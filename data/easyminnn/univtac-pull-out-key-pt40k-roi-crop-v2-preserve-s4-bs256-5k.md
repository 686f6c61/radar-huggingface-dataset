# easyminnn/univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k

## Resumen

`easyminnn/univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k` es un checkpoint de pesos de politica (policy weights) entrenado dentro del framework Cosmos, publicado en Hugging Face bajo el identificador de autor `easyminnn`. Por la nomenclatura del repositorio y de la model card, se trata de un modelo de robotica/tactil orientado a una tarea concreta ("pull-out-key", extraccion de llave) con recorte de region de interes (ROI crop) y preservacion de alguna senal o modalidad ("preserve"), entrenado en un entorno de simulacion o teleoperacion por 5.000 iteraciones con batch size 256.

El checkpoint corresponde a los pesos EMA finales (`iter_000005000`), en precision bf16 y formato torch DCP, sin estado de optimizador. El repositorio ocupa 32,0 GB, lo que sugiere que los pesos son de una red de gran tamano o que el repo incluye artefactos auxiliares, aunque la model card solo describe el directorio `iter_000005000/model`.

Su relevancia es limitada fuera del contexto de investigacion en robotica y aprendizaje por refuerzo/imitation learning: no se publican resultados de benchmarks, no hay licencia declarada y no hay informacion sobre idiomas, contexto ni arquitectura en la model card. Aun asi, se documenta como artefacto reproducible de un experimento concreto con configuracion y codigo referenciados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (policy de robotica, pesos torch DCP, bf16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; sin GGUF ni safetensors declarados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | torch DCP (bf16), directorio `iter_000005000/model` |
| Tamano del repositorio | 32,0 GB |
| Iteraciones de entrenamiento | 5.000 (checkpoint final EMA) |
| Batch size | 256 |
| Framework | Cosmos (`github.com/jiminlx/cosmos-framework`, commit `b903e790...`, rama `alin-dev`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Los indicios disponibles son el nombre del experimento (`univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k`) y el directorio de ejecucion `cosmos3-tactile-wam/univtac/...`, que apuntan a un modelo de tipo world-action model (WAM) tactil dentro de la familia Cosmos 3, entrenado sobre una tarea de extraccion de llave con recorte ROI y una variante de preservacion. No se especifica el numero de parametros, la composicion del dataset ni si se empleo RLHF, DPO u otra tecnica de ajuste.

El entrenamiento se ejecuto durante 5.000 iteraciones con batch size 256, y el artefacto publicado son unicamente los pesos EMA finales escritos por `FinalEMAWeights`, en bf16 y formato torch DCP, sin estado de optimizador. La configuracion completa esta referenciada en `config.yaml` y el comando de lanzamiento en `launch_info.yaml`, ambos dentro del repositorio o del espacio de trabajo del autor (no se incluyen en la informacion proporcionada). El directorio de origen en almacenamiento NAVER DDN y el commit exacto del framework permiten reproducir el experimento, pero no se detalla la innovacion tecnica concreta del metodo `univtac`.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision en la informacion disponible.
- Por el nombre y el contexto (`tactile-wam`, `pull-out-key`), el modelo parece orientado a control robotico y percepcion tactil para una tarea especifica de manipulacion.
- No hay informacion sobre soporte de tool calling, function calling ni agentes.
- No hay informacion sobre capacidades multilingues.
- No hay informacion sobre modos especiales (thinking, vision, audio) ni sobre decodificacion especulativa.

## Casos de uso

- Reproduccion de experimentos de robotica tactil: el checkpoint permite reproducir el resultado de la iteracion 5.000 del experimento `univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k` usando el commit exacto del framework Cosmos indicado en la model card.
- Evaluacion de politicas de manipulacion en tareas de extraccion de llave: el modelo puede cargarse como policy para medir exito en la tarea "pull-out-key" en el entorno de simulacion o banco de pruebas correspondiente.
- Comparacion de variantes de preprocesado: al tratarse de una variante con `roi-crop-v2` y `preserve-s4`, sirve como referencia frente a otras ejecuciones del mismo framework para aislar el efecto del recorte ROI.
- Punto de partida para fine-tuning en tareas tactiles relacionadas: los pesos bf16 en torch DCP pueden cargarse en el framework Cosmos y reentrenarse sobre nuevas tareas de manipulacion.
- Analisis de estabilidad del entrenamiento: al ser pesos EMA finales, son utiles para estudiar la convergencia de la politica tras 5.000 iteraciones con batch 256.
- Integracion en pipelines de investigacion en RL/imitation learning: el checkpoint puede servirse como politica congelada en un bucle de evaluacion o en un entorno de simulacion para generar rollouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de exito en la tarea, ni comparaciones con otras politicas, ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 32,0 GB, pero no se indica si ese tamano corresponde solo a los pesos bf16 o incluye artefactos adicionales; como referencia, 32 GB en bf16 equivaldria a unos 16.000 millones de parametros, aunque es una estimacion no confirmada.
- GPU recomendadas: no disponible. Por el tamano del repositorio, es probable que requiera GPUs de clase数据中心 (A100 40/80 GB, H100) para carga completa en bf16, pero no hay confirmacion en la model card.
- Cabe en GPU de consumo: no disponible; con 32 GB de repo, no cabria en RTX 4090 (24 GB) sin cuantizacion o sin confirmar el tamano real de los pesos.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico camino documentado es cargar los pesos torch DCP con el framework Cosmos en el commit indicado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (politicas tactiles para la tarea "pull-out-key" dentro de Cosmos), ni datos de parametros, contexto, rendimiento o licencia de alternativas.

## Limitaciones y advertencias

- La model card no declara licencia; no se puede asumir uso comercial permitido sin consultar al autor.
- No hay informacion sobre sesgos, idiomas ni dominio de aplicacion fuera de la tarea de robotica descrita.
- El checkpoint es especifico de una tarea ("pull-out-key") y de una configuracion concreta (`roi-crop-v2`, `preserve-s4`, batch 256); no se garantiza generalizacion a otras tareas o entornos.
- Al ser pesos EMA finales sin estado de optimizador, no permiten reanudar el entrenamiento tal cual; solo sirven para inferencia o fine-tuning desde cero del optimizador.
- El formato torch DCP no es directamente compatible con herramientas de inferencia estandar (vLLM, llama.cpp, Ollama); requiere el framework Cosmos y el commit exacto `b903e790b5e76ecc11e06003b60994137860e930`.
- El repositorio ocupa 32,0 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para descarga y carga.
- No hay resultados de benchmarks ni metricas de exito publicadas, por lo que no se puede evaluar su rendimiento real en produccion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero no hay informacion sobre fiabilidad de la politica en escenarios fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/easyminnn/univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k
- Codigo del framework: https://github.com/jiminlx/cosmos-framework (commit `b903e790b5e76ecc11e06003b60994137860e930`, rama `alin-dev`)
- Directorio de ejecucion de origen (NAVER DDN): `/data/rlwrld-unified-checkpoints/jimin/univtac-pull-out-key-pt40k-roi-crop-v2-preserve-s4-bs256-5k_bg/cosmos3-tactile-wam/univtac/univtac_pull_out_key_pt40k_roi_crop_v2_preserve_s4_bs256_5k`
