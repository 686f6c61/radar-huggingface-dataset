# kroonen-ai/kai-decider-30b-glimmer

## Resumen

kai-decider-30b-glimmer es un modelo de decisión desarrollado por kroonen-ai a partir de meta-models/Muse-Glimmer-30B mediante fine-tuning con LoRA y posterior fusión de los adaptadores. No es un modelo generativo al uso: lee un estado (texto o JSON) y una o varias preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extraída de la distribución del siguiente token sobre las etiquetas de las opciones, sin escribir texto. Está pensado para tareas de clasificación y enrutamiento con salida probabilística calibrada.

El modelo tiene 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) y se distribuye en formato safetensors con un repositorio de 59,6 GB. Se entrenó sobre 117.870 filas repartidas en seis familias de tareas y se publica bajo la licencia muse-spark-open. Está etiquetado como `text-classification` y `image-text-to-text`, aunque la documentación se centra en decisiones sobre estados de texto y JSON.

Su relevancia radica en la calibración: incorpora temperaturas por tipo de pregunta ajustadas en un split de calibración, con un error de calibración (ECE) de 0,0082 en el conjunto de test retenido. Está construido para la White Circle Halo Competition y requiere transformers 5.26 o superior para leer los ficheros `decision.json` y `decision_template.jinja`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tuning LoRA sobre Muse-Glimmer-30B, adaptadores fusionados) |
| Parámetros totales | 29.776.626.688 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; existe versión GGUF para Ollama y llama.cpp |
| Idiomas soportados | en |
| Licencia | muse-spark-open (license: other) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B en la revisión `1297fd7` y se ajusta con supervisión (SFT) con la pérdida calculada únicamente sobre el turno de respuesta. El fine-tuning emplea LoRA con r 64 y alpha 128 sobre las proyecciones de atención y MLP, 1 época con tasa de aprendizaje 0,0001 (coseno), secuencias empaquetadas de 8.192 tokens y recorte de gradiente a 1,0, ejecutado en 8 GPU B200. El adaptador se fusiona en los pesos base, por lo que el repositorio contiene el modelo completo.

Los datos de entrenamiento suman 117.870 filas en seis familias: typed_public (30.000), policy_verdict (23.999), tool_gating (23.998), routing (20.000), typed (13.879) y policy_severity (5.994). Cada etiqueta procede de la anotación gold de un dataset o de construcción (el código que genera la fila fija su etiqueta); ninguna es juicio de un modelo. El profesor (Muse Spark Open sobre Baseten) redacta el texto de los escenarios sintéticos según una especificación, y una segunda llamada descarta escenarios cuyo texto no coincide con la especificación. Se retuvieron 6.726 filas de test y 1.886 de calibración, divididas por grupo, con tipos de escenario e intenciones no vistos en entrenamiento.

La innovación principal es el mecanismo de decisión: las opciones se etiquetan de A a Z y luego de AA a ZZ, hasta 255 por pregunta, y las probabilidades se leen de la distribución del siguiente token sobre esas etiquetas. Las temperaturas de calibración por tipo de pregunta son 1,01 para `choice`, 0,856 para `noul` y 1,16 para `score`.

## Capacidades

