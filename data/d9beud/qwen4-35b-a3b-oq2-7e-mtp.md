# d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7e-mtp es una cuantizacion MLX del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario d9beuD. Se trata de una version comprimida en precision mixta generada con la herramienta oQe (oMLX v0.8.5) mediante cuantizacion ponderada por matriz de importancia (imatrix). El objetivo es reducir el peso del modelo original a unos 28 GB para que pueda ejecutarse en equipos Apple Silicon con memoria unificada, manteniendo la cabeza de prediccion multi-token (MTP) y el codificador de vision.

El modelo base es un MoE de tipo qwen4_moe con 56.823.261.843 parametros totales segun los tensores safetensors del repositorio (aunque el nombre comercial indica 35B-A3B, es decir, 35 mil millones totales y 3 mil millones activos por token en el modelo original). Esta version cuantizada emplea una mezcla de precisiones que va de 8 a 2 bits, con un promedio efectivo de aproximadamente 4,01 bits por peso.

Es relevante porque demuestra la viabilidad de ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo Apple mediante cuantizacion agresiva selectiva, preservando capacidades de vision, tool calling y decodificacion especulativa por MTP. No obstante, requiere un runtime especifico (oMLX) y no es compatible con mlx-lm o mlx-vlm estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE transformer multimodal con cabeza MTP) |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos en el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX safetensors con precision mixta: 8-bit (5,1%), 4-bit (37,8%), 3-bit (17,1%), 2-bit (40,0%); promedio ~4,01 bits por peso; group size 64 (algunos modulos 32 o 128) |
| Idiomas soportados | no disponible (el set de calibracion es multilingue y orientado a codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales (pipeline image-text-to-text) e incluye un cabezal de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa. Esta version cuantizada conserva el codificador de vision, la tabla de embeddings N-gram y el cabezal MTP. El tokenizer es el encoding oficial de chat de Qwen4 (tokenization_qwen4.py, encoding_qwen4.py, tiktoken.model) y requiere `trust_remote_code=True`.

La cuantizacion se realizo con oQe (oMLX v0.8.5) usando una matriz de importancia calculada sobre el checkpoint bf16 original, transmitido capa a capa desde los safetensors de origen (sin modelo proxy). El conjunto de calibracion fue `oqe_code_multilingual`, con 1.024 muestras de 512 tokens en modo adaptativo (de 128 a 1.024 muestras en 8 rondas). Se activaron 31.476 de 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa se midio directamente sobre el checkpoint bf16. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de vision incluido.
- Generacion de codigo, con calibracion especifica orientada a codigo multilingue.
- Decodificacion especulativa mediante cabezal MTP (prediccion multi-token).
- Soporte de tool calling y plantillas de chat Jinja de Qwen (incluidas en tokenizer-compat/).
- Capacidades multilingues inferidas del set de calibracion, aunque no se detallan idiomas concretos.
- Compatible con modo de razonamiento si el modelo base lo soporta (no confirmado en la informacion disponible).

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo en un equipo Apple Silicon con 48 GB de memoria unificada, aprovechando la calibracion orientada a codigo multilingue y el soporte de tool calling para integrarse en editores o terminales.
- Analisis de documentos con imagenes: al conservar el codificador de vision, permite extraer informacion de capturas, diagramas o formularios combinando entrada image-text-to-text en flujos de oficina.
- Prototipado de agentes multi-paso: la cabeza MTP y la decodificacion especulativa aceleran la generacion en bucles de razonamiento encadenado, util para agentes que planifican y ejecutan subtareas.
- Chat de atencion al cliente en local: despliegue en estaciones de trabajo Apple para conversaciones multi-turno sin enviar datos a la nube, con licencia Apache 2.0 que facilita uso comercial.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de precisiones mixtas de 2 a 8 bits en un MoE multimodal, comparandolo con la version oQ estandar del mismo autor.
- Generacion asistida en pipelines de CI/CD: mediante tool calling y plantillas de chat, puede integrarse en herramientas de revision automatica de parches o generacion de tests en entornos macOS.
- Educacion y demostraciones offline: ejecucion de un modelo multimodal grande sin conexion en portatiles o estaciones Mac para talleres y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 28 GB solo para pesos; se recomienda un Mac con mas de 28 GB de memoria unificada (el autor sugiere 48 GB).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (serie M con 48 GB o superior); no aplica a GPU NVIDIA por el formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con 48 GB o mas de memoria unificada; no en GPUs consumer NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura.
- Latencia y throughput: no disponible.
- Carga del tokenizer: requiere `trust_remote_code=True`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7e-mtp (este) | 56,8B totales | no disponible | MLX mixta 2-8 bits, ~4,01 bpw | Apache 2.0 | Hugging Face, requiere oMLX |
| d9beuD/Qwen4-35B-A3B-oQ2.7-mtp | mismo base | no disponible | oQ estandar (sin imatrix) | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | no disponible | bf16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar.
- El tokenizer necesita `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- La cuantizacion a 2 bits en el 40% de los parametros puede degradar la calidad frente al modelo bf16, especialmente en tareas sensibles a precision.
- 12 expertos enrutados no recibieron tokens de calibracion y usan cuantizacion estandar, lo que puede introducir heterogeneidad de calidad.
- Solo ejecutable en hardware Apple Silicon con memoria unificada suficiente; no apto para despliegues en GPU NVIDIA.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados oficialmente.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria del rendimiento real.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar sus terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp
- Version oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQe/oMLX: https://github.com/jundot/omlx
- README del tokenizer: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp/blob/main/README-tokenizer.md
- Informe de imatrix: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp/blob/main/oq_imatrix_report.json
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp/blob/main/LICENSE
