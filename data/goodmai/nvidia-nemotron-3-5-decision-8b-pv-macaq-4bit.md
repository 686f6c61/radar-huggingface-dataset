# goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-4bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-4bit es una conversion comunitaria cuantizada del modelo nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16, realizada por el usuario goodmai. Se trata de un modelo especializado en toma de decisiones estructuradas: evalua opciones y puntua decisiones, pensado para enrutar peticiones y clasificar alternativas antes de delegar la respuesta generativa en otro modelo (por ejemplo, Cascade-3).

La cuantizacion emplea el esquema propietario PV-MACaQ en 4 bits sobre las 217 proyecciones de atencion y MLP de las capas 2 a 32, mientras que embeddings, cabeza de salida, capas 0, 1 y 33 y todas las normalizaciones se conservan en precision original. El resultado es un checkpoint de 7,3 GB en 35 shards en formato MLX/safetensors, con un ratio efectivo de 6,843 bits por parametro original.

Su relevancia actual es practica: permite ejecutar en Apple Silicon un modelo de decision de 8,49 mil millones de parametros con un coste de memoria reducido, integrándolo en pipelines de enrutamiento y triaje junto a modelos generativos mayores. Es un checkpoint experimental, orientado a desarrolladores que usan Basalt como runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Ministral 3 (tag `ministral3`); detalles internos no disponibles |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PV-MACaQ 4 bits en proyecciones (217 matrices, capas 2-32); 6,843 bits por parametro efectivo; escalado por canal, transformada de Hadamard de 64, cuantizacion afin en grupos de 64, clipping y reconstruccion local |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors en 35 shards, libreria MLX |

## Arquitectura y entrenamiento

El checkpoint es una conversion cuantizada del modelo base NVIDIA Nemotron 3.5 Decision 8B en BF16, etiquetado como `ministral3` en los metadatos. La arquitectura subyacente es un transformer de 8,49 mil millones de parametros con al menos 34 capas (0 a 33), ya que la cuantizacion afecta a las capas 2 a 32 y preserva las capas 0, 1 y 33. No se dispone de informacion sobre el numero de cabezas de atencion, dimensiones ocultas ni datos de entrenamiento del modelo original en la informacion proporcionada.

La innovacion tecnica destacable de esta version es el metodo PV-MACaQ: un esquema de cuantizacion post-entrenamiento que combina estadisticas de pesos para el escalado por canal, una transformada de Hadamard de ancho 64, cuantizacion afin agrupada de 64 en 64, clipping y un paso de refinamiento de reconstruccion local. No se usaron prompts ni calibracion de activaciones. El autor reporta un SQNR medio de 21,524 dB (minimo 21,512 dB, mediana 21,523 dB, maximo 21,554 dB) y ninguna de las 217 proyecciones por debajo de la referencia RTN. Los 309 tensores fuente fueron verificados contra los digests del repositorio original y 92 tensores se conservaron sin cambios.

## Capacidades

