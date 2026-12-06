# DreamBlooms/JAD-S1-7B-A1B-v0.3

## Resumen

JAD-S1-7B-A1B-v0.3 es un adaptador LoRA publicado por DreamBlooms sobre el modelo base `inclusionAI/LLaDA-MoE-7B-A1B-Instruct`, un transformer de difusión de tipo MoE con 7B parámetros totales y 1B activos. El adaptador transforma el modelo base en un clasificador de decisión de opción múltiple: dado un estado, una pregunta y una lista de opciones etiquetadas de la A a la Z, realiza una única pasada forward con una máscara en el slot del asistente y devuelve una distribución normalizada de probabilidad sobre las etiquetas disponibles, sin generar texto ni requerir parseo de la salida.

La propuesta es relevante porque evita el coste y la fragilidad de la generación libre en tareas de decisión: la respuesta es directamente la letra de mayor probabilidad, con calibración por temperatura (T = 1.33) que reduce el error de calibración esperado de 0.047 a 0.016. El adaptador tiene solo 311 MB (LoRA con r=8, alpha=16 sobre q/k/v/o/gate/up/down) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial tanto del adaptador como del código y la documentación.

Esta versión v0.3 está marcada como superada por v0.5 en la propia model card, y se mantiene por referencia. Aun así, sus cifras son sustanciales: 195/231 (84.4%) en JevBench v1.2.2, frente a 155/231 (67.1%) del modelo base, con una mejora concentrada en el tramo difícil (de 40.5% a 69.4%). El contexto recomendado es de 4.096 tokens, ampliable a 8.192.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (LLaDA) con mezcla de expertos (MoE) sobre el modelo base; adaptador LoRA |
| Parametros totales | 7B (modelo base); adaptador LoRA de 311 MB |
| Parametros activos | 1B (modelo base MoE) |
| Longitud de contexto | 4.096 tokens recomendado; hasta 8.192 soportado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 (adaptador, código y documentación) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base no se incluye en el repositorio |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `inclusionAI/LLaDA-MoE-7B-A1B-Instruct`, un modelo de difusión de lenguaje (dLLM) con arquitectura MoE de 7B parámetros totales y 1B activos. La innovación central del adaptador es el mecanismo de lectura *one-step restricted-label*: se inserta una única máscara en el slot del asistente y, en una sola pasada forward, se obtiene la distribución sobre las etiquetas de opción efectivamente ofrecidas por la tarea (de 2 a 26 opciones, etiquetas A–Z, con 6 recomendadas). No hay generación autoregresiva ni decodificación especulativa: la decisión es directa.

El adaptador LoRA usa r=8, alpha=16 y afecta a las proyecciones q/k/v/o/gate/up/down. Según la model card, se entrenó con datos públicos de licencia abierta y datos sintéticos generados para el proyecto, sin datos de uso no comercial o solo de investigación. La calibración de probabilidades se realiza con una temperatura única ajustada sobre datos held-out (T = 1.33), que no altera la letra elegida, solo la confianza reportada. El repositorio incluye `inference.py`, una implementación de referencia autocontenida que además reconstruye el rotary embedding del modelo base en el dispositivo destino por compatibilidad con versiones de transformers.

## Capacidades

- Decisión de opción múltiple en una sola pasada forward, con distribución de probabilidad normalizada sobre las etiquetas de opción.
- Manejo de entre 2 y 26 opciones por tarea (etiquetas A–Z), con 6 opciones recomendadas.
- Soporte de tareas de decisión definidas por un estado (`state`), una pregunta y una lista de opciones etiquetadas.
- Ruta entrenada de verificación de afirmaciones (*claim verification*) manteniendo licencia Apache-2.0.
- Capacidades multilingües limitadas a inglés y chino.
- Integración estándar con PEFT (`PeftModel.from_pretrained`) y con el script `inference.py` del repositorio.
- Calibración de confianza mediante temperatura ajustada (T = 1.33).
- No genera texto libre: la salida es una etiqueta de opción, lo que elimina el parseo de respuestas.

## Casos de uso

- Enrutamiento de decisiones en pipelines de agentes: dado un estado del entorno y un conjunto de acciones posibles, el modelo devuelve directamente la acción de mayor probabilidad, sin necesidad de parsear texto generado, lo que simplifica la integración en bucles de control.
- Clasificación de intenciones en atención al cliente: con un estado conversacional y opciones de intención predefinidas, el adaptador selecciona la categoría en una sola pasada, aprovechando el contexto de 4.096 tokens para conversaciones multi-turno.
- Verificación de afirmaciones en pipelines de moderación o fact-checking: la ruta de *claim verification* entrenada permite clasificar afirmaciones contra opciones de veredicto con confianza calibrada.
- Evaluación automática de sistemas: uso como juez de opción múltiple en suites de evaluación tipo JevBench, donde el formato restringido evita la variabilidad de los jueces generativos.
- Triaje de tickets o incidencias: con opciones de prioridad o categoría, el modelo asigna la etiqueta de mayor probabilidad en un único forward, adecuado para volúmenes altos con latencia baja.
- Selección de respuesta en sistemas de preguntas y respuestas: dado un contexto y varias respuestas candidatas, el adaptador elige la más probable sin generar texto adicional.
- Decisión en entornos simulados o juegos de texto: con opciones de acción etiquetadas, el modelo actúa como política de selección discreta en una sola pasada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JevBench v1.2.2 (231 tareas de decisión de opción múltiple), con el mismo harness, lectura *one-step restricted-label* y contexto de 4.096 tokens:

