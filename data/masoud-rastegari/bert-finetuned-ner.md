# Masoud-Rastegari/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de clasificación de tokens (token classification) obtenido al ajustar (fine-tuning) google-bert/bert-base-cased para una tarea de reconocimiento de entidades nombradas (NER). Lo publica el usuario Masoud-Rastegari en Hugging Face y se generó automáticamente con el Trainer de Transformers, tal como indica la etiqueta generated_from_trainer de su model card.

El modelo parte de la arquitectura BERT-base en su variante cased, con 107.726.601 parámetros de pesos completos y un repositorio de 1,3 GB en formato safetensors. Su pipeline declarado es token-classification, lo que lo hace directamente cargable con la librería transformers para etiquetar secuencias token a token, por ejemplo para extraer personas, organizaciones o lugares de un texto.

Su relevancia es limitada pero concreta: es un punto de partida ligero y de licencia permisiva (Apache 2.0) para tareas de NER, con métricas de evaluación publicadas por el autor (F1 de 0,9415 y accuracy de 0,9866 sobre un conjunto de evaluación no especificado). No obstante, la model card está incompleta en descripción, usos previstos y datos de entrenamiento, por lo que debe tratarse con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder bidireccional), variante base-cased |
| Parametros totales | 107.726.601 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-cased admite hasta 512 tokens; no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo base es en inglés cased; la ficha no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio gestionado por transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google-bert/bert-base-cased, un transformer encoder con atención bidireccional y tokenización cased (distingue mayúsculas y minúsculas), orientado a clasificación de tokens. Los pesos completos suman 107.726.601 parámetros y se distribuyen en un repositorio de 1,3 GB.

El entrenamiento se realizó con el Trainer de Transformers durante 3 épocas, con batch de entrenamiento y evaluación de 8, semilla 42, optimizador AdamW (betas 0,9 y 0,999, epsilon 1e-08), learning rate de 2e-05 y planificador lineal. El conjunto de datos de entrenamiento no se identifica en la model card ("unknown dataset"). La evolución por época muestra una pérdida de entrenamiento que baja de 0,0765 a 0,0211 y un F1 de validación que asciende de 0,9269 a 0,9415, con una pérdida de evaluación mínima en la época 1 (0,0590) y un ligero repunte en la época 2 (0,0649) antes de estabilizarse en 0,0615. El framework utilizado fue Transformers 4.57.6, PyTorch 2.7.1+cu118, Datasets 4.4.1 y Tokenizers 0.22.2.

## Capacidades

- Clasificación de tokens a nivel de secuencia para tareas de reconocimiento de entidades nombradas (NER).
- Extracción de entidades en texto en inglés con distinción de mayúsculas y minúsculas.
- Integración directa con la librería transformers mediante el pipeline de token-classification.
- Compatible con endpoints de inferencia del Hub (etiqueta endpoints_compatible).
- No dispone de generación de texto, razonamiento, código ni matemáticas: es un encoder discriminativo, no un modelo generativo.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües no declaradas; el modelo base es cased en inglés.

## Casos de uso

- Extracción de entidades en documentos empresariales: el modelo etiqueta token a token nombres de personas, organizaciones y localizaciones en contratos, facturas o informes en inglés, aprovechando su F1 de 0,9415 sobre el conjunto de evaluación del autor.
- Enriquecimiento de bases de datos y CRM: procesar descripciones de clientes o notas de reuniones para poblar campos estructurados de entidad con un coste de inferencia bajo (107 M de parámetros).
- Preprocesado para pipelines de búsqueda y recuperación: detectar menciones de entidades para indexar o filtrar documentos antes de pasarlos a un sistema RAG o a un buscador.
- Anonimización y etiquetado previo: localizar nombres propios u organizaciones en textos para su posterior enmascarado, aunque con revisión humana por el riesgo de falsos negativos.
- Clasificación de contenido periodístico o legal: identificar actores y lugares en artículos en inglés para análisis de cobertura o trazabilidad documental.
- Prototipado rápido de tareas NER: servir de línea base ajustable con pocas épocas (el autor entrenó solo 3) para validar un enfoque antes de invertir en un modelo mayor.
- Filtrado de menciones en redes sociales o foros en inglés: extracción de entidades para monitorización de marca con un despliegue en CPU o GPU de gama baja.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación (dataset no especificado en la model card):

