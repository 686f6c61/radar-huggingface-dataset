# lopentu/microsoft-mdeberta-v3-base-DottedWSD

## Resumen

El modelo `microsoft-mdeberta-v3-base-DottedWSD` es un ajuste fino (fine-tuning) de `microsoft/mdeberta-v3-base` desarrollado por el usuario lopentu. Se trata de un clasificador de texto especializado en la desambiguación de sentidos léxicos (Word Sense Disambiguation, WSD) sobre chino mandarín de Taiwán, concretamente para asignar sentidos del Chinese Wordnet (CWN) a palabras y tipos de polisemia regular (regular polysemy, denotados como "dot") a nombres propios. El checkpoint se publica como parte del proyecto CwnSenseTagger, una herramienta de etiquetado semántico.

El modelo resuelve un problema lingüístico concreto: dado un texto segmentado y etiquetado morfológicamente, determina qué sentido de CWN corresponde a cada palabra y qué tipo de polisemia regular corresponde a cada nombre propio. Es relevante para pipelines de procesamiento del lenguaje natural en chino que requieran desambiguación semántica fina, como análisis de corpus, extracción de información o sistemas de comprensión lectora en mandarín.

Con 278.810.882 parámetros (aproximadamente 279 millones), se trata de un encoder transformer de tamaño base. La model card no especifica la longitud de contexto, los idiomas soportados ni la composición del dataset de entrenamiento, que aparece como "None". El modelo se distribuye con licencia MIT y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, variante multilingüe mDeBERTa-v3) |
| Parametros totales | 278.810.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto en chino mandarín de Taiwán) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder transformer de la familia DeBERTa-v2 con atención disentangled y mecanismo de atención mejorado, en su variante multilingüe v3. Sobre esta base se realizó un ajuste fino supervisado para clasificación de texto, orientado a la tarea de asignación de sentidos CWN y tipos de polisemia regular. No se documenta en la model card el uso de RLHF, DPO ni decodificación especulativa; se trata de un fine-tuning clásico con `Trainer`.

Los hiperparámetros de entrenamiento declarados son: learning rate de 5e-05, batch size de entrenamiento de 32 con acumulación de gradientes de 16 (batch efectivo de 512), optimizador AdamW de 8 bits con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con warmup del 10 %, semilla 42 y 3 épocas. El dataset de entrenamiento aparece como "None" en la model card, por lo que no se dispone de información sobre su composición ni número de tokens. Las versiones de framework empleadas fueron Transformers 4.46.2, PyTorch 2.5.0+cu121, Datasets 3.0.1 y Tokenizers 0.20.1.

## Capacidades

- Clasificación de texto para desambiguación de sentidos léxicos (WSD) sobre Chinese Wordnet (CWN).
- Asignación de tipos de polisemia regular ("dot") a nombres propios.
- Etiquetado semántico por palabra, devolviendo `sense_id`, definición y probabilidad.
- Integración con la librería CwnSenseTagger (versión 1.0 o superior) para etiquetar texto crudo o pre-segmentado.
- Soporte de segmentación y etiquetado POS mediante la dependencia opcional CKIP.
- Ejecución en GPU con precisión bfloat16 por defecto (configurable a fp32 para reproducir la evaluación del paper).
- Interfaz de línea de comandos (`cwn-sense-tagger`) y API Python (`DottedWsdTagger`).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling ni agentes; es un modelo discriminativo de clasificación.

## Casos de uso

