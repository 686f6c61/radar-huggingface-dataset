# Hannibal52Barca/pi_atlas_bellman_history_vfe

## Resumen

Pi-Atlas Bellman history VFE es una función de valor visual (value function) desarrollada por el usuario Hannibal52Barca como componente del sistema Pi-Atlas termination monitor, un mecanismo de detección en línea de finalización y fallo de subtareas para el modelo robótico Pi-Atlas. No es un modelo de lenguaje generativo, sino un cabezal de predicción de progreso construido sobre el backbone PaliGemma de `pi05_base` (familia openpi), afinado para estimar cuánto falta para completar una subtarea robótica a partir de tres cámaras y el estado del robot.

El modelo implementa el objetivo terminal de RECAP por subtarea: predice un valor de progreso en el rango [0, 1] (value + 1) y, mediante un segundo cabezal, el valor 30 fotogramas hacia delante, entrenado con un término de agreement de Bellman. Incorpora además una historia de 8 segundos de la cámara base (16 fotogramas separados 0,5 s) para dotar al estimador de memoria temporal, lo que permite detectar estancamientos y fallos que una observación instantánea no capturaría.

Es relevante porque aborda un problema práctico en robótica de manipulación con políticas de imitación: saber cuándo una subtarea ha terminado o ha fallado sin depender de un oráculo externo. El repositorio ocupa 10,9 GB, se distribuye con licencia Apache 2.0 y los pesos están en formato Orbax (no safetensors ni GGUF), lo que lo ata al ecosistema openpi/JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone PaliGemma de `pi05_base` (openpi) con cabezal de valor/finalización; entrada multimodal cámara + estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (historia temporal de 16 fotogramas a 0,5 s = 8 s de cámara base) |
| Tipos de cuantizacion | no disponible (pesos Orbax en precisión de entrenamiento) |
| Idiomas soportados | no disponible (prompt = subtarea del vocabulario de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | Orbax (`params/`), más `assets/` con estadísticas de normalización y `_CHECKPOINT_METADATA` |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone PaliGemma de `pi05_base`, afinado con un cabezal de valor y finalización. Las entradas son tres cámaras (base `zed_left`, muñeca izquierda y muñeca derecha), el vector `state_21` y un prompt con la subtarea del vocabulario de entrenamiento; adicionalmente se alimenta la cámara base en los instantes t − 0,5 s × (16..1), es decir, 16 fotogramas que cubren 8 segundos de historia. Las salidas son dos: `progress` (value + 1, en [0, 1]) y `progress_ahead` (el valor 30 fotogramas hacia delante, también + 1).

El entrenamiento se realizó sobre el split de entrenamiento de `adityx23/pi-atlas-full-640p-spatialanno`, durante 10.000 pasos con batch 64 (checkpoint 9999). La innovación técnica principal es el término de agreement de Bellman: el segundo cabezal predice el valor futuro y se entrena para que sea coherente con la evolución del primero, lo que actúa como regularizador temporal y permite calcular una señal de "Bellman surprise" (discrepancia entre valor predicho y observado) que el monitor usa para detectar fallos. La configuración exacta es `pi05_recap_sa_hist8_h30_bellman`, disponible en el repositorio `pi_atlas_value_functions` junto con el parche `openpi_patch/pi_atlas_value_models.patch`.

## Capacidades

- Estimación de progreso de subtarea robótica: devuelve un valor continuo en [0, 1] que indica el grado de completitud.
- Predicción de progreso futuro a 30 fotogramas (ventana de anticipación) mediante el segundo cabezal.
- Detección de finalización en línea: con umbral de progreso > 0,95 combinado con un clasificador visual (progreso > 0,2 y luego P(done now) > 0,7).
- Detección de fallo: déficit acumulado > 5 (variante EMA de 0,5 s con el mismo umbral) y Bellman surprise > 0,2.
- Memoria temporal de 8 segundos sobre la cámara base, útil para distinguir pausas legítimas de estancamientos.
- Fusión multimodal de tres vistas de cámara más estado proprioceptivo de 21 dimensiones.
- Condicionamiento por prompt de subtarea (vocabulario cerrado de entrenamiento).
- No soporta tool calling, agentes de texto ni generación de lenguaje; su ámbito es exclusivamente la monitorización de políticas robóticas.

## Casos de uso

- Monitorización de finalización en pipelines de manipulación: integrado en el bucle de control de Pi-Atlas, el modelo evalúa cada paso si la subtarea actual ha alcanzado progreso > 0,95 y dispara la transición a la siguiente subtarea sin intervención humana.
- Detección temprana de fallos de agarre o colocación: el déficit acumulado y la Bellman surprise permiten abortar una ejecución cuando la política se queda atascada, evitando que el robot insista en una trayectoria inviable.
- Orquestación de tareas de larga duración: al segmentar una tarea compleja en subtareas con prompt explícito, el monitor encadena subtareas y reinicia la política cuando corresponde.
- Evaluación automática de rollouts: durante el desarrollo de nuevas políticas, el modelo etiqueta episodios como completados o fallidos sin anotación manual, acelerando la comparación de checkpoints.
- Supervisión de robots en producción: como capa de seguridad, un fallo detectado puede activar una parada controlada o el retorno a una pose segura.
- Recogida de datos activa: el monitor identifica episodios fallidos y permite descartarlos o marcarlos antes de incorporarlos al dataset de entrenamiento de la política principal.
- Investigación en funciones de valor para RL robótico: el par de cabezales y la señal de Bellman surprise sirven como base para experimentos de recompensa aprendida y planificación con modelos de valor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta umbrales recomendados ajustados por rollout (progreso > 0,95, déficit acumulado > 5, Bellman surprise > 0,2), sin métricas cuantitativas de precisión, recall ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 10,9 GB en Orbax, lo que da una cota inferior aproximada al tamaño de los pesos en precisión de entrenamiento.
- GPU recomendadas: no disponible en la información proporcionada; por el stack openpi/JAX se espera compatibilidad con aceleradores CUDA de NVIDIA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; el tamaño de pesos sugiere que una GPU de 24 GB podría albergarlo en precisión reducida, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante `cfg.model.load(restore_params(<repo>/params))` con la configuración `pi05_recap_sa_hist8_h30_bellman`, o a través del wrapper de detección del repositorio del monitor. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pi-Atlas Bellman history VFE | Función de valor visual sobre PaliGemma | 3 cámaras + state_21 + prompt + historia 8 s | Progreso [0,1] y progreso a 30 frames | Apache 2.0 | Hugging Face (0 descargas) |
| Pi-Atlas value functions (repo base) | Funciones de valor openpi | Configurable | Valor por subtarea | no disponible | GitHub |
| pi05_base | Política VLA openpi | Cámaras + estado + prompt | Acciones | no disponible | openpi |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes: no hay validación comunitaria ni reportes independientes de robustez.
- Dependencia estricta del vocabulario de subtareas de entrenamiento: los prompts fuera de ese vocabulario pueden degradar la calibración del valor.
- Umbrales ajustados por rollout sobre un dataset concreto (`adityx23/pi-atlas-full-640p-spatialanno`); su transferencia a otros robots, cámaras o entornos no está garantizada.
- Riesgo de calibración incorrecta del progreso: un valor > 0,95 mal estimado puede provocar transiciones prematuras de subtarea.
- La detección de fallo depende de la Bellman surprise, que puede dispararse ante cambios visuales legítimos no vistos en entrenamiento.
- Formato Orbax y stack openpi/JAX: no es portable a ecosistemas PyTorch o GGUF sin conversión adicional.
- Sin información sobre sesgos demográficos o de escena; al operar sobre imágenes de cámara, hereda los sesgos de los datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de `pi05_base` y PaliGemma, cuyas condiciones deben verificarse por separado.
- No apto para generación de texto, razonamiento lingüístico ni tareas fuera de la robótica de manipulación.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/pi_atlas_bellman_history_vfe
- Repositorio del monitor: https://github.com/HannibalofBarca/pi_atlas_termination_monitor
- Repositorio de funciones de valor: https://github.com/HannibalofBarca/pi_atlas_value_functions
- Dataset de entrenamiento: `adityx23/pi-atlas-full-640p-spatialanno` (Hugging Face)
- openpi: no disponible como enlace directo en la información proporcionada
