# Hannibal52Barca/pi_atlas_bellman_history_vfe_spatial

## Resumen

Pi-Atlas Bellman history VFE (spatial) es un modelo de funcion de valor (value function) para robotica desarrollado por el usuario Hannibal52Barca, disenado como parte del sistema Pi-Atlas termination monitor para deteccion online de finalizacion y fallo de subtareas. Se construye sobre el backbone PaliGemma de pi05_base (familia openpi) afinado con una cabeza de valor/completion, y estima el progreso de una subtarea robotica en el intervalo [0, 1] a partir de observaciones multimodales.

El modelo incorpora informacion espacial: cuando se conoce un objetivo (target) en el marco base del robot, se anade al prompt como "{x y z}" en metros. Ademas, consume un historial visual de la camara base (16 frames muestreados a intervalos de 0.5 s hacia atras) junto con tres camaras actuales (base `zed_left` y dos muñecas), el estado del robot (state_21) y un prompt de subtarea del vocabulario de entrenamiento. Se entreno con modality dropout para robustecer la inferencia ante la ausencia de sensores.

Su relevancia radica en que proporciona senales cuantitativas (progreso, progreso adelantado 30 frames y sorpresa de Bellman) que permiten a un monitor externo decidir cuando una subtarea ha terminado o ha fallado, con umbrales recomendados ya calibrados en rollout. El repositorio ocupa 10.9 GB y los pesos se distribuyen en formato Orbax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PaliGemma de pi05_base (openpi), afinado con cabeza de valor/completion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada multimodal: 3 camaras + historial de 16 frames de camara base + state_21 + prompt) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (directorio `params/`), con `assets/` de estadisticas de normalizacion y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo parte del backbone PaliGemma de pi05_base, un modelo vision-lenguaje-accion de la familia openpi, y lo afina con una cabeza de valor/completion para predecir el progreso de una subtarea. La entrada combina tres camaras actuales (base `zed_left`, muñeca izquierda y muñeca derecha), el vector de estado del robot `state_21`, un prompt de subtarea del vocabulario de entrenamiento, un objetivo espacial opcional "{x y z}" en el marco base del robot (metros) y un historial de 16 frames de la camara base muestreados a intervalos de 0.5 s hacia atras (t - 0.5 s x 16..1).

El entrenamiento se realizo sobre el split de entrenamiento del dataset `adityx23/pi-atlas-full-640p-spatialanno`, durante 10k pasos (checkpoint 9999) con batch de 64. Se aplico modality dropout con probabilidades explicitas: 0.4 de modalidad completa, 0.1 sin target, 0.15 sin camara base, 0.15 sin camaras de muñeca y 0.2 sin camaras, lo que permite que el modelo opere cuando falta algun sensor. Las salidas son `progress = value + 1` en [0, 1] y `progress_ahead = value 30 frames ahead + 1`. La configuracion de openpi asociada es `pi05_recap_sa_hist8_h30_bellman_target` del repositorio `pi_atlas_value_functions` en el commit 2b141e8 o posterior.

## Capacidades

- Estimacion de progreso de subtareas roboticas en el intervalo [0, 1] (`progress`).
- Prediccion de progreso adelantado 30 frames (`progress_ahead`), util para anticipar la finalizacion.
- Deteccion online de finalizacion de subtarea mediante umbral de progreso (> 0.95) con compuerta de clasificador visual.
- Deteccion de fallo mediante deficit acumulado (> 3) y sorpresa de Bellman (> 0.5).
- Consumo de multiples camaras (base y dos muñecas) y del estado del robot (`state_21`).
- Incorporacion de objetivo espacial "{x y z}" en el prompt cuando esta disponible.
- Uso de historial visual temporal (16 frames de camara base a 0.5 s de intervalo).
- Robustez ante ausencia de sensores gracias al modality dropout durante el entrenamiento.
- Integracion con el wrapper detector del monitor Pi-Atlas termination monitor.

