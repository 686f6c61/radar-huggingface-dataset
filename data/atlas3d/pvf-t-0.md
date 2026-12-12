# Atlas3D/PVF-T-0

## Resumen

PVF-T-0 es una colección de adaptadores LoRA y micro-aLoRAs experimentales publicada por Atlas3D, no un modelo base entrenado desde cero. El repositorio agrupa pesos de adaptadores obtenidos durante el seguimiento empírico "PVF-T-0" (un experimento de falsificación y verificación de hipótesis sobre modelos existentes) y los vincula a modelos base de terceros fijados por hash SHA-256, que no se redistribuyen. Los adaptadores principales son LoRA de 24 000 pasos de entrenamiento del tipo iCoT-SI, aplicados sobre Qwen3.5-4B, Gemma-4-E4B-it y Qwen3.5-0.8B.

El interés del artefacto es metodológico más que de rendimiento: documenta un protocolo de evaluación con controles falsificados (por ejemplo, un adaptador sin replay que colapsa la métrica X_mcq y se registra explícitamente como control falsificado) y publica sumas SHA-256 de cada peso para garantizar reproducibilidad. El tamaño del repositorio es de 0,6 GB, coherente con un conjunto de adaptadores y no con pesos completos.

No hay información sobre arquitectura propia, datos de entrenamiento, idiomas soportados ni resultados de benchmarks estándar. La licencia declarada es MIT y el pipeline no está especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA / micro-aLoRA sobre transformers de terceros (Qwen3.5-4B, Gemma-4-E4B-it, Qwen3.5-0.8B); arquitectura base no disponible |
| Parametros totales | No disponible (el repo pesa 0,6 GB en adaptadores; los modelos base no se incluyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de adaptadores LoRA); modelos base referenciados, no incluidos |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo propio, sino adaptadores de bajo rango (LoRA y micro-aLoRA) entrenados sobre tres modelos base: Qwen3.5-4B, Gemma-4-E4B-it y Qwen3.5-0.8B. Los checkpoints principales son LoRA de 24 000 pasos del esquema denominado iCoT-SI. La model card menciona además "prelude-reinjector collars" y "Householder adapters", que se suben a medida que terminan las ejecuciones en GPU, pero no se detalla su arquitectura interna ni el número de rangos, capas objetivo o hiperparámetros.

No se especifican el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias. El único dato de evaluación cualitativo es que el adaptador sobre Qwen3.5-4B alcanza un 90,0 % de "paridad silenciosa" y un 100 % en OOD con d=16, mientras que la variante sin replay colapsa la métrica X_mcq y se registra como control falsificado. Estos valores no son comparables con benchmarks estándar y no se acompañan de la definición de las métricas.

## Capacidades

- Aplicación de adaptadores LoRA sobre modelos base Qwen3.5 y Gemma-4, sin capacidades propias declaradas.
- El adaptador de Qwen3.5-4B se describe con paridad silenciosa del 90,0 % y 100 % en OOD d=16 según el protocolo del autor.
- El adaptador sobre Gemma-4-E4B-it se usa como línea base de reevaluación con `<|im_end|>` limpio.
- El adaptador sobre Qwen3.5-0.8B se emplea como ancla del "suelo de aprendibilidad" por debajo de 3B.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Reproducción de experimentos de falsificación: cargar los checkpoints `.pt` sobre los modelos base fijados por SHA-256 para replicar las métricas de paridad silenciosa y OOD del protocolo PVF-T-0.
- Auditoría de metodología de evaluación: usar el control falsificado (adaptador sin replay con X_mcq colapsada) como ejemplo documentado de cómo detectar adaptadores que no generalizan.
- Investigación sobre adaptadores de bajo rango: comparar el comportamiento de un mismo LoRA de 24K pasos aplicado a modelos de 0,8B, 4B y un modelo tipo Gemma-4 para estudiar el suelo de aprendibilidad.
- Verificación de integridad de artefactos: emplear `SHA256SUMS.txt` y los hashes de `config.json` y `tokenizer.json` para validar que los modelos base no han sido alterados antes de evaluar.
- Estudio de estabilidad de plantillas de chat: el checkpoint sobre Gemma-4-E4B-it sirve como referencia para reevaluaciones con tokens de fin de turno limpios (`<|im_end|>`).
- Docencia y divulgación: el dashboard y el repositorio de evidencias permiten ilustrar un flujo completo de experimento con controles negativos y trazabilidad de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos son internos al protocolo del autor (90,0 % de paridad silenciosa, 100 % OOD d=16, colapso de X_mcq en el control sin replay) y no son comparables con MMLU, HumanEval, GSM8K ni otras métricas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; depende del modelo base sobre el que se apliquen (0,8B, 4B o Gemma-4-E4B).
- GPU recomendadas: no disponibles. Los modelos base de 0,8B y 4B son compatibles con GPU de consumo en cuantizaciones habituales, pero el autor no publica requisitos.
- Compatibilidad con GPU de consumo: previsible para los modelos base pequeños, no verificada por el autor.
- Opciones de despliegue: los checkpoints están en formato `.pt`, por lo que requieren carga mediante PyTorch y las librerías de PEFT/Hugging Face; no se ofrecen pesos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/PVF-T-0 | Colección de adaptadores LoRA | No disponible (0,6 GB de adaptadores) | No disponible | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | Modelo base transformer | 4B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado por hash) |
| google/gemma-4-E4B-it | Modelo base transformer | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado por hash) |
| Qwen/Qwen3.5-0.8B | Modelo base transformer | 0,8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face (referenciado por hash) |

La comparación directa con adaptadores LoRA de otros autores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el modelo base correspondiente y la configuración exacta, los checkpoints `.pt` no son utilizables.
- Ausencia total de benchmarks estándar; las métricas publicadas son internas al protocolo del autor y no están definidas en la model card.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.
- No se documentan sesgos, riesgo de alucinación, idiomas soportados ni limitaciones de contexto.
- El adaptador sin replay se declara explícitamente como control falsificado con X_mcq colapsada; no debe interpretarse como un adaptador funcional.
- La licencia MIT se aplica a los artefactos publicados, pero el uso comercial de los modelos base subyacentes depende de las licencias de Qwen y Google, que no se detallan aquí.
- El repositorio se actualiza automáticamente con nuevos adaptadores a medida que terminan las ejecuciones, por lo que su contenido puede cambiar sin versionado semántico.
- No hay información sobre el pipeline de inferencia ni sobre compatibilidad con frameworks de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/PVF-T-0
- Dashboard del proyecto: https://atlas3dss.github.io/PVF-T-0/
- Repositorio de evidencias en GitHub: https://github.com/Atlas3DSS/PVF-T-0
- Colección en Hugging Face: https://huggingface.co/collections/Atlas3D/pvf-t-0-6b1da3be12c6bd26d1593d44
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Gemma-4-E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
