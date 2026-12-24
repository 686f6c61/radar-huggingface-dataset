# midco/Qwen3.8-Flash-Next-oQ5h-ngram-mtp

## Resumen

Qwen3.8-Flash-Next-oQ5h-ngram-mtp es una distribucion cuantizada y adaptada a MLX del modelo Qwen3.8-Flash-Next, publicada por el usuario midco. La cuantizacion se ha realizado con oQ (oMLX v0.8.7), un esquema de cuantizacion de precision mixta que combina capas en BF16, U32, I64 y bloques afines de 8 bits, y a la que el autor ha anadido un componente N-gram y una cabecera MTP (multi-token prediction). El checkpoint ocupa 196,8 GB (183,25 GiB) en disco y agrupa 80,884B de pesos logicos.

El modelo esta orientado al ecosistema Apple Silicon mediante la libreria MLX, con tensores en formato safetensors. Su interes practico esta en quien quiera ejecutar una variante de Qwen3.8-Flash-Next con decodificacion especulativa via cabecera MTP y una tabla de embeddings N-gram que acelera la prediccion de tokens frecuentes, aunque a un coste de almacenamiento elevado.

Las datos publicados sobre el modelo base son minimos: el repositorio tiene 0 descargas y 0 likes, no declara licencia, ni idiomas, ni pipeline, y la model card solo documenta la cuantizacion. No hay evidencia publicada de evaluaciones de calidad tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3.8-Flash-Next, no especificada en la informacion disponible; con cabecera MTP y tabla de embeddings N-gram anadida |
| Parametros totales | 80,884B logicos; 26,627B en el modelo de lenguaje, 51,200B en embeddings N-gram, 0,449B en vision y 2,607B en la cabecera MTP |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8 bits con grupo 128 (0,236B), affine 8 bits con grupo 64 (4,646B), BF16 (56,210B), U32 (19,792B), I64 (0,000B); media efectiva de 25,433 bits/peso excluyendo la tabla N-gram y 19,462 bits/peso en el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano en disco | 196,767 GB / 183,253 GiB |
| Fecha de subida | 24 de diciembre de 2026 |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del modelo base: no indica numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, ni innovaciones de atencion. Lo que si documenta es el proceso de cuantizacion posterior. El checkpoint reparte sus pesos en cuatro formatos: el 69,494% de los pesos logicos permanece en BF16 (104,698 GiB), un 24,470% se almacena en U32 (73,730 GiB), un 5,744% en affine 8 bits con grupo 64 y un 0,292% en affine 8 bits con grupo 128.

La estructura interna se desglosa en cuatro componentes: modelo de lenguaje (26,627B, 82,193 GiB), tabla de embeddings N-gram (51,200B, 95,368 GiB), torre de vision (0,449B, 0,836 GiB) y cabecera MTP (2,607B, 4,856 GiB). La tabla N-gram es el componente dominante en almacenamiento y se almacena en U32, lo que explica el alto coste en disco y que la media efectiva suba de 19,462 hasta 25,433 bits/peso al excluirla. La cabecera MTP y la tabla N-gram sugieren soporte de decodificacion especulativa y de prediccion asistida por n-gramas, aunque no se publican detalles de implementacion ni parametros de temperatura de muestreo.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.8-Flash-Next, sujeto a la calidad que permita la cuantizacion.
- Procesamiento de imagenes mediante la torre de vision de 0,449B de parametros incluida en el checkpoint.
- Decodificacion especulativa mediante cabecera MTP (multi-token prediction) de 2,607B.
- Prediccion asistida por n-gramas a traves de la tabla de embeddings N-gram de 51,200B.
- Soporte de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Modo de pensamiento (thinking) y etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato safetensors y la libreria MLX permiten cargar el checkpoint directamente en equipos con memoria unificada, usando la decodificacion especulativa de la cabecera MTP para reducir la latencia por token.
- Prototipado de decodificacion especulativa: investigadores que quieran comparar el rendimiento de MTP frente a decodificacion autoregresiva clasica pueden usar este checkpoint como referencia, aunque solo es viable en maquinas con al menos 183 GiB de memoria.
- Modelos con memoria de n-gramas para entornos de dominio cerrado: la tabla N-gram permite favorecer secuencias frecuentes en tareas repetitivas (plantillas, registros estructurados), reduciendo pasos de generacion.
- Tareas multimodales basicas: la torre de vision de 0,449B permite describir imagenes o responder preguntas sobre ellas, aunque su tamano reducido limita la precision.
- Evaluacion de perdida de calidad por cuantizacion: al conservar el 69,5% de los pesos en BF16, este checkpoint sirve como caso de estudio de cuantizacion mixta, comparando sus salidas con el modelo original.
- I+D en plataformas Apple: equipos que desarrollen aplicaciones con MLX pueden integrar este modelo como endpoint local para tareas de generacion y resumen, siempre que dispongan de hardware de gama alta con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta tablas de distribucion de bits y de almacenamiento; no hay MMLU, HumanEval, GSM8K ni comparaciones con el modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 183,253 GiB en disco; la carga completa en memoria requiere al menos 184 GiB, y en la practica mas para las activaciones y el KV cache.
- GPU recomendadas: no es viable en GPUs consumer convencionales (RTX 4090 con 24 GB, RTX 5090 con 32 GB). Requiere hardware con 192 GB o mas de memoria unificada, como un Mac Studio M3 Ultra de 256 GB, o un Mac Studio M2 Ultra de 192 GB con margen ajustado.
- Opciones de despliegue: MLX (libreria declarada), con el tooling de oMLX v0.8.7 empleado en la cuantizacion; llama.cpp, Ollama, vLLM y TGI no soportan MLX safetensors de forma nativa, por lo que su uso requeriria conversion previa a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| midco/Qwen3.8-Flash-Next-oQ5h-ngram-mtp | 80,884B logicos (26,627B LM + 51,200B N-gram + 0,449B vision + 2,607B MTP) | no disponible | no disponible | safetensors MLX | Hugging Face, 0 descargas |
| Qwen3.8-Flash-Next (modelo base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MLX de Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | safetensors MLX | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia solida es el propio modelo base, del que no se detallan parametros ni contexto.

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explicita no se puede asumir permiso de uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Cuantizacion agresiva en ciertas capas: el peso medio efectivo de 25,433 bits/peso excluyendo la tabla N-gram indica que la mayor parte de los pesos del LM estan en BF16 (69,494%) pero otros bloques se cuantizan a 8 bits, con riesgo de degradacion en tareas de precision (matematicas, codigo).
- Almacenamiento desproporcionado: la tabla N-gram ocupa 95,368 GiB de los 183,253 GiB totales; es dudoso que su beneficio compense el coste para la mayoria de despliegues.
- Riesgo de alucinacion: no se ha publicado ninguna evaluacion post-cuantizacion, por lo que no se conoce el impacto en fidelidad de las salidas.
- Contexto e idiomas desconocidos: no hay datos sobre longitud de contexto ni sobre el conjunto de idiomas soportados.
- Repositorio sin traccion: 0 descargas y 0 likes; no hay senales de validacion comunitaria ni de mantenimiento.
- Formato exclusivo MLX: no es portable a CUDA sin conversion, lo que reduce las opciones de despliegue.
- Fecha de creacion muy reciente (24 de diciembre de 2026): el modelo no ha sido auditado ni contrastado por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/midco/Qwen3.8-Flash-Next-oQ5h-ngram-mtp
- oQ / oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
- Modelo base Qwen3.8-Flash-Next: enlace no disponible
- Papers, blogs y demos: no disponibles