- Anotación semántica de corpus en chino mandarín de Taiwán: el modelo asigna sentidos CWN a cada palabra de un texto previamente segmentado y etiquetado POS, lo que permite construir corpus anotados semánticamente para investigación lingüística.
- Desambiguación en pipelines de PLN: integrado mediante CwnSenseTagger, se puede insertar como etapa de desambiguación tras la segmentación y el POS tagging en flujos de procesamiento de texto en mandarín.
- Extracción de información y resolución de entidades: la asignación de tipos de polisemia regular a nombres propios ayuda a distinguir usos metonímicos o sistemáticos de entidades en textos periodísticos o técnicos.
- Análisis de corpus para lexicografía: los `sense_id` y definiciones devueltos permiten estudiar distribuciones de sentidos y frecuencias de uso en grandes colecciones de texto.
- Reproducción de experimentos académicos: el checkpoint permite reproducir los resultados de Chen, Lian & Hsieh (2026) mediante el repositorio `lopentu/dotted-wsd-public`, útil para investigación en WSD.
- Enriquecimiento de bases de conocimiento: los sentidos asignados pueden emplearse para poblar o validar ontologías y bases léxicas basadas en CWN.
- Sistemas de búsqueda semántica en chino: la desambiguación por sentido mejora la coincidencia entre consultas y documentos cuando se indexa por sentido léxico.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre el conjunto de evaluación (datos del autor, sin especificar el dataset):

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0.1818 |
| Accuracy | 0.9279 |

Evolución durante el entrenamiento:

| Epoca | Step | Training loss | Validation loss | Accuracy |
|---|---|---|---|---|
| 0.9997 | 770 | 0.2075 | 0.1969 | 0.9197 |
| 1.9994 | 1540 | 0.1838 | 0.1815 | 0.9279 |
| 2.9990 | 2310 | 0.1888 | 0.1818 | 0.9279 |

El model-index oficial no incluye resultados adicionales (lista vacía). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~279 millones de parámetros, en fp32 requiere aproximadamente 1,1 GB solo para pesos; en bfloat16/fp16 unos 0,56 GB. Con overhead de activaciones y batch, es holgado en GPUs de 8 GB o más.
- GPU recomendadas: cualquier GPU con soporte bfloat16 (Ampere o superior) para el modo por defecto; también funciona en fp32 en GPUs más antiguas.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB) y superiores; incluso en GPUs con 4-6 GB en fp16 con batches pequeños.
- Opciones de despliegue: la librería CwnSenseTagger (con o sin CKIP), Transformers estándar, y el tag de `text-embeddings-inference` / `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte explícito de vLLM, llama.cpp u Ollama para esta tarea de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de WSD en chino. A continuación se ofrece una comparación cualitativa a nivel de especificaciones con la base y alternativas genéricas de encoder:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| microsoft-mdeberta-v3-base-DottedWSD | ~279 M | no disponible | WSD CWN + polisemia regular | MIT |
| microsoft/mdeberta-v3-base (base) | ~279 M | 512 tokens (típico en DeBERTa) | encoder multilingüe genérico | MIT |
| Modelos WSD específicos para chino | no disponible | no disponible | WSD | no disponible |

La comparación con alternativas específicas de WSD en chino no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en desambiguación de sentidos CWN sobre chino mandarín de Taiwán; no es un modelo generativo ni de propósito general.
- Requiere texto segmentado y etiquetado POS como entrada (o la dependencia CKIP para texto crudo), lo que añade una etapa previa obligatoria.
- El dataset de entrenamiento no está documentado ("None"), lo que impide evaluar sesgos de dominio o cobertura.
- El uso por defecto de bfloat16 puede alterar predicciones entre sentidos casi empatados; para reproducir la evaluación del paper debe usarse fp32.
- No se documentan sesgos conocidos, pero al entrenarse sobre una variedad concreta (mandarín de Taiwán) puede tener peor rendimiento en otras variedades del chino.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede asignar sentidos incorrectos con alta confianza en palabras ambiguas o fuera de dominio.
- La licencia MIT permite uso comercial, pero el modelo base mDeBERTa-v3 también es MIT, por lo que no hay restricciones adicionales conocidas.
- El número de descargas (9) y likes (0) es muy bajo, lo que sugiere escasa validación por parte de la comunidad.
- No se especifican la longitud de contexto ni los idiomas soportados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopentu/microsoft-mdeberta-v3-base-DottedWSD
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Repositorio CwnSenseTagger: https://github.com/lopentu/CwnSenseTagger
- Documentación de CwnSenseTagger: https://lopentu.github.io/CwnSenseTagger/
- Repositorio de experimentos (dotted-wsd-public): https://github.com/lopentu/dotted-wsd-public
- Paper de referencia (Chen, Lian & Hsieh, 2026): https://doi.org/10.1017/nlp.2026.10033
