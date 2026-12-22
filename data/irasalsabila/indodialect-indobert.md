# irasalsabila/indodialect-indobert

## Resumen

IndoDialect IndoBERT es un clasificador de texto basado en BERT entrenado para identificar dialectos del indonesio. Lo desarrolla el usuario irasalsabila y se publica en Hugging Face bajo el identificador `irasalsabila/indodialect-indobert`. Resuelve una tarea concreta: la clasificación en 12 clases de dialectos y variantes regionales del indonesio a partir de diálogos completos de varios turnos.

El modelo parte de `indobenchmark/indobert-base-p1`, un BERT base con 124.450.572 parámetros, y se ajusta sobre el split Talkshow del conjunto de datos `irasalsabila/IndoDialect`. La entrada es el diálogo completo, truncado a un máximo de 256 tokens. Las etiquetas disponibles son `day_nij`, `day_tmn`, `id`, `jv_are`, `jv_cir`, `jv_mat`, `jv_mur`, `jv_nga`, `min_agm`, `min_lkt`, `su_btn` y `su_par`.

Es relevante para tareas de identificación dialectal y análisis sociolingüístico en indonesio, un ámbito con pocos modelos específicos publicados. Su licencia Apache 2.0 facilita la integración en pipelines de procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base) |
| Parametros totales | 124.450.572 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base derivado de `indobenchmark/indobert-base-p1`, con 124.450.572 parámetros y un máximo de 256 tokens de entrada. Se trata de un clasificador de secuencias para 12 clases, entrenado sobre el split Talkshow de `irasalsabila/IndoDialect`, donde la entrada es el diálogo completo de varios turnos.

La partición de datos se realizó a nivel de diálogo con proporciones 70/15/15 para entrenamiento, validación y test, con semilla 1. Los hiperparámetros de ajuste fueron: tasa de aprendizaje `5e-5`, tamaño de lote 16 y 5 épocas. La métrica de selección fue el macro-F1 de validación. La model card indica que el conjunto de datos no contiene una columna `others` y que no se fabricó esa clase.

## Capacidades

- Clasificación de texto en 12 clases de dialectos y variantes regionales del indonesio.
- Identificación dialectal sobre diálogos completos de varios turnos, con truncado a 256 tokens.
- Etiquetas disponibles: `day_nij`, `day_tmn`, `id`, `jv_are`, `jv_cir`, `jv_mat`, `jv_mur`, `jv_nga`, `min_agm`, `min_lkt`, `su_btn` y `su_par`.
- Compatible con la librería `transformers` y con `text-embeddings-inference` (endpoints compatibles).
- No se documentan capacidades de generación de texto, tool calling, razonamiento multi-paso ni visión.

## Casos de uso

- Identificación dialectal en corpus de conversaciones: el modelo clasifica diálogos completos en una de las 12 etiquetas, lo que permite etiquetar automáticamente transcripciones de talkshows o programas de radio en indonesio.
- Análisis sociolingüístico a escala: procesar grandes volúmenes de texto para cuantificar la distribución de dialectos javaneses, minangkabau, sundaneses y otras variantes en un corpus.
- Enrutamiento de contenido por variante regional: usar la etiqueta predicha para dirigir textos a revisores o sistemas especializados según el dialecto detectado.
- Preprocesamiento para modelos posteriores: filtrar o agrupar documentos por dialecto antes de entrenar modelos de generación o de análisis de sentimiento específicos por variante.
- Moderación y control de calidad de datos: detectar etiquetas de dialecto inconsistentes en conjuntos de datos anotados manualmente comparando la predicción del modelo con la anotación.
- Investigación en NLP de bajos recursos: servir como línea base reproducible (macro-F1 de test 0.9521) para comparar nuevos enfoques de identificación dialectal en indonesio.
- Servicio de inferencia ligero: desplegar como endpoint de clasificación mediante `text-embeddings-inference` o un pipeline de `transformers` para consultas puntuales de dialecto.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 de validacion | 0.9565 |
| Macro-F1 de test | 0.9521 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0.5 GB para los pesos, más overhead de activaciones y tokenizador; en fp16/bf16, alrededor de 0.25 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: `transformers` (pipeline de `text-classification`), `text-embeddings-inference` (endpoints compatibles), y exportación a ONNX u otros formatos si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irasalsabila/indodialect-indobert | 124.450.572 | 256 tokens | Clasificacion de 12 dialectos del indonesio | Apache 2.0 | Hugging Face |
| indobenchmark/indobert-base-p1 | no disponible | no disponible | Modelo base BERT en indonesio | no disponible | Hugging Face |
| indobenchmark/indobert-large-p1 | no disponible | no disponible | Modelo base BERT en indonesio | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente sobre el split Talkshow de `irasalsabila/IndoDialect`; su generalización a otros dominios (redes sociales, prensa, texto formal) no está documentada.
- La longitud máxima de entrada es de 256 tokens; los diálogos más largos se truncan, lo que puede degradar la clasificación.
- Solo admite indonesio y las 12 etiquetas definidas; no existe una clase `others`, por lo que cualquier texto fuera de esas variantes se forzará a una de las 12 clases.
- Es un clasificador de texto, no un modelo generativo; no soporta tool calling ni razonamiento multi-paso.
- Riesgo de sesgo derivado de la distribución del conjunto de datos de entrenamiento (dominio talkshow), no cuantificado en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en entradas ambiguas o cortas.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni evaluaciones fuera del dominio de entrenamiento.
- El modelo tiene 20 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/irasalsabila/indodialect-indobert
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Conjunto de datos: https://huggingface.co/datasets/irasalsabila/IndoDialect
