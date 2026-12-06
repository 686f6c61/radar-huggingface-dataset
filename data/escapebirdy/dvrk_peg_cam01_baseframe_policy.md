# escapebirdy/dvrk_peg_cam01_baseframe_policy

## Resumen

`escapebirdy/dvrk_peg_cam01_baseframe_policy` es una política de control visuomotor para robótica entrenada con el algoritmo Diffusion Policy, publicada en Hugging Face por el usuario escapebirdy y empaquetada con la librería LeRobot de Hugging Face. El modelo resuelve el problema de generar trayectorias de acción continuas y multimodales en tareas de manipulación con contacto rico, en este caso concreto una tarea de inserción de clavija (peg insertion) sobre un entorno quirúrgico simulado o teleoperado tipo dVRK (da Vinci Research Kit), usando la cámara `cam01` y un sistema de referencia de marco base.

Técnicamente no es un modelo de lenguaje: es una red neuronal de 367.125.770 parámetros que implementa un proceso generativo de difusión sobre secuencias de acciones, condicionado por observaciones visuales y propioceptivas. El repositorio ocupa 2,9 GB y distribuye los pesos en formato safetensors bajo licencia Apache 2.0. La relevancia actual radica en que ejemplifica el flujo estándar de LeRobot para políticas de imitación: dataset etiquetado, entrenamiento reproducible y evaluación mediante `lerobot-record`.

La información disponible es escasa: la model card es prácticamente la plantilla por defecto de LeRobot, sin resultados de evaluación, sin detalle de la arquitectura interna de la red de difusión ni de la composición exacta del dataset de entrenamiento. Todo lo que sigue se limita a lo verificable en los metadatos y en la documentación referenciada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (proceso generativo de difusión sobre acciones, condicionado por observaciones; red troncal no especificada en la model card) |
| Parametros totales | 367.125.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; depende del horizonte de observación y predicción configurado en la política) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones oficiales para esta política) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | escapebirdy/dvrk_peg_cam012_baseframe |
| Tamano del repo | 2,9 GB |
| Descargas | 78 |
| Fecha de creacion | 2026-11-24 |
| Fecha de actualizacion | 2026-11-25 |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, el método descrito en el paper arXiv:2303.04137, que formula el control visuomotor como un problema de generación: en lugar de predecir una única acción de forma determinista, la política aprende a denoising una trayectoria de acciones completa a partir de ruido gaussiano, condicionada por la observación actual. Esta formulación permite representar distribuciones multimodales de comportamiento (varias formas válidas de realizar la misma tarea) y produce trayectorias suaves, lo que resulta especialmente adecuado en manipulación con contacto, como la inserción de una clavija.

El entrenamiento se realizó con LeRobot sobre el dataset `escapebirdy/dvrk_peg_cam012_baseframe`, que por el nombre corresponde a episodios de teleoperación o demostración en un entorno dVRK con vistas de cámara 01 y 02 en marco base. No se especifican en la model card el número de episodios, el número de tokens o pasos de entrenamiento, la composición del dataset, la resolución de las imágenes, la frecuencia de control ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta la red troncal visual (ResNet, ViT u otra) ni el scheduler de difusión utilizado. El comando de entrenamiento incluido en la model card usa `--policy.type=act`, lo que parece un residuo de la plantilla y no refleja necesariamente la configuración real de esta política de difusión.

## Capacidades

