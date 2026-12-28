# dubu-stack/DeepSeek-V4.1-Flash-1214-Uncensored-DUBU

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-DUBU es una cuantizacion nativa en formato `.dubu` del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, un derivado sin censura del DeepSeek-V4.1-Flash-1214 de deepseek-ai, publicada por el usuario dubu-stack el 27 de diciembre de 2026. El repositorio no contiene pesos en safetensors ni GGUF, sino artefactos `.dubu` orientados al runtime Dubu, con un perfil de dos nodos en paralelo de tensores (`200gb-2node`) y tablas Engram FP8 descargadas a SSD.

El modelo resuelve un caso muy concreto: ejecutar un modelo de la familia DeepSeek V4.1 Flash sin las capas de rechazo del modelo original, en una configuracion de despliegue por cluster de dos nodos con enlace USB4-RDMA, algo que no cubren los runtimes habituales de cuantizacion. Es relevante ahora por ser un ejemplo de cuantizacion especifica de runtime en lugar de formatos universales, con datos de integridad (SHA256SUMS, manifest.json y benchmarks.json) y una ventana de contexto declarada de 32.768 tokens en el ejemplo de arranque.

La informacion disponible es escasa en lo relativo a arquitectura, numero de parametros, idiomas y evaluacion: la model card no detalla ninguna de esas facetas y los benchmarks aparecen explicitamente como pendientes. El repositorio ocupa 412,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de arranque con `--ctx 32768`) |
| Tipos de cuantizacion | Perfil `200gb-2node`; pesos `.dubu`; tablas Engram en FP8; KV cache en `q8` segun el comando de ejemplo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.dubu` (formato nativo del runtime Dubu, dividido en `rank0-of-2.dubu` y `rank1-of-2.dubu`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base. Los unicos elementos tecnicos observables son los derivados del formato de distribucion: pesos divididos en dos particiones para paralelismo de tensores entre dos nodos (`cluster.mode=tp`, `cluster.world_size=2`), transporte USB4-RDMA con bootstrap en `<HEAD_IP>:42100`, y unas tablas Engram cuantizadas a FP8 con descarga a SSD activada por defecto (`ssd.offload=on`). Esa referencia a tablas Engram sugiere un mecanismo de memoria o recuperacion de conocimiento externo al bloque de atencion, pero la informacion disponible no permite confirmar su naturaleza ni su dimension.

No hay datos sobre tokens de entrenamiento, composicion del dataset, ajuste por RLHF o DPO, ni innovaciones tecnicas declaradas. La model card solo indica que los pesos proceden de un commit fijado del modelo OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored, a su vez derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, y que la cuantizacion se realizo con la herramienta Dubu (commit `94a31e3`).

## Capacidades

- Generacion de texto y razonamiento en modo `--reasoning`, segun el flag habilitado en el comando de servir; la model card no detalla si se usan etiquetas think.
- Ejecucion en cluster de dos nodos con paralelismo de tensores y transporte USB4-RDMA.
- Descarga a SSD de tablas Engram FP8 mediante `ssd.offload=on`.
- Variable de rechazo eliminada: el modelo upstream se distribuye como "uncensored", sin que la informacion permita cuantificar el alcance de ese ajuste.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, multimodalidad ni soporte multilingue.
- No disponible: contexto efectivo mas alla de los 32768 tokens del ejemplo de arranque.

## Casos de uso

- Servicio de inferencia en cluster domestico o de laboratorio: el perfil `200gb-2node` y el transporte USB4-RDMA apuntan a dos nodos con interconexion USB4, un escenario propio de estaciones de trabajo con dos armazones y no de centros de datos con NVLink; el modelo se levanta con un comando rank 0 y otro rank 1, lo que simplifica la operacion frente a otros sistemas de paralelismo.
- Experimentacion con modelos sin censura: el modelo upstream se etiqueta como "uncensored", por lo que puede emplearse para estudiar el comportamiento de un generador de texto con politicas de seguridad relajadas en tareas de red teaming o evaluacion de alineacion, sujeto a las advertencias de la seccion siguiente.
- Pruebas de argumentos largos dentro del limite de 32768 tokens: el flag `--ctx 32768` del ejemplo permite validar calidad y coste de KV cache cuantizado en `q8` en cargas como analisis de documentos tecnicos o revision de codigo de un repositorio pequeno.
- Banco de pruebas de cuantizacion especifica de runtime: como artefacto `.dubu` con sumas SHA256 y `benchmarks.json`, sirve para reproducir procesos de cuantizacion nativa y comparar la derivacion de pesos frente a safetensors o GGUF.
- Evaluacion con `lm-eval`: la model card anuncia una bateria unificada de 6 tareas con razonamiento habilitado como trabajo pendiente, lo que convierte este modelo en un candidato para contribuir esa evaluacion y comparar el efecto de la cuantizacion sobre un modelo base concreto.
- Separar capas de seguridad del modelo en pipelines de investigacion: el modelo permite estudiar que respuestas se producen cuando se retiran las capas de rechazo, siempre con supervisión humana y fuera de entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica literalmente que la evaluacion con `lm-eval` sobre 6 tareas, con razonamiento habilitado, esta pendiente. El repositorio incluye un fichero `benchmarks.json` y un `manifest.json`, pero su contenido no se ha proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El tamaño del repositorio es de 412,6 GB y el perfil se denomina `200gb-2node`, lo que sugiere aproximadamente 200 GB de pesos activos repartidos entre dos nodos junto con tablas Engram FP8 descargadas a SSD.
- Tarjetas recomendadas: no disponibles. El uso de USB4-RDMA como transporte indica hardware con USB4 y capacidad de interconexion entre nodos, pero no se especifica modelo de GPU.
- GPU de consumo: no hay evidencia en la informacion disponible de que quepa en una GPU de consumo unica; el arranque requiere dos nodos.
- Opciones de despliegue: `dubu` (runtime propio, commit `94a31e3` o posterior), con `dubu pull`, `serve` y `cluster worker`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.dubu` no es compatible con ellos segun la informacion disponible.
- Latencia y throughput: no disponibles. Requiere `cluster.mode=tp`, `cluster.transport=usb4-rdma`, `cluster.world_size=2`, `kv-dtype q8` y `ctx 32768` como parametros base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-DUBU (este) | no disponible | 32768 (ejemplo) | MIT | `.dubu` (2 particiones, tabla Engram FP8) | Hugging Face, runtime Dubu |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen de esta cuantizacion) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face (origen del modelo upstream) |

