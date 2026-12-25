# mradermacher/Dragan-4B-Croatian-Qwen3.5-i1-GGUF

## Resumen

Dragan-4B-Croatian-Qwen3.5-i1-GGUF es la recopilación de cuantizaciones GGUF generadas por mradermacher a partir del modelo base xtools-at/Dragan-4B-Croatian-Qwen3.5, un modelo de aproximadamente 4.000 millones de parámetros ajustado mediante SFT para razonamiento, programación y uso de herramientas en croata (hr), con soporte adicional de inglés, chino, español, ruso y japonés. La model card lo describe como un modelo de visión.

La relevancia de esta ficha reside en que pone a disposición de equipos con hardware modesto un modelo afinado específicamente para croata con trazas de razonamiento (etiquetas think), capacidad de tool calling y un ajuste denominado "uncensored/decensored/heretic" en las etiquetas del repositorio. Las cuantizaciones con imatrix permiten ejecutar el modelo en GPU de consumo mediante llama.cpp u Ollama, aunque parte de los metadatos de esta ficha están incompletos: el tamaño del repositorio figura como 0.0 GB y el número de parámetros reportado en los metadatos del Hub es inconsistente con la denominación "4B".

Conviene señalar desde el principio que la página analizada no incluye tabla de cuantizaciones descargables (solo el fichero imatrix), ni datos de benchmarks, ni longitud de contexto declarada; todos esos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen 3.5 (según etiquetas del repo; detalle de capas y atención no disponible) |
| Parametros totales | No disponible de forma fiable: la denominación del modelo indica 4B; los metadatos del Hub reportan 1.613.456 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones ponderadas/imatrix. La model card lista como tipos disponibles: Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL |
| Idiomas soportados | Croata (hr), inglés (en), chino (zh), español (es), ruso (ru), japonés (ja) |
| Licencia | other (no se especifican términos en la información disponible) |
| Formato de pesos | GGUF (safetensors disponible en el repositorio base xtools-at/Dragan-4B-Croatian-Qwen3.5) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre una base Qwen 3.5, según las etiquetas `qwen3_5`, `qwen3.5` y `sft` del repositorio. No se documenta en la información disponible el número de capas, el mecanismo de atención ni la ventana de contexto nativa. La model card califica el modelo como "vision model", lo que sugiere capacidad de entrada de imágenes, pero los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estáticas (Dragan-4B-Croatian-Qwen3.5-GGUF) y no en este de imatrix.

El entrenamiento combina nueve conjuntos de datos, según los metadatos: trazas sintéticas de razonamiento en croata (Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x), datos sintéticos en croata de croguana (hy4-croatian-synthetic-v1), instrucciones de Wikipedia en croata (hr-wiki-instruct), chat de reconocimiento de entidades (hr-ner-chat) y aritmética (hr-arithmetic), junto con destilaciones y trazas de agentes en inglés: DeepSeek-V4-Distill-8000x, trazas de Claude Opus 4.6 y 4.7 (TraceInversion) y lambda/hermes-agent-reasoning-traces. No se indica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El modelo emplea un modo de razonamiento con etiquetas think, inferido de las categorías `reasoning` y del origen en trazas de razonamiento de los datasets.

## Capacidades

- Generación de texto conversacional multilingüe, con foco en croata y cobertura declarada de inglés, chino, español, ruso y japonés.
- Razonamiento explícito en modo "thinking" mediante etiquetas think.
- Programación: las etiquetas del repositorio incluyen `coding`.
- Uso de herramientas y function calling: etiquetas `tool-use` y datos de trazas de agentes (lambda/hermes-agent-reasoning-traces).
- Razonamiento de varios pasos orientado a agentes, derivado de las trazas destiladas de Claude Opus y DeepSeek V4.
- Capacidad de visión anunciada de forma indirecta ("This is a vision model"), sujeta a la disponibilidad de ficheros mmproj en el repositorio estático.
- Aritmética supervisada con datos específicos (croguana/hr-arithmetic) y reconocimiento de entidades en croata (croguana/hr-ner-chat).
- Ajuste sin censura ni rechazo declarado en etiquetas (`uncensored`, `decensored`, `heretic`), es decir, menor propensión a negativas restrictivas.

## Casos de uso