- Generación de trayectorias de acción continuas y multimodales mediante difusión, adecuadas para manipulación con contacto.
- Control visuomotor a partir de observaciones de cámara (`cam01`) y, presumiblemente, estado propioceptivo del robot, aunque la model card no detalla las entradas exactas.
- Ejecución de tareas de inserción de clavija (peg insertion) en entornos tipo dVRK.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con robots de la familia SO-100/SO-101 en los ejemplos de la plantilla (no confirmado para el robot real de esta política).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Inserción de clavija en montaje de precisión: la política está entrenada específicamente para esta tarea y genera trayectorias suaves que toleran pequeños errores de alineación, algo crítico cuando las tolerancias son milimétricas.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar Diffusion Policy frente a ACT u otras políticas de LeRobot sobre el mismo dataset.
- Benchmark de manipulación con contacto: al estar publicada con dataset asociado, permite evaluar la robustez de métodos generativos en tareas de ensamblaje.
- Teleoperación asistida en cirugía robótica simulada: el entorno dVRK sugiere aplicaciones de investigación en destrezas quirúrgicas, donde la suavidad de trayectoria es un requisito.
- Automatización de ensamblaje en línea de producción: con el hardware adecuado y validación previa, podría integrarse en celdas de montaje de piezas con holguras reducidas.
- Docencia y formación en robótica: el flujo LeRobot (dataset, entrenamiento, evaluación) es lo bastante accesible para usarse en cursos prácticos de aprendizaje por imitación.
- Reentrenamiento con datos propios: al estar bajo Apache 2.0 y en safetensors, puede ajustarse con nuevos episodios del mismo entorno para adaptarse a variaciones de iluminación o de pieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 367 millones de parámetros en fp32, los pesos ocupan aproximadamente 1,5 GB; en fp16, unos 0,75 GB. A ello hay que sumar activaciones y el coste del bucle de denoising (múltiples pasos por cada predicción de acción), que puede dominar el consumo de memoria en tiempo de ejecución.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 8-16 GB de VRAM debería ser suficiente para inferencia en fp16; para entrenamiento se recomienda al menos 24 GB (RTX 3090/4090, A5000) y, para lotes grandes, A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), que es el camino documentado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La latencia real depende del número de pasos de difusión, de la frecuencia de control del robot y del hardware; en Diffusion Policy es habitual que la inferencia requiera decenas de milisegundos por acción, lo que condiciona la frecuencia de control alcanzable.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| escapebirdy/dvrk_peg_cam01_baseframe_policy | Diffusion Policy (LeRobot) | 367 M | no disponible | Apache 2.0 | Hugging Face, 78 descargas |
| Políticas ACT de LeRobot (p. ej. `lerobot/act_*`) | Action Chunking Transformer | del orden de decenas de millones (variable) | horizonte de chunk configurable | Apache 2.0 (segun repo) | Hugging Face / LeRobot |
| Políticas Diffusion Policy de referencia en LeRobot | Diffusion Policy | variable segun configuracion | horizonte configurable | Apache 2.0 (segun repo) | Hugging Face / LeRobot |
| Otros checkpoints dVRK publicados por el mismo autor (p. ej. variantes cam012) | Diffusion Policy | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no es posible: no hay benchmarks publicados para esta política ni métricas de éxito en la tarea de inserción. La comparación se limita a tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay métricas de éxito ni curvas de aprendizaje publicadas: se desconoce la tasa de acierto real de la política en la tarea de inserción.
- La model card es la plantilla por defecto de LeRobot y contiene incoherencias (el comando de entrenamiento usa `--policy.type=act` pese a ser una política de difusión), lo que dificulta reproducir el entrenamiento exacto.
- Especialización estrecha: entrenada para una tarea concreta (peg insertion) con una cámara concreta (`cam01`) y un marco base concreto; no se espera generalización a otras piezas, cámaras o entornos sin reentrenamiento.
- Dependencia del dataset `escapebirdy/dvrk_peg_cam012_baseframe`: si el dataset cambia o se retira, la reproducibilidad se pierde.
- Sin información sobre sesgos: al ser un modelo de control, los sesgos relevantes serían de distribución (iluminación, posiciones iniciales, variabilidad de la pieza), no sociales, pero no se documentan.
- Riesgo de fallo silencioso en producción: un modelo de difusión puede generar trayectorias plausibles pero incorrectas ante observaciones fuera de distribución; se recomienda supervisión humana y límites de seguridad en el robot.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la validación de seguridad en un entorno real es responsabilidad del integrador.
- El uso en robótica quirúrgica real requiere validación regulatoria y clínica que este checkpoint no aporta en absoluto.
- No apto para tareas de lenguaje, visión general o razonamiento: cualquier uso fuera del control robótico carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/dvrk_peg_cam01_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/dvrk_peg_cam012_baseframe
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137 (arXiv:2303.04137)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas en LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
