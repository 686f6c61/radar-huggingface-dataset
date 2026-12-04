# d9beuD/Qwen4-35B-A3B-oQ2.7-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario d9beuD. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), y esta cuantizacion reduce el peso a unos 28 GB mediante la herramienta oQ (oMLX v0.8.5), con una mezcla de precisiones que va de 2 a 8 bits segun la sensibilidad de cada capa.

El interes de esta version radica en que hace viable ejecutar un modelo MoE multimodal de gran tamano en un Mac con memoria unificada moderada (por ejemplo, 48 GB), algo imposible con el checkpoint bf16 completo. Conserva la cabeza de prediccion multi-token (MTP) para decodificacion especulativa y el codificador de vision, de modo que mantiene entrada de imagen y texto.

La ficha se basa unicamente en la informacion disponible en la model card y los metadatos de Hugging Face; los datos del modelo base que no aparecen alli se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`) con cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ nivel 2.7 (2, 3, 4 y 8 bits; ~4,01 bits efectivos por peso); group size 64 por defecto, con modulos a 32 y 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bf16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Qwen, con un codificador de vision integrado que le permite procesar entradas de imagen y texto (`pipeline_tag: image-text-to-text`). Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que habilita decodificacion especulativa, y una tabla de embeddings de n-gramas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

Esta publicacion no entrena el modelo, sino que aplica cuantizacion mixta con oQ (oMLX v0.8.5). El mapa de sensibilidad por capa se midio sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibracion `code_multilingual`) en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. La distribucion de parametros cuantizados es: 5,1 % a 8 bits, 37,8 % a 4 bits, 17,1 % a 3 bits y 40,0 % a 2 bits.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen4 (capacidades especificas del base no detalladas en la informacion disponible).
- Entrada multimodal imagen-texto: incluye el codificador de vision, por lo que puede procesar imagenes junto con texto.
- Decodificacion especulativa mediante la cabeza MTP conservada, orientada a reducir latencia de generacion.
- Tool calling y function calling: no confirmado en la informacion disponible; depende de las capacidades del modelo base.
- Razonamiento multi-paso y uso como agente: no confirmado en la informacion disponible.
- Capacidades multilingues: los idiomas soportados no estan disponibles en la model card de esta cuantizacion.
- Tokenizador oficial Qwen4 con codificacion de chat (requiere `trust_remote_code=True`).

## Casos de uso

- Inferencia local en Mac con memoria unificada: permite ejecutar un MoE multimodal de ~56,8 mil millones de parametros en equipos con 48 GB o mas de memoria unificada, gracias a los 28 GB de pesos cuantizados, sin depender de GPU dedicadas.
- Prototipado de asistentes multimodales en local: al conservar el codificador de vision, sirve para experimentar con tareas de descripcion de imagenes o preguntas sobre imagenes en un entorno de desarrollo sobre Apple Silicon.
- Evaluacion de cuantizacion mixta: util para comparar la calidad de una mezcla 2/3/4/8 bits frente al checkpoint bf16 o a la variante oQ4e del mismo autor en tareas de codigo y texto.
- Generacion de codigo asistida en local: el conjunto de calibracion usado es `code_multilingual`, lo que sugiere un sesgo hacia cargas de trabajo de codigo; adecuado para entornos de desarrollo sin conexion.
- Pruebas de decodificacion especulativa: la cabeza MTP conservada permite medir el impacto del multi-token prediction en latencia dentro de oMLX.
- Investigacion sobre eficiencia de memoria: sirve como referencia para estudiar el compromiso entre tamano de pesos, precision por capa y calidad en despliegues de un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 28 GB de pesos; se recomienda un Mac con mas de 28 GB de memoria unificada (por ejemplo, 48 GB) para dejar margen al contexto y al codificador de vision.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (memoria unificada).
- Cabe en consumer GPU: no disponible para GPUs NVIDIA/AMD; en Apple Silicon requiere equipos de gama alta con 48 GB o mas.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan aun esta arquitectura. Requiere `trust_remote_code=True` para el tokenizador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7-mtp (este) | ~56,8 mil millones | no disponible | MLX safetensors (mixta 2-8 bits) | Apache 2.0 | Cuantizacion oQ 2.7, ~28 GB, con MTP y vision |
| Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | MLX safetensors | Apache 2.0 | Variante oQ 4 bits del mismo autor; usada para calibrar la sensibilidad |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil millones (segun safetensors de esta ficha) | no disponible | bf16 | Apache 2.0 | Checkpoint completo, no cabe en un Mac de 128 GB |

Comparativa de rendimiento frente a alternativas: no disponible.

## Limitaciones y advertencias

- La cuantizacion mixta agresiva (40 % de parametros a 2 bits) puede degradar la calidad frente al modelo base bf16; no se aportan metricas de degradacion.
- El mapa de sensibilidad se calibro sobre una variante oQ4e y un conjunto de codigo, no sobre el checkpoint completo, lo que puede introducir desviaciones en otras tareas.
- Requiere oMLX v0.8.5 o superior; no funciona con `mlx-lm`/`mlx-vlm` estandar, lo que limita su portabilidad.
- El tokenizador exige `trust_remote_code=True`, con el riesgo de seguridad asociado a ejecutar codigo remoto.
- Plataforma restringida a Apple Silicon; no es desplegable en ecosistemas CUDA convencionales.
- Idiomas soportados y contexto no documentados; riesgo de alucinacion y sesgos del modelo base no evaluados en esta publicacion.
- Licencia Apache 2.0 heredada del base: permite uso comercial, pero conviene revisar los terminos del modelo original.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante usada para calibracion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
