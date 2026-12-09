# janantos/Qwen3-Embedding-4B-GGUF-loom-strix

## Resumen

Qwen3-Embedding-4B-GGUF-loom-strix es un paquete de despliegue de embeddings creado por janantos que empaqueta los pesos oficiales de Qwen3-Embedding-4B en formato GGUF Q8_0 para ejecutarlos de forma nativa sobre la GPU integrada AMD Strix Halo (arquitectura RDNA3.5, target `gfx1151`). No se trata de un modelo nuevo ni de un fine-tune: los pesos son los de Qwen sin modificar, cargados directamente desde el repositorio oficial de Qwen y verificados por revision y SHA-256. El valor anadido reside en el runtime Loom (hrx-loom), que compila kernels especificos para `gfx1151` y expone el modelo mediante un endpoint compatible con la API de OpenAI en `/v1/embeddings`.

El modelo subyacente, Qwen3-Embedding-4B, es un transformer de 36 capas y aproximadamente 4.000 millones de parametros desarrollado por el equipo Qwen, especializado en generacion de representaciones vectoriales (feature extraction) con pooling de ultimo token, normalizacion L2 y dimensiones Matryoshka de 1 a 2.560. Su contexto nativo es de 40.960 tokens, aunque este paquete limita la exposicion a 4.096 tokens por lote y por secuencia.

La relevancia de este paquete es practica: permite servir embeddings de calidad en hardware consumer AMD sin depender de CUDA ni de GPUs dedicadas, con un rendimiento superior a llama.cpp ROCm en cargas por lotes y concurrentes, aunque notablemente inferior en documentos largos individuales. Es una opcion a considerar para pipelines RAG locales sobre equipos con Ryzen AI Max.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas, con pooling de ultimo token y normalizacion L2 |
| Parametros totales | Aproximadamente 4.000 millones (modelo base Qwen3-Embedding-4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens nativos en el modelo base; limitado a 4.096 tokens por lote y por secuencia en este paquete |
| Tipos de cuantizacion | GGUF Q8_0 (unica variante empaquetada) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) mas tokenizer.json de Qwen; manifiesto `model.json` y lock con SHA-256 |
| Dimensiones de salida | 1 a 2.560 (Matryoshka, por defecto 2.560) |
| Tamano en disco | Aproximadamente 4,3 GB de pesos mas hasta 0,6 GB de scratch para lotes de 4.096 tokens |
| Hardware objetivo | AMD Strix Halo unicamente (Ryzen AI Max, Radeon 8060S / 8050S, `gfx1151`) |
| Runtime | hrx-loom >= 0.3.0 con soporte Hugging Face |
| Endpoint | `/v1/embeddings` compatible con OpenAI |

## Arquitectura y entrenamiento

