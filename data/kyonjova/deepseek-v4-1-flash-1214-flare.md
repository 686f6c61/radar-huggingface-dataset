# kyonjova/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es una distribucion precompilada de inferencia (runtime core) publicada por el usuario comunitario kyonjova para el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No se trata de pesos entrenados desde cero, sino de un paquete de ejecucion firmado con Ed25519 que contiene kernels CUDA precompilados y grafos de ejecucion capturados para el runtime nativo en Rust denominado Flare. El objetivo es ejecutar el modelo multimodal texto-imagen (pipeline image-text-to-text) sobre clusters de tres o cuatro NVIDIA DGX Spark con GPU GB10/SM121 interconectadas mediante RoCEv2 a 200 Gb/s (ConnectX-7 de doble rail).

El paquete ocupa 1056.3 GB en el repositorio y se distribuye en una revision `gb10` con configuracion tensor-parallel TP3 y TP4 (LCM=12), con un tamano de 481,18 GiB reconstruible: 73,98 GiB por rango en TP4 y 96,54-96,63 GiB por rango en TP3. Incluye cuantizacion MXFP4, escalas CSF por experto, prefill empaquetado, soporte de prompt-logprobs, decodificacion especulativa MTP con D=7 adaptativo y cache de embeddings "Engram" gestionada en RAM o disco. La relevancia actual radica en que ofrece una via de despliegue sin Python ni conversion de modelo para hardware de escritorio de NVIDIA (GB10) que otros runtimes como Transformers, vLLM, SGLang o llama.cpp no pueden cargar en este formato propietario.

