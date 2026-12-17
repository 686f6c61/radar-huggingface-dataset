# AtomGradient/Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4 es un paquete de inferencia en formato OpenVINO INT4 que adapta el modelo base Qwen/Qwen3.5-4B a un flujo de vision-lenguaje (VLM) ejecutable en CPU x86_64 sin bloqueos, orientado a despliegue on-device en Linux y Windows. Lo publica el usuario AtomGradient bajo licencia Apache-2.0 y se distribuye como un repositorio de 3,8 GB.

El paquete combina subgrafos OpenVINO IR (embeddings de vision, embeddings de texto y modelo de lenguaje) con dos puentes de manifold firmados en formato `.v9rk` (`chronos_coupling.v9rk` y `chronos_coupling_vision.v9rk`), pensados para la version Chronos v0.6.17 y su runtime nativo en C++ `v9_openvino_vlm`. La propuesta anade memoria espacial `Z_256` de "zero-token", es decir, almacenamiento de observaciones visuales asociadas a loci espaciales sin consumir tokens del contexto textual.

Su relevancia actual es acotada pero concreta: permite ejecutar un VLM de 4.000 millones de parametros cuantizado a INT4 sobre CPU Intel/AMD sin GPU, con un flujo de preguntas y respuestas visuales y memoria persistente de escenas. No obstante, el repositorio no documenta resultados de benchmarks, idiomas soportados ni detalles de entrenamiento, y presenta cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM derivado de Qwen3.5-4B; subgrafos OpenVINO IR (vision embeddings, text embeddings, language model) con puentes Chronos `.v9rk` |
| Parametros totales | 4B (segun el nombre del modelo y el modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (subgrafos) + puentes `.v9rk`; tamano del repo 3,8 GB |
| Runtime objetivo | OpenVINO CPU en x86_64 (Intel/AMD), Linux y Windows |
| Memoria espacial | `Z_256` zero-token, gestionada por ChronosBrain |
| Dependencias | `chronos-learn`, `chronos-infer` (pip) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: adapta Qwen/Qwen3.5-4B a un pipeline de vision-lenguaje compuesto por tres subgrafos OpenVINO IR (`openvino_vision_embeddings_*`, `openvino_text_embeddings_model` y `openvino_language_model`). Sobre esa base se anaden dos puentes de manifold firmados en formato `.v9rk`: `chronos_coupling.v9rk` (con cabecera `0x1c9 VSP1`) y `chronos_coupling_vision.v9rk` (cabecera `0x59`), que conectan el modelo con el runtime Chronos v0.6.17 y su modulo nativo en C++ `v9_openvino_vlm`.

La innovacion tecnica destacable es la memoria espacial `Z_256` de "zero-token": la API `brain.vlm_observe_and_remember(image_path=..., spatial_locus=...)` registra observaciones visuales asociadas a un locus espacial (por ejemplo, `bay_north`) y permite recuperarlas despues con `brain.ask(...)` sin que esas observaciones ocupen tokens del contexto textual. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; tampoco se detalla el esquema de cuantizacion INT4 (por ejemplo, si es de solo pesos o con activaciones).

## Capacidades

- Generacion de texto y respuesta a preguntas visuales (VQA) mediante `VLMSession.describe(prompt, image_path=...)`.
- Descripcion concisa de escenas a partir de una imagen local.
- Memoria espacial persistente de observaciones visuales indexadas por locus (`vlm_observe_and_remember`) y consulta posterior (`brain.ask`).
- Ejecucion on-device en CPU x86_64 sin GPU, mediante OpenVINO.
- Integracion con el runtime Chronos v0.6.17 en C++ (`v9_openvino_vlm`) y con las librerias Python `chronos-learn` y `chronos-infer`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no documentados).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en planta industrial: el modelo puede describir una imagen de camara (`frame_north.png`) y registrar la observacion en un locus espacial (`bay_north`) para responder despues que objeto se detecto en esa zona, util en lineas de montaje con bahias fijas.
- Robotica movil de bajo coste: al ejecutarse en CPU x86_64 con INT4 y memoria espacial `Z_256`, encaja en plataformas embebidas tipo mini-PC Intel/AMD sin GPU dedicada, donde el robot necesita recordar que ha visto en cada zona del entorno.
- Vigilancia y trazabilidad de almacenes: el flujo `vlm_observe_and_remember` + `brain.ask` permite construir un registro consultable de observaciones por ubicacion sin reenviar imagenes al modelo en cada consulta.
- Asistencia a operarios en puesto de trabajo: un cliente C++ o Python puede lanzar `vlm.describe` sobre capturas de pantalla o fotos de componentes para obtener una descripcion textual breve y alimentar un panel de ayuda.
- Prototipado de VLM on-device en entornos sin GPU: sirve para validar pipelines de vision-lenguaje en portatiles y equipos de escritorio x86_64 con OpenVINO antes de migrar a un despliegue con aceleracion.
- Archivado semantico de imagenes por ubicacion: la combinacion de locus espacial y pregunta en lenguaje natural permite indexar capturas por zona fisica y recuperar informacion sin un motor de busqueda vectorial adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K, VQAv2, TextVQA ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado, que es inferencia en CPU x86_64 mediante OpenVINO; el repositorio ocupa 3,8 GB en disco con pesos INT4.
- GPU recomendadas: no se documentan; el paquete esta orientado a CPU Intel/AMD x86_64 sin bloqueos.
- Compatibilidad con GPU de consumo: no disponible (no se menciona soporte CUDA ni ROCm).
- Sistemas operativos soportados: Linux y Windows x86_64.
- Opciones de despliegue: runtime nativo C++ `v9_openvino_vlm` de Chronos v0.6.17 y API Python via `chronos-infer` (`VLMSession`, `ChronosBrain`) y `chronos-learn`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4 | 4B | no disponible | OpenVINO IR INT4 + `.v9rk` | Apache-2.0 | VLM on-device en CPU x86_64 con memoria espacial Chronos |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | safetensors (formato habitual de Qwen) | Apache-2.0 | Modelo base del que deriva este paquete; sin capa VLM ni puentes Chronos |
| Otros VLM de ~4B en OpenVINO INT4 | no disponible | no disponible | OpenVINO IR | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado con alternativas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- No se publican benchmarks ni evaluaciones de calidad; el rendimiento real del VLM y de los puentes Chronos es desconocido.
- La cuantizacion INT4 puede degradar la precision en tareas de percepcion fina y OCR; no se documenta el esquema exacto ni evaluaciones de perdida de calidad.
- Los idiomas soportados no estan documentados; no se garantiza un comportamiento correcto en castellano.
- Los puentes `.v9rk` estan firmados y ligados a Chronos v0.6.17 y al runtime `v9_openvino_vlm`; cualquier cambio de version del runtime puede romper la compatibilidad.
- La memoria espacial `Z_256` es una capa propietaria del ecosistema Chronos; su semantica, limites de capacidad y persistencia no se detallan en la model card.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse en produccion.
- Aunque la licencia es Apache-2.0, el paquete incluye archivos `NOTICE.md` y `LICENSE-weights.txt` con atribuciones que conviene revisar antes de un uso comercial.
- El despliegue documentado es exclusivamente en CPU x86_64; no hay evidencia de funcionamiento en ARM, GPU o entornos en la nube.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-4B-VLM-OpenVINO-INT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Atribucion y licencia de pesos (referenciados en la model card): `NOTICE.md` y `LICENSE-weights.txt` dentro del repositorio
- Documentacion de OpenVINO: no disponible en la informacion proporcionada
- Documentacion de Chronos v0.6.17 y `v9_openvino_vlm`: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
