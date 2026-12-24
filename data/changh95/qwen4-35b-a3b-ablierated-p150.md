# changh95/Qwen4-35B-A3B-ablierated-p150

## Resumen

Qwen4-35B-A3B-abliterated-p150 es un paquete de despliegue (bundle) de tt-model-manager v6 creado por changh95 que sirve un modelo de lenguaje de mezcla de expertos (MoE) de 35.000 millones de parametros, derivado de Qwen/Qwen4-35B-A3B y con el subespacio de rechazo eliminado (abliterated) en el checkpoint intermedio orcarouter/Qwen4-35B-A3B-abliterated. El modelo mantiene 3.000 millones de parametros activos por token y una ventana de contexto nativa de 1.048.576 tokens.

La relevancia de este paquete reside en su portabilidad: `tt-lab-qwen4` es un programa C++ bare-metal con su propio firmware RISC-V para el chip Tenstorrent Blackhole p150, que ejecuta el modelo directamente sobre Linux sin Python, PyTorch, tt-metal, Docker ni compilador en tiempo de ejecucion. Incluye Prefill Engine v2, decodificacion especulativa MTP y una tabla de embeddings n-grama int8 gestionada en CPU anfitriona.

El repositorio no contiene pesos: el peso de la descarga reside en el checkpoint upstream (113,7 GB) y en las imagenes de dispositivo convertidas localmente, por lo que el tamano del repo es 0,0 GB y no hay resultados de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 40 capas, 3 capas Gated DeltaNet (atencion lineal) por cada 1 capa Qwen Sparse Attention; MoE con 256 expertos enrutados (8 enrutados + 1 compartido por token) y embedding n-grama de 20.000 millones de parametros |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | Tabla n-grama en int8; imagenes de pesos de dispositivo convertidas localmente (perfiles `default` y `fast`); no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint upstream en Hugging Face (113,7 GB) convertido a imagenes de pesos de dispositivo propietarias para Blackhole; tabla n-grama int8 |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido MoE de 40 capas: cada bloque de cuatro capas repite tres capas Gated DeltaNet (atencion lineal) seguidas de una capa Qwen Sparse Attention, esta ultima con 16 cabezas de consulta, 2 cabezas de clave/valor y un indexador que selecciona 2.048 tokens anteriores. Sobre cada bloque se aplican los expertos: 256 enrutados con 8 activos mas 1 compartido por token. Ademas, el modelo incorpora un embedding n-grama de 20.000 millones de parametros; la CPU anfitriona recupera las filas de esta tabla desde un fichero int8 y ejecuta el tokenizador, la plantilla de chat, la mascara gramatical JSON Schema 2020-12, el muestreo y el servidor HTTP.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La unica modificacion conocida respecto al Qwen4-35B-A3B original es la eliminacion del subespacio de rechazo en el checkpoint orcarouter (abliteration), descrita en la model card upstream. El despliegue en hardware afirma Prefill Engine v2 (2.484–2.741 tok/s HTTP en 1K y 2.690–2.923 tok/s HTTP en 32K) y decodificacion especulativa MTP con limite de 128K en el perfil `default` y de 256K en `fast`.

## Capacidades

