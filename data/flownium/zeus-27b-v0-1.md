# Flownium/zeus-27B-v0.1

## Resumen

Zeus-27B-v0.1 es un modelo de decisión tipada desarrollado por Flownium, construido sobre el modelo base Qwen/Qwen3.8-27B-FP8 y el adaptador convaiinnovations/laya. No es un modelo de chat generalista al uso: está diseñado para seleccionar opciones, clasificar y enrutar decisiones estructuradas (selección de herramientas, triaje, elección simple y múltiple, puntuación ordinal), devolviendo una selección tipada en lugar de texto libre. Su pipeline declarado es image-text-to-text, aunque el uso principal documentado es la toma de decisiones sobre entradas textuales con reglas y hechos explícitos.

El modelo emplea una arquitectura transformer heredada de Qwen3.8-27B en formato FP8, con 27.781.427.952 parámetros totales (unos 27,8 mil millones) y un adaptador de decisión entrenado con Muon sobre datasets propios (zeus-dataset, zeus-30k-trace-dataset) y de terceros (LocalLLaMA/typed-decisions, Team-ACE/ToolACE). La licencia es Apache 2.0 y los pesos se distribuyen en safetensors dentro de un repositorio de 31,3 GB.

La relevancia de este lanzamiento radica en su enfoque: separar la decisión estructurada del texto generativo, con una compuerta (gate) de confianza y escalado automático para casos que el modelo no resuelve con fiabilidad. Los resultados publicados por el autor son modestos y transparentes (6/12 aciertos en una muestra ilustrativa), por lo que debe evaluarse como un experimento de investigación más que como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B-FP8) con adaptador de decisión Laya |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato base); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B-FP8, un transformer de aproximadamente 27,8 mil millones de parámetros en precisión FP8, y le añade un adaptador de decisión denominado Laya. La salida no es texto libre sino una selección tipada entre opciones proporcionadas, con una compuerta de confianza que acepta o escala la decisión. El entrenamiento del adaptador utiliza el optimizador Muon y combina datasets propios de trazas de decisión (zeus-dataset, zeus-30k-trace-dataset) con datos de selección de funciones (Team-ACE/ToolACE) y decisiones tipadas (LocalLLaMA/typed-decisions).

La model card documenta la distribución de datos de entrenamiento: aproximadamente 83% de elección simple, 10% de elección múltiple, 4% de puntuación y 3% de sí/no en extracciones ponderadas esperadas. Las 11.676 filas de elección múltiple provienen íntegramente de selección de siguiente función de ToolACE, y la puntuación dispone de 2.400 filas etiquetadas por profesor de cuatro familias de flujos de trabajo. El autor reconoce que estos formatos difieren de tareas generales de elegibilidad, planificación y rúbricas aritméticas explícitas, lo que apunta a un problema de generalización. La validación y selección de checkpoints no incluyó ejemplos de puntuación ni de sí/no, y el ajuste de la compuerta solo usó ejemplos de elección simple.

## Capacidades

- Selección de herramientas o acciones: elige una opción entre un conjunto de herramientas o acciones propuestas.
- Clasificación y triaje: asigna categorías a entradas con hechos y reglas suministrados.
- Decisiones de elección simple: selecciona una única opción entre varias, con confianza calibrada en este lanzamiento.
- Decisiones de elección múltiple: selecciona un conjunto de opciones válidas (con escalado automático en esta versión).
- Preguntas de sí/no y puntuación ordinal: responde decisiones binarias y asigna niveles ordinales (con escalado automático).
- Enrutamiento de decisiones con compuerta de confianza: acepta la selección o la escala a un mecanismo externo.
- Procesamiento image-text-to-text según el pipeline declarado, aunque no se detallan capacidades de visión en la información disponible.
- Soporte de tool calling implícito en su caso de uso principal (selección de funciones), sin ejecución real de herramientas.

## Casos de uso

- Selección de acciones en incidentes: dado un conjunto de evidencias y acciones de depuración candidatas, el modelo elige la acción más adecuada. Es el caso con mejores resultados publicados (3/3 aciertos en la muestra del autor).
- Triaje de soporte: clasifica tickets entrantes en categorías de prioridad o equipo. El autor reporta 2/3 aciertos y una clasificación de prioridad incorrecta aceptada por la compuerta, por lo que requiere supervisión.
- Enrutamiento de herramientas en agentes: selecciona la siguiente función a invocar en un pipeline de agente, aprovechando el entrenamiento sobre ToolACE.
- Decisiones de elegibilidad y recursos: evalúa si una solicitud cumple reglas suministradas (por ejemplo, pedidos elegibles o capacidad de trabajadores). Los resultados publicados muestran fallos en elección múltiple, por lo que debe usarse con escalado a revisión humana.
- Puntuación de cumplimiento documental: asigna una calificación ordinal según criterios explícitos. La dependencia del orden de opciones documentada limita su uso directo.
- Filtro previo en pipelines de decisión: actúa como primera etapa que acepta decisiones de alta confianza y escala el resto, reduciendo carga en un modelo mayor o en revisión humana.
- Clasificación de baja latencia: con tiempos de decisión medios de 117-186 ms en dos RTX 5090, puede integrarse en flujos interactivos donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica una muestra ilustrativa de doce tareas sintéticas, que él mismo califica como no representativa de la precisión general:

