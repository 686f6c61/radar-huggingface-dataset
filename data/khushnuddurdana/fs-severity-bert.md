# khushnuddurdana/fs-severity-bert

## Resumen

fs-severity-bert es un modelo de clasificación de texto basado en bert-base-uncased, ajustado por el autor khushnuddurdana para asignar un grado de severidad (Low, Medium o High) a fragmentos de aproximadamente 200 palabras extraídos de presentaciones financieras (SEC filings) previamente marcadas como sospechosas. Forma parte del proyecto "AI-Based Financial Statement Integrity Checker", donde actúa como segunda etapa tras un clasificador de riesgo a nivel de compañía.

El modelo resuelve una tarea de triaje: dado un chunk de una empresa señalada como posible fraude, estima si su contenido contiene indicios de gravedad baja, media o alta. Su relevancia es limitada y muy específica: no es un detector de fraude general ni un modelo validado por auditores, sino un clasificador que reproduce reglas de palabras clave definidas manualmente por el autor.

Con 109.484.547 parámetros, arquitectura transformer encoder (BERT base) y una ventana de 512 tokens, el modelo está entrenado únicamente en inglés y se distribuye bajo licencia MIT en formato safetensors. Su utilidad práctica debe entenderse en el contexto de un pipeline de revisión documental, no como un sistema autónomo de decisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, google-bert/bert-base-uncased) |
| Parametros totales | 109.484.547 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento) |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en fp32/fp16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto multietiqueta de 3 clases (Low=0, Medium=1, High=2) |
| Tamano del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo parte de bert-base-uncased y añade una cabeza de clasificación de secuencia con 3 etiquetas. Se entrenó con max_length de 512 tokens, 3 épocas, learning rate 2e-5, warmup de 100 pasos, batch size 16 y precisión fp16, seleccionando el mejor checkpoint según macro-F1. El entrenamiento consistió en una única ejecución (baseline), sin búsqueda de hiperparámetros documentada.

Los datos provienen exclusivamente de chunks de compañías etiquetadas como fraudulentas en el dataset amitkedia/Financial-Fraud-Dataset, con el mismo split a nivel de compañía 70/20/10 que el Risk Scorer del mismo proyecto: 3.539 chunks de entrenamiento (2.105 Low, 1.147 Medium, 287 High), 1.020 de evaluación y 480 de verificación. Las etiquetas no son anotaciones humanas: se derivan de reglas de palabras clave (por ejemplo, "going concern", "restatement", "material weakness" para High; "related party", "impairment", "litigation" para Medium). El autor documenta comprobaciones de fuga: sin solapamiento de compañías entre splits, 0 chunks duplicados exactos y 1 casi duplicado según los primeros 200 caracteres.

La innovación técnica es nula en términos de arquitectura; el valor del trabajo está en la documentación transparente de las comprobaciones de fuga y, sobre todo, en el test de enmascaramiento de palabras clave que revela la naturaleza real del modelo.

## Capacidades

- Clasificación de fragmentos de texto financiero en tres niveles de severidad: Low, Medium y High.
- Detección implícita de vocabulario asociado a eventos contables y regulatorios graves (going concern, restatement, material weakness, Wells notice, Chapter 11, etc.).
- Procesamiento de chunks de hasta 512 tokens, suficiente para fragmentos de aproximadamente 200 palabras con margen.
- Salida de logits por clase, lo que permite umbralizar o combinar con otras señales en un pipeline.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene modo thinking ni capacidades de visión o audio.
- Multilingüe: no; solo inglés.

## Casos de uso

