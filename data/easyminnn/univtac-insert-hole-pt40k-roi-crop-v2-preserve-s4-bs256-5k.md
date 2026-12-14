# easyminnn/univtac-insert-hole-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-insert-hole-pt40k-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos de política (policy weights) correspondiente a la iteración 5.000 de un entrenamiento de robótica táctil denominado "univtac-insert-hole". El modelo se enmarca en el proyecto Cosmos Framework (repositorio `jiminlx/cosmos-framework`, rama `alin-dev`), un entorno de investigación sobre modelos de mundo y manipulación con percepción táctil.

El artefacto publicado contiene exclusivamente los pesos EMA finales de la política en formato bf16 y torch DCP, sin estado del optimizador, lo que indica que está pensado para evaluación o inferencia, no para reanudar el entrenamiento. El nombre del repositorio desglosa la configuración experimental: tarea de inserción en agujero (`insert-hole`), preentrenamiento de 40.000 pasos (`pt40k`), recorte por región de interés (`roi-crop-v2`), preservación (`preserve`), tamaño de paso 4 (`s4`), batch size 256 (`bs256`) y 5.000 iteraciones (`5k`).

El interés de este artefacto es acotado: se trata de un checkpoint de investigación de robótica táctil, no de un modelo de lenguaje generativo. Su relevancia radica en documentar el progreso de la línea de trabajo univtac dentro de Cosmos Framework y en servir como referencia reproducible de una configuración concreta de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de robótica táctil dentro de Cosmos Framework; no se especifica el tipo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (Distributed Checkpoint), bf16, ruta `iter_000005000/model` |
| Tamano del repositorio | 32,0 GB |
| Iteracion del checkpoint | 5.000 (EMA final) |
| Estado del optimizador incluido | no |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. La información disponible indica únicamente que se trata de pesos de política EMA finales (iteración 5.000) generados por el componente `FinalEMAWeights`, almacenados en bf16 y formato torch DCP, sin estado del optimizador. El código asociado se encuentra en `github.com/jiminlx/cosmos-framework`, commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`.

El nombre del experimento sugiere un pipeline de entrenamiento con preentrenamiento de 40.000 pasos (`pt40k`), recorte por ROI en versión 2 (`roi-crop-v2`), una estrategia de preservación (`preserve`), tamaño de paso 4 (`s4`) y batch size 256 (`bs256`), seguido de un ajuste de 5.000 iteraciones. La configuración exacta está en `config.yaml` y el comando de lanzamiento en `launch_info.yaml`, ambos referenciados pero no incluidos en la información proporcionada. No se dispone de datos sobre número de tokens, composición del dataset, ni si se empleó RLHF o DPO (en el contexto de robótica táctil estos conceptos no aplican directamente).

## Capacidades

- Política de manipulación robótica para la tarea de inserción en agujero (`insert-hole`), según el nombre del checkpoint.
- Percepción táctil integrada en el pipeline de Cosmos Framework (`cosmos3-tactile-wam`), según la ruta del directorio de origen.
- Procesamiento basado en recorte por región de interés (`roi-crop-v2`), presumiblemente para enfocar la observación en la zona de contacto.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de audio.

## Casos de uso

- Investigación en manipulación robótica táctil: el checkpoint sirve como punto de partida reproducible para evaluar la política `insert-hole` en el entorno de simulación o banco de pruebas del proyecto Cosmos Framework, comparando la iteración 5.000 con checkpoints anteriores o posteriores.
- Reproducción de experimentos: al incluir la referencia exacta al commit del código (`b903e790...`) y a la configuración de entrenamiento, permite reproducir la evaluación de esta configuración concreta (`roi-crop-v2`, `preserve`, `s4`, `bs256`).
- Ablación de componentes: el nombre del experimento indica variantes diferenciadas (`roi-crop-v2`, `preserve`, `s4`), por lo que el checkpoint es útil para aislar el efecto de cada componente frente a configuraciones base.
- Punto de partida para ajuste fino: al ser pesos de política sin estado del optimizador, puede cargarse como inicialización para continuar el entrenamiento o para transferencia a tareas de inserción relacionadas.
- Evaluación de políticas EMA: al ser los pesos EMA finales, permite medir el efecto de la media exponencial de pesos sobre la estabilidad y el rendimiento de la política en la tarea de inserción.
- Referencia de infraestructura: el formato torch DCP y la ruta de checkpoint documentada sirven como ejemplo de integración con el sistema de checkpoints distribuidos del framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 32,0 GB, lo que da una cota superior del espacio en disco necesario para descargar los pesos en bf16.
- VRAM estimada para inferencia: no disponible. Depende de la arquitectura de la política, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El formato torch DCP sugiere carga mediante PyTorch y el código de Cosmos Framework, no mediante servidores de inferencia de LLM como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de robótica táctil para inserción) con datos de parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card no especifica licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse el repositorio de código o contactar con el autor antes de cualquier uso productivo.
- No se documentan sesgos, pero al ser un modelo entrenado para una tarea robótica concreta (`insert-hole`), su comportamiento fuera de esa distribución no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero no hay información sobre tasas de fallo en la tarea de inserción.
- El checkpoint contiene solo pesos de política sin estado del optimizador, por lo que no permite reanudar el entrenamiento de forma exacta.
- El nombre del repositorio indica una configuración experimental muy específica (`pt40k`, `roi-crop-v2`, `preserve`, `s4`, `bs256`, `5k`); generalizar su rendimiento a otras configuraciones no está respaldado por datos.
- No se proporcionan idiomas soportados ni contexto, ya que no es un modelo de lenguaje.
- La fecha de creación del repositorio (2026-12-14) y el tamaño (32,0 GB) deben tenerse en cuenta para planificar el almacenamiento y la descarga.
- No hay descargas ni likes registrados, lo que sugiere que el artefacto no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-insert-hole-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Código: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Configuración de entrenamiento: `config.yaml` (referenciado en la model card, no enlazado)
- Comando de lanzamiento: `launch_info.yaml` (referenciado en la model card, no enlazado)
