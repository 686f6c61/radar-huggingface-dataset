# FizzahFarooq/paperproof-roles

## Resumen

PaperProof sentence roles es un checkpoint de clasificación de secuencias obtenido mediante el ajuste fino de SciBERT sobre el conjunto de datos CSAbstruct. El modelo etiqueta cada frase de un resumen (abstract) de un artículo de informática con una de cinco funciones retóricas: background, method, objective, other o result. Lo desarrolla FizzahFarooq como proyecto de curso universitario y se publica en el Hub bajo licencia Apache 2.0.

La entrada no es una frase aislada, sino un par de frases (frase anterior, frase actual), lo que aporta contexto local para desambiguar funciones como objective o method. El checkpoint reporta un macro F1 de 0,7842 en test (semilla 43), frente a 0,7406 de una línea base TF-IDF con regresión logística sobre la misma entrada.

Su relevancia es acotada pero concreta: cubre una tarea de análisis estructural de literatura científica en inglés, con un modelo de 109,9 millones de parámetros que se puede ejecutar en hardware modesto y servir como componente de pipelines de extracción de información o minería de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base SciBERT (`allenai/scibert_scivocab_uncased`) |
| Parametros totales | 109.922.309 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita en la model card; el modelo base SciBERT admite hasta 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de SciBERT, un encoder tipo BERT con vocabulario científico entrenado sobre texto de publicaciones. La tarea es clasificación de secuencias sobre pares de frases: la frase anterior y la frase actual se codifican conjuntamente, y para la primera frase del resumen se indica una cadena vacía como frase anterior. El conjunto de datos de entrenamiento es CSAbstruct (Cohan et al., EMNLP 2019), que anota la estructura discursiva de resúmenes de ciencias de la computación.

La configuración de entrenamiento reportada es tasa de aprendizaje 3e-05, tamaño de lote 16, hasta 5 épocas y selección de la mejor época según la métrica de validación. No se indica el número de tokens vistos, la composición detallada del dataset ni si hubo ajuste adicional con RLHF o DPO, algo esperable en un modelo de clasificación. Como resultado reportado, el macro F1 en test alcanza 0,7842 (semilla 43), por encima de los 0,7406 de la línea base TF-IDF con regresión logística.

## Capacidades

- Clasificación de frases de resúmenes de artículos de informática en cinco categorías: background, method, objective, other y result.
- Uso de contexto secuencial mediante pares de frases (frase anterior, frase actual).
- Procesamiento de texto científico en inglés.
- Extracción de estructura retórica de resúmenes para downstream tasks.
- Inferencia sobre CPU o GPU de gama baja, dado el tamaño del checkpoint.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento explícito.
- No maneja visión, audio ni multimodalidad.

## Casos de uso

- Indexación semántica de resúmenes científicos: etiquetar cada frase para poder recuperar, por ejemplo, solo los resultados o los métodos de un conjunto de abstracts.
- Extracción de afirmaciones de resultado: filtrar las frases con etiqueta result para alimentar bases de datos de hallazgos o herramientas de síntesis.
- Resumen de revisión de literatura: usar la secuencia de etiquetas para segmentar publicaciones y agruparlas según el objetivo o el método declarado.
- Preprocesado para modelos de QA sobre literatura: separar background de objective ayuda a construir contextos más limpios para sistemas de pregunta-respuesta.
- Análisis de estilo de escritura científica: estudiar la distribución de roles retóricos en abstracts por conferencia o año.
- Componente de evaluación de resúmenes generados: comparar la estructura de un resumen generado con la de abstracts reales anotados.
- Filtrado de calidad editorial: detectar resúmenes atípicos o incompletos en repositorios de preprints.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son:

| Modelo | Métrica | Valor |
|---|---|---|
| paperproof-roles (SciBERT, semilla 43) | Macro F1 en test | 0,7842 |
| TF-IDF + regresión logística | Macro F1 en test | 0,7406 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Peso del repositorio: 0,4 GB, lo que sugiere un checkpoint en fp32 de unos 110 millones de parámetros (aproximadamente 440 MB). En fp16 ocuparía del orden de 220 MB.
- VRAM estimada para inferencia: entre 0,5 y 1,5 GB según el tamaño de lote y la longitud de secuencia (valores orientativos; no publicados).
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090 o incluso en CPU.
- GPU de centro de datos: A100, H100 y similares son innecesarias, aunque pueden usarse para procesar lotes grandes.
- Opciones de despliegue: la propia librería Transformers de Hugging Face, así como Text Embeddings Inference o servidores basados en ONNX. No se menciona soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FizzahFarooq/paperproof-roles | 109,9 M | no disponible (base 512) | Clasificación de frases en abstracts de informática | Apache 2.0 | Hugging Face |
| allenai/scibert_scivocab_uncased | 110 M (aprox.) | 512 tokens | Modelo base de dominio científico | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística | n/a | n/a | Línea base del mismo experimento | n/a | n/a |

No se han identificado en la información disponible otros modelos comparables específicamente entrenados para clasificación de roles retóricos en abstracts. Cualquier comparación con alternativas no verificadas queda fuera de esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre abstracts; su aplicación a frases del cuerpo de un artículo puede degradar significativamente el rendimiento, según advierte el propio autor.
- Solo está disponible en inglés y sobre literatura de ciencias de la computación; otros dominios o idiomas no están cubiertos.
- Es un proyecto de curso, con una única semilla reportada (43) y sin validación cruzada detallada; el macro F1 de 0,7842 debe tomarse con la debida cautela.
- No se reportan sesgos específicos, pero los modelos basados en BERT pueden heredar sesgos del corpus de entrenamiento científico.
- Riesgo de alucinación no aplica estrictamente por ser un clasificador, pero sí existe riesgo de predicciones incorrectas en frases ambiguas o con más de un rol.
- Licencia Apache 2.0, que permite uso comercial con atribución de aviso de licencia y sin garantías.
- No se garantiza la robustez fuera de la distribución de CSAbstruct.
- La entrada exige siempre un par (frase anterior, frase actual); usar una sola frase sin respetar el formato puede dar resultados erráticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FizzahFarooq/paperproof-roles
- Dataset CSAbstruct (referenciado en la model card): https://huggingface.co/datasets/allenai/csabstruct
- Modelo base SciBERT: https://huggingface.co/allenai/scibert_scivocab_uncased
- Paper de CSAbstruct (Cohan et al., EMNLP 2019): no disponible enlace directo en la información proporcionada
- Paper de SciBERT (Beltagy et al., EMNLP 2019): no disponible enlace directo en la información proporcionada
