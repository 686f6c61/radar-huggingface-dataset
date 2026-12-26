# Eng-Ali/spam-ham-classifier

## Resumen

El modelo `Eng-Ali/spam-ham-classifier` es un clasificador binario de correo electrónico en inglés que distingue entre `spam` (mensaje no deseado) y `ham` (mensaje legítimo). Lo desarrolla Ali Motahar, bajo el usuario de Hugging Face Eng-Ali, y se publica con licencia MIT. No es una red neuronal ni un transformer: es un pipeline clásico de aprendizaje automático compuesto por vectorización TF-IDF seguida de un clasificador SVM lineal (`LinearSVC`), serializado con joblib.

El modelo resuelve un problema acotado pero muy común en sistemas de mensajería: filtrar correo no deseado con un coste computacional mínimo. Su relevancia radica en que consigue un 97,8 % de precisión y un F1 de 0,980 para la clase `spam` sobre 1.998 correos de prueba, con un artefacto de tamaño despreciable (el repositorio ocupa 0,0 GB) que puede ejecutarse en CPU sin GPU. Está entrenado sobre el conjunto de datos propio `Eng-Ali/spam-ham-emails`, compuesto por 9.989 correos cuyas etiquetas originales estaban invertidas y fueron corregidas antes del entrenamiento.

Es una alternativa práctica frente a modelos generativos o transformers grandes cuando el requisito es baja latencia, bajo consumo de memoria y despliegue embebido, siempre que el dominio de entrada sea correo electrónico en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline clásico: vectorización TF-IDF + clasificador `LinearSVC` (scikit-learn) |
| Parámetros totales | No disponible (no es un modelo neuronal; no aplica el concepto de parámetros) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera sobre el documento completo tras la tokenización; no hay ventana definida en la documentación) |
| Tipos de cuantización | No aplica (artefacto joblib; no hay pesos cuantizables) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `spam_model.joblib` (serialización joblib de scikit-learn); se distribuye además `training_notebook.ipynb` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline lineal en dos etapas. Primero se aplica un preprocesado de texto que convierte a minúsculas, elimina palabras de parada y conserva únicamente tokens de tres caracteres o más. A continuación se vectoriza el texto con TF-IDF y se clasifica con `LinearSVC`. No hay capas de atención, embeddings preentrenados, ni fases de ajuste fino; el modelo entero cabe en un fichero joblib.

El entrenamiento parte de 9.989 correos procedentes del dataset `Eng-Ali/spam-ham-emails`, en el que las etiquetas estaban originalmente invertidas y fueron corregidas antes de entrenar. Los datos se dividieron en un 80 % de entrenamiento y un 20 % de prueba, manteniendo la proporción de cada clase (estratificación). El autor comparó dos modelos sobre la misma partición: `LinearSVC`, finalmente seleccionado con una precisión del 97,8 %, y Naive Bayes, descartado con una precisión del 97,3 % en la comparación final (el cuaderno reporta un 97,1 % para Naive Bayes en las primeras exploraciones). No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Clasificación binaria de texto de correo electrónico en inglés en dos etiquetas: `spam` y `ham`.
- Preprocesado integrado de texto (minúsculas, eliminación de palabras de parada, filtrado de tokens de longitud menor que 3).
- Inferencia por lotes mediante `predict` de scikit-learn, con salida de etiqueta de texto.
- Ejemplos de predicción documentados por el autor: «Congratulations! You won a free prize, click here to claim now» → `spam`; «Cheap medication online, no prescription needed, order today» → `spam`; «Hi team, the project meeting is moved to Monday at 10 am» → `ham`; «Please review the attached report before Friday» → `ham`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio, generación de texto libre ni modo de pensamiento.
- No soporta multilingüismo: trabaja exclusivamente sobre inglés.

## Casos de uso

- Filtrado en pasarelas de correo corporativo: la pasarela invoca el modelo con el cuerpo del mensaje y descarta o marca como sospechosos los correos clasificados como `spam`. La latencia de un `LinearSVC` sobre TF-IDF es de orden de microsegundos por documento, lo que permite procesar colas de miles de mensajes por segundo en CPU.
- Moderación en formularios de contacto y buzones de soporte: clasificar mensajes entrantes antes de enrutarlos a un equipo humano, con el fin de separar formularios legítimos de propuestas comerciales no solicitadas.
- Etiquetado automático en pipelines de datos: usar el modelo como preetiquetador para grandes volúmenes de correos históricos y acelerar la anotación manual en tareas de análisis de incidencias o archivado.
- Detección de campañas de phishing con texto genérico: aunque no se ha entrenado específicamente para phishing, las muestras de `spam` suelen compartir patrones léxicos con correos fraudulentos, por lo que puede usarse como primera capa de filtrado combinada con listas de bloqueo de remitentes y análisis de URL.
- Despliegue en entornos con recursos limitados: como el artefacto es un único `.joblib` y se ejecuta en CPU, es adecuado para Raspberry Pi, contenedores sin GPU o servicios serverless de bajo coste donde no cabe un transformer.
- Clasificación por lotes en investigación sobre spam: el modelo puede servir como línea base reproducible para comparar contra clasificadores neuronales o generativos en estudios sobre detección de spam en inglés.
- Integración en pipelines de CI/CD para validar datos: dado que el autor documenta la inversión de etiquetas del dataset original, el modelo puede usarse como control de calidad para detectar etiquetas mal formadas en nuevos conjuntos de correo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model card (no verificados por terceros). Evaluación sobre 1.998 correos reservados (20 % del dataset `Eng-Ali/spam-ham-emails`, split `test`).

| Métrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,978 (97,8 %) | Spam / Ham Emails (20 % held-out), split `test` |
| F1 (spam) | 0,980 | Spam / Ham Emails (20 % held-out), split `test` |
| F1 (ham) | 0,977 | Spam / Ham Emails (20 % held-out), split `test` |
| Spam correctamente detectado | 1.049 de 1.059 | Spam / Ham Emails (20 % held-out), split `test` |
| Ham mal clasificado como spam | 33 de 939 | Spam / Ham Emails (20 % held-out), split `test` |

Comparación interna de modelos declarada por el autor:

| Modelo | Accuracy |
|---|---|
| `LinearSVC` (seleccionado) | 97,8 % |
| Naive Bayes | 97,3 % (97,1 % en el cuaderno) |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar por encima de esta evaluación interna.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB. El modelo no usa GPU; se ejecuta en CPU con scikit-learn y joblib.
- GPU recomendadas: ninguna. No hay aceleración GPU relevante para este tipo de pipeline.
- Cabe en cualquier consumer GPU por ausencia de requisitos de VRAM; también en CPU de un solo núcleo.
- Opciones de despliegue: cualquier entorno con `scikit-learn>=1.6` y `joblib` (Python). No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos neuronales y formatos GGUF/Safetensors. El despliegue típico es un script Python, una API REST (FastAPI/Flask) que envuelva el `.joblib` o un servicio de funciones serverless.
- Latencia y throughput estimados: no disponibles en la documentación. Por la naturaleza de `LinearSVC` sobre TF-IDF cabe esperar latencias del orden de microsegundos a milisegundos por documento en CPU, pero el autor no publica medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / parámetros | Contexto | Rendimiento (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Eng-Ali/spam-ham-classifier` | TF-IDF + `LinearSVC` | No aplica (artefacto joblib) | No disponible | 97,8 % en 1.998 correos en inglés | MIT | Hugging Face (repo `Eng-Ali/spam-ham-classifier`) |
| Naive Bayes (baseline del propio autor) | TF-IDF + Naive Bayes | No aplica | No disponible | 97,3 % (97,1 % en el cuaderno) | No documentada de forma independiente | Ejecutado por el autor, sin artefacto publicado |
| Clasificadores genéricos de spam basados en transformers (BERT/DistilBERT fine-tune) | Transformer encoder | Cientos de millones de parámetros (tipicamente 110M-340M) | 512 tokens habitualmente | No disponible en esta información | Variable según el modelo | Hugging Face Hub (múltiples) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa frente a modelos concretos de terceros. La única comparación documentada con cifras es la del propio autor entre `LinearSVC` y Naive Bayes sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo del modelo. Al entrenarse sobre un dataset de correos en inglés extraído de una fuente concreta, hereda los sesgos léxicos y de dominio de esa colección.
- Riesgo de alucinación: no aplica en el sentido habitual, ya que el modelo no genera texto. Pero sí puede producir falsos negativos y falsos positivos: en la evaluación se documentan 33 correos legítimos clasificados como `spam` sobre 939 y 10 correos `spam` no detectados sobre 1.059.
- Limitaciones de idioma: trabaja exclusivamente en inglés. No hay soporte para castellano ni para otros idiomas.
- Limitación de dominio temporal: el autor advierte de que los datos son de correos antiguos, por lo que el modelo puede no detectar técnicas de spam modernas (por ejemplo, mensajes con texto evasivo, imágenes de phishing o enlaces acortados).
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y conservación del aviso de licencia. No se imponen restricciones adicionales en la información disponible.
- Advertencia de calidad de datos: el dataset original tenía las etiquetas invertidas, como documenta el autor; cualquier reutilización del dataset o del modelo debe verificar que las etiquetas estén en la orientación correcta.
- Advertencia de evaluación: los resultados de benchmarks son declarados por el autor y figuran con `verified: false`. No han sido reproducidos por terceros independientes.
- Caveat de producción: no es un filtro antispam completo. Debe combinarse con autenticación de correo (SPF, DKIM, DMARC), reputación de remitentes, análisis de URL y listas de bloqueo. Un clasificador de un solo rasgo textual mal calibrado puede ser evadido introduciendo caracteres aleatorios o texto benigno.
- Riesgo de deriva: al no haber sido entrenado con correos recientes, es recomendable reentrenarlo periódicamente con datos recientes si se usa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/spam-ham-classifier
- Dataset: https://huggingface.co/datasets/Eng-Ali/spam-ham-emails
- Cuaderno de entrenamiento: https://huggingface.co/Eng-Ali/spam-ham-classifier/blob/main/training_notebook.ipynb
- Perfil del autor en Hugging Face: https://huggingface.co/Eng-Ali