| Uso previsto | Aciertos | Decision media (ms) | Decision mediana (ms) | Aceptadas por compuerta | Escaladas |
|---|---:|---:|---:|---:|---:|
| Seleccion de herramienta o accion | 3/3 (100,0%) | 121,9 | 118,0 | 3 | 0 |
| Clasificacion y triaje | 2/3 (66,7%) | 119,1 | 115,7 | 3 | 0 |
| Decision eleccion simple y multiple | 0/3 (0,0%) | 386,2 | 179,3 | 0 | 3 |
| Si/no estructurado y puntuacion ordinal | 1/3 (33,3%) | 117,1 | 116,9 | 0 | 3 |
| Total doce muestras | 6/12 (50,0%) | 186,1 | 117,9 | 6 | 6 |

Entre las 6 selecciones aceptadas por la compuerta, 5/6 coincidieron con la referencia. Solo la confianza de elección simple está calibrada en este lanzamiento. Los tiempos se midieron con dos RTX 5090 sincronizadas, sin relleno, e incluyen codificación de entrada, transferencias, prefill de Qwen, cabeza Laya, compuerta y conversión de resultado; excluyen carga del modelo (25,5 s) y un calentamiento no puntuado (10,81 s).

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 27,8 mil millones de parámetros en FP8, se requiere aproximadamente 28 GB solo para pesos, más overhead de activaciones y contexto; en la práctica, más de 30 GB.
- GPU recomendadas: el autor ejecutó el modelo en dos RTX 5090; también cabría en A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- GPU de consumo: una única RTX 5090 (32 GB) podría alojar los pesos FP8, pero el autor usó dos, lo que sugiere que una sola no basta con overhead. No se documentan cuantizaciones GGUF para reducir requisitos.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: tiempos de decisión de 117-186 ms de media según el tipo de tarea, medidos en dos RTX 5090. No se publica throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para Zeus-27B-v0.1 frente a alternativas. La siguiente tabla recoge solo lo que puede afirmarse con la información disponible:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zeus-27B-v0.1 | 27,8 mil millones | no disponible | Apache 2.0 | Decision tipada sobre Qwen3.8-27B-FP8 |
| Qwen/Qwen3.8-27B-FP8 (base) | ~27,8 mil millones | no disponible | no disponible en la informacion | Modelo generativo generalista |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible en la informacion | Adaptador de decision |

El autor menciona una comparación académica Qwen-Zeus cuyos resultados y limitaciones quedan documentados en la model card, pero no se incluyen cifras en la información proporcionada.

## Limitaciones y advertencias

- Fiabilidad limitada: 6/12 aciertos en la muestra ilustrativa del propio autor; no es un benchmark y no garantiza precisión general.
- Elección múltiple deficiente: la cabeza clasifica opciones inválidas por encima de las válidas (94,2% y 94,6% para opciones no elegibles frente a 83,9% para una elegible); ningún umbral monotónico recupera el conjunto correcto.
- Sensibilidad al orden de opciones: la puntuación ordinal depende del orden presentado pese a hechos idénticos; el orden ascendente y descendente producen resultados distintos.
- Cobertura de entrenamiento sesgada: 83% elección simple; toda la elección múltiple proviene de ToolACE; validación y calibración de la compuerta sin ejemplos de puntuación ni sí/no.
- Confianza calibrada solo para elección simple; elección múltiple, sí/no y puntuación escalan automáticamente.
- No ejecuta herramientas reales: seleccionar correctamente una herramienta propuesta no demuestra ejecución exitosa.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación.
- Idiomas soportados no disponibles; no se garantiza rendimiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y los fallos documentados desaconsejan su uso en producción sin supervisión y escalado.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión ni su evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Flownium/zeus-27B-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Adaptador base: https://huggingface.co/convaiinnovations/laya
- Dataset zeus-dataset: https://huggingface.co/datasets/Flownium/zeus-dataset
- Dataset zeus-30k-trace-dataset: https://huggingface.co/datasets/Flownium/zeus-30k-trace-dataset
- Dataset typed-decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Ejemplos de uso previsto: https://huggingface.co/Flownium/zeus-27B-v0.1/tree/main/examples/intended-use-2026-10-10