- Generacion de texto en contextos de hasta 1.048.576 tokens.
- Razonamiento y generacion de codigo segun la model card upstream.
- Llamada a herramientas (tool calling) y generacion estructurada con JSON Schema 2020-12 (mascara gramatical).
- Flujos agente y razonamiento multi-paso.
- Capacidades multilingues no especificadas en la informacion disponible.
- Decodificacion especulativa MTP con limites de 128K (`default`) y 256K (`fast`).
- Servido compatible con clientes OpenAI y Anthropic.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno aprovechando la ventana de 1.048.576 tokens y el coste reducido de 3.000 millones de parametros activos por token, siempre que se anadan controles de seguridad propios.
- Trabajo con documentos longos: analisis, resumen y preguntas sobre corpus de hasta un millon de tokens mediante los perfiles `default` y `fast`, con cache de prefijo de hasta 6 GiB.
- Generacion de codigo y salidas estructuradas: la mascara gramatical JSON Schema 2020-12 permite integrar el modelo en pipelines que requieran respuestas validadas.
- Agentes y tool calling: el soporte de llamadas a herramientas y de razonamiento multi-paso encaja en flujos automatizados locales sobre una unica p150.
- Investigacion de interpretabilidad y mecanismos de rechazo: el abliterated es adecuado para estudiar el subespacio de rechazo y realizar red teaming.
- Despliegue offline y bare-metal: el programa C++ sin Python ni PyTorch permite servir el modelo en entornos Linux aislados con una unica tarjeta Blackhole p150.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son de servicio: Prefill Engine v2 a 2.484–2.741 tok/s HTTP en 1K y 2.690–2.923 tok/s HTTP en 32K; carga posterior con cache de pagina caliente de 25,0 s; y memoria anfitriona maxima de 21,66 GB `RssAnon` (22,63 GB `VmRSS`) en `default` con cache de prefijo y 21,12 GB `RssAnon` (22,09 GB `VmRSS`) en `fast` durante servicio HTTP de 1M de contexto.

## Requisitos de hardware

- VRAM/acelerador: una tarjeta Tenstorrent Blackhole p150 (chip 0, `/dev/tenstorrent/0`); no es GPU CUDA y no se indica VRAM en el sentido tradicional.
- Memoria anfitriona: 64 GB recomendados; 21,1 GB residentes para la tabla n-grama int8 y hasta 6 GiB de cache de prefijo; pico medido de 21,66 GB `RssAnon` en `default` y 21,12 GB en `fast`.
- Disco: 113,7 GB del checkpoint upstream; imagenes convertidas de 26,7 GB (`default`) y 21,0 GB (`fast`); tabla n-grama de 21,1 GB; total aproximado de 162 GB para `default` y 183 GB con ambos perfiles.
- Requisitos de sistema: Linux x86-64 con AVX2 y glibc 2.35 o superior, driver tt-kmd 2.10 o superior, una pagina gigante de 1 GiB libre por servidor.
- No cabe en GPU de consumo (RTX 4090 u otras): requiere hardware Tenstorrent.
- Opciones de despliegue: `tt-model pull`/`serve`/`check`/`stop` de tt-model-manager o scripts `install.sh` y `run.sh` con bash; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.484–2.741 tok/s HTTP en prefill a 1K y 2.690–2.923 tok/s a 32K; carga en 25,0 s con cache caliente; primera ejecucion con conversion de 8–10 minutos y construccion de la tabla n-grama de unos 6 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-p150 | 35B totales / 3B activos | 1.048.576 | Sin benchmarks publicados; prefill 2.484–2.923 tok/s HTTP | Apache-2.0 | Bundle para Tenstorrent Blackhole p150 |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 (acceso controlado) | Hugging Face, checkpoint de 113,7 GB |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint upstream tiene sustancialmente eliminado el alineamiento de rechazo; el usuario es el unico responsable de anadir controles de seguridad, moderacion y cumplimiento antes de cualquier despliegue.
- Es un port de terceros, no afiliado ni respaldado por OrcaRouter, el equipo Qwen ni Alibaba Cloud.
- El repositorio upstream exige aceptar el acuerdo de acceso (`gated: auto`) y autenticarse con `HF_TOKEN` o `hf auth login`.
- El repositorio no contiene pesos (0,0 GB): la primera ejecucion descarga 113,7 GB y convierte las imagenes localmente.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluaciones de rendimiento.
- Requiere hardware especifico Tenstorrent Blackhole p150, driver tt-kmd 2.10+ y una pagina enorme de 1 GiB libre; el servidor se niega a arrancar sin ella.
- El limite de decodificacion especulativa MTP es de 128K en `default` y 256K en `fast`, inferior al contexto nativo de 1.048.576 tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/changh95/Qwen4-35B-A3B-abliterated-p150
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
