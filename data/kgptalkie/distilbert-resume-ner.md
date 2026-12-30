# kgptalkie/distilbert-resume-ner

## Resumen

distilbert-resume-ner es un modelo de clasificación de tokens (token classification) desarrollado por kgptalkie, consistente en un ajuste fino (fine-tuning) de distilbert/distilbert-base-uncased sobre el conjunto de datos kgptalkie/resume-ner. Su propósito es la extracción de entidades nombradas (NER) en currículums, una tarea clave para sistemas de selección de personal, parsers de CV y automatización de procesos de reclutamiento. El modelo emplea la arquitectura DistilBERT, una versión destilada de BERT con 66,38 millones de parámetros, lo que permite una inferencia ligera y rápida en comparación con BERT-base.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería transformers y con endpoints de Hugging Face. Su relevancia radica en la creciente demanda de herramientas de procesamiento automático de documentos de reclutamiento y en la posibilidad de desplegarlo en infraestructura modesta gracias a su tamaño reducido. No obstante, el autor no ha proporcionado información sobre los idiomas soportados ni sobre el conjunto de etiquetas de entidades, lo que limita su uso directo en producción sin una evaluación previa.

La model card está generada automáticamente por el Trainer y contiene secciones sin completar ("More information needed"), por lo que la documentación disponible es escasa y debe complementarse con pruebas propias antes de adoptarlo en un flujo real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base) |
| Parámetros totales | 66.379.029 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base DistilBERT admite hasta 512 tokens, pero no se indica en la ficha) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Token classification (NER) |
| Modelo base | distilbert/distilbert-base-uncased |
| Dataset de entrenamiento | kgptalkie/resume-ner |
| Tamaño del repositorio | 0,3 GB |
| Librería | transformers |
| Versiones de framework | Transformers 5.24.0, PyTorch 2.15.0+cu132, Datasets 5.2.0, Tokenizers 0.23.3 |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una arquitectura transformer encoder obtenida mediante destilación de conocimiento de BERT-base. DistilBERT conserva aproximadamente el 97 % del rendimiento de BERT-base con un 40 % menos de parámetros y una velocidad de inferencia alrededor de un 60 % superior, gracias a la reducción de capas (de 12 a 6) y a la eliminación de la tarea de predicción de siguiente frase durante el preentrenamiento. El modelo base es distilbert-base-uncased, que opera sobre texto en minúsculas y fue preentrenado en inglés, aunque la ficha no confirma los idiomas efectivamente soportados tras el ajuste fino.

El ajuste fino se realizó sobre el dataset kgptalkie/resume-ner con los siguientes hiperparámetros: tasa de aprendizaje 5e-05, tamaño de lote de entrenamiento 8, tamaño de lote de evaluación 32, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, planificador lineal y 4 épocas. El entrenamiento se ejecutó durante 288 pasos (72 pasos por época). No se registra el número de tokens de entrenamiento ni la composición del dataset, ni se menciona el uso de RLHF o DPO (no aplica a un modelo NER). No se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Extracción de entidades nombradas en textos de currículums (token classification).
- Procesamiento de texto en inglés en minúsculas (el modelo base es uncased).
- Generación de etiquetas a nivel de token, adecuada para pipelines de parsing de CV.
- Compatible con la pipeline `token-classification` de transformers.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá de lo que herede del modelo base.
- No se documentan capacidades de visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Parsing automático de currículums en plataformas de empleo: el modelo clasifica tokens para extraer nombres, empresas, cargos, fechas, habilidades y niveles educativos de un CV, lo que permite poblar bases de datos estructuradas de candidatos sin intervención manual.
- Sistemas de selección de personal (ATS): integrado en un Applicant Tracking System, el modelo puede etiquetar automáticamente entidades clave de los CV recibidos para filtrar candidatos por habilidades, experiencia o formación.
- Enriquecimiento de perfiles de candidatos: en una base de datos de talento, el modelo extrae entidades de los CV para completar campos estructurados y normalizar información de experiencia laboral y estudios.
- Automatización de procesos de reclutamiento: combinado con reglas de negocio, el modelo puede alimentar alertas cuando un CV contiene habilidades o certificaciones relevantes para una vacante.
- Anonimización de documentos de RR. HH.: el modelo puede ayudar a localizar entidades personales en currículums para su posterior seudonimización antes de compartirlos con terceros.
- Análisis agregado de mercado laboral: procesando lotes de CV, el modelo permite extraer tendencias sobre habilidades, empresas y titulaciones demandadas, siempre que se disponga de volúmenes suficientes y se valide la precisión en el dominio.
- Prototipado rápido de pipelines NER en reclutamiento: por su tamaño reducido y su licencia permisiva, es adecuado para validar conceptos en entornos de desarrollo antes de optar por modelos más grandes o multilingües.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) son los siguientes:

