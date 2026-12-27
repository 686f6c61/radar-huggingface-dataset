# hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar

## Resumen

Inkling 2 Mini · Agentic progress bar es un repositorio de adaptadores LoRA de rango 32 publicados por el autor de Hugging Face hanspeterlyngsoeraaschoujensen. El paquete agrupa 19 adaptadores PEFT entrenados sobre un modelo base denominado Inkling 2 Mini y orientados a una tarea muy concreta: la estimación de progreso en flujos agénticos, es decir, predecir qué porcentaje de una tarea con uso de herramientas se ha completado y cuánto tiempo queda.

La relevancia de este lanzamiento es metodológica más que de rendimiento generalista: documenta una secuencia completa de experimentos de ajuste supervisado (SFT) y aprendizaje por refuerzo (RL) en la plataforma Tinker, con variantes que cambian la posición de la predicción (antes o después de la llamada a herramienta), el equilibrio por longitud de trayectoria, el tratamiento del historial de porcentajes previos y la estimación separada de tiempo de modelo y de herramienta. El archivo incluye un índice de checkpoints y un manifiesto de exportación con rutas de origen y sumas SHA-256.

No se dispone de información sobre la arquitectura del modelo base, el número de parámetros, la longitud de contexto ni los idiomas soportados. El repositorio ocupa 28,2 GB, un tamaño considerable para un conjunto de adaptadores LoRA, lo que sugiere que los pesos archivados pueden incluir componentes adicionales o múltiples copias de los adaptadores; el dato no permite deducir el tamaño del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base no disponible; adaptadores LoRA de rango 32 (PEFT) |
| Parametros totales | No disponible (el modelo base no se especifica) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Numero de adaptadores | 19 |
| Rango LoRA | 32 |
| Libreria | peft |
| Tamano del repositorio | 28,2 GB |
| Plataforma de entrenamiento | Tinker |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo, sino una colección de 19 adaptadores LoRA de rango 32 almacenados con la librería PEFT en formato safetensors. Cada adaptador se identifica por un nombre descriptivo que apunta a la carpeta original de entrenamiento, y el repositorio conserva los nombres de fichero PEFT sin modificar. La model card no describe la arquitectura del modelo base sobre el que se aplican los adaptadores.

El entrenamiento sigue una secuencia documentada en tres fases. La primera es el ajuste supervisado: los checkpoints `sft-length-balanced-*` corresponden a experimentos de 48 actualizaciones y los `sft-tool-history-*` a 48 actualizaciones que varían el tratamiento del porcentaje previo (omitido aleatoriamente, sustituido por un valor aleatorio o conservado exacto). Los checkpoints `sft-clock-*` son controles de solo temporización con 24 actualizaciones, uno con duraciones registradas y otro con duraciones reescaladas y objetivos recalculados. La segunda fase es el RL sobre parcelas (`rl-parcel-progress-16`, 65 actualizaciones acumuladas), que continúa la ejecución R3 reconstruida durante 16 actualizaciones en línea y estima acciones de menú de parcela junto con el porcentaje transcurrido. La tercera fase es el reloj dual (`rl-dual-clock-parcel-08`, 97 actualizaciones acumuladas), que parte del RL de parcelas y añade 24 actualizaciones supervisadas y 8 en línea con un optimizador nuevo para estimar por separado el tiempo restante de modelo y de herramienta.

La reconstrucción R3 (`sft-r3-rebuild-cabra-mix-16m`, 49 actualizaciones) reinicia el entrenamiento con los primeros 16 millones de tokens de entrada del plan R3, incluye datos CABRA y enfatiza las llamadas finales en tareas cortas. La model card aclara que los adaptadores originales de las evaluaciones CABRA Q y B de 16M y 32M no están en el archivo, que los muestreadores originales de R1, R2 y R3 eran temporales y que la reconstrucción comparte datos de entrenamiento con esos experimentos pero usa pesos de etiqueta distintos.

## Capacidades

- Estimación de porcentaje de progreso transcurrido en trayectorias agénticas con llamadas a herramientas.
- Predicción de tiempo restante separada para tiempo de modelo y tiempo de herramienta (adaptador `rl-dual-clock-parcel-08`).
- Predicción de progreso antes de la llamada a herramienta (checkpoints `rl-*` y `sft-context-forecast-actions-48`) o después de recibir el resultado de la herramienta (checkpoints `sft-length-balanced-*`, `sft-tool-history-*` y `sft-clock-*`).
- Supervisión de acciones nativas en el mismo paso que la estimación de progreso (variantes `sft-context-actions-*`).
- Selección de acciones de menú de parcela junto con la estimación de progreso (`rl-parcel-progress-16`).
- Previsión del siguiente retorno a partir del historial visible, con supervisión de comandos y respuesta final (`sft-context-forecast-actions-48`).
- Robustez ante historial de porcentajes incompleto o ruidoso, mediante las variantes masked y randomized de `sft-tool-history-*`.
- Modo de chat completo en el adaptador `sft-full-chat-every-tool-50` (la descripción aparece truncada en la model card).
- Soporte de tool calling implícito: los adaptadores están entrenados sobre trayectorias que incluyen llamadas a herramientas y resultados de herramienta.
- Capacidades multilingües: no disponible.

## Casos de uso

