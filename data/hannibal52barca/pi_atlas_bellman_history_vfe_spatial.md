# Hannibal52Barca/pi_atlas_bellman_history_vfe_spatial

## Resumen

Pi-Atlas Bellman history VFE (spatial) es un modelo de función de valor para robótica desarrollado por el usuario Hannibal52Barca, construido sobre el backbone PaliGemma del modelo pi0.5 (familia pi0 de Physical Intelligence) y afinado dentro del ecosistema openpi. No es un modelo de lenguaje generativo, sino un cabezal de valor y detección de éxito que estima el progreso de una subtarea robótica y predice el valor esperado del retorno a 30 fotogramas vista. Forma parte del sistema Pi-Atlas termination monitor, un monitor de terminación en línea que detecta cuándo una subtarea se ha completado o ha fallado.

El modelo recibe tres cámaras (cámara base `zed_left` y dos cámaras de muñeca), el vector de estado `state_21`, un prompt con la subtarea en vocabulario de entrenamiento y, opcionalmente, un objetivo espacial `{x y z}` en el marco de la base del robot. Incorpora además un historial de la cámara base a 16 fotogramas hacia atrás con paso de 0,5 s, lo que le permite razonar sobre la evolución temporal de la escena y no solo sobre el fotograma actual.

Su relevancia radica en que resuelve un problema concreto de los pipelines de manipulación robótica: saber cuándo una subtarea ha terminado o ha fallado sin depender únicamente de heurísticas. El modelo está entrenado con dropout de modalidad para tolerar la ausencia de sensores en producción, y se distribuye con licencia Apache 2.0 y pesos en formato Orbax.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PaliGemma (backbone de pi0.5) con cabezal de valor / completitud, condicionado a historial visual |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible (historial de 16 fotogramas de cámara base a t − 0,5 s) |
| Tipos de cuantización | no disponible (pesos en Orbax sin cuantización declarada) |
| Idiomas soportados | no disponible (prompts en vocabulario de subtareas de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), con estadísticas de normalización en `assets/` |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone PaliGemma de `pi05_base`, afinado con un cabezal de valor y completitud. Las entradas son tres cámaras (base `zed_left`, muñeca izquierda y muñeca derecha), el estado `state_21`, un prompt con la subtarea y, cuando se conoce, el objetivo espacial `{x y z}` en metros en el marco de la base del robot, añadido al prompt como ` {x y z}`. Además se concatena la cámara base en los instantes t − 0,5 s × (16..1), es decir, 16 fotogramas de historial con paso de medio segundo.

El entrenamiento se realizó sobre el split de entrenamiento del dataset `adityx23/pi-atlas-full-640p-spatialanno`, durante 10 000 pasos con batch de 64 (checkpoint 9999). Se aplicó dropout de modalidad con las siguientes probabilidades: 0,4 sin objetivo espacial completo, 0,1 sin objetivo, 0,15 sin cámara base, 0,15 sin cámaras de muñeca y 0,2 sin cámaras. Esta estrategia busca que el detector siga siendo fiable cuando en producción falte algún sensor. Las salidas son `progress = value + 1` en el rango [0, 1] y `progress_ahead = value` a 30 fotogramas de anticipación + 1, lo que permite anticipar la evolución de la subtarea.

## Capacidades

- Estimación de progreso de subtarea robótica en el rango [0, 1] a partir de observaciones multimodales.
- Predicción del valor a 30 fotogramas vista (`progress_ahead`), útil para anticipar el desenlace de la subtarea.
- Detección de completitud en línea, con umbral recomendado de progreso > 0,95.
- Detección de fallo mediante déficit acumulado (> 3, también en variante EMA de 1 s) y sorpresa de Bellman (> 0,5).
- Condicionamiento espacial opcional mediante el objetivo `{x y z}` en el marco de la base del robot.
- Robustez a la ausencia de sensores gracias al dropout de modalidad durante el entrenamiento (sin objetivo, sin cámara base, sin muñecas, sin cámaras).
- Razonamiento temporal sobre un historial de 16 fotogramas de la cámara base.
- Integración con el ecosistema openpi mediante la configuración `pi05_recap_sa_hist8_h30_bellman_target`.

