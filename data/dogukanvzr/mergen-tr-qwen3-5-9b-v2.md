# dogukanvzr/Mergen-TR-Qwen3.5-9B-v2

## Resumen

Mergen-TR-Qwen3.5-9B-v2 es un ajuste fino en turco del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario dogukanvzr. Su objetivo principal es la correccion de errores ortograficos y gramaticales en turco, tarea en la que mejora de forma sustancial a su modelo base: en el conjunto GECTurk, el exact match pasa de 20,2 (Qwen3.5-9B) a 57,1 con el modo de razonamiento activado.

El modelo mantiene las capacidades de conocimiento, matematicas y seguimiento de instrucciones del modelo base, segun las pruebas de "forgetting gate" del autor (12 tareas superadas, compuesto +0,2 con error estandar 0,2). Ademas, segun las ejecuciones del autor, supera a Bilge-9B-base de TUBITAK BILGEM en conocimiento turco, lectura de opcion multiple, matematicas y ortografia.

La arquitectura subyacente es la de Qwen3.5-9B, un transformer de aproximadamente 9.000 millones de parametros con soporte de razonamiento (etiquetas think) y de entrada imagen-texto. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a usos conversacionales y de generacion de texto en turco e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B) |
| Parametros totales | ~9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Mergen v2 es un ajuste fino (finetune) de Qwen/Qwen3.5-9B, segun los metadatos de la model card. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card menciona un informe tecnico (TECHNICAL_REPORT.md) y un documento de detalles de evaluacion (EVALUATION_DETAILS.md) que no se incluyen en la informacion proporcionada.

El modelo hereda la arquitectura transformer de Qwen3.5-9B, con soporte de razonamiento mediante etiquetas think y capacidad de procesamiento imagen-texto segun los tags del repositorio. Una innovacion destacable documentada por el autor es la reduccion del coste de razonamiento en tareas de correccion ortografica: una correccion tipica consume una mediana de 718 tokens de razonamiento frente a los 6.418 del modelo base.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Razonamiento con modo de pensamiento (etiquetas think), activable o desactivable.
- Correccion ortografica y gramatical en turco, con una mejora notable respecto al modelo base.
- Conocimiento general en turco (evaluado con TR-MMLU y TurkishMMLU).
- Razonamiento matematico de nivel escolar en turco (GSM8K-TR).
- Seguimiento de instrucciones (evaluado con MIF-TR e IFEval-TR).
- Capacidad imagen-texto segun los tags del repositorio (no se detalla en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Correccion ortografica y gramatical en produccion: el modelo puede procesar textos turcos y devolver la version corregida, con un exact match del 57,1% en GECTurk y un F0.5 de 69,4 en texto web de OSCAR, lo que lo hace adecuado para pipelines de normalizacion de contenido generado por usuarios.
- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con modo de razonamiento activable, lo que permite respuestas mas precisas en consultas complejas manteniendo el nivel de conocimiento del modelo base (76,3% en TR-MMLU).
- Educacion y tutoria en turco: con un 90,2% de acierto en GSM8K-TR, el modelo puede resolver y explicar problemas matematicos de nivel escolar, util para plataformas educativas.
- Evaluacion de calidad de textos turcos: el modelo puede integrarse en herramientas de revision editorial para detectar y corregir errores gramaticales antes de publicar.
- Generacion de contenido en turco con instrucciones estrictas: con un 86,6% de precision estricta en IFEval-TR y un 85,6% en MIF-TR, es adecuado para tareas donde el formato de salida debe cumplirse con precision.
- Sistemas de razonamiento con coste controlado: la reduccion del numero de tokens de razonamiento en tareas de correccion (mediana de 718 frente a 6.418) permite desplegar el modelo en escenarios de latencia baja sin perder calidad en la tarea principal.
- Procesamiento de documentos con imagenes: segun los tags del repositorio (image-text-to-text), el modelo podria utilizarse para extraer y corregir texto turco a partir de imagenes, aunque esta capacidad no se detalla en la model card.

## Benchmarks y rendimiento

| Benchmark (items), configuracion | Mergen v2 | Qwen3.5-9B | Diferencia |
|---|---:|---:|---:|
| GECTurk (1.000), exact match, thinking on | 57,1 | 20,2 | +36,9 (1,7) |
| GECTurk (20.769), exact match, plain completion | 53,4 | 46,3 | +7,1 (0,3) |
| OSCAR web GEC (2.408), edit F0.5, thinking off | 69,4 | 67,2 | +2,2 [+1,6, +2,8] |
| TR-MMLU (6.200), accuracy, thinking on | 76,3 | 76,0 | +0,3 (0,4) |
| GSM8K-TR (1.317), accuracy, thinking on | 90,2 | 90,4 | -0,2 (no disponible) |
| TurkishMMLU (900), accuracy, CoT, thinking on, greedy | 85,4 | no disponible | no disponible |
| TurkishMMLU (900), accuracy, zero-shot option log-likelihood | 66,2 | no disponible | no disponible |
| MIF-TR (541), prompt-level strict accuracy | 85,6 | no disponible | no disponible |
| MIF-TR (541), media prompt/instruction, strict y loose | 88,8 | no disponible | no disponible |
| IFEval-TR (350), prompt-level strict accuracy | 86,6 | no disponible | no disponible |

Todos los resultados son declarados por el autor del modelo y no estan verificados (verified: false). Los datos de comparacion con Qwen3.5-9B provienen de la tabla de resultados de la model card; el resto de comparaciones con el modelo base no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 19,3 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) para un modelo de ~9B.
- GPU recomendadas: no disponible. Para un modelo de ~9B en bf16 se requeririan del orden de 18-20 GB de VRAM, lo que encaja en GPUs como A100 40GB, H100 o RTX 4090 (24 GB), pero esta estimacion no esta confirmada por el autor.
- Cabe en GPU consumer: no confirmado; por tamano de pesos, una RTX 4090 (24 GB) seria la candidata mas probable en bf16, y GPUs con menos VRAM requeririan cuantizacion.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. El autor menciona una mediana de 718 tokens de razonamiento para correcciones ortograficas frente a 6.418 del modelo base, pero no se proporcionan cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mergen-TR-Qwen3.5-9B-v2 | ~9B | no disponible | GECTurk 57,1 EM; TR-MMLU 76,3; GSM8K-TR 90,2 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | GECTurk 20,2 EM; TR-MMLU 76,0; GSM8K-TR 90,4 | no disponible | Hugging Face |
| Mergen-TR-Qwen3.5-9B (v1) | ~9B | no disponible | GECTurk 24,6 EM; superado por v2 en 32,5 puntos | Apache 2.0 | Hugging Face |
| Bilge-9B-base (TUBITAK BILGEM) | ~9B | no disponible | Inferior a Mergen v2 en conocimiento turco, lectura, matematicas y ortografia segun el autor | no disponible | no disponible |