| Metrica | Valor |
|---|---|
| Loss | 0,0615 |
| Precision | 0,9331 |
| Recall | 0,9502 |
| F1 | 0,9415 |
| Accuracy | 0,9866 |

Evolución por época declarada por el autor:

| Epoca | Step | Validation Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1,0 | 1756 | 0,0590 | 0,9140 | 0,9403 | 0,9269 | 0,9833 |
| 2,0 | 3512 | 0,0649 | 0,9304 | 0,9455 | 0,9379 | 0,9851 |
| 3,0 | 5268 | 0,0615 | 0,9331 | 0,9502 | 0,9415 | 0,9866 |

No se han publicado resultados comparativos con otros modelos ni métricas sobre conjuntos estándar (CoNLL, WNUT, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,43 GB solo para pesos (107,7 M de parámetros), con overhead adicional de activaciones y tokenizador; en la práctica suele requerir entre 1 y 2 GB según longitud de secuencia y batch.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp32, como GTX 1650, RTX 3050 o superiores; para entrenamiento se recomienda RTX 3090, RTX 4090, A100 o H100 según tamaño de batch y longitud de secuencia.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales (GTX 10xx en adelante) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (pipeline de token-classification), vLLM no aplica para modelos encoder de clasificación, llama.cpp no soporta de forma estándar este modelo, Ollama no lo ofrece; sí es desplegable mediante TorchServe, FastAPI con transformers, ONNX Runtime o TGI en modo encoder si la versión lo permite.
- Latencia y throughput estimados: no se han publicado datos; por el tamaño (107 M de parámetros) se espera inferencia en decenas de milisegundos por secuencia en GPU consumer y cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Masoud-Rastegari/bert-finetuned-ner | 107,7 M | no disponible (base BERT-base: 512 tokens) | Apache 2.0 | Fine-tuning NER; F1 0,9415 en su propio conjunto |
| google-bert/bert-base-cased | 108,3 M | 512 tokens | Apache 2.0 | Modelo base sin ajustar; no realiza NER por sí solo |
| dbmdz/bert-large-cased-finetuned-conll03-english | ~340 M | 512 tokens | MIT/Apache 2.0 (según ficha) | NER en inglés sobre CoNLL-2003, ampliamente usado |
| dslim/bert-base-NER | ~110 M | 512 tokens | MIT | NER en inglés sobre CoNLL-2003, muy popular y con métricas públicas |

La comparativa directa de rendimiento no está disponible, ya que el modelo no publica métricas sobre conjuntos estándar y no se han encontrado resultados comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card está incompleta: no se identifican el dataset de entrenamiento, los usos previstos ni las limitaciones declaradas por el autor.
- Las métricas de evaluación (F1 0,9415) se obtuvieron sobre un conjunto no especificado, por lo que no son directamente comparables con benchmarks estándar de NER como CoNLL-2003 o WNUT.
- El modelo base es cased y en inglés; no hay declaración de soporte multilingüe ni de otros idiomas.
- No se especifican las etiquetas de entidad utilizadas en el fine-tuning, lo que puede dificultar su integración sin inspeccionar id2label.
- Como modelo de clasificación discriminativa, puede producir falsos positivos y falsos negativos en entidades; no genera explicaciones ni razonamiento.
- El modelo tiene 0 descargas y 0 likes en el Hub y fue creado recientemente, lo que indica falta de validación por la comunidad.
- Licencia Apache 2.0: permisiva para uso comercial, pero el usuario debe verificar el origen del dataset de entrenamiento para cumplir obligaciones si aplica.
- No se han publicado datos de sesgo, robustez ni comportamiento fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Masoud-Rastegari/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Librería transformers: https://huggingface.co/docs/transformers/index
