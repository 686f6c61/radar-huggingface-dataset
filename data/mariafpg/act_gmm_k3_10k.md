# MariaFPG/act_gmm_k3_10k

## Resumen

`MariaFPG/act_gmm_k3_10k` es un checkpoint experimental de política robótica basada en ACT (Action Chunking Transformer) con un decodificador de acciones de mezcla gaussiana (GMM) de 3 componentes, entrenado con la librería LeRobot. Lo publica la usuaria MariaFPG como material de investigación para transparentar una exploración de arquitecturas de decodificación de acciones, no como un modelo listo para producción. El entrenamiento se realizó durante 10 000 pasos sobre el dataset `MariaFPG/place_the_cubes_in_the_drawers_v5c`, correspondiente a un robot bimanual Trossen AI Stationary a 30 fps, con un chunk de acciones de tamaño 100 y sin VAE.

El modelo no es un modelo de lenguaje ni un modelo generativo de texto: es una política de imitación para control robótico que mapea observaciones (imágenes y estado del robot) a secuencias de acciones. Su relevancia es acotada al ámbito de la investigación en robótica: sirve como referencia reproducible para comparar decodificadores deterministas frente a decodificadores probabilísticos GMM en tareas de manipulación bimanual. El autor advierte explícitamente de que no se reporta evaluación alguna y de que no se garantiza que funcione en el robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con decodificador de acciones GMM de 3 componentes, sin VAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de acciones de 100 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por checkpoint) |

## Arquitectura y entrenamiento

La política sigue el esquema ACT: un transformer que consume observaciones (imágenes de cámaras y estado propioceptivo del robot) y predice un chunk de 100 acciones futuras de forma autorregresiva o paralela. La variante concreta sustituye la cabeza de regresión habitual por un decodificador de mezcla gaussiana con 3 componentes (`policy.type = act_gmm`), lo que permite modelar multimodalidad en las acciones (por ejemplo, distintas formas válidas de agarrar un objeto) sin recurrir al VAE que emplea el ACT original. No se especifica el número de capas, dimensión de embeddings ni tamaño del encoder visual.

El entrenamiento duró 10 000 pasos sobre el dataset bimanual `place_the_cubes_in_the_drawers_v5c`, grabado con un Trossen AI Stationary a 30 fps. El repositorio incluye los checkpoints intermedios en `checkpoints/<step>/` (con `model.safetensors`, configuraciones y pre/post-procesadores), pero no el estado del optimizador. No se documenta uso de RLHF, DPO ni datos adicionales fuera del dataset citado. La carga requiere el plugin `lerobot_policy_act_gmm` (`lerobot_policy_act_gmm`), que no está incluido en el repositorio.

## Capacidades

- Generación de chunks de acciones de 100 pasos para control robótico bimanual.
- Decodificación probabilística de acciones mediante mezcla de 3 gaussianas, capturando multimodalidad en la distribución de acciones.
- Procesamiento de observaciones visuales y propioceptivas propias de LeRobot (pre/post-procesadores incluidos en cada checkpoint).
- Integración con el ecosistema LeRobot para entrenamiento e inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de razonamiento ni capacidades de visión general fuera del pipeline de política robótica.

## Casos de uso

- Investigación en decodificadores de acciones: comparar el rendimiento de un decodificador GMM de 3 componentes frente al decodificador determinista o al VAE del ACT original en la misma tarea y dataset, usando los checkpoints intermedios como referencia reproducible.
- Reproducción de experimentos de manipulación bimanual: cargar los checkpoints con el plugin `lerobot_policy_act_gmm` para replicar el entrenamiento de 10 000 pasos sobre `place_the_cubes_in_the_drawers_v5c` y analizar la evolución de la pérdida en `train.log`.
- Estudio de multimodalidad en políticas de imitación: analizar cómo la mezcla gaussiana distribuye la probabilidad entre modos de acción alternativos en tareas de colocación de cubos en cajones.
- Punto de partida para fine-tuning: reutilizar los pesos como inicialización en tareas de manipulación bimanual similares con el robot Trossen AI Stationary, siempre que se disponga del plugin y del dataset de destino.
- Análisis de curvas de entrenamiento: inspeccionar `train.log` y los checkpoints por paso para estudiar la convergencia de la cabeza GMM con chunk de 100 acciones y 3 componentes.
- Docencia y formación en robótica de imitación: usar el repositorio como ejemplo mínimo de una política ACT modificada con decodificador probabilístico, dado que incluye configuraciones y pre/post-procesadores por checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se reporta evaluación y que los checkpoints no están garantizados para funcionar en el robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,6 GB, lo que sugiere que la inferencia cabe en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible. Al ser una política ACT de tamaño moderado, es plausible que funcione en GPUs de gama media (RTX 3060 o superior), pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente sí, dado el tamaño del repo, aunque no está verificado.
- Opciones de despliegue: LeRobot con el plugin `lerobot_policy_act_gmm` (no incluido en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 30 fps, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MariaFPG/act_gmm_k3_10k | ACT + GMM (3 componentes) | no disponible | chunk de 100 acciones | Apache 2.0 | Hugging Face (repo de 0,6 GB) |
| ACT original (LeRobot) | ACT con VAE | no disponible | chunk configurable | Apache 2.0 | LeRobot |
| Políticas ACT deterministas en LeRobot | ACT sin VAE | no disponible | chunk configurable | Apache 2.0 | LeRobot |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint experimental de investigación: el autor declara que se publica por transparencia y que no se garantiza su funcionamiento en el robot.
- Sin evaluación publicada: no hay métricas de éxito en la tarea ni comparación con baselines.
- Dependencia de un plugin externo: la carga requiere `lerobot_policy_act_gmm`, que no está en el repositorio; sin él, los pesos no son utilizables.
- `train_config.json` contiene la ruta local de la máquina de entrenamiento en `dataset.root`, que debe ignorarse.
- No se incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde los checkpoints.
- Específico de un robot y un dataset concretos (Trossen AI Stationary, `place_the_cubes_in_the_drawers_v5c`); no hay evidencia de generalización a otras tareas o robots.
- Licencia Apache 2.0: permite uso comercial, pero al no haber evaluación ni garantías de funcionamiento, su uso en producción no está respaldado por el autor.
- No es un modelo de lenguaje: no tiene capacidades de texto, multilingües ni de razonamiento general.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MariaFPG/act_gmm_k3_10k
- Dataset de entrenamiento: https://huggingface.co/datasets/MariaFPG/place_the_cubes_in_the_drawers_v5c
- LeRobot (librería): https://github.com/huggingface/lerobot