| Modelo | easy | original | hard | all |
|---|---:|---:|---:|---:|
| Base (LLaDA-MoE-7B-A1B-Instruct) | 48/48 | 62/72 | 45/111 | 155/231 (67.1%) |
| JAD-S1 Early Preview | 48/48 | 67/72 | 60/111 | 175/231 (75.8%) |
| JAD-S1 v0.3 (este adaptador) | 48/48 | 70/72 | 77/111 | 195/231 (84.4%) |

Intervalo de confianza del 95% para 195/231: 79.2%–88.5%. El adaptador reduce el 49% de los errores del modelo base (de 76 a 39 respuestas incorrectas) y eleva el tramo difícil del 40.5% al 69.4%.

Puntos de referencia públicos sobre las mismas 231 tareas (según cada proyecto o el índice Open-Jev; protocolo distinto, con límite de 16.384 tokens):

| Modelo | all (231) |
|---|---:|
| GPT-5.6 Luna (none) | 206/231 (89.2%) |
| Jev 1.13.0 | 200/231 (86.6%) |
| Open-Jev 27B v1.1 | 197/231 (85.3%) |
| CLEF Flash | 191/231 (82.7%) |
| Open-Jev-9B | 179/231 (77.5%) |
| Dohnuts-0.1.0-0.8B | 152/231 (65.8%) |
| Laya Vision | 111/231 (48.1%) |
| Laya multilingual | 110/231 (47.6%) |

Otros resultados reportados en la model card: Kev con 75.44% por decisión (75.8% con pesos iguales) y VitaminC-dev con 83.1%. La sección de benchmarks externos de la model card está truncada en la información disponible.

## Requisitos de hardware

- El adaptador pesa 311 MB; el modelo base de 7B parámetros debe descargarse por separado.
- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; depende de la cuantización del modelo base y del contexto (4.096 tokens recomendado, 8.192 máximo).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; depende de la cuantización aplicada al modelo base.
- Opciones de despliegue: PEFT con transformers (`PeftModel.from_pretrained`), `inference.py` del repositorio, y `attn_implementation="sdpa"` en la carga del modelo base.
- Latencia y throughput: no disponible. La ventaja estructural es que la decisión requiere una sola pasada forward sin generación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench v1.2.2 (231) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JAD-S1-7B-A1B-v0.3 | 7B totales / 1B activos (base) + LoRA 311 MB | 4.096 (hasta 8.192) | 195/231 (84.4%) | Apache-2.0 | Hugging Face (adaptador; base aparte) |
| Open-Jev 27B v1.1 | 27B | no disponible | 197/231 (85.3%) | no disponible | no disponible |
| Open-Jev-9B | 9B | no disponible | 179/231 (77.5%) | no disponible | no disponible |
| Jev 1.13.0 | no disponible | no disponible | 200/231 (86.6%) | no disponible | no disponible |
| GPT-5.6 Luna (none) | no disponible (propietario) | no disponible | 206/231 (89.2%) | propietaria | API |

## Limitaciones y advertencias

- Versión superada: la propia model card indica que v0.5 es la versión actual, más equilibrada entre suites, formas de tarea e idiomas; este repositorio se mantiene solo como referencia.
- Solo inglés y chino: no hay soporte declarado para castellano ni otros idiomas.
- El adaptador no incluye los pesos del modelo base; es necesario descargar `inclusionAI/LLaDA-MoE-7B-A1B-Instruct` por separado.
- Para reproducir exactamente las puntuaciones publicadas hay que usar `inference.py`, que reconstruye el rotary embedding del modelo base en el dispositivo destino; sin ese paso algunas decisiones ajustadas pueden cambiar.
- La lectura está restringida a etiquetas de opción: el modelo no genera texto libre y no sirve para tareas generativas.
- El contexto recomendado es de 4.096 tokens; por encima hay que activar `--max-seq-len 8192`.
- La calibración de confianza se ajustó con una temperatura única (T = 1.33) sobre datos held-out; puede no transferirse a dominios muy distintos.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser una clasificación restringida, el riesgo se manifiesta como elección de una opción incorrecta, no como texto inventado.
- Los benchmarks de referencia de otros modelos usan protocolos distintos (16.384 tokens, vectores de probabilidad verbalizados), por lo que no son estrictamente comparables con la lectura de una sola pasada.
- La sección de benchmarks externos de la model card está truncada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.3
- Versión actual (v0.5): https://huggingface.co/DreamBlooms/JAD-S1-7B-A1B-v0.5
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- README en chino: README.zh.md (en el repositorio del modelo)
