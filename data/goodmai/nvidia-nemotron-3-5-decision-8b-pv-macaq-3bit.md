# goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit es una conversion comunitaria cuantizada a 3 bits del modelo NVIDIA Nemotron 3.5 Decision 8B (BF16), publicada por el usuario goodmai. El modelo original esta disenado especificamente para tomar decisiones estructuradas: clasificar, enrutar peticiones y evaluar opciones definidas, en lugar de generar texto libre. Esta version emplea el esquema de cuantizacion PV-MACaQ (escalado por canal, transformada de Hadamard de 64 elementos, cuantizacion afin en grupos de 64 y reconstruccion local) y se distribuye en formato MLX para Apple Silicon.

La relevancia de esta ficha radica en su rol dentro de arquitecturas de enrutamiento: el checkpoint se utiliza como etapa de triaje que decide si una peticion debe derivarse a un modelo generativo mayor (como Cascade-3), con umbrales de absteccion y margen configurables. El repositorio ocupa 6,4 GB en 35 shards, con un payload de tensores de 6.417.117.184 bytes, lo que equivale a 6,047 bits por parametro original incluyendo tensores preservados y metadatos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el tag indica "ministral3"; el modelo base es NVIDIA-Nemotron-3.5-Decision-8B-BF16) |
| Parametros totales | 8.489.553.920 (originales, antes de cuantizar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PV-MACaQ 3-bit (proyecciones empaquetadas; 6,047 bits por parametro original en el payload completo) |
| Idiomas soportados | no disponibles |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | MLX safetensors (35 shards, 6,4 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El tag de la ficha indica "ministral3", lo que sugiere una base de la familia Ministral, pero no se confirma en la model card. El modelo base es NVIDIA-Nemotron-3.5-Decision-8B-BF16, y esta version es una conversion cuantizada del mismo.

En cuanto al proceso de cuantizacion, la model card detalla que las 217 proyecciones de atencion y MLP de las capas 2 a 32 usan pesos empaquetados, mientras que los embeddings, la cabeza de salida, las capas 0, 1 y 33 y todos los pesos de normalizacion conservan sus valores originales. El conversor aplica estadisticas de pesos para el escalado por canal, una transformada de Hadamard de 64 elementos, cuantizacion afin en grupos de 64, recorte (clipping) y un paso de reconstruccion local. No se usaron prompts ni calibracion de activaciones; el campo alpha esta inactivo. Los pesos fuente se verificaron contra los digests de los ficheros fijados. Una comprobacion independiente en NumPy desempaqueto cada matriz, invirtio la transformada y recalculo las relaciones senal-ruido de cuantizacion (SQNR): media de 15,451 dB, minimo 15,439 dB, mediana 15,450 dB y maximo 15,480 dB, con 0 de 217 grupos de proyeccion por debajo de la referencia RTN (media RTN de 14,30 dB). No se proporcionan datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Toma de decisiones estructuradas: el modelo puntua decisiones y evalua opciones definidas mediante plantillas y etiquetas de opcion incluidas en el repositorio (decision.json, decision_template.jinja).
- Enrutamiento de peticiones: disenado para clasificar solicitudes y decidir si deben pasar a un modelo generativo mayor, con soporte de umbral de absteccion y margen minimo en el plan de Compose.
- Integracion con Basalt: funciona con el cargador nativo MACaQ de Basalt (build con soporte Nemotron), no con cargadores afines genericos.
- Modo de decision con preguntas tipadas: la CLI acepta preguntas con tipo (por ejemplo "noul") e instrucciones, devolviendo decisiones estructuradas.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Triaje de peticiones en pipelines de atencion al cliente: el modelo decide si una consulta debe resolverse con un modelo pequeno o derivarse a un generativo mayor, usando el umbral de absteccion (0,75 en el ejemplo) y el margen minimo (0,1) para evitar decisiones poco fiables.
- Enrutamiento en sistemas multi-modelo: como etapa "decide" en un grafo de Compose v3, clasifica la entrada antes de invocar un modelo como Cascade-3, reduciendo el coste computacional al no activar el modelo grande para peticiones simples.
- Monitorizacion de salud de servicios: la CLI permite evaluar estados como "The status endpoint returned HTTP 503" con preguntas tipadas ("Is the endpoint healthy?"), integrable en scripts de observabilidad.
- Clasificacion de tickets de soporte: evalua opciones predefinidas para asignar categoria o prioridad antes de que un modelo generativo redacte la respuesta.
- Filtrado de solicitudes en entornos con recursos limitados: al ser una conversion 3-bit para Apple Silicon, permite ejecutar la etapa de decision en portatiles Mac sin depender de GPU dedicada.
- Control de calidad previo a generacion: valida que la peticion cumple criterios definidos (por ejemplo, si es apta para respuesta automatica) antes de pasar al modelo generativo, con verificacion de calibracion y deriva de probabilidades sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de reconstruccion de pesos (SQNR medio de 15,451 dB; 0 de 217 proyecciones por debajo de la referencia RTN), y advierte explicitamente que estas mediciones describen la reconstruccion de los pesos y no la calidad de salida, la tasa de aceptacion, el uso de memoria a una longitud de contexto dada ni el throughput, que requieren mediciones de inferencia separadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 6,4 GB en disco (35 shards), lo que da una cota inferior del espacio de pesos.
- GPU recomendadas: no disponible; el formato MLX y el tag "apple-silicon" indican ejecucion en Apple Silicon (Mac con chip de la serie M).
- Cabe en consumer GPU: no confirmado; el formato MLX esta orientado a Apple Silicon, no a GPU NVIDIA/AMD.
- Opciones de despliegue: Basalt con soporte Nemotron y cargador nativo MACaQ (build experimental); los paquetes no contienen codigo ejecutable del modelo y un cargador generico solo-afin omitiria el escalado por canal y la transformada de Hadamard.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit (este) | 8.489.553.920 (originales) | no disponible | PV-MACaQ 3-bit, MLX | OpenMDW 1.1 | Hugging Face, ModelScope |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8.489.553.920 | no disponible | BF16 | no disponible | Hugging Face (fuente) |
| Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit | no disponible | no disponible | PV-MACaQ 3-bit | no disponible | Hugging Face (modelo generativo complementario) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental: la model card indica que son checkpoints experimentales y que los paquetes no contienen codigo ejecutable del modelo.
- Requiere cargador especifico: un cargador generico solo-afin omitiria el escalado por canal y la transformada de Hadamard, produciendo resultados incorrectos.
- Mediciones de reconstruccion no equivalen a calidad: las metricas SQNR describen la reconstruccion de pesos, no la calidad de salida, la tasa de aceptacion, el uso de memoria por contexto ni el throughput.
- Calibracion no verificada: se recomienda comprobar el acuerdo, la calibracion de puntuaciones y la deriva de probabilidades sobre datos propios antes de usar la conversion para enrutamiento.
- Plantilla obligatoria: debe usarse la plantilla de decision y las etiquetas de opcion incluidas en el repositorio.
- Licencia: OpenMDW 1.1; la distribucion omite las entradas auto_map del upstream para modulos Python personalizados. Las condiciones de uso comercial deben consultarse en la licencia y en las notas de origen (NOTICE).
- Idiomas no disponibles: no se especifican los idiomas soportados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Descargas y popularidad muy bajas (3 descargas, 0 likes en el momento de la ficha), lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit
- ModelScope: https://www.modelscope.ai/models/goodmai/NVIDIA-Nemotron-3.5-Decision-8B-PV-MACaQ-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/cb83b363e8cbef0b2345a5f656eee0c5fc820146
- Basalt en GitHub: https://github.com/goodmai/basalt
- Issue de soporte Nemotron en Basalt: https://github.com/goodmai/basalt/issues/1685
- Modelo generativo complementario: https://huggingface.co/goodmai/Nemotron-Labs-Cascade-3-30B-A3B-PV-MACaQ-3bit
- Informe de proyecciones (sqnr_report.md): referenciado en la model card del repositorio