| Dataset | Tarea | Precisión | Recall | F1 |
|---|---|---|---|---|
| kgptalkie/resume-ner | Token classification | 1,0 | 1,0 | 1,0 |

La model card también incluye la evolución por épocas durante el entrenamiento:

| Training Loss | Época | Paso | Validation Loss | Precisión | Recall | F1 |
|---|---|---|---|---|---|---|
| 0,4912 | 1,0 | 72 | 0,0319 | 0,9666 | 0,9752 | 0,9709 |
| 0,0187 | 2,0 | 144 | 0,0058 | 0,9978 | 0,9987 | 0,9982 |
| 0,0069 | 3,0 | 216 | 0,0036 | 0,9982 | 0,9987 | 0,9985 |
| 0,0050 | 4,0 | 288 | 0,0031 | 1,0 | 1,0 | 1,0 |

Estos valores corresponden al conjunto de evaluación, no a un conjunto de test independiente, y no se ha publicado comparación con otros modelos NER.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 66,38 millones de parámetros, la inferencia cabe holgadamente en GPU de consumo; en FP32 se estiman unos 265 MB para los pesos, y en FP16 aproximadamente 133 MB, sin contar activaciones ni el tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en lotes pequeños; se puede ejecutar en GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales y en CPU para lotes reducidos.
- Opciones de despliegue: pipeline `token-classification` de transformers, inferencia directa con PyTorch, exportación a ONNX, y despliegue mediante Hugging Face Inference Endpoints (el tag `endpoints_compatible` está presente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kgptalkie/distilbert-resume-ner | 66,38 M | no disponible | Apache 2.0 | Hugging Face (transformers) | Fine-tuning DistilBERT sobre resume-ner |
| distilbert/distilbert-base-uncased | 66,36 M | no disponible en la ficha | Apache 2.0 | Hugging Face | Modelo base sin ajuste específico de NER |
| bert-base-uncased | 109,5 M | no disponible en la ficha | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño y coste de inferencia |
| Otros modelos NER para CV | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas en la información proporcionada |

La comparación se limita al modelo base y a Bert-base como referencia general; no se han facilitado métricas de otros modelos NER aplicados a currículums.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de distilbert-base-uncased entrenado principalmente en inglés, es previsible que herede sesgos de género, procedencia y estatus socioeconómico presentes en corpus web, especialmente relevante en un dominio sensible como el reclutamiento.
- Riesgo de alucinación: en una tarea de clasificación de tokens no hay generación libre, pero sí riesgo de etiquetado erróneo o falsos positivos en entidades no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no se especifica ni la longitud máxima de entrada usada en el ajuste fino ni los idiomas soportados; el modelo base es uncased y preentrenado en inglés, por lo que el uso con textos en castellano o con mayúsculas relevantes para nombres propios puede degradar la precisión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se reconozca la autoría; no se exige compartir derivados.
- Caveat para producción: los resultados F1=1,0 declarados proceden del conjunto de evaluación del propio entrenamiento y no de un test bloqueado ni de datos externos; deben considerarse optimistas. La model card no documenta las etiquetas (esquema BIO/BIOES) ni el proceso de anotación, y la sección de descripción del modelo está sin completar, por lo que no es recomendable desplegarlo sin una evaluación propia en el conjunto de datos real de destino.
- Número de descargas y likes igual a 0 en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kgptalkie/distilbert-resume-ner
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/kgptalkie/resume-ner
- Repositorio de transformers: https://github.com/huggingface/transformers