El paquete no reentrena ni modifica el modelo: reutiliza los pesos de Qwen3-Embedding-4B, un transformer denso de 36 capas con atencion causal estandar, y aplica la semantica de embedding propia de Qwen3: pooling sobre el ultimo token (el token `<|endoftext|>` anadido al final de la secuencia), normalizacion L2 de la salida y truncado Matryoshka con renormalizacion del prefijo solicitado. El modelo base fue entrenado por el equipo Qwen; los detalles de composicion del dataset, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este paquete es el runtime Loom, que compila kernels especificos para `gfx1151` e implementa el batching con atencion aislada por secuencia (cada secuencia atiende solo a si misma), empaquetado de hasta 64 secuencias y 4.096 tokens por lote, y validacion estricta de peticiones con rechazo HTTP 400 para lotes sobredimensionados, dimensiones fuera de rango o token IDs desconocidos. El programa se deriva del paquete `aegisofpaean/Qwen3-Embedding-0.6B-GGUF-loom` (revision `286c7b80`) rescalado a la geometria del 4B. La carga de pesos esta fijada por revision y SHA-256 en `model.json.lock`, sin paso de conversion.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, similitud y recuperacion de informacion.
- Pooling de ultimo token con normalizacion L2, alineado con la semantica oficial de Qwen3-Embedding.
- Dimensiones de salida reducibles de 1 a 2.560 mediante truncado Matryoshka (util para ahorrar almacenamiento en indices vectoriales).
- Procesamiento por lotes de hasta 64 secuencias y 4.096 tokens por lote, con aislamiento de atencion entre secuencias.
- Acepta texto plano o token IDs explicitos como entrada.
- Soporte de instruccion para consultas (prefijo `Instruct: ... Query: ...`) frente a documentos sin prefijo, segun la convencion del modelo original.
- Servicio mediante API compatible con OpenAI (`/v1/embeddings`), lo que facilita la integracion con clientes existentes.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica local en un equipo Strix Halo: indexar un corpus de documentos con embeddings de 2.560 dimensiones y consultar con el prefijo de instruccion de Qwen para recuperar pasajes relevantes, sin depender de servicios en la nube.
- Pipeline RAG sobre hardware consumer AMD: servir el modelo en `/v1/embeddings` y conectarlo a frameworks que hablan la API de OpenAI, aprovechando que el paquete ya valida y normaliza las peticiones.
- Deduplicacion y clustering de documentos: generar embeddings por lotes de hasta 64 secuencias y agrupar por similitud coseno; el rendimiento en lote (1,51x frente a llama.cpp en lotes de 16) lo hace adecuado para procesos masivos de corta longitud.
- Clasificacion y enrutamiento de tickets: embeber consultas cortas y compararlas contra un conjunto de prototipos por categoria; la latencia de 37,1 ms por consulta de ~9 tokens permite uso interactivo.
- Indices vectoriales con dimensiones reducidas: usar `dimensions` a 256 o 1.024 para reducir el coste de almacenamiento y de busqueda, con renormalizacion exacta del prefijo Matryoshka verificada (coseno 1.00000000 frente al vector completo renormalizado).
- Coexistencia con un modelo de chat en el mismo servidor: anadir el paquete como un `--model` extra de un `loom-serve` ya en marcha con un pool elastico compartido, en lugar de arrancar un segundo proceso (que sobresuscribe el planificador de colas de la GPU).
- Evaluacion de similitud entre pares de frases en investigacion: comparar embeddings con la garantia de que la salida coincide con llama.cpp ROCm (coseno 0,99951-0,99984 en cinco entradas de 3 a 2.500 palabras).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, MTEB u otros). Si incluye mediciones de rendimiento del runtime en Strix Halo frente a llama.cpp ROCm b1393 con el mismo GGUF:

| Carga de trabajo | llama.cpp | Loom | Loom vs llama.cpp |
|---|---:|---:|---:|
| 1 consulta, ~9 tokens | 32,4 ms | 37,1 ms | 0,87x |
| 1 documento, ~512 tokens | 228,8 ms | 320,6 ms | 0,71x |
| 1 documento, ~1.800 tokens | 803,4 ms | 2.433,6 ms | 0,33x |
| 1 documento, ~4.000 tokens | 1.989,9 ms | 21.456,4 ms | 0,09x |
| Lote de 16 x ~64 tokens | 816,0 ms | 539,3 ms | 1,51x |
| Lote de 32 x ~64 tokens | 1.628,6 ms | 1.147,4 ms | 1,42x |
| 4 clientes concurrentes, consultas cortas | 34,0 req/s | 52,8 req/s | 1,55x |

Comprobaciones de correccion frente a llama.cpp ROCm:

| Comprobacion | Resultado | Umbral |
|---|---|---|
| Similitud coseno frente a llama.cpp, 5 entradas (3 a 2.500 palabras) | 0,99951-0,99984 | >= 0,995 |
| Error de norma L2 abs(||v||2 - 1) | <= 1e-7 | <= 2e-6 |
| Prefijo Matryoshka (64 / 256 / 1.024 / 2.560) frente a vector completo renormalizado | coseno 1,00000000 | exacto |
| Peticiones por lote frente a individuales | coseno 1,00000000 | exacto |
| Peticiones invalidas (4 tipos) | 4 / 4 rechazadas con HTTP 400 | HTTP 400 |

Nota del autor: las cifras de Loom se midieron con un segundo `loom-serve` residente (sobresuscripcion de colas), por lo que son una cota superior; llama.cpp se ejecuto en solitario.

## Requisitos de hardware