- Triaje de documentos en auditoría interna: dado un filing marcado como sospechoso por un clasificador de riesgo previo, el modelo prioriza qué chunks revisar primero, ordenando por severidad predicha y reduciendo el volumen de lectura manual.
- Enrutamiento en pipelines de compliance: los chunks clasificados como High pueden dirigirse a revisión humana inmediata, mientras que los Low se archivan con muestreo aleatorio posterior.
- Generación de alertas tempranas en herramientas de análisis financiero: integrado como segunda etapa tras un detector de fraude a nivel de compañía, aporta granularidad sobre qué parte del documento concentra las señales de alarma.
- Etiquetado asistido para construcción de datasets: los logits del modelo pueden usarse como señal débil para preetiquetar nuevos chunks antes de una revisión humana, siempre que se documente el origen de la etiqueta.
- Investigación académica sobre weak supervision: el modelo sirve como caso de estudio reproducible de hasta qué punto un transformer aprende reglas de palabras clave en lugar de patrones semánticos, gracias al experimento de enmascaramiento publicado.
- Filtrado de ruido en extracción de información: descartar chunks sin indicios de gravedad antes de pasarlos a modelos más costosos de análisis semántico o de extracción de entidades.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Split | n | Accuracy | Macro-F1 |
|---|---|---|---|
| Eval | 1.020 | 0.965 | 0.942 |
| Verification | 480 | 0.971 | 0.946 |

Recall en verificación: Low 0.99, Medium 0.99, High 0.80 (sobre 54 chunks High).

Matriz de confusión en verificación (filas reales, columnas predichas; Low, Medium, High): `[[276,1,1],[1,147,0],[6,5,43]]`.

Comprobaciones de sanidad sobre el split de evaluación:

| Condición | Accuracy | Macro-F1 |
|---|---|---|
| Palabras clave visibles | 0.965 | 0.942 |
| Palabras clave enmascaradas | 0.627 | 0.402 |
| TF-IDF + regresión logística | 0.802 | 0.745 |

La caída de macro-F1 de 0.942 a 0.402 al enmascarar las palabras clave indica que el modelo aprende principalmente a recuperar la regla léxica, no una noción semántica de severidad. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los pesos (109M parámetros); menos de 1 GB incluyendo activaciones para batches pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores; también funciona en CPU con latencia aceptable para clasificación por lotes.
- Opciones de despliegue: transformers con PyTorch, TGI (Text Generation Inference no es aplicable por ser clasificación; usar Text Embeddings Inference o un servidor FastAPI propio), ONNX Runtime, o exportación a GGUF para llama.cpp si se convierte manualmente (no se publica variante GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, en una GPU moderna se espera procesamiento de cientos a miles de chunks por segundo en batch, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-severity-bert | 109M | 512 tokens | Clasificación de severidad en 3 clases sobre chunks financieros | MIT | Hugging Face |
| bert-base-uncased | 110M | 512 tokens | Modelo base sin ajuste; requiere fine-tuning para esta tarea | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | No aplica | No aplica | Clasificación de severidad con las mismas etiquetas débiles | No disponible | Referencia interna del proyecto |

No se dispone de comparaciones con modelos financieros especializados de terceros en la información proporcionada. El baseline TF-IDF alcanza 0.802 de accuracy y 0.745 de macro-F1 en evaluación, por debajo del BERT ajustado con palabras clave visibles, pero muy por encima del BERT con palabras clave enmascaradas (0.627 / 0.402), lo que sugiere que parte de la ventaja del transformer depende de la coincidencia léxica.

## Limitaciones y advertencias

- Las métricas miden principalmente la capacidad de recuperar una regla de palabras clave: al enmascarar los términos disparadores, el macro-F1 cae de 0.942 a 0.402.
- Las etiquetas nunca fueron revisadas por un auditor; son weak labels derivadas de reglas definidas por el autor.
- La clase High tiene pocos ejemplos (90 en evaluación, 54 en verificación) y proviene de un número reducido de compañías, lo que limita la fiabilidad de las predicciones en esa clase.
- El modelo solo se ha evaluado sobre chunks previamente marcados por el Risk Scorer; su comportamiento sobre texto no señalado es desconocido.
- Entrenado únicamente en inglés y sobre filings de empresas estadounidenses; no se ha validado en otros idiomas ni en otros marcos regulatorios.
- Riesgo de alucinación en sentido estricto bajo (es un clasificador), pero riesgo alto de falsos positivos y negativos por dependencia léxica: textos con vocabulario grave pero sin contexto real de fraude pueden clasificarse como High.
- No debe usarse como medida validada de severidad del mundo real ni como base para decisiones legales o de inversión sin revisión humana.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la calidad de las etiquetas.
- El repositorio tiene un número muy bajo de descargas (29) y ningún "like", lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-severity-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset utilizado: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
