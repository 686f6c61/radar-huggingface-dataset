# Delta-OPD/Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-4b-adaptive-kl

## Resumen

Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-4b-adaptive-kl es un modelo de lenguaje de 4.411.424.256 parámetros derivado de Qwen/Qwen3-4B mediante destilación on-policy Delta-OPD con regularización KL adaptativa. Lo publica el grupo Delta-OPD como parte de un experimento de destilación en el que dos profesores de 7B (Polaris-7B y RLinf-7B, ambos con DeepSeek-R1-Distill-Qwen-7B como referencia) transfieren capacidades de razonamiento matemático a un estudiante de 4B.

El modelo se centra en razonamiento matemático y conversación en inglés y chino, y se distribuye en formato BF16 de Hugging Face con licencia Apache 2.0. Su relevancia radica en mostrar el resultado de una técnica de destilación con coeficiente KL que se ajusta dinámicamente según la recompensa del lote, un enfoque poco habitual frente a la destilación clásica con KL fija.

Al tratarse de un modelo de investigación con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parámetros totales | 4.411.424.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en BF16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, formato Hugging Face) |

## Arquitectura y entrenamiento

El estudiante es Qwen/Qwen3-4B, un transformer decoder-only de 4.4B parámetros. El entrenamiento aplica destilación on-policy Delta-OPD con dos profesores de 7B (Polaris-7B y RLinf-7B) y regularización KL adaptativa contra el estudiante inicial congelado. El coeficiente KL arranca en 2.5 y se actualiza una vez por paso global: se multiplica por 0.99 cuando la recompensa media ponderada por lote (`delta_opd/weighted_reward_token_mean`) es negativa y por 1.01 cuando es positiva, con recorte al intervalo [0.5, 2.5].

El entrenamiento se realizó con 8 GPU, 300 pasos, 128 prompts × 4 respuestas por paso, longitud máxima de respuesta de 2.048 tokens, AdamW con learning rate 1e-6. El checkpoint exportado es `global_step_90`, convertido de FSDP a BF16 mediante `scripts/convert_fsdp_to_hf.sh`. La selección de checkpoint se hizo con validación durante el entrenamiento (pasos 30, 60, …, 300), usando como puntuación la media a partes iguales de la precisión en AIME24 y AIME25 (`mean@32`, 30 preguntas por dataset, 32 muestras por pregunta). Los conjuntos de test no se usaron para la selección.

## Capacidades

- Generación de texto y razonamiento matemático, con énfasis en problemas de competición (AIME).
- Razonamiento multi-paso y modo de pensamiento, heredado del linaje Qwen3 y de los profesores destilados de DeepSeek-R1.
- Conversación multi-turno mediante plantilla de chat de Qwen3.
- Multilingüe limitado a inglés y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está destilado específicamente para razonamiento matemático y muestra un 72,6 % de precisión media en AIME24/AIME25 (mean@32), lo que lo hace adecuado para bancos de problemas de nivel avanzado.
- Generación de soluciones paso a paso en inglés y chino: útil para asistentes educativos bilingües que necesiten explicar derivaciones matemáticas.
- Investigación en destilación: sirve como referencia reproducible del método Delta-OPD con KL adaptativa para comparar frente a destilación con KL fija.
- Evaluación de técnicas de selección de checkpoint: el modelo documenta la selección por validación en AIME, útil como caso de estudio metodológico.
- Prototipado de asistentes conversacionales en entornos de investigación, dado su formato de chat y su licencia permisiva.
- Fine-tuning posterior sobre dominios matemáticos o científicos, aprovechando la base Qwen3-4B y la licencia Apache 2.0.

## Benchmarks y rendimiento

| Checkpoint | AIME24 acc mean@32 | AIME25 acc mean@32 | Media |
|---|---|---|---|
| 90 (seleccionado) | 0.7479 | 0.7042 | 0.7260 |
| 300 | 0.7406 | 0.6740 | 0.7073 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 10-12 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia cómoda en BF16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantización de 4 bits, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: transformers (uso documentado en la model card), vLLM, TGI (tag `text-generation-inference`), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-4b-adaptive-kl | 4.41B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base) | 4.0B aprox. | no disponible | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (referencia de los profesores) | 7B aprox. | no disponible | no disponible en la información | Hugging Face |

El modelo comparte base con Qwen3-4B y se diferencia por la destilación desde dos profesores de 7B. Frente a DeepSeek-R1-Distill-Qwen-7B, reduce el tamaño a 4.4B manteniendo un enfoque de razonamiento matemático. No se dispone de comparativas de rendimiento con otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; los modelos de razonamiento matemático pueden generar cadenas plausibles pero incorrectas.
- Limitaciones de idioma: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto: no disponible; el entrenamiento usó respuestas de hasta 2.048 tokens, lo que puede limitar el rendimiento en contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los profesores (Polaris-7B, RLinf-7B, DeepSeek-R1-Distill-Qwen-7B) no se redistribuyen y sus términos deben consultarse por separado.
- El checkpoint seleccionado (paso 90) se eligió con validación en AIME, por lo que puede existir sobreajuste a ese tipo de problemas.
- No se incluyen checkpoints de entrenamiento, estados del optimizador, logs ni trayectorias de generación, lo que limita la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/Delta-OPD/Delta-OPD-polaris-7b-plus-rlinf-7b-to-qwen3-4b-adaptive-kl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Referencia de los profesores: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
