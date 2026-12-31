# Kawlyn/ministral-3-14b-q6_k-loom

## Resumen

Ministral 3 14B Instruct 2512 (Q6_K) es un paquete de despliegue para el modelo de lenguaje Ministral 3 14B Instruct en su version de diciembre de 2025, publicado por el usuario Kawlyn bajo el formato AMD Loom (`hrx-loom v0.3.0`). No se trata de un modelo nuevo ni de un fine-tune: el repositorio no almacena pesos y se limita a referenciar el GGUF cuantizado Q6_K de 11,09 GB alojado en `unsloth/Ministral-3-14B-Instruct-2512-GGUF`, fijado a una revision concreta con SHA-256 verificable.

El paquete resuelve un problema de infraestructura: ejecutar un modelo de 14.000 millones de parametros en una GPU de consumo AMD Radeon RX 9070 XT (arquitectura RDNA4, `gfx1201`, 16 GB de VRAM) con un preset preconfigurado (`chat-16gb`, contexto de 16.384 tokens) y un servidor compatible con Lemonade Server y `loom-serve`. Es relevante ahora porque el ecosistema de inferencia para RDNA4 en Linux ha estado dominado por ROCm y `llama.cpp`, y este paquete aporta una alternativa con carga en frio de 2,52 s y mejoras notables en time to first token con contextos largos (277 ms frente a 633 ms en `1k_pp`, 2453 ms frente a 5161 ms en `8k_pp`).

