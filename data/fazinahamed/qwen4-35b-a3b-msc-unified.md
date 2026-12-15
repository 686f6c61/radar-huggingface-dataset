# fazinahamed/Qwen4-35B-A3B-MSC-Unified

## Resumen

Qwen4-35B-A3B-MSC-Unified es una distribucion cuantizada en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario fazinahamed. Se trata de un empaquetado experimental orientado a ejecutar un modelo de arquitectura Mixture of Experts (MoE) de gran tamano en GPUs de gama consumer con poca VRAM, concretamente desde una GTX 1060 de 6 GB hasta una RTX 3060 de 12 GB. El repositorio incluye, ademas de los pesos, un launcher en Bash para Linux con CUDA que planifica la asignacion de capas a GPU en funcion de la VRAM libre detectada en tiempo de arranque.

La cuantizacion parte de un checkpoint previo del mismo autor (Qwen4-35B-A3B-RTX3060-MSC), basado en Unsloth UD-IQ2_XXS con una modificacion de draft Q2_K y una tabla de busqueda Q8_0. Los bytes del GGUF son identicos a los de la release original; lo nuevo es el par unificado de shards y el launcher. El modelo se sirve mediante un endpoint local compatible con la API de OpenAI en `http://127.0.0.1:8080/v1`, con el nombre de modelo `Qwen4-35B-A3B-MSC-Unified`.

Es relevante ahora porque demuestra una via practica para llevar modelos MoE de decenas de miles de millones de parametros a hardware muy limitado mediante cuantizacion agresiva (2 bits), offloading controlado de capas y cache de lookup en disco. No obstante, el propio autor advierte de que es experimental y que ni el rendimiento en tokens por segundo ni la calidad en contexto largo estan verificados en las tarjetas objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el modelo base Qwen/Qwen4-35B-A3B; detalles de capas no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, dato no confirmado en la informacion proporcionada) |
| Longitud de contexto | 8192 tokens por defecto en perfil GTX 1060 6 GB; 32768 tokens por defecto en perfil RTX 3060 12 GB; configurable hasta 65536 mediante `CTX` |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS con modificacion draft Q2_K y tabla de lookup Q8_0; cache KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`Qwen4-35B-A3B-MSC-Unified-00001-of-00002.gguf` y `Qwen4-35B-A3B-MSC-Unified-00002-of-00002.gguf`), 33.45 GB en total |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture of Experts. La informacion proporcionada no detalla el numero de capas, cabezas de atencion, dimension de embedding ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la modificacion de inferencia: se parte de una cuantizacion UD-IQ2_XXS de Unsloth, se anade una modificacion de draft Q2_K para decodificacion especulativa y una tabla de lookup cuantizada en Q8_0 que reside en disco (21.76 GB) con caches acotadas en aplicacion y page cache del sistema operativo.

El launcher utiliza kernels CUDA de llama.cpp fijados a la version d317870, Flash Attention de un solo slot, cache K/V en Q8 y batches de prefill pequenos. Incluye un kernel de lookup en CPU de cuatro carriles que particiona las entradas empaquetadas y decodificadas por bits de hash compartidos para mantener escrituras disjuntas; los batches pequenos se mantienen en serie y se puede forzar el modo serie con `MSC_SERIAL=1`. En sistemas Linux con poca memoria, el lector de lookup cambia a lecturas directas alineadas cuando `MemAvailable` baja de 768 MiB y vuelve a lecturas bufferizadas por encima de 1536 MiB, con bypass selectivo de page cache para nuevos fallos de lookup. El planificador de capas (`-ngl`) tiene en cuenta posiciones de salida y draft, tamanos de peso por capa, estado recurrente, cache de atencion Q8 y espacio de scratch.

## Capacidades

