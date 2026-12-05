# GrillingWithJorge/Qwen4-35B-A3B-oQ3e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-fp16-mtp es una cuantizacion de 3 bits del modelo Qwen4-35B-A3B, desarrollada por el usuario GrillingWithJorge y publicada en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, orientado a tareas multimodales de imagen y texto. Esta version concreta esta empaquetada en formato MLX para su ejecucion en Apple Silicon, con pesos en float16 y las capas de prediccion multi-token (MTP) preservadas.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en equipos Mac con memoria unificada, algo que seria inviable con los pesos originales en precision completa. Al reducir la cuantizacion a 3 bits con el metodo oQ3e de oMLX 0.8.5, el repositorio ocupa 31,8 GB, un tamano manejable en configuraciones de memoria unificada de 32 GB o superiores.

El autor indica que esta compilacion esta pensada especificamente para chips M1 y M2, que carecen de soporte nativo de bfloat16, por lo que se usa float16 para evitar la penalizacion de rendimiento. En M3 y posteriores, una compilacion en bfloat16 podria ser preferible. El modelo conserva la entrada de imagen (vision) y requiere ejecucion de codigo remoto con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capas MTP |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ3e, enhanced), pesos en float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE), tal como indica la etiqueta `qwen4_moe`. El nombre comercial sugiere 35B de parametros totales y 3B activos por token, aunque los safetensors del repositorio cuantizado reportan 56,8 mil millones de parametros totales, probablemente por la inclusion de capas adicionales y el empaquetado en 3 bits. El modelo incorpora capas de prediccion multi-token (MTP), que esta version preserva gracias al flag `preserve_mtp=True` durante la cuantizacion.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: los pesos derivan del modelo base Qwen/Qwen4-35B-A3B, cuyos detalles de dataset, numero de tokens y proceso de alineacion (RLHF/DPO) no se detallan en la informacion disponible. La cuantizacion se realizo con oMLX 0.8.5 mediante `quantize_oq_streaming`, con nivel oQ 3 enhanced, dtype float16 y reutilizacion de cache de imatrix. La innovacion tecnica principal es la preservacion de las capas MTP y de la entrada de vision tras la cuantizacion a 3 bits.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes junto con texto.
- Entrada de vision: la model card confirma que la entrada de imagen esta incluida en esta compilacion cuantizada.
- Prediccion multi-token (MTP): las capas MTP se conservan, lo que puede habilitar decodificacion especulativa o generacion acelerada.
- Razonamiento multi-paso: heredado del modelo base MoE, aunque no se documentan modos de pensamiento explicitos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado en MLX y en float16 para chips M1/M2, lo que permite ejecutar un MoE de gran tamano en memoria unificada sin GPU dedicada.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para experimentar con descripcion de imagenes, respuesta a preguntas visuales y dialogos que combinan capturas o diagramas.
- Evaluacion de cuantizaciones de 3 bits: util para investigadores que quieran medir la perdida de calidad de oQ3e frente al modelo base en tareas de razonamiento y vision.
- Desarrollo de aplicaciones de escritorio en macOS: al usar la libreria mlx, se integra en apps nativas de Apple Silicon que necesiten inferencia local sin conexion.
- Generacion acelerada con MTP: las capas de prediccion multi-token preservadas permiten probar tecnicas de decodificacion especulativa en entornos MLX.
- Investigacion sobre eficiencia de MoE: el modelo permite estudiar el comportamiento de un MoE de ~57B parametros totales con cuantizacion agresiva en hardware de consumo.
- Pruebas de pipelines de vision-lenguaje en local: adecuado para validar flujos image-text-to-text antes de desplegar en servidores con GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 31,8 GB, por lo que se recomienda al menos 32 GB de memoria unificada; para margen de contexto y cache KV, 48-64 GB es mas seguro.
- GPU recomendadas: chips Apple M1 y M2 (objetivo declarado del autor); en M3 o posteriores el autor sugiere una compilacion en bfloat16.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 32 GB o mas; no esta pensado para GPUs NVIDIA consumer por su formato MLX.
- Opciones de despliegue: libreria MLX, con `trust_remote_code=True`; requiere ejecucion de codigo remoto en apps y servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16-mtp (este) | 56,8B totales (MoE) | no disponible | safetensors MLX, 3 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Cuantizacion a 3 bits: la compresion agresiva puede degradar la calidad frente al modelo base, especialmente en tareas de razonamiento y vision; no hay benchmarks publicados que cuantifiquen la perdida.
- Requiere ejecucion de codigo remoto: es imprescindible `trust_remote_code=True`, lo que implica riesgos de seguridad si no se audita el codigo.
- Exclusivo para Apple Silicon: el formato MLX no es portable a GPUs NVIDIA ni a entornos CUDA estandar.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; presente como en cualquier modelo generativo.
- Limitaciones de contexto e idioma: no documentadas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ3e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