La licencia declarada es Apache 2.0 y el pipeline es generacion de texto. El repositorio tiene un uso muy bajo (23 descargas, 0 likes) y fue creado el 24 de diciembre de 2026, apenas una semana antes de la fecha de actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete referencia un GGUF de la familia Mistral 3; la model card no detalla la arquitectura interna) |
| Parametros totales | 14.000 millones (segun el nombre del modelo, Ministral 3 14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens en el preset `chat-16gb` (`ctx=16384`) |
| Tipos de cuantizacion | Q6_K (unica variante empaquetada, GGUF de 11,09 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Ministral-3-14B-Instruct-2512-Q6_K.gguf`), descargado externamente desde `unsloth/Ministral-3-14B-Instruct-2512-GGUF` |

## Arquitectura y entrenamiento

El paquete no documenta la arquitectura ni el proceso de entrenamiento del modelo base. La informacion disponible se limita al etiquetado `mistral3` en los tags y a la referencia al repositorio `unsloth/Ministral-3-14B-Instruct-2512-GGUF`, con revision fijada `9b948841b705cc11285ff274b84ba6c885908b19` y SHA-256 `4052c1aa81dee9151efc51ccdc90de584e926bac487b5098f296fb440d990c73`. No se declara numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias.

La innovacion tecnica del repositorio es de despliegue, no de modelado: el formato Loom (`hrx-loom v0.3.0`) define un manifiesto `model.json` y un preset `chat-16gb` con parametros ajustados (`ctx=16384`, `rows=4`, `prefill=1024`) para encajar en 16 GB de VRAM. El servidor `loom-serve` se lanza con asignaciones explicitas de memoria (`--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`), ocho workers y un dispositivo `amdgpu://` con `completion_spin_ns=4294967295`, lo que sugiere un diseno de slab allocator y espera activa en la finalizacion de tokens.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada de Ministral 3 14B Instruct 2512.
- Procesamiento de contextos de hasta 16.384 tokens con el preset `chat-16gb`.
- Escenarios de codigo: la propia tabla de benchmarks incluye un caso `code`, aunque no se detalla el rendimiento especifico en tareas de programacion.
- Generacion de textos largos: existe un caso de benchmark denominado `essay`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas del repositorio aparece vacio).
- Capacidades de vision o audio: no disponibles; el `pipeline_tag` es `text-generation`.
- Servido via Lemonade Server (`lemonade pull Kawlyn/ministral-3-14b-q6_k-loom`) y via `loom-serve` autonomo con API HTTP en `127.0.0.1:8080`.

## Casos de uso

- Asistente conversacional local en una estacion de trabajo con RX 9070 XT: el preset `chat-16gb` ofrece 16.384 tokens de contexto y alrededor de 41-47 tok/s de decodificacion, suficiente para dialogos multi-turno con historial extenso sin salir de la maquina.
- Generacion de codigo asistida en el IDE: con throughput de decodificacion de 46,9 tok/s en el caso `code` y prefill de 456,0 tok/s, el modelo responde en tiempos compatibles con autocompletado y explicacion de fragmentos.
- Procesamiento de documentos largos de hasta 8.000 tokens de entrada: en el caso `8k_pp` el TTFT es de 2.453 ms frente a 5.161 ms de `llama.cpp`, lo que reduce a la mitad la espera antes de la primera respuesta en resumenes y extraccion de informacion.
- Nueve conversaciones concurrentes o servidor de varios usuarios: el lanzamiento con `--workers=8` y `rows=4` apunta a servir peticiones en paralelo desde un unico nodo.
- Banco de pruebas y evaluacion de inferencia en RDNA4: el repositorio acompaña scripts y reportes en `github.com/kawlyn/rx9070xt-loom-models`, utiles como referencia reproducible de rendimiento frente a `llama.cpp` ROCm `b12973`.
- Integracion con Lemonade Server como backend de modelo local: el comando `lemonade pull` descarga el paquete y lo expone a traves de la API de Lemonade, aprovechando el formato Loom en lugar de un GGUF gestionado manualmente.
- Arranque rapido en entornos efimeros: con carga en frio de 2,52 s (frente a 5,65 s de `llama.cpp`), el modelo es adecuado para contenedores o demonios que se reinician con frecuencia.

## Benchmarks y rendimiento

Datos publicados en la model card para RX 9070 XT, preset `chat-16gb` (`ctx=16384`, `rows=4`, `prefill=1024`), comparando Loom con `llama.cpp` ROCm `b12973`:

| Caso | Loom TTFT (ms) | llama.cpp TTFT (ms) | Loom dec (tok/s) | llama.cpp dec (tok/s) | Loom pp (tok/s) | llama.cpp pp (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| `short` | 36,9 | 44,0 | 47,1 | 41,2 | 406,1 | 12.465,0 |
| `essay` | 64,2 | 52,2 | 46,7 | 43,7 | 342,4 | 10.624,5 |
| `code` | 63,6 | 42,9 | 46,9 | 44,2 | 456,0 | 13.095,7 |
| `1k_pp` | 277,4 | 633,5 | 45,7 | 43,5 | 3.659,6 | 2.443,5 |
| `2k_dec` | 553,7 | 1.377,8 | 44,3 | 43,0 | 3.659,0 | 1.857,3 |
| `8k_pp` | 2.453,4 | 5.161,2 | 41,1 | 39,4 | 3.266,9 | 1.656,2 |
| `8k_dec` | 2.203,6 | 5.589,9 | 41,0 | 40,0 | 3.643,1 | 1.531,5 |

Carga en frio: 2,52 s con Loom frente a 5,65 s con `llama.cpp` (2,24x mas rapido).

Lectura critica: la tabla muestra ventajas claras de Loom en TTFT con contextos de 1k a 8k, pero `llama.cpp` es entre 25 y 30 veces mas rapido en prefill en los casos cortos (`short`, `essay`, `code`), donde Loom registra 342-456 tok/s frente a 10.624-13.095 tok/s. Es decir, el paquete esta optimizado para latencia de primera respuesta y contextos largos, no para throughput de procesamiento de entrada en secuencias cortas.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset apunta a 16 GB, con `--memory_bytes=15000000000` (15 GB) como limite de memoria configurado. El GGUF Q6_K pesa 11,09 GB, por lo que el margen restante cubre cache KV para 16.384 tokens, slabs de estado (4 MiB) y de pesos (64 MiB) y sobrecarga del runtime.
- GPU recomendada: AMD Radeon RX 9070 XT (`gfx1201`, RDNA4, 16 GB de VRAM), unica plataforma validada en la documentacion.
- Otras GPU: no disponible. No se documenta prueba alguna en NVIDIA ni en otras AMD.
- ¿Cabe en GPU de consumo? Si, en la RX 9070 XT de 16 GB, y por tamano del archivo (11,09 GB) seria viable en cualquier GPU con 12-16 GB o mas, aunque el paquete Loom solo esta ajustado y medido para RDNA4.
- Opciones de despliegue: Lemonade Server (`lemonade pull`) y `loom-serve` autonomo. No se documenta compatibilidad con vLLM, Ollama, TGI ni con `llama.cpp` como backend de este mismo paquete; `llama.cpp` aparece solo como referencia comparativa.
- Latencia y throughput medidos (RX 9070 XT, preset `chat-16gb`): 36,9-2.453,4 ms de TTFT segun caso, 41,0-47,1 tok/s de decodificacion y 342,4-3.659,6 tok/s de prefill. Carga en frio de 2,52 s.
- Configuracion de ejecucion: 8 workers, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`, escucha en `127.0.0.1:8080`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 14B Instruct 2512 (Q6_K) — paquete Loom | 14B | 16.384 tokens (preset) | Decodificacion 41-47 tok/s en RX 9070 XT; TTFT 37-2.453 ms | Apache 2.0 | `Kawlyn/ministral-3-14b-q6_k-loom` (23 descargas) |
| Ministral 3 14B Instruct 2512 GGUF (unsloth) | 14B | no disponible | no disponible | Apache 2.0 | `unsloth/Ministral-3-14B-Instruct-2512-GGUF` |
| Mismo GGUF Q6_K sobre `llama.cpp` ROCm b12973 | 14B | 16.384 tokens (configuracion comparativa) | Decodificacion 39-44 tok/s; TTFT 43-5.590 ms; prefill 1.532-13.096 tok/s | Apache 2.0 (modelo) | Ejecutable en cualquier plataforma ROCm compatible |

No se dispone de otros modelos comparables de 14B en la informacion proporcionada. Las diferencias entre las tres filas no son de calidad del modelo, sino de runtime: el GGUF es el mismo en los tres casos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: requiere descargar el GGUF de 11,09 GB desde un repositorio de terceros y verificar la revision y el SHA-256 indicados. Un cambio de revision en origen invalidaria la reproducibilidad.
- El rendimiento solo esta validado en una GPU concreta (RX 9070 XT, `gfx1201`, RDNA4) con un preset concreto (`chat-16gb`). Fuera de ese escenario no hay datos.
- Prefill en secuencias cortas entre 25 y 30 veces mas lento que `llama.cpp` ROCm `b12973` (342-456 tok/s frente a 10.624-13.095 tok/s). Para cargas con muchas entradas cortas y poca decodificacion, el paquete no es la mejor opcion.
- El preset limita el contexto a 16.384 tokens; no se documenta soporte de contextos mayores.
- Idioma: el campo de idiomas esta vacio; no hay declaracion de soporte multilingue. La documentacion del paquete esta integramente en ingles.
- No hay benchmarks de calidad (razonamiento, codigo, matematicas) que permitan valorar el rendimiento del modelo en tareas sustantivas.
- Riesgo de alucinacion no evaluado en la informacion disponible; no debe asumirse fiabilidad sin validacion propia.
- Licencia Apache 2.0 declarada en el repositorio y heredada del base model, pero la model card no incluye avisos sobre sesgos, datos de entrenamiento ni uso responsable.
- Proyecto de autor unico con 23 descargas y 0 likes: sin comunidad, sin issues documentados y con un cambio de formato (Loom v0.3.0) que aun puede romper compatibilidades.
- El sistema de paquetes depende de `hrx-loom` y `lemonade`; un cambio en la libreria o en el preset puede invalidar los comandos de inicio documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kawlyn/ministral-3-14b-q6_k-loom
- Modelo base (GGUF): https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF
- Revision fijada del GGUF: https://huggingface.co/unsloth/Ministral-3-14B-Instruct-2512-GGUF/tree/9b948841b705cc11285ff274b84ba6c885908b19
- Repositorio con scripts y reportes: https://github.com/kawlyn/rx9070xt-loom-models
