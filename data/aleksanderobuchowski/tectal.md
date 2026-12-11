# AleksanderObuchowski/Tectal

## Resumen

Tectal es un modelo de decisión orientado a preguntas de opción múltiple en polaco e inglés, desarrollado por AleksanderObuchowski. A diferencia de un modelo generativo convencional, recibe una pregunta, entre 2 y 26 opciones y un contexto opcional, y devuelve una probabilidad para cada opción. Se distribuye como un modelo derivado de `google/gemma-4-31b-it` mediante cuantización (relación declarada: cuantizado), con pesos safetensors, GGUF, W4A16 Marlin y MLX 4-bit.

El modelo ofrece dos modos de funcionamiento. El modo rápido (`mode="fast"`) responde en una sola pasada hacia delante con pesos fusionados, sin sobrecarga de LoRA en tiempo de ejecución, y aplica una comprobación adaptativa del orden de las opciones. El modo de razonamiento (`mode="think"`) razona primero en un canal oculto de pensamiento y después lee las probabilidades de las opciones. Según la model card, alcanza un 92,0-92,3% en sus tareas de decisión en modo rápido y un 92,6% en MMLU en modo razonamiento.

Es relevante para desarrolladores que necesitan un componente de clasificación o selección entre alternativas con contexto largo y cobertura bilingüe polaco-inglés, con opciones de despliegue en CPU, GPU de consumo, servidores GPU y Apple Silicon. La licencia es de tipo research-preview con acceso restringido mediante solicitud manual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-31b-it (cuantizado); pesos fusionados en modo rápido y adaptador LoRA en modo razonamiento |
| Parametros totales | 122.429.440 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_M (GGUF), W4A16 Marlin, MLX 4-bit |
| Idiomas soportados | pl, en |
| Licencia | research-preview (other, con acceso restringido por solicitud) |
| Formato de pesos | safetensors, GGUF, W4A16 Marlin, MLX 4-bit |

## Arquitectura y entrenamiento

Tectal se construye sobre `google/gemma-4-31b-it` en relación de cuantización, con un adaptador LoRA (`tectal-adapter.gguf`) para el modo de razonamiento y pesos fusionados para el modo rápido. El modelo está etiquetado con `custom_code` y requiere `transformers`. La salida no es texto libre sino una distribución de probabilidad sobre las opciones proporcionadas, lo que lo convierte en un modelo de decisión y no en un generador.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí describe dos innovaciones operativas: la fusión de pesos para eliminar la sobrecarga de LoRA en inferencia rápida y la comprobación adaptativa del orden de opciones, que solo ejecuta la pasada en orden inverso cuando `max(p) < 0.90`. El modo de razonamiento emplea un canal oculto de pensamiento antes de leer las probabilidades.

## Capacidades

- Selección entre 2 y 26 opciones con contexto opcional, devolviendo probabilidad por opción.
- Modo rápido de una sola pasada con pesos fusionados.
- Modo de razonamiento con canal oculto de pensamiento (etiquetas think).
- Comprobación adaptativa del orden de las opciones para mitigar sesgos posicionales.
- Soporte bilingüe polaco e inglés.
- Respuesta a preguntas tipo examen en polaco (80,5% según la model card).
- Rendimiento en MMLU del 92,6% en modo razonamiento.
- Compatibilidad de despliegue con llama.cpp, vLLM y mlx-lm.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Evaluación automática de exámenes tipo test: el modelo recibe el enunciado, las opciones y el contexto y devuelve la probabilidad de cada respuesta, útil para sistemas de corrección con umbral de confianza.
- Enrutamiento de consultas en atención al cliente: dado un mensaje y un conjunto de intenciones predefinidas, selecciona la más probable con una puntuación calibrada.
- Clasificación documental con contexto largo: permite elegir entre categorías predefinidas usando el contexto adjunto, sin generar texto libre.
- Sistemas de recomendación con opciones cerradas: ordena candidatos (productos, artículos, rutas) por probabilidad en una sola pasada.
- Verificación de respuestas en pipelines RAG: dado un contexto recuperado y varias respuestas candidatas, selecciona la más consistente con el contexto.
- Soporte a decisiones clínicas o legales asistidas: selección entre alternativas predefinidas con probabilidad explícita, facilitando la revisión humana.
- Despliegue en Apple Silicon para prototipado: el formato MLX 4-bit permite ejecutar el modelo en Macs con 32 GB o más de memoria.

## Benchmarks y rendimiento

| Benchmark / formato | Resultado | Notas |
|---|---|---|
| Tareas de decisión, tectal-fast-IQ3_M.gguf | 92,0% | ~155 ms de latencia mediana en GPU |
| Tareas de decisión, w4/ (W4A16 Marlin) | 92,3% | ~91 ms de latencia mediana; 10-20 dec/s en batching |
| Tareas de decisión, mlx/ (MLX 4-bit) | 91,7% | Apple Silicon |
| Tareas de decisión, modo razonamiento | 90,1% | tectal-base-IQ3_M.gguf + tectal-adapter.gguf |
| Preguntas de examen en polaco, modo razonamiento | 80,5% | Según model card |
| MMLU, modo razonamiento | 92,6% | Según model card |

No se han publicado resultados adicionales de benchmarks (HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,4 GiB para IQ3_M (CPU y GPU de 16 GiB), 18,4 GiB para W4A16 Marlin (servidores de 24 GiB o más), 16,7 GiB para MLX 4-bit (Macs con 32 GB o más de memoria).
- GPU recomendadas: GPU de 16 GiB para el formato GGUF IQ3_M; GPU de 24 GiB o más para el formato Marlin con vLLM.
- Cabe en GPU de consumo: sí, en GPUs de 16 GiB con el formato IQ3_M.
- Opciones de despliegue: llama.cpp (GGUF), vLLM (W4A16 Marlin), mlx-lm (Apple Silicon), transformers con `custom_code`.
- Latencia y throughput: ~155 ms mediana en GPU con IQ3_M; ~91 ms mediana y 10-20 dec/s en batching con Marlin.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tectal | 122,4 M (pesos cuantizados de gemma-4-31b-it) | no disponible | Decisión de opción múltiple pl/en | research-preview | Hugging Face, acceso restringido |
| Modelos de clasificación tipo BERT | Variable | no disponible | Clasificación de texto | Variable | Amplia |
| Gemma-4-31b-it base | 31 B | no disponible | Generación de texto | Gemma | Amplia |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia research-preview con acceso restringido mediante solicitud manual; no se garantiza uso comercial.
- El modelo está limitado a polaco e inglés.
- Solo devuelve probabilidades sobre opciones predefinidas; no genera texto libre.
- Riesgo de alucinación en el modo de razonamiento al usar el canal de pensamiento.
- La longitud de contexto no está documentada.
- El sesgo posicional se mitiga parcialmente mediante la comprobación adaptativa, que solo se activa cuando `max(p) < 0.90`.
- El número de parámetros reportado (122,4 M) no coincide con el tamaño del modelo base (31 B), lo que sugiere pesos cuantizados o parciales; conviene verificar la integridad del despliegue.
- No hay información sobre sesgos demográficos o lingüísticos específicos.

## Enlaces

- Hugging Face: https://huggingface.co/AleksanderObuchowski/Tectal
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