La comparativa con Bilge-9B-base se basa en ejecuciones del propio autor bajo el mismo protocolo; no se dispone de resultados publicados de terceros para contrastar. El autor indica que no existe ningun modelo abierto de hasta 15B parametros publicado en 2025 o despues con resultados publicados bajo estos protocolos.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- El modelo esta especializado en turco; su rendimiento en ingles no se detalla en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Existen cuatro pequenas perdidas respecto al modelo base, todas sin plantilla de chat o con el modo de pensamiento desactivado, segun el informe tecnico citado por el autor.
- El modelo puede abrir un segundo bloque de etiquetas think en algunas respuestas, lo que el harness del autor puntua como incorrecto; esto afecta a la comparacion con Mergen v1.
- Riesgo de alucinacion: no se documenta explicitamente en la informacion disponible.
- Sesgos conocidos: no se documentan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Version anterior (Mergen v1): https://huggingface.co/dogukanvzr/Mergen-TR-Qwen3.5-9B
- Informe tecnico: TECHNICAL_REPORT.md (referenciado en la model card, no se proporciona URL directa)
- Detalles de evaluacion: EVALUATION_DETAILS.md (referenciado en la model card, no se proporciona URL directa)
- Dataset GECTurk: https://huggingface.co/datasets/mcemilg/GECTurk-generation
- Dataset OSCAR Turkish GEC: https://huggingface.co/datasets/asimokby/Turkish-GEC-Evaluation
- Dataset TR-MMLU: https://huggingface.co/datasets/alibayram/turkish_mmlu
- Dataset TurkishMMLU: https://huggingface.co/datasets/AYueksel/TurkishMMLU
- Dataset GSM8K-TR: https://huggingface.co/datasets/malhajar/gsm8k_tr-v0.2
- Dataset MIF-TR: https://huggingface.co/datasets/ATH-MaaS/Marco-Bench-MIF
- Dataset IFEval-TR: https://huggingface.co/datasets/bezir/IFEval_tr