- Barras de progreso en agentes autónomos: el adaptador `rl-dual-clock-parcel-08` permite mostrar al usuario dos barras independientes, una para el tiempo de cómputo del modelo y otra para el tiempo de ejecución de herramientas, lo que mejora la percepción de avance en tareas largas de varios minutos.
- Orquestación de pipelines con pasos heterogéneos: al predecir antes de la llamada a herramienta (variantes `sft-context-forecast-actions-48`), el sistema puede reservar recursos o ajustar timeouts antes de lanzar un comando potencialmente costoso.
- Interfaces de usuario para agentes de código: los adaptadores `sft-length-balanced-*` infieren el porcentaje tras cada resultado de herramienta, lo que permite actualizar una barra de progreso tras cada compilación, test o lectura de fichero sin necesidad de instrumentar el propio agente.
- Estimación de coste y planificación de cuotas: la separación entre tiempo de modelo y tiempo de herramienta permite presupuestar por separado el gasto en tokens de inferencia y el tiempo de ejecución en entornos de CI/CD o sandboxes.
- Tareas de shell y automatización: la variante `sft-length-balanced-with-shell-48` añade tareas de shell recolectadas al pool original, lo que la hace adecuada para agentes que ejecutan comandos en terminal y necesitan estimar cuánto falta para terminar.
- Entornos con historial de progreso poco fiable: los adaptadores `sft-tool-history-masked-48` y `sft-tool-history-randomized-48` están entrenados para predecir un porcentaje coherente aunque el porcentaje anterior falte o sea erróneo, útil en sistemas donde varios agentes escriben en el mismo estado.
- Evaluación comparativa de estimadores de progreso: los pares de control `sft-clock-recorded-latency-24` y `sft-clock-latency-augmented-24` permiten medir el efecto de la aumentación de latencias sobre la calidad de la estimación temporal, útil como referencia metodológica en investigación.
- Selección de acción en entornos con menú de parcelas: `rl-parcel-progress-16` combina la elección de acción con la estimación de progreso, aplicable a agentes que operan sobre interfaces con opciones discretas y necesitan informar del avance mientras deciden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la secuencia de entrenamiento, los presupuestos de tokens y el número de actualizaciones, pero no incluye métricas de evaluación (por ejemplo, error absoluto medio en la estimación de porcentaje, calibración temporal ni comparaciones con líneas base).

## Requisitos de hardware

- VRAM para inferencia: no disponible. Depende por completo del modelo base sobre el que se aplican los adaptadores LoRA, que no se especifica. El repositorio ocupa 28,2 GB, pero ese tamaño corresponde al conjunto de 19 adaptadores y a los ficheros de procedencia, no al modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, al no conocerse el tamaño del modelo base.
- Opciones de despliegue: los adaptadores son compatibles con la librería PEFT y se cargan en formato safetensors sobre el modelo base correspondiente. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La model card menciona que algunos adaptadores estiman el tiempo restante de modelo y de herramienta, pero no publica mediciones de latencia del propio modelo.
- Nota práctica: al tratarse de adaptadores LoRA de rango 32, el coste de memoria adicional sobre el modelo base es pequeño en relación con el modelo completo; el requisito dominante será siempre el del modelo base.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se conocen otros repositorios públicos de adaptadores LoRA orientados específicamente a la estimación de progreso en agentes con separación de reloj de modelo y de herramienta, ni el autor ofrece comparaciones con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-agentic-progressbar (19 LoRA, rango 32) | No disponible (base no especificado) | No disponible | No disponible | No disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se indica licencia en la model card ni en los metadatos, por lo que no puede asumirse uso comercial sin consultar al autor.
- Modelo base no identificado: los adaptadores LoRA solo son utilizables junto al modelo base Inkling 2 Mini, cuyas especificaciones, disponibilidad y licencia no se detallan.
- Ausencia de métricas: no hay benchmarks ni evaluaciones publicadas, por lo que no es posible valorar la calidad de las estimaciones de progreso frente a alternativas.
- Repositorio con cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por parte de la comunidad.
- Procedencia parcial: la model card advierte de que los adaptadores originales de las evaluaciones CABRA Q y B de 16M y 32M no están en el archivo, que los muestreadores de R1, R2 y R3 eran temporales y que las rutas de origen de Tinker son identificadores de procedencia que pueden no ser cargables en la plataforma.
- Riesgo de alucinación en las estimaciones: al predecir porcentajes de avance y tiempos restantes, los adaptadores pueden producir valores sobreconfiados cuando la trayectoria se aleja de la distribución de entrenamiento; las variantes de historial aleatorio o enmascarado mitigan parcialmente este problema, pero no lo eliminan.
- Dominio estrecho: los adaptadores están especializados en estimación de progreso y selección de acciones de parcela; no deben emplearse como modelos de propósito general.
- Idiomas no especificados: se desconoce si las estimaciones y las salidas de acción funcionan correctamente fuera del idioma o los idiomas de entrenamiento.
- Tamaño del repositorio: 28,2 GB para 19 adaptadores LoRA de rango 32 es un volumen elevado; conviene verificar antes de la descarga qué componente ocupa la mayor parte del espacio.
- Descripción truncada: la entrada del adaptador `sft-full-chat-every-tool-50` aparece cortada en la model card, por lo que su comportamiento exacto no está completamente documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar
- Indice de checkpoints: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar/blob/main/checkpoint-index.json
- Manifiesto de exportacion: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar/blob/main/manifest.json
- Carpeta del adaptador de reloj dual: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar/tree/main/adapters/dual-clock-rl-08
- Carpeta del adaptador de RL de parcelas: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar/tree/main/adapters/parcel-rl-16
- Carpeta de la reconstruccion R3: https://huggingface.co/hanspeterlyngsoeraaschoujensen/inkling-agentic-progressbar/tree/main/adapters/r3-rebuilt-16m
