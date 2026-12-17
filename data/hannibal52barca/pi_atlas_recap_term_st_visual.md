# Hannibal52Barca/pi_atlas_recap_term_st_visual

## Resumen

Pi-Atlas RECAP value function (visual, term_st) es una función de valor y detección de éxito publicada por el usuario Hannibal52Barca dentro del ecosistema openpi, orientada a robótica. No es un modelo de lenguaje generativo, sino un cabezal de valor (value / completion head) construido sobre el backbone PaliGemma de pi05_base, afinado para estimar el progreso de una subtarea robótica a partir de una única observación visual. Su propósito es actuar como monitor de terminación en línea: detectar cuándo una subtarea de Pi-Atlas se ha completado o ha fallado.

El modelo se entrenó sobre el split de entrenamiento del dataset `adityx23/pi-atlas-full-640p-spatialanno`, durante 10 000 pasos con tamaño de lote 64 (checkpoint 9999). Recibe tres cámaras (base `zed_left` y muñecas izquierda y derecha), un vector de estado de 21 dimensiones y un prompt correspondiente a una subtarea del vocabulario de entrenamiento, y devuelve un valor de progreso en el rango [0, 1] tras aplicar la transformación `progress = value + 1`.

Su relevancia radica en que proporciona una señal de terminación explícita y calibrada (con umbrales recomendados ajustados en rollout) para pipelines de manipulación robótica, algo que los modelos de política puros no ofrecen de forma nativa. El repositorio ocupa 10,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PaliGemma de pi05_base con cabezal de valor / finalización (value / completion head) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (entrada de una sola observación; prompt de subtarea) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (directorio `params/`) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone PaliGemma del checkpoint pi05_base y lo afina con un cabezal de valor orientado a la predicción de finalización de subtarea. La formulación es de tipo RECAP: sobre un único fotograma se estima un objetivo terminal por subtarea, definido como menos pasos hasta el final de la subtarea dividido por la longitud máxima, con penalización de fallo de −C. La salida es un valor escalar que, desplazado mediante `progress = value + 1`, se interpreta como probabilidad de progreso en [0, 1].

Las entradas son multimodales: tres cámaras (base `zed_left`, muñeca izquierda y muñeca derecha), un vector de estado de 21 componentes y un prompt textual con la subtarea del vocabulario de entrenamiento. El entrenamiento se realizó sobre el split de entrenamiento de `adityx23/pi-atlas-full-640p-spatialanno` durante 10 000 pasos con lote de 64, finalizando en el checkpoint 9999. No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Estimación de progreso de subtarea robótica: devuelve un valor continuo en [0, 1] a partir de una observación visual, el estado del robot y un prompt de subtarea.
- Detección de finalización en línea: permite identificar cuándo una subtarea se ha completado mediante umbrales de progreso calibrados.
- Detección de fallo: la formulación RECAP con penalización −C permite señalar subtareas fallidas mediante el déficit acumulado.
- Entrada multimodal visual: procesa tres cámaras simultáneas (base y dos muñecas) junto con estado proprioceptivo de 21 dimensiones.
- Condicionamiento por prompt de subtarea: el comportamiento se selecciona mediante prompts del vocabulario de entrenamiento.
- Integración con monitor de terminación: dispone de un wrapper de detector en el repositorio del monitor, con reglas recomendadas (progreso > 0,85 con compuerta de clasificador visual; déficit acumulado > 2; variante EMA de 1 s con umbral > 3).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes o multilingüismo.

## Casos de uso

- Monitor de terminación en manipulación robótica: el modelo se integra como detector de finalización en un bucle de control de Pi-Atlas, evaluando cada observación y activando la transición a la siguiente subtarea cuando el progreso supera el umbral recomendado de 0,85. Es adecuado porque ofrece una señal calibrada en rollout en lugar de heurísticas manuales.
- Detección temprana de fallos en tareas de pick-and-place: mediante el déficit acumulado (umbral > 2, o > 3 en la variante EMA de 1 s), el sistema puede abortar subtareas que no progresan y activar recuperación o re-planificación.
- Control de calidad en líneas de ensamblaje automatizadas: el cabezal de valor puede verificar la finalización de cada paso de una secuencia de montaje antes de liberar la pieza, reduciendo transiciones prematuras.
- Supervisión de robots de doble brazo con cámaras de muñeca: al consumir las tres cámaras (base y ambas muñecas) junto con el estado de 21 dimensiones, el modelo es apto para tareas bimanuales donde la visibilidad de la base es insuficiente.
- Segmentación automática de episodios de entrenamiento: el valor de progreso por subtarea permite anotar automáticamente los instantes de inicio y fin de cada subtarea en demostraciones grabadas, generando datos etiquetados para reentrenamiento de políticas.
- Compuerta de seguridad en operaciones de laboratorio: combinado con el clasificador visual (progreso > 0,2 y luego P(done now) > 0,7), el modelo puede condicionar la liberación de un objeto o el paso a una fase peligrosa solo cuando la subtarea previa está confirmada como completada.
- Evaluación comparativa de políticas: el valor de progreso sirve como métrica continua para comparar checkpoints de política sobre el mismo conjunto de subtareas, con umbrales consistentes entre experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio de pesos ocupa 10,9 GB en formato Orbax, lo que da una cota inferior del orden de decenas de GB si se carga el backbone PaliGemma completo junto con el cabezal.
- GPU recomendadas: no disponible; por el tamaño del backbone PaliGemma de pi05_base, se espera hardware de clase数据中心 (A100, H100) o GPUs de gama alta con suficiente memoria, pero no se documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la configuración de openpi `pi05_recap_sa_term_st` con `cfg.model.load(restore_params(<repo>/params))`, o a través del wrapper de detector del monitor de terminación. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato Orbax.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los modelos de la familia openpi (pi05_base) comparten backbone PaliGemma, pero no se ofrecen datos de parámetros, contexto ni rendimiento que permitan una comparación cuantitativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas RECAP value function (visual, term_st) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (Hannibal52Barca/pi_atlas_recap_term_st_visual) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo para este modelo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el valor de progreso es una estimación y puede sobreestimar o subestimar la finalización real; de ahí que se recomiende compuerta con clasificador visual y umbrales calibrados en rollout.
- Limitaciones de contexto o idioma: el prompt debe pertenecer al vocabulario de subtareas visto en entrenamiento; no se documenta comportamiento fuera de ese vocabulario ni soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende del backbone PaliGemma de pi05_base, cuyas condiciones deben verificarse por separado.
- Caveats para producción: los umbrales recomendados (progreso > 0,85; compuerta visual con progreso > 0,2 y P(done now) > 0,7; déficit acumulado > 2 o > 3 en EMA 1 s) están ajustados en rollout y pueden requerir recalibración según la tarea y el robot; el repositorio tiene 0 descargas y 0 likes, sin validación externa documentada; el formato Orbax exige el stack de openpi para la carga.
- Dependencia de configuración: la carga requiere la configuración `pi05_recap_sa_term_st` del repositorio `pi_atlas_value_functions` en el commit 2b141e8 o posterior; versiones distintas pueden romper la compatibilidad de pesos.
- Entrada restringida: el modelo espera exactamente tres cámaras con los nombres `zed_left`, muñeca izquierda y muñeca derecha, y un vector de estado de 21 dimensiones; no se documenta adaptación a otras configuraciones de sensores.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_recap_term_st_visual
- Repositorio del monitor de terminación: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions (commit 2b141e8 o posterior)
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card; no se proporciona URL directa)
