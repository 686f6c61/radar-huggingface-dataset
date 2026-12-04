# d9beuD/Qwen4-35B-A3B-oQ2.5-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5-mtp es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario d9beuD. El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Qwen4, con capacidades de entrada imagen-texto (pipeline image-text-to-text), y esta cuantizado con la herramienta oQ (oMLX v0.8.5) en formato MLX safetensors para su ejecucion en hardware Apple Silicon.

La cuantizacion emplea una estrategia de precision mixta de nivel 2.5: un 49,5% de los parametros queda en 2 bits, un 37,8% en 4 bits, un 7,6% en 3 bits y un 5,1% en 8 bits, con un tamano efectivo de aproximadamente 3,92 bits por peso. El resultado ocupa unos 28 GB en disco, lo que permite ejecutar un modelo de 56.823.261.843 parametros totales en un Mac con memoria unificada de 48 GB o superior.

Su relevancia practica es doble: por un lado, demuestra que es posible comprimir un MoE multimodal de gran tamano hasta un tamano manejable en hardware de consumo Apple; por otro, preserva la cabeza de prediccion multi-token (MTP) y el codificador de vision, lo que habilita decodificacion especulativa y entrada de imagenes incluso tras la cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo qwen4_moe) con codificador de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ nivel 2.5: 2 bits (49,5%), 4 bits (37,8%), 3 bits (7,6%), 8 bits (5,1%); grupo 64 por defecto (algunos modulos 32 o 128); ~3,92 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con un codificador de vision integrado que le permite procesar entradas de imagen y texto. La cuantizacion conserva la cabeza de prediccion multi-token (MTP) con una capa oculta (`mtp_num_hidden_layers: 1`), lo que permite decodificacion especulativa en tiempo de inferencia, y mantiene tambien la tabla de embeddings de n-gramas del modelo original.

La cuantizacion se realizo con oQ (oMLX v0.8.5) mediante un mapa de sensibilidad por capas medido sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibracion `code_multilingual`), en lugar del checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general en un modelo MoE de gran escala.
- Procesamiento de imagenes: el codificador de vision esta incluido en la cuantizacion, por lo que admite entradas image-text-to-text.
- Decodificacion especulativa mediante la cabeza MTP preservada, que acelera la generacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Tokenizador oficial de Qwen4 con codificacion de chat propia, cargable con `trust_remote_code=True`.

## Casos de uso

- Inferencia local en Mac: el modelo cabe en un Mac con 48 GB de memoria unificada, lo que permite ejecutar un MoE multimodal de 56,8B parametros en un equipo de sobremesa sin GPU dedicada.
- Prototipado de aplicaciones multimodales: gracias al codificador de vision incluido, se pueden construir demos de descripcion de imagenes o respuesta a preguntas visuales en local antes de escalar a infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar la calidad de la precision mixta oQ nivel 2.5 frente al modelo base en tareas de codigo y texto, dado que el conjunto de calibracion es `code_multilingual`.
- Generacion de codigo asistida en local: el conjunto de calibracion orientado a codigo sugiere un uso previsto en tareas de programacion, aunque no hay benchmarks que lo confirmen.
- Decodificacion especulativa en produccion ligera: la cabeza MTP preservada permite acelerar la generacion en oMLX, util para servicios de inferencia en hardware Apple.
- Investigacion sobre sensibilidad por capas: el mapa de sensibilidad medido sobre el checkpoint oQ4e es un artefacto reutilizable para estudiar que capas toleran cuantizacion agresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 28 GB de pesos; se recomienda un Mac con mas de 28 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente; no se mencionan GPU NVIDIA en la informacion.
- Cabe en consumer GPU: no aplica segun la informacion; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan aun esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5-mtp (este) | 56,8B | no disponible | oQ 2.5 mixta, ~3,92 bits/peso, 28 GB | Apache 2.0 | MLX, oMLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | no disponible | bf16 completo | Apache 2.0 | safetensors |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | 56,8B | no disponible | oQ 4 bits efectivos | Apache 2.0 | MLX, oMLX |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni de otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2 bits en casi la mitad de los parametros puede degradar la calidad frente al modelo bf16; no hay benchmarks publicados que cuantifiquen la perdida.
- El mapa de sensibilidad se midio sobre un checkpoint ya cuantizado (oQ4e), no sobre el bf16 completo, lo que puede introducir desviaciones en la asignacion de bits.
- Requiere oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- El tokenizador necesita `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Solo funciona en hardware Apple Silicon con memoria unificada suficiente; no es desplegable en GPU NVIDIA con las herramientas habituales.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de calibracion: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