- Generacion de texto conversacional en un endpoint local compatible con OpenAI.
- Modo thinking con presupuestos de razonamiento bajo, medio y alto solicitables via `server_effort.py`; la aplicacion efectiva depende del soporte de la plantilla.
- Decodificacion especulativa opcional mediante un draft Q2_K (activable con `DRAFT=1`), pensada para acelerar la generacion en el perfil de 12 GB.
- Inferencia con cuantizacion de 2 bits y offloading parcial a memoria de host, lo que permite ejecutar un MoE de ~56B parametros totales en GPUs de 6 a 12 GB.
- Contexto configurable desde 4096 hasta 65536 tokens, segun VRAM disponible.
- No se documentan capacidades de vision, audio, tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con GPU antigua: el modelo puede atender conversaciones multi-turno en un endpoint local OpenAI-compatible, con contexto por defecto de 8192 tokens en una GTX 1060 6 GB y de 32768 en una RTX 3060 12 GB, util para entornos sin acceso a la nube.
- Prototipado de aplicaciones sobre API OpenAI sin coste de inferencia: al exponer `http://127.0.0.1:8080/v1` con el nombre `Qwen4-35B-A3B-MSC-Unified`, cualquier SDK compatible con OpenAI puede apuntarse al servidor local para pruebas de integracion.
- Experimentacion con decodificacion especulativa en hardware consumer: el par draft Q2_K y target IQ2_XXS permite medir el impacto de la spec decoding en una RTX 3060 12 GB, activando `DRAFT=1` o `DRAFT=2` y comparando con `DRAFT=0`.
- Investigacion sobre offloading y gestion de memoria en MoE: el planificador `plan.py` y los modos de lectura directa/bufferizada del lookup permiten estudiar el compromiso entre VRAM, RAM y disco en sistemas con poca memoria.
- Servicio de generacion de texto en entornos aislados o air-gapped: los pesos se descargan con `hf download` y se sirven localmente, sin dependencias de red en tiempo de inferencia, con licencia Apache 2.0.
- Evaluacion de calidad en contexto largo con presupuestos de thinking: el servidor expone el contexto activo y permite solicitar presupuestos de razonamiento bajo, medio y alto para comparar respuestas en tareas de razonamiento.
- Reproduccion de benchmarks de un MoE cuantizado a 2 bits: util para investigadores que quieran medir la degradacion de calidad de UD-IQ2_XXS frente a cuantizaciones de 4 bits en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la compilacion CUDA parcheada, el margen de VRAM, la calidad en contexto largo y los tokens por segundo siguen sin verificar en ambas tarjetas objetivo (GTX 1060 6 GB y RTX 3060 12 GB), y que las pruebas realizadas son un test de CPU comparando 20480 filas reales de lookup byte a byte contra el lector anterior y un smoke test de CPU que decodifica un prompt corto con KV Q8 y una asignacion de 8192 tokens. Ninguna de las dos pruebas mide throughput en ventana completa.

## Requisitos de hardware

- VRAM: perfil minimo de 4096 MiB libres para GTX 1060 6 GB (contexto 8192, `-ngl` estimado 10, reserva 640 MiB, draft desactivado); perfil de 10734 MiB libres para RTX 3060 12 GB (contexto 32768, `-ngl` estimado 33, reserva 1024 MiB, draft de dos tokens).
- La GTX 1060 3 GB no puede proporcionar 4 GB libres y no esta soportada.
- Se requiere al menos 9 GB de RAM libre en el caso de la GTX 1060 6 GB para evitar paginacion excesiva, y un SSD con al menos 40 GB libres para una instalacion limpia.
- GPU recomendadas: GTX 1060 6 GB (Pascal, sm_61, requiere CUDA Toolkit 12.8; CUDA 13 no compila sm_61) y RTX 3060 12 GB. El launcher selecciona el perfil segun la VRAM libre medida al arranque y compila para la GPU detectada.
- Opciones de despliegue: llama.cpp parcheado (commit d317870) con kernels CUDA, servidor local compatible con OpenAI en el puerto 8080, launcher Bash con subcomandos `plan`, `build`, `download`, `verify` y `serve`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no ha medido tokens por segundo en las tarjetas objetivo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MSC-Unified | 56.376.690.560 | 8192-65536 configurable | GGUF UD-IQ2_XXS + draft Q2_K + lookup Q8_0 | Apache 2.0 | Distribucion experimental con launcher CUDA para GTX 1060 a RTX 3060 |
| Qwen4-35B-A3B-RTX3060-MSC | no disponible | no disponible | GGUF UD-IQ2_XXS + draft Q2_K | Apache 2.0 | Release previa del mismo autor; los bytes del GGUF son identicos a los de esta ficha |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | pesos originales | no disponible | Modelo base del que deriva esta cuantizacion |
| Checkpoint MLX de 4 bits (mencionado por el autor) | no disponible | no disponible | 4 bits MLX | no disponible | Release distinta, no equivalente a esta cuantizacion de 2 bits |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte de que el rendimiento en tokens por segundo, el margen de VRAM y la calidad en contexto largo no estan verificados en las tarjetas objetivo.
- Cuantizacion muy agresiva (UD-IQ2_XXS, ~2 bits): es esperable degradacion de calidad frente a cuantizaciones de 4 bits o pesos originales, aunque no se aportan mediciones.
- El draft Q2_K y la tabla de lookup Q8_0 anaden complejidad y dependencias de disco; la tabla de lookup ocupa 21.76 GB y permanece en disco con caches acotadas, por lo que el rendimiento depende del almacenamiento.
- Las lecturas directas en modo de poca memoria pueden ser mucho mas lentas con datos calientes; el autor recomienda usar primero el modo automatico.
- Los umbrales de memoria del lector de lookup usan la memoria del sistema, no el limite de un contenedor, lo que puede comportarse de forma inesperada en entornos contenerizados.
- El launcher esta pensado para Linux con CUDA; no se documenta soporte para Windows, macOS ni ROCm.
- La GTX 1060 3 GB no esta soportada y la GTX 1060 6 GB puede paginar de forma intensa con solo 9 GB de RAM libre.
- El presupuesto de thinking solo se aplica si la plantilla del modelo lo soporta; el propio autor lo condiciona a ese soporte.
- No hay informacion sobre sesgos, idiomas soportados ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- Las etiquetas think se mencionan en la model card del autor en relacion con los presupuestos de razonamiento, pero no se detalla su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-MSC-Unified
- Checkpoint previo MSC CUDA: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-RTX3060-MSC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
