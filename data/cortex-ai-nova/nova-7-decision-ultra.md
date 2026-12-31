# cortex-ai-nova/NOVA-7-Decision-Ultra

## Resumen
NOVA-7-Decision-Ultra es un modelo multimodal de decision con backbone Qwen3.5 y una cabeza de esquema conjunta llamada "Clef". Lo publica el autor cortex-ai-nova y resuelve un problema muy concreto: convertir un estado y un conjunto de preguntas tipadas en respuestas estructuradas, con soporte opcional de imagenes y videos. La config lo identifica como `Qwen3_5ForConditionalGeneration` con tipo de modelo `qwen3_5`.

Los metadatos del Hub reportan 4.659.865.088 parametros (~4,66B) en tensores BF16/F32, un repositorio de unos 9,4 GB, y una ventana configurada de 262.144 posiciones (`max_position_embeddings`). Se publica con licencia Apache 2.0 y dos shards de safetensors, ademas de procesador, plantilla de chat, pesos de la cabeza conjunta y el modulo `joint_schema_model.py`.

Su relevancia ahora es de nicho: es un experimento de interfaz de decision (preguntas `noul`, `choice` y `score`) con 24 descargas y 0 likes, por lo que debe tratarse como un artefacto de investigacion que requiere evaluacion propia antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`, tipo `qwen3_5`) con cabeza de esquema conjunta (Clef) |
| Parametros totales | 4.659.865.088 (~4,66B) segun metadatos del Hub y model card |
| Parametros activos | no disponible (la informacion no indica que sea MoE) |
| Longitud de contexto | 262.144 (`max_position_embeddings`); el contexto practico depende del runtime y la carga de trabajo |
| Tipos de cuantizacion | no disponible (solo BF16/F32 documentados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards), mas procesador, plantilla de chat y modulos Python del repositorio |

## Arquitectura y entrenamiento
La arquitectura parte de un backbone Qwen3.5 multimodal identificado como `Qwen3_5ForConditionalGeneration`, al que se anade una cabeza de esquema conjunta que mapea estado y preguntas tipadas a respuestas estructuradas. El repositorio incluye configuracion de vision (`vision_config`), dos shards de pesos, `joint_schema_model.py` y los pesos y la configuracion de la cabeza conjunta. La interfaz exportada por el codigo incluye `load_release_model` (carga backbone, cabeza y procesador) y `systemone` (recibe modelo, estado, preguntas y opcionalmente imagenes o videos, y devuelve respuestas y uso).

Los tipos de pregunta documentados son `noul`, `choice` y `score`; los dos ultimos emplean criterios. En cuanto al entrenamiento, la model card afirma explicitamente que los datos y el procedimiento de entrenamiento no estan establecidos por los archivos referenciados, y tampoco se documentan fases de RLHF, DPO ni decodificacion especulativa.

## Capacidades
- Generacion de texto y de decisiones tipadas a partir de un estado y un conjunto de preguntas estructuradas.
- Preguntas con tipo `noul`, `choice` (seleccion con criterios) y `score` (puntuacion con criterios).
- Entrada multimodal: acepta imagenes y videos como contexto opcional.
- Salida estructurada con uso registrado (el helper `systemone` devuelve respuestas y datos de uso).
- Plantilla de chat integrada en el repositorio y procesador propio.
- Capacidades de tool calling, function calling, agentes, multi-step reasoning, matemeticas o codigo: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible (la model card no documenta etiquetas think).

## Casos de uso
- Triaje de tickets de soporte: cargar un estado con el historial del caso y un conjunto de preguntas `choice` (prioridad, categoria, escalado) y obtener respuestas tipadas listas para insertar en el sistema de ticketing.
- Revision visual de incidencias: pasar una imagen junto con el estado y preguntas `score` para puntuar criterios como gravedad o estado del material, validando despues la salida contra un esquema.
- Validacion de formularios y expedientes: usar la cabeza de esquema para rellenar campos de forma tipada a partir de un estado textual, con validacion posterior por esquema y revision humana.
- Agentes de decision con multiples preguntas: encadenar llamadas a `systemone` con estados actualizados en cada paso, aprovechando la interfaz tipada para seguir el estado de la decision.
- Prototipos de investigacion sobre salidas estructuradas: evaluar cuanto aporta una cabeza de esquema conjunta frente a prompting puro sobre el mismo backbone, midiendo acierto por tipo de pregunta.
- Analisis de video en inspeccion: pasar clips de video junto con criterios de `score` para obtener puntuaciones comparables entre muestras, siempre con verificacion independiente.
- Generacion de datos etiquetados: producir respuestas candidatas tipadas para anotacion asistida, descartando las que no pasen la validacion de esquema.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmarks y la precision medida en tareas no estan establecidas por los archivos referenciados, y que la ambicion declarada de actuacion como asistente de decision no es una afirmacion medida sobre calidad de razonamiento ni una comparacion con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 9,3 GB solo para pesos (4,66B parametros), mas overhead de activaciones, KV cache y copias del procesador; con la ventana de 262.144 posiciones, el KV cache puede dominar el consumo en contextos largos.
- En F32 los pesos rondan los 18,6 GB, por lo que BF16 es la opcion practica.
- Compatible con GPU consumer de 24 GB (RTX 4090, RTX 3090) en BF16 con contexto moderado; en 16 GB (RTX 4080, RTX 4060 Ti) es necesario cuantizar a 8/4 bits o reducir el contexto.
- Aceleradores de datacenter (A100 40/80 GB, H100, L40S) son adecuados para contextos largos y procesamiento por lotes, aunque no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: el repositorio incluye codigo Python propio (`load_release_model`, `systemone`) que debe cargarse con la libreria de transformers compatible con `qwen3_5`; no hay artefactos GGUF, ni recetas de vLLM, TGI, llama.cpp u Ollama documentadas en la informacion disponible.
- Latencia, throughput y memoria medida: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida estructurada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-7-Decision-Ultra | ~4,66B | 262.144 posiciones configuradas | Si, via cabeza Clef (`noul`, `choice`, `score`) y `joint_schema_model.py` | Apache 2.0 | Repositorio HF con 24 descargas, 0 likes |
| Qwen3.5 base (familia) | no disponible (tamano del backbone no confirmado) | no disponible | Solo via prompting o gramaticas, no en el modelo | Apache 2.0 (segun la licencia declarada del release) | Distribucion estandar de la familia Qwen |
| Modelos genericos de ~4-8B con function calling | no disponible | no disponible | Salidas JSON via tool calling | Variable | Amplia |

La comparacion cuantitativa de rendimiento no es posible: el autor no publica benchmarks ni evaluaciones frente al backbone sin la cabeza conjunta, por lo que no hay evidencia de que la cabeza de esquema mejore la precision respecto a un esquema forzado por decodificacion.

## Limitaciones y advertencias
- Sin benchmarks ni evaluacion publicada: cualquier afirmacion sobre calidad de decision o robustez carece de respaldo en los archivos del repositorio.
- Las respuestas estructuradas no garantizan decisiones correctas; la model card recomienda revision humana y comprobaciones independientes en usos consecuentes.
- Sensibilidad declarada al fraseo de las preguntas y a la calidad de los medios de entrada (imagenes y video).
- Riesgo de alucinacion inherente a un backbone de ~4,66B, agravado por la ausencia de datos de entrenamiento y post-entrenamiento documentados.
- Idiomas soportados no declarados: el rendimiento multilingue es desconocido y debe probarse antes de usar el modelo fuera de la lengua de desarrollo.
- Sesgos: no hay evaluacion de sesgo disponible; el autor recomienda probar casos de fallo.
- El codigo debe revisarse antes de ejecutarse: hay que preparar un estado y preguntas tipadas, cargar el release con el helper incluido y pasar los datos por `systemone`.
- Madurez del artefacto: 24 descargas y 0 likes, actualizado el 2026-12-31, lo que sugiere un experimento reciente sin validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (incluir la licencia y avisos); revisar `LICENSE` del repositorio para los terminos exactos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-7-Decision-Ultra
- Repositorio del modelo: https://huggingface.co/cortex-ai-nova/NOVA-7-Decision-Ultra/tree/main
- Licencia del repositorio: https://huggingface.co/cortex-ai-nova/NOVA-7-Decision-Ultra/blob/main/LICENSE
- No se ha encontrado informacion adicional en la busqueda web (papers, blogs, repositorios o demos).
