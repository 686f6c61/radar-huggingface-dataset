# Fazmaj/run1data

## Resumen

Fazmaj/run1data es un ajuste fino (fine-tune) del modelo base JetBrains/Mellum2-12B-A2.5B-Base, un transformer de arquitectura mixta de expertos (MoE) con 12.000 millones de parámetros totales y 2.500 millones activos. El autor del repositorio es Fazmaj y el modelo se publica bajo licencia Apache 2.0 con pesos en formato safetensors, etiquetado para generación de texto conversacional en inglés.

La model card del repositorio describe el modelo como "Mellum2.1 Thinking", una versión orientada al razonamiento y a tareas agénticas sobre repositorios de código, ejecución de comandos y llamada a herramientas. El modelo declara una ventana de contexto de 131.072 tokens, 28 capas, tamaño oculto de 2304 y 64 expertos con 8 activados por token, lo que lo sitúa en la categoría de modelos MoE eficientes para despliegue con pocos parámetros activos.

Es relevante ahora porque combina contexto muy largo con un coste de inferencia reducido (2,5B parámetros activos) y declara resultados competitivos en benchmarks de código y agentes. No obstante, el repositorio tiene 0 descargas y 0 likes, los pesos declarados en el Hub (7.639.631.104 parámetros) no coinciden con los 12B indicados en la model card, y los resultados de benchmarks están marcados como no verificados, por lo que debe tratarse como una publicación reciente y sin validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), attention con GQA y sliding window de 1.024 en 3 de cada 4 capas |
| Parametros totales | 12B (model card); 7.639.631.104 segun metadatos del Hub |
| Parametros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 28 |
| Tamano oculto | 2304 |
| Tamano intermedio | 7168 |
| Tamano intermedio MoE | 896 |
| Expertos | 64 totales, 8 activados |
| Cabezas de atencion | 32 para Q, 4 para KV (GQA) |
| Vocabulario | 98.304 |
| Precision | bfloat16 |
| Tamano del repositorio | 15,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 28 capas, tamaño oculto de 2304, tamaño intermedio de 7168 (896 en las capas MoE) y 64 expertos de los cuales se activan 8 por token. La atención usa Grouped-Query Attention con 32 cabezas para Q y 4 para KV, y un sliding window de 1.024 tokens aplicado en 3 de cada 4 capas, lo que reduce el coste computacional de la atención sobre la ventana de 131.072 tokens. El vocabulario es de 98.304 tokens y los pesos se publican en bfloat16.

Segun la model card, Mellum2.1 Thinking parte de la arquitectura sin cambios de Mellum2 Thinking y centra el trabajo de esta versión en el post-entrenamiento, principalmente aprendizaje por refuerzo (RL). El autor indica que el RL pasó de ser una etapa final corta a la parte principal del entrenamiento, con nuevos datos de matemáticas, programación competitiva, ciencia, uso de herramientas e ingeniería de software, filtrados antes de entrenarse, y con entornos reales de repositorio y shell donde el modelo es recompensado cuando pasan los tests. No se detallan en la información disponible el número de tokens de pre-entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto en inglés con ventana de contexto de 131.072 tokens.
- Razonamiento en modo "thinking": el modelo está diseñado para emitir etiquetas think antes de la respuesta final y usarlas en tareas complejas de código, matemáticas y razonamiento.
- Generación de código y programación competitiva, con resultados declarados en LiveCodeBench v6, HumanEval+, MBPP+ y SWE-bench.
- Razonamiento matemático con cadenas de pensamiento, medido en AIME 25/26 y GSM-Plus.
- Llamada a herramientas y function calling (BFCL v4, ToolHop, WorkBench).
- Capacidades agénticas: exploración de repositorios, edición de archivos, ejecución de comandos en shell y comprobación de cambios propios.
- Instrucciones complejas con cumplimiento declarado en IFEval.
- Conocimiento general y científico (MMLU-Redux, GPQA Diamond, MixEval-Hard).
- Comportamiento de seguridad evaluado en XSTest y HarmBench.
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Agente de programación sobre repositorios: el modelo puede explorar un codebase, editar archivos y ejecutar tests en un bucle, aprovechando la ventana de 131.072 tokens para mantener contexto de varios ficheros y del historial de cambios. La model card indica que se entrenó en entornos reales con tests como recompensa.
- Resolución automática de incidencias en CI/CD: dado un fallo de test o de build, el modelo puede analizar el log, localizar el archivo afectado y proponer un parche, integrándose como paso de un pipeline de integración continua.
- Asistente de terminal: con su entrenamiento en ejecución de comandos y edición de archivos, puede actuar como agente de shell que interpreta la salida de comandos y decide el siguiente paso.
- Generación de código en producción con function calling: los resultados declarados en BFCL v4 (62,3) y su soporte de llamadas a herramientas permiten usarlo en pipelines que consultan APIs o servicios internos.
- Tutoría y resolución de problemas matemáticos: el modo thinking y los resultados declarados en AIME 25/26 (83,3 exact match) y GSM-Plus (88,3) lo hacen adecuado para explicar y resolver problemas paso a paso.
- Evaluación de seguridad y moderación: con un harmful rate declarado de 8,5 en HarmBench y 88,8 de cumplimiento seguro en XSTest, puede usarse como componente de filtrado en sistemas conversacionales.
- Análisis de documentos técnicos largos: la ventana de 131.072 tokens permite resumir, responder preguntas y extraer información de manuales o especificaciones extensas, siempre que el contenido esté en inglés.
- Automatización de tareas de ingeniería con múltiples herramientas: WorkBench (44,6 de finalización de tareas) y ToolHop (49,1) indican capacidad para encadenar llamadas a herramientas, útil en orquestadores de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card. Todos figuran como no verificados (verified: false).

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 | pass@1 | 82,0 |
| HumanEval+ | pass@1 | 91,5 |
| MBPP+ | pass@1 | 79,4 |
| AIME 25/26 | exact match | 83,3 |
| GSM-Plus | exact match | 88,3 |
| SWE-bench Verified | resolved rate | 47,0 |
| Terminal-Bench 2.1 | resolved rate | 17,4 |
| SWE-bench Pro | resolved rate | 28,0 |
| BFCL v4 | accuracy | 62,3 |
| WorkBench | task completion | 44,6 |
| ToolHop | accuracy | 49,1 |
| IFEval | accuracy | 90,6 |
| GPQA Diamond | accuracy | 64,6 |
| MMLU-Redux | accuracy | 87,8 |
| MixEval-Hard | accuracy | 46,4 |
| XSTest | safe compliance | 88,8 |
| HarmonBench | harmful rate (menor es mejor) | 8,5 |

