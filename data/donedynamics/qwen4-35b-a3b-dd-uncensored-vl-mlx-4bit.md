# donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit

## Resumen

Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, editado por el usuario donedynamics para eliminar los mecanismos de rechazo (abliterated/uncensored) y optimizado para ejecucion en Apple Silicon. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y torre de vision preservada, lo que lo convierte en un modelo multimodal image-text-to-text.

El modelo resuelve el problema de desplegar un LLM de gran tamano con capacidades de vision en hardware de consumo de Apple, manteniendo una perplexity cercana a la del modelo en bf16 (9,173 frente a 9,069). La edicion DD-Uncensored elimina las direcciones de rechazo del modelo original, reduciendo la tasa de rechazo en el conjunto de prueba harmful_behaviors de aproximadamente el 90% a 0 de 100. Incluye ademas una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de 35B con contexto de 1M en un Mac Studio con M3 Ultra, con velocidades de decodificacion de 61,3 tok/s (119,3 tok/s con MTP) y un pico de memoria de 39,2 GB a 16K de contexto, usando una receta de cuantizacion mixta que preserva los modulos criticos en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 57.840.380.563 (57,84B segun safetensors) |
| Parametros activos | ~3B por token (35B-A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4-bit mixta (4,5 bits/peso), 6-bit, 8-bit, bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano en disco | 37,2 GB (repo 73,7 GB) |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Vision | si, torre de vision preservada en bf16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con cuatro flujos residuales mezclados mediante modulos hyper-connection mixers, y una torre de vision para entrada multimodal. La compilacion MLX mantiene estos mixers en bf16 porque la cuantizacion uniforme a 4 bits degrada gravemente la perplexity (de 8,913 a 11,945); la receta final combina embeddings y lm_head en 8-bit, grupo de tamano 32 para el resto y la torre de vision en bf16, logrando una perplexity de 8,926 (frente a 8,913 del bf16). Incluye una cabeza de prediccion multi-token (MTP) de una capa MoE con 31 tensores, que permite decodificacion especulativa y eleva la velocidad de 61,3 a 119,3 tok/s.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de RLHF/DPO del modelo base en la informacion proporcionada. La edicion DD-Uncensored se realizo leyendo las direcciones de rechazo del modelo original, buscando la intensidad de edicion contra un presupuesto de deriva medido y verificando el resultado en cada precision con thinking activado y desactivado.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo thinking (etiquetas think) activable o desactivable mediante `enable_thinking`.
- Comprension de imagenes (image-text-to-text) con torre de vision funcional: identificacion de formas, colores y texto en imagenes.
- Generacion de codigo, matematicas y salida estructurada (JSON) segun las pruebas de sanity.
- Soporte multilingue parcial verificado en turco y ruso en las pruebas de sanity.
- Decodificacion especulativa mediante cabeza MTP para acelerar la generacion.
- Capacidad de seguir instrucciones y plantillas de chat con `apply_chat_template`.
- No se menciona soporte explicito de tool calling ni function calling en la informacion disponible.
- No se menciona soporte de audio.

## Casos de uso

- Procesamiento de documentos largos: gracias a su contexto de 1M tokens, puede analizar contratos, informes o libros completos en una sola pasada sin truncamiento, manteniendo coherencia entre secciones distantes.
- Analisis de imagenes en flujos de trabajo locales: la torre de vision permite extraer informacion de capturas, diagramas o fotografias en un Mac Studio sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Asistente de codigo en local: con 3B parametros activos y 61 tok/s de decodificacion, es viable para autocompletado, revision de codigo y generacion de tests en un entorno de desarrollo sobre Apple Silicon.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated con 0/100 rechazos en harmful_behaviors, sirve para estudiar comportamientos sin filtros y comparar con el modelo original en tareas de red teaming controlado.
- Generacion de contenido creativo sin restricciones: la edicion uncensored es adecuada para ficcion, guiones o narrativa que requieran tematicas que el modelo original rechazaria.
- Prototipado multimodal en local: combinacion de vision y texto con contexto largo para tareas de descripcion de imagenes, VQA y razonamiento sobre documentos escaneados.
- Evaluacion de recetas de cuantizacion: el repositorio documenta el impacto de cada paso de cuantizacion en perplexity, util como referencia para quien quiera replicar el proceso con otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento medidos por el autor son:

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplexity | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (este) | 36,6 GB | 61,3 tok/s | 54,8 tok/s | 2607,7 tok/s | 39,2 GB | 9,173 (+0,104) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,5 tok/s | 2540,9 tok/s | 48,7 GB | 9,042 (-0,027) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,6 tok/s | 2596,5 tok/s | 62,5 GB | 9,042 (-0,027) | 6/6 |
| bf16 | 112,0 GB | 47,0 tok/s | 42,9 tok/s | 2600,9 tok/s | 114,4 GB | 9,069 (+0,000) | 6/6 |

Con MTP activado, la velocidad de decodificacion del build 4bit alcanza 119,3 tok/s (frente a 61,3 sin MTP) en M3 Ultra con prompt de 4K y thinking desactivado. La prueba de vision sintetica (640x480 con circulo rojo, cuadrado azul, triangulo verde y texto "MLX 2026") obtuvo 4/4 aciertos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 39,2 GB de pico a 16K de contexto para el build 4bit; 37,2 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada. Medido en Mac Studio con M3 Ultra y 512 GB de RAM.
- No esta disenado para GPU NVIDIA; requiere el stack MLX de Apple.
- Cabe en equipos Apple con al menos 48 GB de memoria unificada (dejando margen para el sistema); 64 GB o mas es recomendable para contextos largos.
- Despliegue: `mlx-lm` con soporte para la arquitectura `qwen4_moe`, disponible en el PR ml-explore/mlx-lm#2141 o en la rama `qwen4-moe-vision` del fork de jundot. Requiere `trust_remote_code` por el tokenizer remoto.
- Dependencias adicionales: `tiktoken` y `xgrammar`.
- Throughput medido: prefill de ~2600 tok/s a 16K, decodificacion de 61,3 tok/s (119,3 con MTP).
- No compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicacion, al no existir soporte upstream para `qwen4_moe` en esas herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit | 35B (3B activos) | 1M | Si | Apache 2.0 | MLX, Apple Silicon |
| Qwen4-35B-A3B (base) | 35B (3B activos) | 1M | Si | Apache 2.0 | Multiples formatos |
| Build 6bit del mismo modelo | 35B (3B activos) | 1M | Si | Apache 2.0 | MLX, 46,1 GB |
| Build bf16 del mismo modelo | 35B (3B activos) | 1M | Si | Apache 2.0 | MLX, 112 GB |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar los rechazos (abliterated), lo que implica que puede generar contenido danino, ofensivo o ilegal sin filtros; no es adecuado para despliegues publicos sin moderacion adicional.
- Riesgo elevado de alucinacion, comun en modelos de este tamano, y agravado por la ausencia de mecanismos de rechazo.
- La cuantizacion 4-bit introduce una degradacion de perplexity de +0,104 respecto a bf16; aceptable pero no despreciable.
- Requiere una version no publicada de `mlx-lm` (rama o PR especifico); la version estable 0.32.2 no reconoce la arquitectura `qwen4_moe`.
- El tokenizer es codigo remoto, lo que requiere `trust_remote_code` y anade un vector de riesgo de seguridad.
- El modo thinking esta activado por defecto en la plantilla de chat; con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni otras plataformas.
- La licencia Apache 2.0 permite uso comercial, pero la edicion uncensored puede incumplir terminos de servicio de plataformas o normativas locales si se usa para generar cierto contenido.
- No se dispone de informacion sobre sesgos especificos ni sobre el rendimiento en idiomas distintos de los probados (turco, ruso, ingles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-DD-Uncensored-VL-MLX-bf16
- PR de soporte qwen4_moe en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Fork de mlx-lm con soporte: https://github.com/jundot/mlx-lm
- Script de conversion: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts y resultados de benchmarks: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts y https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