- Decisiones tipadas: responde preguntas `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Entrada sobre estados de texto o JSON, con tablas de enrutamiento o políticas escritas dentro del propio estado.
- Policy verdicts: evaluar contenido bajo una política dada, con pares de intercambio de política.
- Tool gating: decidir si ejecutar, corregir o bloquear una llamada a herramienta propuesta, incluida la detección de instrucciones inyectadas en resultados de herramientas.
- Routing: enrutar un mensaje a un equipo o escalarlo, con aproximadamente un 10% de intenciones no vistas en entrenamiento.
- Severidad ordinal en una escala de niveles 2 a 10.
- Calibración probabilística con temperaturas ajustadas por tipo de pregunta.
- No genera texto: la salida es exclusivamente probabilística.
- Soporte multilingüe limitado al inglés (`en`).

## Casos de uso

- Triaje de facturas y alertas financieras: el modelo recibe un estado JSON con datos de la factura y devuelve la probabilidad de cada estado (pagada, vencida, borrador) y la urgencia esperada, lo que permite priorizar la cola de revisión con umbrales calibrados.
- Moderación de contenido bajo política: dado un texto y una política escrita en el estado, el modelo emite un veredicto (flagged o no) con probabilidad, útil para sistemas que cambian de política sin reentrenar.
- Control de llamadas a herramientas en agentes: antes de ejecutar una llamada propuesta por un LLM, el modelo puntúa si debe ejecutarse, corregirse o bloquearse, incluyendo la detección de instrucciones plantadas en resultados de herramientas.
- Enrutamiento de tickets de soporte: con la tabla de enrutamiento en el estado, el modelo asigna el mensaje a un equipo o lo escala, manteniendo robustez ante intenciones no vistas durante el entrenamiento.
- Puntuación de severidad en revisiones de contenido: sobre una escala ordinal de 2 a 10, el modelo devuelve la probabilidad de cada nivel y el valor esperado, adecuado para colas de revisión priorizadas.
- Gate de decisiones en pipelines de CI/CD: usar la salida probabilística como condición de aceptación o rechazo con umbral explícito, aprovechando la calibración para fijar el punto de corte.
- Extracción de decisiones estructuradas en back office: recasting de anotaciones de datasets públicos sobre estados de texto y JSON con hasta 255 opciones por pregunta.

## Benchmarks y rendimiento

Conjunto de test retenido (6.726 filas, en distribución): decision score 84,14, exactitud micro 88,4% y error de calibración (ECE) 0,0082.

| Benchmark | Ítems | Puntuación | Otras métricas | Posición |
|---|---:|---|---|---|
| Typed Decisions (test, zero-shot) | 2.000 decisiones | accuracy 0,711 | KL 0,379 · Brier 0,140 · ECE 0,040 | 26 de 46 |
| OpenDecisions (1.0.1) | 2.352 | Capability 73,9 | Intelligence 66,2 · Calibration 81,7 · TVD 0,234 | 19 de 26 |
| DecisionPivot (v1.1, core track) | 7.800 | pair accuracy 25,0 | accuracy 59,2 · level-3 pair 11,6 · auto at 5% 10,5 | no disponible (dato truncado en la información) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 29,8 mil millones de parámetros, en bfloat16 se sitúa en torno a 60 GB de pesos, y en cuantizaciones de 8 y 4 bits se reduce aproximadamente a la mitad y a un cuarto respectivamente.
- GPU recomendadas: el entrenamiento se realizó en 8 GPU B200; para inferencia se requiere hardware de clase profesional con memoria suficiente para el tamaño del modelo.
- ¿Cabe en GPU de consumo? No disponible en la información; con cuantización GGUF podría evaluarse en GPUs de consumo de gama alta, pero no se aportan cifras.
- Opciones de despliegue: pipeline `decision` de transformers 5.26 o superior con `dtype="bfloat16"` y `device_map="auto"`; `transformers serve` expone `POST /v1/systemone`; para Ollama y llama.cpp existe el repositorio GGUF rob-x-ai/kai-decider-30b-glimmer-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada; solo se conocen las posiciones relativas en las tablas publicadas de los benchmarks.

| Benchmark | Este modelo | Posición relativa |
|---|---|---|
| Typed Decisions | accuracy 0,711 | 26 de 46 |
| OpenDecisions | Capability 73,9 | 19 de 26 |
| DecisionPivot | pair accuracy 25,0 | no disponible |

No se han publicado comparativas directas con alternativas concretas en la información disponible.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza comportamiento en otros idiomas.
- No genera texto: cualquier caso de uso que requiera explicaciones o justificaciones textuales queda fuera de su alcance.
- El conjunto de test retenido es en distribución; los benchmarks públicos muestran un rendimiento notablemente inferior (por ejemplo, accuracy 0,711 en Typed Decisions frente a 88,4% en test interno).
- En DecisionPivot el rendimiento es bajo en precisión de pares (25,0) y en nivel-3 (11,6), lo que sugiere dificultades en comparaciones finas entre opciones.
- Riesgo de alucinación no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; las temperaturas se ajustaron en un split concreto.
- La licencia muse-spark-open es de tipo "other"; deben revisarse sus términos antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica poca validación externa.
- El límite de 255 opciones por pregunta y el etiquetado A-Z/AA-ZZ condicionan el diseño de las preguntas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/kroonen-ai/kai-decider-data
- Versión GGUF: https://huggingface.co/rob-x-ai/kai-decider-30b-glimmer-GGUF
- Repositorio Halo: https://github.com/whitecircle/halo
- Licencia: https://huggingface.co/kroonen-ai/kai-decider-30b-glimmer/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Benchmark Typed Decisions: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Benchmark OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions
- Benchmark DecisionPivot: https://huggingface.co/datasets/startlux-models/DecisionPivot