No hay datos disponibles de rendimiento ni de parametros que permitan una comparacion cuantitativa con modelos de la misma categoria.

## Limitaciones y advertencias

- Falta absoluta de documentacion sobre arquitectura, parametros, idiomas y datos de entrenamiento; cualquier evaluacion tecnica debe hacerse con el modelo en ejecucion.
- Las mitades de la cuantizacion se distribuyen sin evaluacion publicada: la model card declara `lm-eval` como pendiente, por lo que se desconoce la degradacion introducida respecto al modelo upstream.
- Perfil denominado "uncensored": el modelo upstream se distribuye con politicas de rechazo eliminadas, lo que aumenta la probabilidad de generar contenido dañino, ilegal o inseguro y traslada la responsabilidad de filtrado al operador.
- Riesgo de alucinacion no cuantificado; no hay estudios de veracidad ni de sesgos en la informacion disponible.
- Dependencia de un runtime propietario y de un formato no estandar: sin `dubu` (commit `94a31e3`), los pesos no se pueden cargar en vLLM, llama.cpp, Ollama ni TGI.
- Requisito de dos nodos con USB4-RDMA: no se garantiza el funcionamiento en una sola maquina, y el `ssd.offload=on` por defecto hace que el rendimiento dependa de la velocidad del almacenamiento.
- Licencia MIT respecto a los pesos de la cuantizacion, con obligacion de conservar el aviso de licencia upstream al redistribuir, segun la propia model card.
- El repositorio no registra descargas ni likes (0 y 0) y no indica pipeline de inferencia, lo que dificulta validar su madurez antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/DeepSeek-V4.1-Flash-1214-Uncensored-DUBU
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Commit fijado del modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored/tree/2d1d634fd464e987ab41fbe4ce073468192d064b
- Modelo upstream original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de referencia (ficheros internos): SHA256SUMS, manifest.json y benchmarks.json en el propio repositorio de Hugging Face
- No se han encontrado enlaces web relevantes: los resultados de busqueda para "dubu" se refieren a un estudio de fotografia, a un dibujante de webtoon, a una base de datos de K-pop y a un canal de Dota 2, sin relacion con el modelo.
