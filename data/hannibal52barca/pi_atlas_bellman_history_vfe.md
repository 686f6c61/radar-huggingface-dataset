# Hannibal52Barca/pi_atlas_bellman_history_vfe

## Resumen

Pi-Atlas Bellman history VFE es una función de valor (value function) orientada a robótica, desarrollada por el usuario Hannibal52Barca como parte del sistema Pi-Atlas termination monitor. Su propósito es la detección en línea de finalización y fallo de subtareas de Pi-Atlas: estima el progreso de una subtarea a partir de observaciones visuales y de estado, y predice además el valor 30 fotogramas hacia adelante, entrenado con un término de acuerdo de Bellman (Bellman agreement term).

El modelo se construye sobre el backbone PaliGemma de pi05_base, afinado con una cabeza de valor/completado, y procesa tres cámaras (base `zed_left` y dos muñecas) junto con un vector de estado de 21 dimensiones y un prompt de subtarea. Incorpora además un historial de 8 segundos de la cámara base (16 fotogramas separados 0,5 s), lo que le permite razonar sobre la evolución temporal de la tarea.

Es relevante porque aborda un problema práctico en robótica de manipulación: saber cuándo una subtarea ha terminado o ha fallado sin depender de etiquetas manuales, mediante una función de valor entrenada con datos de demostración y umbrales ajustados en rollout. El repositorio ocupa 10,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PaliGemma de pi05_base con cabeza de valor/completado (fine-tuned) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial de 16 fotogramas a 0,5 s = 8 s de cámara base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Orbax (directorio `params/`), con estadísticas de normalización en `assets/` |

## Arquitectura y entrenamiento

El modelo parte del backbone PaliGemma de pi05_base y lo afina con una cabeza de valor que predice el progreso de la subtarea (value + 1 en el rango [0, 1]) y una segunda cabeza que predice el valor 30 fotogramas hacia adelante (progress_ahead). La entrada combina tres cámaras (base `zed_left`, muñeca izquierda y muñeca derecha), un vector `state_21`, un prompt correspondiente a la subtarea del vocabulario de entrenamiento y el historial de la cámara base en los instantes t − 0,5 s × (16..1).

El entrenamiento se realizó sobre el split de entrenamiento del dataset `adityx23/pi-atlas-full-640p-spatialanno`, durante 10 000 pasos (checkpoint 9999) con batch de 64. La innovación técnica principal es el término de acuerdo de Bellman: la predicción a 30 fotogramas se usa como objetivo consistente con la evolución del valor, lo que da al modelo una señal temporal que mejora la detección de finalización y de fallo. La configuración de openpi asociada es `pi05_recap_sa_hist8_h30_bellman`.

## Capacidades

- Estimación de progreso de subtarea robótica en el rango [0, 1] a partir de observaciones multimodales (tres cámaras + estado).
- Predicción del valor 30 fotogramas hacia adelante (progress_ahead) para anticipar la evolución de la tarea.
- Detección en línea de finalización (completion) y de fallo (failure) de subtareas de Pi-Atlas.
- Procesamiento de historial temporal de 8 segundos de la cámara base (16 fotogramas).
- Condicionamiento por prompt de subtarea del vocabulario de entrenamiento.
- Integración con el detector del termination monitor mediante reglas de umbral recomendadas.
- No se documentan capacidades de generación de texto libre, tool calling, agentes ni multilingüismo.

## Casos de uso

- Monitorización de finalización de subtareas en manipulación robótica: el modelo estima el progreso continuo y, combinado con el clasificador visual del monitor (progress > 0,2 y luego P(done now) > 0,7), dispara la señal de completado cuando el progreso supera 0,95.
- Detección de fallos en ejecución: mediante el déficit acumulado (failure cumulative deficit > 5, también en variante EMA de 0,5 s) y la sorpresa de Bellman (> 0,2), el modelo permite abortar o reintentar una subtarea antes de que el robot insista en una trayectoria errónea.
- Control de bucles de reintento en pipelines de robótica: al conocer el progreso y la predicción a 30 fotogramas, el sistema puede decidir si continuar, reiniciar la subtarea o cambiar de estrategia.
- Supervisión de políticas pi0.5 en producción: el modelo actúa como árbitro independiente de la política de control, aportando una señal de valor separada del actor.
- Evaluación automática de rollouts: el valor y la sorpresa de Bellman permiten puntuar trayectorias sin anotación manual, útil para filtrar datos de entrenamiento o comparar checkpoints.
- Segmentación temporal de demostraciones: la predicción de progreso y de valor futuro facilita localizar los instantes de transición entre subtareas en grabaciones de episodios largos.
- Integración en el wrapper del termination monitor: el modelo se carga mediante la configuración de openpi `pi05_recap_sa_hist8_h30_bellman` y se expone a través del detector del repositorio del monitor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 10,9 GB, lo que da una cota inferior del almacenamiento necesario para pesos y estadísticas de normalización.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (10,9 GB en Orbax) se requiere al menos una GPU con memoria suficiente para cargar el backbone PaliGemma y las cabezas de valor.
- GPU recomendadas: no disponible; el backbone PaliGemma de pi05_base sugiere GPUs de datacenter (A100, H100) o consumer de gama alta, pero no se documenta.
- Compatibilidad con consumer GPU: no disponible.
- Opciones de despliegue: carga mediante openpi con `cfg.model.load(restore_params(<repo>/params))` o a través del wrapper del detector del termination monitor. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han documentado modelos comparables en la información disponible. El modelo pertenece a la categoría de funciones de valor para detección de éxito en robótica (value-function, success-detection) sobre backbones tipo PaliGemma/pi0.5, pero no se proporcionan alternativas concretas ni métricas para comparar.

## Limitaciones y advertencias

- El modelo está especializado en subtareas del vocabulario de entrenamiento; los prompts fuera de ese vocabulario pueden degradar la estimación de progreso.
- Los umbrales recomendados (progress > 0,95, déficit > 5, sorpresa de Bellman > 0,2) están ajustados en rollout y pueden requerir recalibración en entornos distintos.
- La entrada exige tres cámaras concretas (`zed_left` y dos muñecas) y un vector `state_21`; no es un modelo de propósito general y no admite entradas arbitrarias.
- Riesgo de alucinación en el sentido de falsos positivos de completado o de fallo cuando la distribución visual difiere de la de entrenamiento.
- No se documentan sesgos conocidos, cobertura multilingüe ni evaluación de robustez fuera de la distribución.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- El modelo es una función de valor auxiliar, no un controlador; debe combinarse con la política y con el monitor para tomar decisiones.
- No se han publicado benchmarks ni métricas de rendimiento en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_bellman_history_vfe
- Repositorio del termination monitor: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions (commit 2b141e8 o posterior)
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card)