- Toma de decisiones estructuradas: puntua opciones y produce decisiones sobre preguntas definidas mediante plantillas (`decision.json` y `decision_template.jinja`).
- Enrutamiento de peticiones y triaje: pensado para clasificar solicitudes antes de pasarlas a un modelo generativo.
- Evaluacion de alternativas con etiquetas de opcion proporcionadas por el usuario.
- Integracion en pipelines multi-etapa mediante Basalt Compose (etapas `decide` con umbrales de abstención y margen minimo).
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, vision, tool calling ni agentes en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Triaje de incidencias en produccion: el modelo recibe el estado de un sistema (por ejemplo, "The status endpoint returned HTTP 503") y responde a preguntas binarias o de opcion multiple como si el endpoint esta sano, permitiendo enrutar la alerta a la cola adecuada antes de invocar un modelo generativo.
- Enrutamiento de peticiones de chat: con `abstain_below` y `min_margin` configurados en Basalt Compose, se usa como primera etapa que decide si la peticion va al modelo generativo Cascade-3 o a otra ruta, reduciendo el coste de inferencia de los casos triviales.
- Clasificacion de tickets de soporte: evalua opciones predefinidas (categoria, prioridad, equipo responsable) sobre el texto del ticket y devuelve una decision estructurada que alimenta el sistema de ticketing.
- Control de calidad en pipelines de datos: puntua si una muestra cumple criterios definidos (idioma, toxicidad, relevancia) usando la plantilla de decision, como filtro previo a entrenamiento o indexacion.
- Automatizacion de revisiones en CI/CD: dado el resultado de un test o un log de error, el modelo decide entre opciones como "reintentar", "escalar" o "ignorar", integrándose en scripts de Basalt.
- Evaluacion comparativa de politicas: con preguntas de opcion multiple, se usa para medir la preferencia del modelo entre alternativas en experimentos de alineacion o evaluacion de sistemas.
- Ejecucion local en Apple Silicon: al estar en formato MLX con 7,3 GB en disco, permite desplegar el modulo de decision en un Mac con memoria unificada sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es la reconstruccion de pesos: SQNR medio de 21,524 dB frente a la referencia RTN de 20,92 dB, con 0 de 217 grupos de proyeccion por debajo de RTN. El autor advierte explicitamente de que estas metricas describen la reconstruccion de los pesos y no la calidad de salida, la tasa de aceptacion, el uso de memoria a una longitud de contexto dada ni el throughput.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 7,3 GB en disco (7.262.377.320 bytes en 35 shards), por lo que se necesita al menos esa cantidad de memoria unificada o VRAM para cargar los pesos, mas el overhead del runtime y de la cache KV (no cuantificada en la informacion disponible).
- GPU recomendadas: el checkpoint esta en formato MLX, orientado a Apple Silicon (M1/M2/M3/M4 con memoria unificada de 16 GB o superior como minimo practico). No se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se indica compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: Basalt con soporte para Nemotron y el loader nativo MACaQ (build experimental); el autor advierte de que un loader afin generico omitiria el escalado por canal y la transformada de Hadamard. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-4bit (este) | 8,49 mil millones | no disponible | MLX safetensors, 4 bits PV-MACaQ | OpenMDW 1.1 | Conversion comunitaria para Apple Silicon |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8,49 mil millones | no disponible | BF16 | no disponible en la informacion | Modelo base oficial del que deriva este checkpoint |
| Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit | no disponible (tag A3B sugiere MoE) | no disponible | MLX, 3 bits PV-MACaQ | no disponible en la informacion | Modelo generativo complementario citado por el autor para la etapa de respuesta |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo califica explicitamente como experimental y requiere un build de Basalt con soporte para Nemotron y el loader nativo MACaQ.
- Riesgo de mal funcionamiento con loaders genericos: un loader afin estandar omitiria el escalado por canal y la transformada de Hadamard, degradando la calidad de forma no controlada.
- Calibracion no verificada: el autor recomienda comprobar la concordancia, la calibracion de puntuaciones y la deriva de probabilidades en datos propios antes de usar la conversion para enrutamiento.
- Metricas de reconstruccion no equivalen a calidad: el SQNR mide la fidelidad de los pesos, no la tasa de aceptacion ni la calidad de las decisiones; no hay mediciones de inferencia publicadas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de decision, la salida queda restringida a las opciones proporcionadas, pero no se documenta su fiabilidad.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia OpenMDW 1.1: es necesario revisar el texto de la licencia y los avisos de origen (NOTICE) para confirmar las condiciones de uso comercial y redistribucion.
- Distribucion sin codigo ejecutable: el paquete omite las entradas `auto_map` del modelo original para modulos Python personalizados, por lo que no se puede cargar con `trust_remote_code` estandar.
- Uso en produccion: al tratarse de una conversion comunitaria con 2 descargas y 0 likes en el momento de la consulta, no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/cb83b363e8cbef0b2345a5f656eee0c5fc820146
- ModelScope: https://www.modelscope.ai/models/goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-4bit
- Repositorio Basalt en GitHub: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
- Modelo generativo complementario Cascade-3: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit
- Informe de proyecciones SQNR: `sqnr_report.md` (referenciado en la model card del repositorio)