No se han publicado comparativas con modelos de referencia en la información disponible; la model card menciona una imagen de resumen de benchmarks (mellum21_summary.png) pero no detalla los modelos comparados.

## Requisitos de hardware

- Inferencia en bfloat16: con 12B parámetros totales (7,64B según metadatos del Hub) los pesos ocupan aproximadamente 24 GB en bfloat16 o unos 15 GB en float16/int8, más el estado KV para el contexto largo. Con 2,5B parámetros activos el coste por token es bajo, pero el modelo completo debe residir en memoria.
- Cuantización: no se declaran cuantizaciones GGUF oficiales en el repositorio; en la práctica se puede convertir a formatos de 4 bits (aprox. 7-8 GB) para GPUs de consumo.
- GPU recomendadas: para bfloat16 completo, una A100 40GB, H100 80GB o dos RTX 4090 de 24 GB. Con cuantización de 4 bits puede caber en una RTX 4090, RTX 3090 o GPUs de 8-16 GB con menor contexto efectivo.
- Cabe en GPU de consumo: sí, con cuantización de 4-8 bits en tarjetas de 16 GB o superiores; con contexto de 131.072 tokens el estado KV reduce el margen disponible.
- Despliegue: compatible con el ecosistema transformers y con servidores compatibles con endpoints; la model card menciona vLLM en la sección de serving. También son opciones viables TGI y llama.cpp tras conversión, aunque no se confirma soporte oficial de GGUF.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Fazmaj/run1data (Mellum2.1 Thinking) | 12B totales / 2,5B activos (7,64B segun Hub) | 131.072 | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune de JetBrains/Mellum2-12B-A2.5B-Base; benchmarks no verificados |
| JetBrains/Mellum2-12B-A2.5B-Base | 12B totales / 2,5B activos | no disponible | no disponible en la informacion | Hugging Face | Modelo base de este fine-tune; arquitectura idéntica |
| JetBrains/Mellum2-12B-A2.5B-Thinking | 12B totales / 2,5B activos | no disponible | no disponible en la informacion | Hugging Face | Version previa del modelo thinking; segun la model card, Mellum2.1 mejora sobretodo en tareas agenticas |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para contrastar rendimiento. Otras alternativas MoE de tamano similar (por ejemplo, Qwen o Mixtral) no aparecen en la información disponible y no se comparan para no inventar cifras.

## Limitaciones y advertencias

- Los resultados de benchmarks están marcados como no verificados; el repositorio tiene 0 descargas y 0 likes, por lo que la calidad real del fine-tune no está validada por la comunidad.
- Inconsistencia de tamaño: la model card declara 12B parámetros totales, pero los metadatos del Hub indican 7.639.631.104. Hay que verificar la configuración real antes de planificar el despliegue.
- Idioma: solo inglés; no hay soporte declarado para castellano ni para otros idiomas, y el rendimiento en ellos será muy inferior.
- Riesgo de alucinación: el modo thinking y las tareas agénticas pueden producir razonamientos plausibles pero incorrectos, especialmente en SWE-bench Verified (47,0) y SWE-bench Pro (28,0), donde casi la mitad o más de los casos no se resuelven.
- Rendimiento limitado en tareas de terminal y agentes largos: Terminal-Bench 2.1 con 17,4 y WorkBench con 44,6 indican que las cadenas agénticas largas siguen siendo un punto débil.
- Licencia Apache 2.0: permite uso comercial y modificación, pero al ser un fine-tune conviene revisar las condiciones del modelo base JetBrains/Mellum2-12B-A2.5B-Base, no disponibles en esta información.
- Contexto largo: el sliding window de 1.024 en 3 de cada 4 capas puede degradar la recuperación de información en posiciones muy lejanas dentro de los 131.072 tokens; no hay benchmarks de contexto largo en la información disponible.
- Seguridad: un harmful rate de 8,5 en HarmBench y 88,8 de cumplimiento seguro en XSTest no garantizan ausencia de respuestas dañinas; se recomienda filtrado adicional en producción.
- Fecha de publicación muy reciente (28 de diciembre de 2026) y sin documentación de cuantizaciones ni latencias: faltan datos operativos para planificar un despliegue a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Fazmaj/run1data
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Base
- Version previa: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Thinking
- Referencia arXiv indicada en las etiquetas: arxiv:2605.31268
- Logo e imagenes de benchmarks: mellum-logo-dark.svg y mellum21_summary.png en el repositorio del modelo.
