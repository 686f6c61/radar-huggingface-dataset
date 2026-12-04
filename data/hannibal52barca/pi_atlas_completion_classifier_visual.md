# Hannibal52Barca/pi_atlas_completion_classifier_visual

## Resumen

Pi-Atlas completion-time classifier (visual) es un clasificador de funcion de valor orientado a robótica, desarrollado por el usuario Hannibal52Barca, que estima el tiempo restante hasta que finaliza una subtarea de manipulación. No es un modelo generativo: se trata de una cabeza de clasificación (value/completion head) montada sobre el backbone PaliGemma del modelo pi05_base, afinada para predecir una distribución de probabilidad sobre 31 bins temporales de 1 segundo cada uno. El bin 0 corresponde a "terminado en menos de 1 s" y el bin 30 a "no terminado en 30 s".

El modelo forma parte del sistema Pi-Atlas termination monitor, un mecanismo de detección online de finalización y fallo de subtareas para el modelo de robot pi0.5 (openpi). Su función es permitir que un pipeline de control robótico determine cuándo una subtarea ha concluido o ha fallado, sin depender únicamente de heurísticas externas. Se entrena con un término de consistencia temporal (TD) contra su propia predicción 30 fotogramas más adelante, lo que aporta coherencia a la estimación a lo largo del tiempo.

Es relevante porque aborda un problema práctico en robótica de manipulación: la señalización fiable de terminación de subtareas en políticas de imitación de extremo a extremo. El repositorio ocupa 10,8 GB y los pesos se distribuyen en formato Orbax, lo que condiciona su integración al ecosistema openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PaliGemma de pi05_base con cabeza de valor/finalización (clasificador sobre 31 bins) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en Orbax, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), con estadísticas de normalización en `assets/` y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo emplea como backbone el PaliGemma de pi05_base, reutilizado como extractor visual y lingüístico, sobre el que se añade una cabeza de clasificación que produce una distribución sobre 31 bins temporales. Las entradas son tres cámaras (base `zed_left`, muñeca izquierda y muñeca derecha), el estado `state_21` y un prompt correspondiente a una subtarea del vocabulario de entrenamiento. La salida es P sobre los 31 bins, y `p_done = P(bin 0)` se interpreta como la probabilidad de que la subtarea termine en menos de 1 segundo.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `adityx23/pi-atlas-full-640p-spatialanno`, durante 10 000 pasos (checkpoint 9999) con batch de 64. La innovación técnica destacable es el término de consistencia temporal (TD): la predicción se regulariza contra su propia predicción 30 fotogramas más adelante, lo que impone coherencia entre estimaciones sucesivas y reduce la volatilidad de la señal de finalización. La configuración de openpi utilizada es `pi05_recap_sa_pdone_td`, disponible en el repositorio de funciones de valor del autor con el parche `openpi_patch/pi_atlas_value_models.patch`.

## Capacidades

- Estimación del tiempo restante hasta la finalización de una subtarea robótica en forma de distribución sobre 31 bins de 1 s.
- Detección online de finalización de subtarea mediante `p_done = P(bin 0)`.
- Detección de fallo de subtarea como segunda etapa de reglas con compuerta (gated rules).
- Consistencia temporal de las predicciones gracias al término TD contra la predicción a 30 fotogramas.
- Procesamiento multimodal de entrada: tres cámaras (base y dos muñecas), estado de 21 dimensiones y prompt de subtarea.
- Integración con el ecosistema openpi/pi0.5 mediante la configuración `pi05_recap_sa_pdone_td`.
- No soporta tool calling, agentes conversacionales ni generación de texto libre; su ámbito es exclusivamente robótico.

## Casos de uso

- Monitorización de terminación en políticas pi0.5: el clasificador se ejecuta en paralelo a la política de manipulación y emite `p_done` para decidir cuándo una subtarea ha concluido, evitando transiciones prematuras o tardías entre subtareas.
- Detección de fallos en ejecución: usado como segunda etapa de reglas con compuerta (umbral P > 0.7), permite abortar o reintentar una subtarea cuando la señal de finalización no llega en el tiempo esperado.
- Segmentación automática de demostraciones: al estimar el tiempo restante por fotograma, puede emplearse para anotar offline los límites entre subtareas en grabaciones de teleoperación.
- Control de bucles de manipulación de larga duración: la consistencia temporal TD reduce el parpadeo de la señal de finalización, lo que resulta adecuado para tareas con decenas de segundos de duración.
- Evaluación de políticas entrenadas: sirve como métrica auxiliar para medir si una política alcanza los objetivos de subtarea en el tiempo previsto, comparando `p_done` con la terminación real.
- Filtrado de datos de entrenamiento: las predicciones de tiempo restante permiten descartar episodios mal segmentados o con subtareas incompletas antes de reentrenar políticas.
- Integración en pipelines de investigación con openpi: al cargarse mediante `cfg.model.load(restore_params(<repo>/params))`, encaja en flujos existentes de evaluación y despliegue de pi0.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 10,8 GB en pesos Orbax, por lo que se requiere al menos esa cifra más el overhead de activaciones y de las tres cámaras de entrada.
- GPU recomendadas: no disponible; por el tamaño del backbone PaliGemma se recomienda una GPU con al menos 24 GB de VRAM (RTX 4090, A100, H100), aunque el dato no está confirmado en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible con certeza; probablemente en RTX 4090 o superiores, pero sin confirmación del autor.
- Opciones de despliegue: carga mediante openpi con la configuración `pi05_recap_sa_pdone_td` y el parche del repositorio del monitor; también a través del wrapper de detector del monitor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pi-Atlas completion-time classifier (visual) | Clasificador de valor sobre PaliGemma | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| pi0.5 / openpi (política base) | Política VLA de manipulación | no disponible | según openpi | Repositorio openpi |
| Alternativas de detección de éxito en robótica | Clasificadores/heurísticas ad hoc | no aplica | variable | no disponible |

No se dispone de datos de rendimiento comparables publicados para este modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo de nicho: solo es aplicable a robótica de manipulación con la configuración de cámaras y estado especificada; no es un modelo de propósito general.
- Dependencia estricta del ecosistema openpi y de la configuración `pi05_recap_sa_pdone_td`; fuera de ese entorno la carga de pesos Orbax requiere trabajo adicional.
- El prompt de subtarea debe pertenecer al vocabulario de entrenamiento; subtareas no vistas pueden degradar la calibración de `p_done`.
- Los umbrales recomendados (P > 0.6 para finalización, P > 0.7 en reglas con compuerta) están ajustados por rollout y pueden requerir recalibración en un dominio distinto.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un único dataset (`adityx23/pi-atlas-full-640p-spatialanno`) hereda sus sesgos de distribución de tareas, entornos y morfología del robot.
- Riesgo de falsos positivos/negativos en la detección de finalización; no se reportan tasas de error ni matrices de confusión.
- Licencia Apache 2.0 permite uso comercial, pero el backbone PaliGemma subyacente puede tener condiciones propias que conviene verificar.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Sin datos de benchmarks, latencia ni requisitos de hardware confirmados; no apto para producción sin evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_completion_classifier_visual
- Repositorio del monitor: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (Hugging Face)
- openpi (ecosistema base): no disponible en la información proporcionada
