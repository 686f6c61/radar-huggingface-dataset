# lopentu/MoritzLaurer-mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-DottedWSD

## Resumen

MoritzLaurer-mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-DottedWSD es un modelo de clasificación de texto obtenido mediante ajuste fino supervisado del modelo multilingüe de inferencia de lenguaje natural (NLI) de MoritzLaurer, que a su vez se basa en la arquitectura DeBERTa-v3-base. Lo publica el usuario lopentu (vinculado al proyecto CwnSenseTagger) y su propósito concreto es la desambiguación de sentidos dentro de Chinese Wordnet (CWN) para mandarín de Taiwán, incluyendo la asignación de tipos de polisemia regular (denominados "dot") a nombres propios.

El modelo no es un generador de texto ni un LLM conversacional: es un clasificador encoder-only de 278 millones de parámetros que, dado un token en contexto, predice su sentido CWN o su tipo de polisemia regular. Se integra en la librería CwnSenseTagger 1.0 o superior, que gestiona la segmentación y el etiquetado morfosintáctico previos (por ejemplo, mediante CKIP) y consulta al modelo para resolver el sentido.

Su relevancia es acotada pero específica: cubre una tarea lingüística de nicho (word sense disambiguation con WordNet chino) con una precisión declarada del 94,87 % en el conjunto de evaluación, y se distribuye con licencia MIT, lo que facilita su uso en investigación y en pipelines de procesamiento de lenguaje natural en chino. No dispone de model card descriptiva más allá de los hiperparámetros de entrenamiento ni de datos publicados sobre composición del corpus.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder-only, clasificación de tokens) |
| Parámetros totales | 278.810.882 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo ocupa 1,7 GB) |
| Idiomas soportados | no disponible (el modelo base es multilingüe; el ajuste fino se orienta a mandarín de Taiwán) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, un DeBERTa-v3-base multilingüe preentrenado con objetivos NLI sobre aproximadamente 2,7 millones de pares. Sobre esa base se realizó un ajuste fino supervisado para la tarea de desambiguación de sentidos CWN y etiquetado de polisemia regular en nombres propios. La arquitectura es un transformer encoder-only con cabeza de clasificación de tokens, no un modelo generativo.

Los hiperparámetros de entrenamiento documentados son: learning rate 5e-05, batch size de entrenamiento 32 con 16 pasos de acumulación (batch efectivo 512), 3 épocas, optimizador adamw_8bit con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 10 % y semilla 42. El conjunto de datos de entrenamiento no se especifica ("None dataset" en la model card). No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificación. La evolución de la pérdida y la precisión en validación fue: época 1, pérdida 0,1470 y accuracy 0,9392; época 2, pérdida 0,1323 y accuracy 0,9462; época 3, pérdida 0,1342 y accuracy 0,9487.

## Capacidades

- Clasificación de sentidos de palabras en contexto para Chinese Wordnet (CWN) en mandarín de Taiwán.
- Asignación de tipos de polisemia regular ("dot") a nombres propios, con identificadores del tipo `RP:<type>`.
- Etiquetado a nivel de token sobre texto ya segmentado y con POS, o sobre texto en bruto si se usa a través de CwnSenseTagger con segmentación CKIP.
- Salida de probabilidad por sentido candidato, lo que permite filtrar por umbral de confianza.
- Soporte de inferencia en bfloat16 sobre GPU CUDA compatible y en float32 (recomendado para reproducir la evaluación del artículo).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni comportamiento de agente. Es exclusivamente un clasificador.

## Casos de uso

- Anotación lingüística de corpus en chino: el modelo permite etiquetar automáticamente los sentidos CWN de cada palabra en corpus de mandarín de Taiwán, reduciendo el coste de la anotación manual en proyectos de lexicografía computacional.
- Investigación en desambiguación de sentidos: sirve como línea base reproducible para experimentos de WSD con WordNet chino, dado que el artículo de Chen, Lian y Hsieh (2026) y el repositorio dotted-wsd-public permiten replicar la evaluación.
- Enriquecimiento semántico de motores de búsqueda en chino: asignar sentidos a los términos de consulta y de los documentos mejora la coincidencia semántica frente a la coincidencia léxica pura.
- Procesamiento de nombres propios y metonimia: la asignación de tipos de polisemia regular a nombres propios (por ejemplo, institución por edificio) resulta útil en sistemas de extracción de información y resolución de entidades.
- Preprocesamiento para sistemas de traducción automática: desambiguar el sentido antes de traducir ayuda a elegir la acepción correcta en la lengua destino.
- Análisis de opiniones y minería de textos en mandarín: la desambiguación por token afina la interpretación de términos polisémicos en reseñas y redes sociales.
- Docencia y herramientas de aprendizaje de chino: mostrar el sentido concreto de una palabra en contexto y su definición CWN asociada.

## Benchmarks y rendimiento

El model-index del autor no declara resultados de benchmarks estándar (la lista `results` está vacía). Los únicos datos de rendimiento publicados son los de validación durante el entrenamiento:

| Métrica | Valor |
|---|---|
| Accuracy (validación, mejor época) | 0,9487 |
| Loss (validación, mejor época) | 0,1342 |
| Accuracy (época 1) | 0,9392 |
| Accuracy (época 2) | 0,9462 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y esos benchmarks no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 278,8 millones de parámetros ocupan aproximadamente 1,1 GB de pesos, más overhead de activaciones; en bfloat16, alrededor de 0,56 GB. Con batch pequeño cabe holgadamente en GPUs de 4-8 GB.
- GPU recomendadas: cualquier GPU CUDA con soporte de bfloat16 (por ejemplo, RTX 3090, RTX 4090, A100, H100) para el modo por defecto; también funciona en CPU, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference según los tags del repo, y la propia librería CwnSenseTagger (con extra `ckip` para segmentación). No se documenta soporte de vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo ni para alternativas de la misma tarea en la información proporcionada. A modo orientativo estructural:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Este modelo (DottedWSD) | 278,8 M | no disponible | WSD CWN + polisemia regular | MIT |
| MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 (base) | ~278 M | no disponible | NLI multilingüe (zero-shot) | MIT |
| Modelos WSD específicos de WordNet inglés | no disponible | no disponible | WSD WordNet inglés | variable |

La comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en mandarín de Taiwán y Chinese WordNet; su rendimiento fuera de ese dominio lingüístico no está documentado y probablemente sea deficiente.
- No es un modelo generativo: no debe usarse para chat, resumen, código ni tareas de razonamiento.
- La model card indica explícitamente "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento, por lo que la composición del corpus y los posibles sesgos no están documentados.
- El cálculo en bfloat16 por defecto puede alterar predicciones entre sentidos casi empatados; para reproducir la evaluación del artículo debe usarse `precision="fp32"`.
- La precisión declarada (0,9487) corresponde al conjunto de validación del propio entrenamiento, no a un benchmark externo independiente.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las licencias del modelo base y de los datos CWN utilizados.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de asignación errónea de sentidos cuando el contexto es ambiguo o el texto está mal segmentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/MoritzLaurer-mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-DottedWSD
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Repositorio CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentación de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Repositorio de reproducción de experimentos: https://github.com/lopentu/dotted-wsd-public
- Artículo de referencia (Chen, Lian y Hsieh, 2026): https://doi.org/10.1017/nlp.2026.10033
