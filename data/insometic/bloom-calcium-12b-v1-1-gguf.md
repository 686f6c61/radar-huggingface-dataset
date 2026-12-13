# Insometic/Bloom-Calcium-12B-v1.1-GGUF

## Resumen

Bloom Calcium 12B v1.1 es un modelo de lenguaje de 12B parámetros derivado de `google/gemma-4-12b-it`, publicado por el usuario Insometic en formato GGUF cuantizado con imatrix Q4_K_M. Se distribuye como un modelo "standalone" pensado para despliegue local directo en LM Studio, Ollama y llama.cpp, con un enfoque explícito en caber en menos de 12 GB de VRAM. La versión v1.1 traslada todas las mejoras directamente a los pesos del modelo, eliminando la dependencia de un pipeline de verificación externo que caracterizaba a la v1.0.

El modelo conserva la plantilla de chat nativa de Gemma 4 sin modificaciones, lo que permite el cumplimiento de system prompts ajenos y una terminación limpia de turnos. Incorpora modos de razonamiento integrados (etiquetas think para los modos Standard y deep, y un modo fast sin razonamiento) y está orientado a instrucciones estrictas, matemáticas y seguimiento de instrucciones multilingüe en inglés, alemán, francés, español y chino.

Su relevancia actual radica en que ofrece un equilibrio entre tamaño (12B), huella de memoria (menos de 12 GB de VRAM en contexto de 8K) y rendimiento en tareas de instrucción y matemáticas, lo que lo hace desplegable en GPUs de consumo de gama alta. La licencia es Gemma Terms of Use, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 (transformer, 48 capas) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion (los benchmarks se ejecutaron con `-c 8192`) |
| Tipos de cuantizacion | imatrix Q4_K_M (4,95 BPW, 667 tensores) |
| Idiomas soportados | en, de, fr, es, zh, multilingual |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | GGUF (safetensors para los parametros originales del modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma4` del modelo `google/gemma-4-12b-it`, con 12B parámetros y 48 capas. La información proporcionada no detalla la composición del dataset de entrenamiento ni el número de tokens utilizados. La model card menciona el uso de DPO (etiqueta `dpo`), lo que sugiere una fase de optimización por preferencias tras el ajuste supervisado, aunque no se especifican los detalles del proceso.

La innovación principal de la v1.1 es que todas las mejoras residen en los pesos del modelo, sin inyección de identidad codificada ni dependencia de un pipeline de verificación externo. Se preserva la plantilla de chat nativa de Gemma 4 (Jinja, `--jinja`) y se elimina la necesidad de `dry_multiplier`, manteniendo una ortografía UTF-8 limpia en alemán e inglés con `repeat_penalty = 1.0`. La cuantización imatrix Q4_K_M se aplicó sobre 667 tensores con 4,95 bits por peso.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones estrictas (IFEval).
- Razonamiento matemático con resolución de problemas de nivel competitivo (MATH-500).
- Modos de razonamiento integrados: modo fast (sin razonamiento, baja latencia), modo Standard y modo deep (con razonamiento estructurado y autoverificación interna en el canal de pensamiento nativo).
- Cumplimiento de system prompts ajenos y terminación limpia de turnos con `<turn|>`.
- Capacidades multilingües en inglés, alemán, francés, español y chino.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidad especial: modo de pensamiento con etiquetas think y presupuesto de razonamiento configurable (`--reasoning-budget`).

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno en LM Studio u Ollama con una huella de VRAM inferior a 12 GB, adecuado para equipos con una única GPU de consumo de gama alta.
- Resolución de problemas matemáticos: con un 81,8% en MATH-500 en una sola pasada, es adecuado para tutoría o verificación de cálculos, usando el modo deep con presupuesto de razonamiento de 2048 tokens.
- Seguimiento estricto de instrucciones en producción: su 90,9% prompt-strict en IFEval lo hace útil para pipelines donde el formato de salida y las restricciones del prompt deben respetarse sin un wrapper de verificación externo.
- Generación de contenido multilingüe: cubre inglés, alemán, francés, español y chino, útil para aplicaciones de traducción o redacción en varios idiomas con un solo modelo.
- Despliegue en entornos con recursos limitados: al caber en menos de 12 GB de VRAM en contexto de 8K, puede ejecutarse en estaciones de trabajo con una sola GPU consumer para prototipado e inferencia local.
- Chat de baja latencia: el modo fast con razonamiento desactivado y `max_tokens` de 1024-2048 ofrece respuestas directas para consultas simples y atención al usuario en tiempo real.
- Procesamiento por lotes con llama.cpp: la integración con `llama-server` y `--jinja` permite servir el modelo en pipelines de inferencia locales con cuantización Q4_K_M y 667 tensores.

## Benchmarks y rendimiento

Los benchmarks fueron ejecutados contra `llama-server` en una sola pasada, con `temperature = 0.3`, `top_p = 0.9`, `top_k = 40`, `repeat_penalty = 1.0`, `dry_multiplier = 0.0`, `seed = 42`, `--jinja`, `-c 8192 -ngl all -fa on -np 1`.

| Benchmark | v1.0 (pipeline externo) | v1.1 (single-pass) | Delta |
|---|---|---|---|
| google/IFEval (prompt-strict, 541) | 67,3% (364/541) | 90,9% (492/541) | +23,6 pp |
| google/IFEval (instruction-strict, 834) | 75,8% (632/834) | 93,6% (781/834) | +17,8 pp |
| HuggingFaceH4/MATH-500 (500) | 77,4% (387/500) | 81,8% (409/500) | +4,4 pp |

Desglose de MATH-500 por dificultad:

| Nivel | Correctos | Precision |
|---|---|---|
| Nivel 1 | 41/43 | 95,3% |
| Nivel 2 | 86/90 | 95,6% |
| Nivel 3 | 95/105 | 90,5% |
| Nivel 4 | 102/128 | 79,7% |
| Nivel 5 | 85/134 | 63,4% |

Detalles de protocolo: IFEval con `--reasoning-budget 768` y `max_tokens = 2048`, latencia media de 10,05 s por prompt; MATH-500 con `--reasoning-budget 2048` y `max_tokens = 4096`, latencia media de 21,25 s por problema y tasa de extracción parseable de `\boxed{...}` del 87,4% (437/500). No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~9,95 GiB a contexto de 4K (delta de modelo ~7,87 GiB); 11,56 GiB (11.837 MiB) a contexto de 8K, medido con `nvidia-smi` durante una ejecución completa de 4,5 h.
- Tamaño del archivo: 6,87 GiB (7.381.383.328 bytes) para la cuantización Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos en la información; por la huella de VRAM, encaja en GPUs de consumo de gama alta con al menos 12 GB y en GPUs profesionales tipo A100/H100 con holgura.
- Cabe en GPU consumer: sí, siempre que dispongan de al menos ~12 GB de VRAM para contexto de 8K.
- Opciones de despliegue: LM Studio, Ollama, llama.cpp (`llama-server` con `--jinja`, `-ngl all`, `-fa on`).
- Latencia y throughput: latencia media de 10,05 s por prompt en IFEval y 21,25 s por problema en MATH-500, medidas en el hardware del autor (no especificado). Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se indican los aspectos estructurales conocidos:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Bloom Calcium 12B v1.1 | 11,9B | no disponible (benchmarks a 8K) | Gemma | GGUF Q4_K_M |
| google/gemma-4-12b-it (base) | 12B | no disponible | Gemma | safetensors |
| Alternativas de 12B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia Gemma Terms of Use: el uso comercial está sujeto a las condiciones de dicha licencia, que deben revisarse antes de un despliegue en producción.
- Riesgo de alucinación: no se documenta en la información proporcionada, pero es inherente a los modelos de lenguaje; la tasa de extracción parseable en MATH-500 es del 87,4%, lo que implica que un 12,6% de las respuestas no produjeron un resultado extraíble.
- Rendimiento matemático desigual: la precisión cae al 63,4% en problemas de nivel 5 de MATH-500, frente al 95% en niveles 1-2.
- Longitud de contexto: no se declara explícitamente en la información; los benchmarks se ejecutaron con 8K, por lo que no hay garantía documentada de contexto superior.
- Idiomas: aunque se listan en, de, fr, es, zh y multilingual, no se aportan métricas por idioma ni garantías de calidad fuera del inglés y el alemán, que son los que la model card destaca.
- Dependencia de configuración: el autor recomienda mantener `dry_multiplier = 0.0` y `repeat_penalty = 1.0` para preservar la ortografía alemana; desviarse de estos valores puede degradar la calidad.
- Tool calling y uso agéntico: no documentados en la información disponible, por lo que no deben asumirse en producción.
- Datos de entrenamiento y sesgos: no se detalla la composición del dataset ni se documentan sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Insometic/Bloom-Calcium-12B-v1.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Benchmark IFEval: https://huggingface.co/datasets/google/IFEval
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
