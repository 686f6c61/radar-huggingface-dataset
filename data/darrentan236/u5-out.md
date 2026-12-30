# darrentan236/u5-out

## Resumen

u5-out es un modelo de reconocimiento automático del habla (ASR) obtenido mediante fine-tuning de openai/whisper-tiny sobre el conjunto de datos PolyAI/minds14. Lo publica el usuario darrentan236 en Hugging Face y se distribuye con licencia Apache 2.0, en formato safetensors y compatible con la librería transformers. Con 37.760.640 parámetros totales, es un modelo muy compacto orientado a transcripción de audio en entornos con recursos limitados.

El problema que aborda es la adaptación de un modelo whisper genérico y pequeño a un dominio concreto de atención al cliente (minds14 recoge grabaciones de consultas bancarias). La relevancia de este tipo de fine-tunes radica en que permiten evaluar hasta qué punto un modelo de ~38 millones de parámetros puede especializarse en una tarea acotada y desplegarse en CPU o GPU doméstica.

El autor declara un WER de 0,3196 sobre el conjunto de evaluación de PolyAI/minds14, junto con una pérdida de validación de 0,7032. No se documentan idiomas soportados, composición del dataset ni detalles adicionales de arquitectura en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | 37.760.640 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 según el hub) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

u5-out parte de openai/whisper-tiny, un transformer encoder-decoder diseñado para reconocimiento automático del habla, y lo afina sobre PolyAI/minds14 con el Trainer de transformers (versión 4.57.1). El entrenamiento se realizó durante 4 épocas con un learning rate de 1e-4, batch de entrenamiento efectivo de 16 (batch 8 con 2 pasos de acumulación de gradientes), optimizador AdamW con betas (0,9; 0,999), epsilon 1e-8, scheduler lineal con 50 pasos de warmup y semilla 42. El resultado por época muestra una caída de la pérdida de entrenamiento de 1,1338 a 0,0345, mientras que la pérdida de validación oscila entre 0,6083 y 0,7032, con un WER final de 0,3196.

No se documentan innovaciones técnicas adicionales, datos de preentrenamiento ni técnicas de alineación (RLHF/DPO). El fine-tuning se limita al ajuste supervisado sobre el dataset de evaluación, y el modelo conserva la arquitectura estándar de Whisper sin modificaciones estructurales documentadas.

## Capacidades

- Reconocimiento automático del habla (ASR) en el dominio de PolyAI/minds14 (consultas de atención al cliente, principalmente bancarias).
- Transcripción de audio a texto mediante el pipeline `automatic-speech-recognition` de transformers.
- Compatible con la infraestructura de transformers y con el formato safetensors.
- No se declaran capacidades de generación de texto libre, razonamiento, código, matemáticas, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento (etiquetas think) en la información disponible.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo puede convertir grabaciones de consultas bancarias en texto para su posterior análisis, aprovechando el ajuste específico sobre minds14.
- Prototipado de pipelines ASR en entornos de bajo recurso: con ~38 millones de parámetros, puede ejecutarse en CPU o GPU doméstica para validar flujos de transcripción antes de invertir en modelos mayores.
- Anonimización y minado de datos de voz: transcribir conjuntos de audio para extraer información estructurada en tareas de búsqueda o clasificación posterior.
- Evaluación educativa o de investigación: servir como referencia de línea base en experimentos sobre fine-tuning de modelos ASR pequeños.
- Integración en aplicaciones embebidas o de borde: su tamaño reducido permite desplegarlo en dispositivos con poca memoria.
- Benchmark de comparación de técnicas de fine-tuning: útil como punto de partida para medir el impacto de hiperparámetros en WER dentro de whispers pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | PolyAI/minds14 | WER | 0,3196 |
| Evaluación | PolyAI/minds14 | Loss | 0,7032 |
| Evaluación | PolyAI/minds14 | WER Ortho | 0,3264 |

Evolución por época según la model card:

| Training Loss | Epoch | Validation Loss | WER | WER Ortho |
|---|---|---|---|---|
| 1,1338 | 1,0 | 0,6083 | 0,3270 | 0,3329 |
| 0,3907 | 2,0 | 0,6893 | 0,3572 | 0,3636 |
| 0,1081 | 3,0 | 0,6899 | 0,5620 | 0,5661 |
| 0,0345 | 4,0 | 0,7032 | 0,3196 | 0,3264 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 150 MB para los pesos, más memoria adicional para activaciones y procesado de audio (típicamente < 1 GB en total).
- VRAM estimada en fp16/bf16: en torno a 75-100 MB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona también en CPU.
- GPU de consumo: cabe sin problemas en RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con soporte CUDA o sin él.
- Opciones de despliegue: pipeline de transformers, servidores de inferencia compatibles con transformers (por ejemplo, TGI o vLLM si se adapta), y exportación a ONNX o GGUF mediante herramientas externas (no documentada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| u5-out (darrentan236) | 37,76 M | No disponible | WER 0,3196 en minds14 | Apache 2.0 | Hugging Face |
| openai/whisper-tiny (base) | 39 M aprox. | No disponible | No especificado en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M aprox. | No disponible | No especificado en esta ficha | Apache 2.0 | Hugging Face |

La comparativa detallada con modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado específicamente sobre PolyAI/minds14 y puede degradar su rendimiento fuera de ese dominio.
- No se declararon sesgos conocidos ni evaluación fuera del conjunto de evaluación.
- Riesgo de alucinación en transcripciones de audio ruidoso o dominios distintos; el WER de 0,3196 implica aproximadamente un 32 % de error de palabra en evaluación.
- La ausencia de idiomas declarados es una carencia de documentación que debe tenerse en cuenta antes de usarlo en producción.
- La pérdida de validación empeora a partir de la época 2 (de 0,6083 a 0,7032) mientras la pérdida de entrenamiento sigue bajando, lo que sugiere sobreajuste; la época 4 mejora el WER pese a ello.
- No hay resultados de benchmarks verificados; los datos son declarados por el autor.
- Compatibilidad con cuantización y despliegue en motores de terceros no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/darrentan236/u5-out
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