## Casos de uso

- Monitorizacion de ejecucion de subtareas en brazos roboticos: el modelo estima el progreso continuo y un monitor externo dispara la finalizacion cuando `progress > 0.95` y el clasificador visual confirma `P(done now) > 0.7`, evitando cortes prematuros o tardios.
- Deteccion temprana de fallos en tareas de manipulacion: el deficit acumulado (`> 3`) y la sorpresa de Bellman (`> 0.5`) permiten abortar o reintentar una subtarea antes de que el robot complete un ciclo erroneo.
- Planificacion con anticipacion: `progress_ahead` (30 frames en el futuro) sirve para anticipar el final de una subtarea y preparar la siguiente en pipelines de control de alto nivel.
- Operacion con sensores degradados: gracias al modality dropout, el modelo sigue produciendo estimaciones utiles si falla la camara base o las de muñeca, algo habitual en entornos de fabrica.
- Tareas guiadas por objetivo espacial: cuando se conoce la posicion objetivo "{x y z}", el modelo condiciona su prediccion a esa coordenada, mejorando la deteccion de finalizacion en tareas de pick-and-place.
- Integracion en pipelines openpi: al cargarse con la configuracion `pi05_recap_sa_hist8_h30_bellman_target`, puede incorporarse al stack de inferencia de pi0.5 y combinarse con el detector del monitor.
- Evaluacion offline de rollouts: el modelo puede puntuar trayectorias grabadas para medir exito/fallo y calibrar umbrales en nuevos dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente documenta umbrales recomendados calibrados en rollout (completion progress > 0.95 con compuerta visual, deficit acumulado > 3, sorpresa de Bellman > 0.5), sin metricas numericas de rendimiento publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio de pesos ocupa 10.9 GB en formato Orbax, lo que da una cota inferior del espacio en disco; la VRAM depende del backbone PaliGemma de pi05_base y del numero de frames de historial procesados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio y el backbone, se requiere una GPU con al menos ~12-16 GB de VRAM en el mejor de los casos, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante openpi con la configuracion `pi05_recap_sa_hist8_h30_bellman_target` (`cfg.model.load(restore_params(<repo>/params))`) o a traves del wrapper detector del Pi-Atlas termination monitor. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas Bellman history VFE (spatial) | no disponible | no disponible (multimodal con historial de 16 frames) | sin benchmarks publicados | Apache 2.0 | Hugging Face (Hannibal52Barca) |
| Pi-Atlas Bellman history VFE (visual, sin target espacial) | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 (segun repositorio del autor) | no disponible en la informacion proporcionada |
| pi05_base (openpi) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; las filas anteriores se basan en referencias mencionadas en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el modelo produce estimaciones continuas de progreso, pero no se documentan tasas de falsos positivos/negativos fuera de los umbrales recomendados.
- Limitaciones de contexto o idioma: el prompt debe pertenecer al vocabulario de subtareas visto en entrenamiento; no se documenta soporte multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; el backbone PaliGemma de pi05_base tiene su propia licencia, que debe verificarse por separado.
- Dependencia de sensores: aunque se entreno con modality dropout, el rendimiento con sensores ausentes no esta cuantificado.
- Umbrales calibrados en rollout: los valores recomendados (progress > 0.95, deficit > 3, sorpresa > 0.5) son especificos del dominio de entrenamiento y pueden requerir recalibracion en otros entornos.
- Formato de pesos Orbax: no es directamente compatible con runtimes de inferencia estandar (vLLM, llama.cpp, Ollama); requiere el stack openpi.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.
- Fecha de creacion y actualizacion: 2026-12-04; puede haber cambios posteriores en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_bellman_history_vfe_spatial
- Codigo del monitor y umbrales recomendados: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor (config openpi): https://github.com/HannibalofBarca/pi_atlas_value_functions (commit 2b141e8 o posterior)
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card; no se proporciona URL directa)