El modelo mantiene la licencia MIT heredada del modelo base, lo que permite uso comercial, y su publicacion comunitaria (176 descargas, 1 like, creado el 14 de diciembre de 2026) indica que se trata de una alternativa emergente y experimental mas que de un lanzamiento oficial de DeepSeek o NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base DeepSeek-V4.1-Flash usa arquitectura transformer con mezcla de expertos segun la nomenclatura de DeepSeek y el uso de escalas CSF por experto y MTP (multi-token prediction) |
| Parametros totales | No disponible (el nombre comercial "1214" sugiere 1214B, pero no esta confirmado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; se menciona capacidad KV de ~29,7M tokens en modo disco "High-KV" con cache de tabla de embeddings de 2 GiB |
| Tipos de cuantizacion | MXFP4 (escalas CSF por experto, "csf-expert-scales") |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Formato propietario de Flare (safetensors del runtime Flare, no compatible con Transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El artefacto publicado no describe el entrenamiento del modelo base; se limita al empaquetado de inferencia. La arquitectura de ejecucion combina kernels CUDA precompilados para SM121/GB10 y grafos de ejecucion capturados, con soporte tensor-parallel de grado 3 y 4 (LCM=12), prefill empaquetado (packed-prefill), comunicaciones colectivas asimetricas sobre RoCEv2 con sharding por filas en prefill y atencion, y un esquema "Split-SWA H24" especifico de SM121. En TP3 se usa un kernel fused_feedback adicional. El paquete admite dos modos de red: anillo sin conmutador (`--roce-ring --roce-proxy`) o cadena abierta (`--roce-chain --roce-proxy`), y sobre clusters conmutados simplemente se omiten esas opciones.

La inferencia se acelera mediante MTP (multi-token prediction) con D=7 tokens de borrador y verificacion adaptativa, lo que permite decodificacion especulativa sin un modelo draft independiente. Los embeddings se gestionan con el subsistema "Engram", configurable como residente en RAM (24 GiB, 0 MiB de swap) o en disco con escalas residentes y cache de 2 GiB para obtener ~29,7M de tokens de KV. La modalidad es texto e imagen (image-text-to-text). No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Prefill empaquetado (packed-prefill) para batching de prompts.
- Devolucion de log-probabilidades del prompt (`--prompt-logprobs`), util para evaluacion y filtrado.
- Sharding de tokens de embedding (`--shard-embed-tokens`) para paralelismo de vocabulario.
- Decodificacion especulativa MTP D=7 adaptativa con verificacion adaptativa.
- Soporte de tensor-parallel TP3 y TP4 sobre RoCEv2 con colectivos compatibles con malla conmutada, anillo de 4 Spark y cadena abierta de 3 Spark.
- Concurrencia configurable (ejemplo con `--max-concurrency 32`).
- Politica de planificador configurable (`--scheduler-policy balanced`).
- Modo de cache KV en memoria (`--kv-cache-limit memory`) o en disco para divergencias de KV muy grandes.
- Ejecucion en un unico proceso unificado (`unified-core`) sin Python, sin conversion de modelo y sin compilacion en tiempo de ejecucion.
- Soporte de herramienta de descarga verificado por firma Ed25519 mediante `publisher.json`.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni audio en la informacion proporcionada.

## Casos de uso

- Despliegue on-premise sobre escritorios DGX Spark: la combinacion de TP4 sobre 4 Spark con Engram residente en 24 GiB permite servir un modelo de gran tamano en hardware de escritorio con interconexion RoCEv2, sin servidores con GPU de datacenter.
- Servicio multimodal de bajo coste: al soportar image-text-to-text y concurrencia 32, permite exponer una API HTTP (`--host 0.0.0.0 --port 8000`) para tareas de descripcion de imagenes, OCR o QA visual en entornos con presupuesto de datacenter limitado.
- Evaluacion de modelos con probabilidades de prompt: la bandera `--prompt-logprobs` habilita pipelines de scoring y analisis de incertidumbre que requieren log-probabilidades del prompt, algo no cubierto por muchas APIs convencionales.
- Clusters conmutados frente a anillo sin conmutador: el uso de colectivos por malla permite reutilizar el mismo paquete firmado tanto en un anillo de 4 Spark sin switch como en un cluster con conmutador RoCEv2 200 Gb/s, simplificando la gestion de despliegues homogeneos.
- Longitud de contexto extendida con cache KV en disco: el modo `--kv-cache-limit disk` con cache de tabla de embeddings de 2 GiB amplia la ventana practica a ~29,7M tokens, adecuado para procesamiento de historiales largos o documentos extensos.
- Integracion en pipelines de investigacion que requieren determinismo y empaquetado reproducible: el formato precompilado y la firma Ed25519 reducen el riesgo de compilaciones divergentes respecto a despliegues con vLLM o SGLang sobre las mismas GPU.
- Portabilidad entre dimensionados: el mismo `model.safetensors` sirve para TP3 y TP4 al estar construido con LCM=12, lo que permite escalar de 3 a 4 Spark sin recompilar ni reconvertir pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "measured benchmarks" en la subficha `gb10/README.md`, pero dichos resultados no se incluyen en la informacion proporcionada para esta ficha.

## Requisitos de hardware

- VRAM/HBM por rango: 73,98 GiB en TP4 (4x DGX Spark) y 96,54-96,63 GiB en TP3 (3x DGX Spark).
- Paquete total desplegable: 481,18 GiB reconstruibles.
- Hardware objetivo: GPU NVIDIA GB10 / SM121 en DGX Spark; hasta 48/48 SMs activas con `--no-gpu-kv-codec`.
- Interconexion: ConnectX-7 RoCEv2 a 200 Gb/s de doble rail; se admite malla conmutada, anillo sin conmutador de 4 Spark (`--roce-ring --roce-proxy`) y cadena abierta de 3 Spark (`--roce-chain --roce-proxy`).
- Memoria del sistema: la configuracion de ejemplo reserva 8 GiB al SO (`--memory-limit=-8GiB`) y usa 24 GiB para Engram residente en RAM (0 MiB swap) en TP4.
- Cabe en GPU consumer (RTX 4090, etc.): no disponible. El runtime esta precompilado para SM121/GB10 y no hay artefactos para otros conjuntos de instrucciones en esta publicacion.
- Opciones de despliegue: exclusivamente el runtime Flare (descarga con `flare download`, arranque con `flare orbit run`). Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Modos de cache: `--kv-cache-limit memory` (baja latencia con Engram en RAM) o modo disco/High-KV (~29,7M KV con cache de 2 GiB).
- Latencia y throughput: no disponible en la informacion proporcionada; la model card apunta a la subficha `gb10/README.md` para cifras medidas.
- Concurrencia maxima configurada en el ejemplo: 32.

## Comparativa con modelos similares

| Aspecto | DeepSeek-V4.1-Flash-1214-FLARE (gb10) | vLLM / SGLang (despliegue generico) | llama.cpp / GGUF | DeepSeek-V4.1-Flash-1214 original |
|---|---|---|---|---|
| Parametros | No disponible | Depende del modelo base | Depende del modelo base | No disponible |
| Contexto practico | ~29,7M tokens KV en modo disco | Depende de la memoria GPU | Limitado por RAM/host | Depende del entorno |
| Formato | Runtime Flare (safetensors Flare) | Pesos HF (safetensors) | GGUF | Pesos HF |
| Hardware objetivo | 3x/4x DGX Spark GB10 (SM121) | GPU NVIDIA/AMD de datacenter | CPU, GPU consola | Multiples |
| Licencia | MIT | Aplica la del modelo | Aplica la del modelo | MIT |
| Capacidad multimodal | Si (image-text-to-text) | Depende del soporte del runtime | Limitada | Si (segun pipeline) |
| Despliegue sin Python | Si | No | No (aunque no requiere Python para inferir, si el runtime) | No |

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con el runtime Flare; Transformers, vLLM, SGLang y llama.cpp no pueden cargarlos, lo que limita la portabilidad.
- Hardware especifico: el kernel precompilado se dirige exclusivamente a SM121/GB10 (DGX Spark); no hay rutas documentadas para RTX 4090, A100, H100 u otras GPU en esta publicacion.
- Dependencia de red: el despliegue requiere interconexion RoCEv2 a 200 Gb/s (ConnectX-7), lo que introduce cuellos de botella y requisitos de red ausentes en despliegues de GPU unica.
- Reputacion de publicador comunitario: la firma Ed25519 y el archivo `publisher.json` acreditan la integridad del paquete respecto al publicador kyonjova, pero no garantizan que el empaquetado de inferencia coincida con los pesos oficiales de DeepSeek; el riesgo de manipulacion recae en la cadena de confianza de kyonjova.
- Idiomas soportados no documentados, por lo que no es posible garantizar cobertura multilingue especifica mas alla del comportamiento del modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre evaluaciones de seguridad, alucinacion o sesgos en el paquete publicado.
- Complejidad operativa: la configuracion (flags de RoCE, Engram, KV en disco, MTP, planificador) es amplia y cualquier reajuste mal documentado puede degradar latencia o provocar OOM (el ejemplo reserva 8 GiB para el SO).
- Confusion con el modelo base: el paquete no contiene pesos entrenados nuevos; cualquier mejora reportada frente al modelo base debe verirse en la ficha `gb10/README.md`, no disponible en esta informacion.
- Licencia MIT heredada del modelo base, pero los terminos de redistribucion de kernels CUDA precompilados y del runtime Flare no estan detallados en la informacion proporcionada.
- Aviso legal y de responsabilidad: la distribucion procede de un tercero y no de DeepSeek ni de NVIDIA; para produccion conviene validar reproduciblemente la integridad de los pesos y la coincidencia con la version oficial del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE
- Revision `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/tree/gb10
- Model card de la revision `gb10`: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb10/README.md
- Modelo base (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime hiperflujo NVIDIA: https://github.com/NVIDIA/hyperflare-inference
- Recetas hiperflujo: https://github.com/local-inference-lab/hyperflare-recipes
- Archivo de firma del publicador: https://huggingface.co/kyonjova/DeepSeek-V4.1-Flash-1214-FLARE/blob/main/publisher.json
