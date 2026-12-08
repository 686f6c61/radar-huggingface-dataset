# Accio-Lab/occamy-1.0-MLX-3bit

## Resumen

Occamy-1.0 MLX 3-bit es una cuantizacion nativa en formato MLX del modelo Occamy-1.0, desarrollado por Accio-Lab. Se trata de un export de 3 bits (afin nativo, group size 64) pensado para ejecucion en Apple Silicon mediante la libreria MLX y mlx-lm. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 34.660.608.768 parametros totales, segun los pesos en safetensors.

El artefacto resuelve un problema muy concreto: permitir desplegar un modelo de ~34,7 mil millones de parametros en equipos con memoria unificada limitada, reduciendo el peso en disco a 15,18 GB (14,14 GiB) frente al checkpoint BF16 original. Es relevante ahora porque el ecosistema MLX permite inferencia local en Mac con Metal, y este export forma parte de una familia completa de precisiones (3, 4, 5, 6 y 8 bits, ademas de MXFP4, MXFP8 y NVFP4) publicada por el mismo autor.

Conviene subrayar que se trata de una release candidata: la validacion nativa en Linux con MLX ha pasado, pero la aceptacion en Mac Metal esta pendiente y la calidad amplia del modelo no esta verificada. El modelo es solo de texto: no incluye vision ni la cabeza MTP (multi-token prediction).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`), derivada de la familia Qwen3.5 |
| Parametros totales | 34.660.608.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afin nativa de 3 bits, group size 64; puertas de router y de expertos compartidos en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Occamy-1.0) |
| Formato de pesos | safetensors (MLX), 15.179.224.395 bytes (15,18 GB / 14,14 GiB) |

## Arquitectura y entrenamiento

El modelo base Occamy-1.0 emplea una arquitectura transformer con mezcla de expertos (MoE), segun el tag `qwen3_5_moe` y la referencia al sanitizer de Qwen3.5 en el proceso de conversion. El export MLX conserva esa estructura y cuantiza los pesos con APIs nativas de MLX: cuantizacion afin de 3 bits con group size 64, manteniendo las puertas del router y de los expertos compartidos en 8 bits para preservar la calidad del enrutamiento. Un adaptador sin perdida apila los pesos de cada experto en orden numerico antes de invocar una unica vez el sanitizer de Qwen3.5; la recarga posterior usa el loader estandar sin adaptador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. Tampoco se detallan innovaciones de decodificacion especulativa en este export: la cabeza MTP existe como checkpoint separado (occamy-1.0-MTP) y no esta incluida en este repositorio. La validacion realizada cubre recarga estricta con el loader estandar, comprobacion completa de valores en coma flotante almacenados, desquantizacion nativa de cada fila cuantizada, comparacion de tokenizer y plantilla, y una generacion greedy acotada con cache en CPU con logits finitos.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento activable o desactivable mediante la plantilla de chat (`enable_thinking`), segun el ejemplo de la model card.
- Plantilla de chat compatible con el formato de Qwen3.5, con `apply_chat_template`.
- Servidor HTTP compatible con la API de OpenAI a traves de `mlx_lm.server` (endpoint `/v1/chat/completions`).
- Inferencia local en Apple Silicon mediante MLX y mlx-lm.
- Capacidades de vision: no incluidas (entrada solo de texto).
- Capacidades de prediccion multi-token (MTP): no incluidas en este export.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Prototipado local en Mac: cargar el modelo con mlx-lm para probar prompts y plantillas de chat sin depender de servicios en la nube, aprovechando que el peso en disco es de 15,18 GB y cabe en equipos con memoria unificada de 32 GB o mas.
- Servicio de inferencia local con API compatible con OpenAI: levantar `mlx_lm.server` en `127.0.0.1:8000` y apuntar clientes existentes al endpoint `/v1`, util para integrar el modelo en herramientas que ya hablan el protocolo de OpenAI.
- Evaluacion de cuantizacion: comparar este export de 3 bits con los de 4, 5, 6 y 8 bits del mismo autor para medir la perdida de calidad frente al ahorro de memoria en un caso de uso concreto.
- Asistente de texto sin conexion: conversaciones multi-turno en entornos aislados o con requisitos de privacidad, dado que la inferencia se ejecuta en la maquina del usuario.
- Generacion de texto en pipelines de investigacion: usar la API local para generar respuestas de forma reproducible con `temperature=0` y `max_tokens` acotado.
- Pruebas de integracion continua del ecosistema MLX: validar recarga, tokenizer y generacion con versiones fijas de dependencias (mlx 0.32.2, mlx-lm 0.31.3, transformers 5.8.1) antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica prueba registrada es un smoke test acotado en CPU con generacion greedy: el prompt "Compute 2+2. Answer briefly." devolvio `4`. El autor indica explicitamente que no es un benchmark de calidad ni un resultado de runtime en Mac.

## Requisitos de hardware

- Peso en disco del checkpoint: 15,18 GB (14,14 GiB). El autor advierte que el tamano de fichero no equivale al requisito de memoria unificada: hay que dejar margen para el sistema operativo, la cache KV y los buffers del runtime.
- Memoria unificada estimada: no disponible de forma oficial; como referencia, el checkpoint ocupa 14,14 GiB, por lo que se necesita un equipo Apple Silicon con memoria unificada holgadamente superior a esa cifra.
- GPU: el export esta pensado para Apple Silicon con Metal. No se documenta soporte para A100, H100 ni RTX 4090 en este repositorio.
- Cabe en GPU de consumo: no aplica directamente, al ser un formato MLX para Mac; el equivalente GGUF del modelo base esta disponible por separado.
- Despliegue: mlx-lm (`load` y `generate`) y `mlx_lm.server` con las versiones mlx 0.32.2, mlx-lm 0.31.3 y transformers 5.8.1. Para otros runtimes, usar los checkpoints GGUF, FP8 o NVFP4 del mismo autor.
- Latencia y throughput: no disponibles. La aceptacion en Mac Metal esta pendiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Occamy-1.0 MLX 3-bit | 34,66 mil millones | no disponible | MLX safetensors 3 bits | Apache 2.0 | Release candidata; Mac Metal pendiente |
| Occamy-1.0 MLX 4-bit | no disponible | no disponible | MLX safetensors 4 bits | Apache 2.0 | Publicado por el mismo autor |
| Occamy-1.0 MLX 8-bit | no disponible | no disponible | MLX safetensors 8 bits | Apache 2.0 | Checks HTTP de inferencia registrados |
| Occamy-1.0 GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Publicado por el mismo autor |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. Las alternativas de otros fabricantes con el mismo tamano y tarea no estan documentadas en esta ficha.

## Limitaciones y advertencias

- Release candidata: la aceptacion en Mac Metal esta pendiente; la inferencia, el rendimiento y la calidad amplia del modelo no estan verificados en Mac.
- Solo texto: no incluye vision ni la cabeza MTP, por lo que no se puede usar para decodificacion especulativa con este repositorio.
- La validacion se limita a comprobaciones estructurales y un smoke test de una sola generacion; no hay evidencia publicada de calidad en tareas reales.
- La cuantizacion a 3 bits con group size 64 puede degradar la calidad frente al checkpoint BF16; el autor recomienda comparar las variantes de 3, 4, 6 y 8 bits antes de elegir.
- El tamano de fichero (15,18 GB) no es el requisito de memoria: hay que sumar cache KV y buffers, y el modelo puede no caber en equipos con memoria unificada ajustada.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento correcto fuera de los idiomas del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 heredada de Occamy-1.0, permisiva para uso comercial, pero conviene revisar el fichero LICENSE del modelo base.
- Dependencias fijadas: el ejemplo usa versiones concretas de mlx, mlx-lm y transformers; otras versiones pueden romper la carga o la plantilla de chat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-3bit
- Modelo base: https://huggingface.co/Accio-Lab/occamy-1.0
- Coleccion de modelos Occamy-1.0: https://huggingface.co/collections/Accio-Lab/occamy-10-6ac00729659e8a86ec11e216
- Coleccion MLX: https://huggingface.co/collections/Accio-Lab/occamy-10-mlx-6ac0072a7c1cdbc5e418e90b
- Checkpoint explorer: https://huggingface.co/spaces/Accio-Lab/Occamy-Explorer
- Pagina del proyecto: https://accio-lab.github.io/occamy/
- Paper: https://arxiv.org/abs/2609.11977
- Checkpoint GGUF: https://huggingface.co/Accio-Lab/occamy-1.0-GGUF
- Checkpoint FP8: https://huggingface.co/Accio-Lab/occamy-1.0-FP8
- Checkpoint NVFP4: https://huggingface.co/Accio-Lab/occamy-1.0-NVFP4
- Checkpoint MLX 8-bit: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-8bit
- Checkpoint MLX 6-bit: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-6bit
- Checkpoint MLX 4-bit: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-4bit
- Cabeza MTP: https://huggingface.co/Accio-Lab/occamy-1.0-MTP
- Resumen de validacion: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-3bit/blob/main/validation_summary.json
- Hashes de artefactos: https://huggingface.co/Accio-Lab/occamy-1.0-MLX-3bit/blob/main/SHA256SUMS
- Licencia del modelo base: https://huggingface.co/Accio-Lab/occamy-1.0/blob/main/LICENSE