- Atención al cliente en croata: modelo de 4B ajustado con datos conversacionales en croata (hr-wiki-instruct, synthetic-v1) que puede gestionar diálogos multi-turno en local; la ventana de contexto no está documentada y debe verificarse antes de desplegar.
- Asistente de desarrollo con tool calling: integrable en pipelines que requieran llamadas a funciones (por ejemplo, consultas a APIs internas) aprovechando las trazas de agentes del dataset de entrenamiento y la etiqueta `tool-use`.
- Procesamiento de textos legales o administrativos en croata con extracción de entidades: el ajuste sobre hr-ner-chat lo hace adecuado para tareas de NER en ese idioma, aunque sin benchmarks publicados conviene evaluarlo con un conjunto propio antes de producción.
- Razonamiento matemático asistido en croata: los datos de hr-arithmetic permiten tareas de cálculo guiado y explicación paso a paso, con etiquetas think para exponer el razonamiento.
- Despliegue local en entornos con privacidad estricta: al ser GGUF cuantizable a Q4_K_M o inferiores, puede ejecutarse sin conexión en portátiles o estaciones con GPU de 8-12 GB, evitando enviar datos a servicios en la nube.
- Generación de código en un contexto multilingüe: útil para equipos que trabajan en croata y necesitan asistencia de código con explicaciones en su idioma, si bien se recomienda compararlo con modelos de código especializados porque no hay benchmarks de HumanEval.
- Traducción o adaptación de contenidos entre croata e inglés/español: el soporte multilingüe declarado lo permite como uso secundario, con calidad no verificada por falta de métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no hay datos publicados. Para un modelo de ~4B parámetros en GGUF, las cifras orientativas serían aproximadamente 8-9 GB en FP16, 4-5 GB en Q8, 2,5-3 GB en Q4_K_M y 1,5-2 GB en Q3 o IQ3, aunque estas cifras no provienen de la model card y deben validarse en el repositorio base.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, una RTX 4090 (24 GB) o una A100 (40/80 GB) permitirían ejecutar cuantizaciones altas con margen amplio.
- GPU de consumo: probablemente cabe en tarjetas de 6-12 GB en cuantizaciones Q4 o menores, sujeto a verificación con el modelo real.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. Las cuantizaciones son ponderadas con imatrix, lo que favorece la compatibilidad con llama.cpp reciente. vLLM y TGI no están documentados para este repositorio GGUF concreto.
- Latencia y throughput: no disponibles. La model card menciona la posibilidad de concatenar ficheros multiparte, lo que sugiere que algunos tamaños podrían dividirse, aunque la tabla de cuantizaciones no lista ficheros descargables en esta página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dragan-4B-Croatian-Qwen3.5-i1-GGUF (este) | ~4B (denominación; metadatos inconsistentes) | No disponible | Sin benchmarks publicados | other | GGUF con imatrix en HF; base safetensors en xtools-at |
| xtools-at/Dragan-4B-Croatian-Qwen3.5 | ~4B | No disponible | Sin benchmarks publicados | other | Modelo base sin cuantizar |
| mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF | ~4B | No disponible | Sin benchmarks publicados | other | Cuantizaciones estáticas; aloja mmproj de visión |
| Qwen 3.5 (modelo original) | Familia no detallada | No disponible | No disponible | Licencia de Qwen (no verificada aquí) | Repositorio de Qwen en HF (no enlazado en la información) |

## Limitaciones y advertencias

- Licencia "other": no se detallan condiciones en la información proporcionada, por lo que el uso comercial debe revisarse antes de desplegar; en particular, las restricciones del modelo base Qwen 3.5 y de los datasets destilados de Claude Opus y DeepSeek V4 pueden aplicar.
- Inconsistencia en los metadatos: el Hub reporta 1.613.456 parámetros y un tamaño de repositorio de 0.0 GB, incompatibles con un modelo de ~4B; conviene verificar los ficheros antes de integrar.
- Riesgo de alucinación: no hay evaluaciones publicadas; un modelo SFT de 4B con datos sintéticos y destilados tiende a producir contenido fluido pero no siempre verificable.
- Censura reducida declarada (`uncensored`, `decensored`, `heretic`): menor rechazo a peticiones sensibles, lo que exige filtros o supervisión en aplicaciones orientadas al público.
- Cobertura lingüística: el foco está en croata; el soporte de español, ruso, chino y japonés es declarado pero sin evaluación publicada, y la calidad puede ser desigual.
- Visión no verificable en este repositorio: los ficheros mmproj, si existen, están en el repositorio estático, no aquí.
- Origen en trazas de modelos propietarios destinadas a destilación: revisar implicaciones de licencia y de política de uso.
- Datos de entrenamiento en su mayoría sintéticos o generados por LLM: riesgo de propagación de sesgos y errores sistemáticos no medidos.

## Enlaces

- Repositorio GGUF (imatrix): https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-i1-GGUF
- Modelo base: https://huggingface.co/xtools-at/Dragan-4B-Croatian-Qwen3.5
- Cuantizaciones estáticas y mmproj (si aplica): https://huggingface.co/mradermacher/Dragan-4B-Croatian-Qwen3.5-GGUF
- Visión general de cuantizaciones de mradermacher: https://hf.tst.eu/model#Dragan-4B-Croatian-Qwen3.5-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantización: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Datasets citados: xtools-at/Dragan-HR-Croatian-Synthetic-Reasoning-Gemini4-Neon-2200x, croguana/hy4-croatian-synthetic-v1, croguana/hr-wiki-instruct, croguana/hr-ner-chat, croguana/hr-arithmetic, Jackrong/DeepSeek-V4-Distill-8000x, Jackrong/Claude-opus-4.6-TraceInversion-9000x, Jackrong/Claude-opus-4.7-TraceInversion-5000x, lambda/hermes-agent-reasoning-traces (todos en https://huggingface.co/datasets/)