## Casos de uso

- Monitor de terminación de subtareas en manipulación robótica: el modelo se ejecuta en línea junto al política pi0.5 y emite una señal de completitud cuando el progreso supera 0,95, permitiendo al planificador pasar a la siguiente subtarea sin esperar un tiempo fijo.
- Detección temprana de fallos en cadenas de montaje: el déficit acumulado y la sorpresa de Bellman permiten abortar una subtarea que se está desviando del objetivo antes de que el robot cause un daño o pierda tiempo.
- Control de calidad en tareas de recogida y colocación: con el objetivo espacial `{x y z}` el modelo verifica que la pieza ha llegado a la posición objetivo, no solo que la escena parece correcta.
- Supervisión de robots con sensores degradados: el dropout de modalidad permite desplegar el detector en configuraciones con una sola cámara o sin cámara de muñeca, manteniendo una señal de progreso utilizable.
- Anticipación de colisiones o bloqueos: la predicción `progress_ahead` a 30 fotogramas permite al sistema replanificar antes de que la subtarea se estanque.
- Investigación en aprendizaje por refuerzo con funciones de valor: el modelo sirve como aproximador de valor para recompensas densas o para el entrenamiento de políticas con señales de progreso intermedias.
- Evaluación automática de rollouts: el monitor puede puntuar episodios completos y generar métricas de tasa de éxito sin anotación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 10,9 GB en formato Orbax; el backbone PaliGemma de pi0.5 y las tres cámaras de entrada implican una carga de memoria considerable, pero no se especifica la VRAM exacta.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint y el backbone, se requiere una GPU con al menos 24 GB de VRAM para cargar los pesos sin cuantizar, aunque este dato no está confirmado en la información proporcionada.
- ¿Cabe en GPU de consumo? No confirmado. Una RTX 4090 (24 GB) podría ser suficiente para los pesos, pero la información no lo verifica.
- Opciones de despliegue: carga mediante la configuración openpi `pi05_recap_sa_hist8_h30_bellman_target` con `cfg.model.load(restore_params(<repo>/params))`, o a través del wrapper de detector del repositorio del monitor. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas Bellman history VFE (spatial) | Función de valor / detector de terminación sobre PaliGemma | no disponible | Historial de 16 fotogramas | Apache 2.0 | Hugging Face |
| pi0.5 (Physical Intelligence) | Política visión-lenguaje-acción | no disponible | no disponible | no disponible | no disponible en la información |
| Alternativas de detección de éxito en robótica | Clasificadores o heurísticas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones comparables de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una tarea concreta (detección de terminación y valor) sobre un dataset específico; no es un modelo de propósito general.
- El prompt debe usar el vocabulario de subtareas visto en entrenamiento; fuera de ese vocabulario el rendimiento no está garantizado.
- Los umbrales recomendados (progreso > 0,95, déficit > 3, sorpresa de Bellman > 0,5) están ajustados para rollouts concretos y pueden requerir recalibración en otros entornos.
- El condicionamiento espacial `{x y z}` solo está disponible cuando se conoce el objetivo; sin él, el modelo opera en modo degradado por el dropout de modalidad.
- Riesgo de alucinación de progreso: al ser una función de valor aprendida, puede sobreestimar la completitud en escenas visualmente similares a las de éxito.
- Sesgos conocidos: no disponibles; el dataset de entrenamiento no se describe en detalle más allá de su identificador.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende del backbone PaliGemma de pi0.5, cuyos términos deben verificarse por separado.
- No se especifican idiomas soportados ni evaluación multilingüe; los prompts son de subtareas, no conversacionales.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_bellman_history_vfe_spatial
- Repositorio del monitor: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions (commit 1abd250)
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (referenciado en la model card, sin URL directa en la información)
- openpi (ecosistema base): no disponible en la información proporcionada