- GPU: exclusivamente AMD Strix Halo (Ryzen AI Max, Radeon 8060S / 8050S, target `gfx1151`). Otras GPU RDNA3 no estan probadas y RDNA4 no esta soportada.
- VRAM o memoria unificada: aproximadamente 4,3 GB para los pesos mas hasta 0,6 GB de scratch para un lote completo de 4.096 tokens.
- No cabe en GPU consumer NVIDIA por diseno: el paquete declara un unico target `gfx1151` y no se distribuye en formatos alternativos.
- Despliegue: `hrx-loom >= 0.3.0` con extra `[hf]`; descarga con `loom-fetch` y servicio con `loom-serve --preset=embedding --device=amdgpu`.
- Modos de memoria: `--pool_backing=fixed` para uso dedicado o `--memory_bytes=...` para pool elastico compartido con otros modelos.
- Advertencia de concurrencia: cada proceso `loom-serve` abre 6 colas de computo en la GPU; dos procesos sobresuscriben el planificador de Strix Halo (GPU al 100 % reportado y 35-50 W en reposo). Se recomienda anadir el modelo a un servidor existente.
- Latencia y throughput: ver tabla de rendimiento; el punto debil es el documento largo individual (21,5 s para ~4.000 tokens), por el coste cuadratico del kernel de atencion actual (una reduccion a nivel de wave por score, sin kernel WMMA tileado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-4B-GGUF-loom-strix (este paquete) | ~4.000 M | 40.960 nativos; 4.096 en el paquete | GGUF Q8_0, solo AMD Strix Halo `gfx1151` | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-Embedding-4B-GGUF (base) | ~4.000 M | 40.960 | GGUF, multiplataforma via llama.cpp y similares | Apache-2.0 | Hugging Face (oficial) |
| Qwen/Qwen3-Embedding-4B (pesos originales) | ~4.000 M | 40.960 | safetensors, GPU NVIDIA/AMD via frameworks estandar | Apache-2.0 | Hugging Face (oficial) |
| aegisofpaean/Qwen3-Embedding-0.6B-GGUF-loom | ~600 M | No disponible | GGUF, runtime Loom | Apache-2.0 | Hugging Face (origen del programa) |

La comparativa de rendimiento frente a llama.cpp ROCm con el mismo GGUF esta en la seccion de benchmarks. No se dispone de datos de benchmarks academicos para comparar la calidad de los embeddings con modelos de la misma categoria.

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en AMD Strix Halo (`gfx1151`); no hay soporte para RDNA4 ni garantias en otras RDNA3.
- Contexto expuesto reducido: aunque el modelo base admite 40.960 tokens, el paquete limita a 4.096 tokens por lote y por secuencia, lo que descarta documentos largos en una sola peticion.
- Rendimiento pobre en documentos largos individuales: 21,5 s para ~4.000 tokens (0,09x frente a llama.cpp), por el kernel de atencion sin tiling; el autor reconoce que falta un kernel WMMA tileado.
- Las mediciones de Loom se tomaron con sobresuscripcion de colas de GPU, por lo que el rendimiento real podria ser algo mejor, pero no esta verificado en condiciones limpias.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes enganosas en dominios fuera de distribucion; no hay datos de evaluacion MTEB en la informacion disponible.
- Idiomas soportados no declarados en la model card; la cobertura multilingue depende del modelo base Qwen3-Embedding-4B y no esta documentada aqui.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero el paquete depende de `hrx-loom >= 0.3.0`; conviene revisar la licencia del runtime y del repositorio ROCm/hrx-system antes de produccion.
- Proyecto con 0 descargas y 0 likes: madurez y soporte comunitario muy limitados; el autor lo deriva de otro paquete y no hay historial de mantenimiento.
- La validacion rechaza con HTTP 400 mas de 64 secuencias, mas de 4.096 tokens, dimensiones superiores a 2.560 o token IDs desconocidos; los clientes deben gestionar estos errores.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/janantos/Qwen3-Embedding-4B-GGUF-loom-strix
- Modelo base (pesos originales): https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo base en GGUF: https://huggingface.co/Qwen/Qwen3-Embedding-4B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Paquete de origen del programa: https://huggingface.co/aegisofpaean/Qwen3-Embedding-0.6B-GGUF-loom
- Informe de correccion y rendimiento: `REPORT.md` dentro del repositorio del paquete
