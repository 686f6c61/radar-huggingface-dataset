# khushnuddurdana/fs-risk-scorer-bert

## Resumen

fs-risk-scorer-bert es un modelo de clasificación de texto en inglés desarrollado por el usuario khushnuddurdana, consistente en un ajuste fino de google-bert/bert-base-uncased sobre fragmentos de 200 palabras de secciones MD&A (Management Discussion and Analysis) de informes SEC. El modelo asigna a cada fragmento una etiqueta binaria: 0 para texto no fraudulento y 1 para texto con lenguaje estadísticamente asociado a casos de fraude financiero. Forma parte de un sistema mayor denominado Financial Statement Integrity Checker, que contempla cuatro componentes (riesgo, severidad, categoría y complejidad).

El modelo resuelve un problema de detección lingüística de riesgo, no de verificación factual: identifica patrones de redacción correlacionados con fraudes pasados, sin comprobar cifras ni estados contables. Su relevancia radica en la escasez de herramientas abiertas para el análisis automatizado de documentación financiera regulatoria, aunque sus propias métricas de validación (F1 macro de 0,669 a nivel de fragmento y 0,664 a nivel de compañía) indican un rendimiento moderado lejos de un uso en auditoría real.

Con 109.483.778 parámetros, arquitectura BERT base y una ventana de contexto limitada a 512 tokens, el modelo se distribuye en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 0,4 GB. Fue publicado en diciembre de 2026 y acumula 81 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, bidireccional) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (text-classification) |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de entrenamiento | amitkedia/Financial-Fraud-Dataset |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de bert-base-uncased, un transformer encoder de 12 capas y 768 dimensiones ocultas con atención bidireccional completa. Sobre la cabeza de clasificación se aplica una capa lineal que produce dos logits (no fraude / fraude). El entrenamiento se realizó sobre el dataset amitkedia/Financial-Fraud-Dataset, compuesto por 85 compañías fraudulentas y 85 no fraudulentas, con una división estratificada a nivel de compañía (sin que una misma empresa aparezca en dos splits): 119 compañías de entrenamiento (5.772 fragmentos), 34 de evaluación (1.665 fragmentos) y 17 de verificación (841 fragmentos), con semilla 42. La etiqueta de cada fragmento hereda la etiqueta de su compañía, lo que introduce ruido a nivel de fragmento.

El autor documenta dos ejecuciones. La línea base (3 épocas, lr 2e-5) alcanzó una precisión de compañía de 0,82 en evaluación, pero mostró desbalanceo y sobreajuste. La corrección final aplicó pesos de clase (1,29 / 0,82), dropout 0,2, weight decay 0,05, warmup de 140 pasos, early stopping y selección de checkpoint por pérdida de evaluación, elevando la precisión a 0,85. Aun así, la pérdida de validación repunta tras la primera época y el modelo guardado corresponde al checkpoint de la época 1. No se documenta uso de RLHF, DPO ni innovaciones arquitectónicas adicionales; el preprocesado del texto de entrada elimina mayúsculas, puntuación y stopwords.

## Capacidades

- Clasificación binaria de fragmentos de texto financiero en inglés como no fraudulento o fraudulento.
- Detección de lenguaje asociado a casos históricos de fraude contable en secciones MD&A de informes SEC.
- Puntuación de riesgo a nivel de fragmento (probabilidad P(fraude)) y agregación a nivel de compañía mediante media de probabilidades.
- Umbrales de decisión configurables: 0,56 a nivel de compañía, 0,57 para "flaggy" y 0,82 para "fake" en el pipeline asociado.
- Procesamiento de fragmentos de 200 palabras, con ventana máxima de 512 tokens.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.
- Capacidad multilingüe inexistente: solo inglés.
- No es un verificador factual: no contrasta cifras ni estados contables.

## Casos de uso

- Triaje previo en revisión de informes SEC: clasificar fragmentos de la sección MD&A de cientos de presentaciones para priorizar qué compañías requieren revisión manual, usando la probabilidad de fraude como señal de ordenación (AUC de 0,903 en verificación).
- Investigación académica en finanzas computacionales: analizar corpus de informes regulatorios para estudiar la correlación entre patrones lingüísticos y fraudes declarados, aprovechando la etiqueta a nivel de compañía.
- Monitorización de carteras de inversión: aplicar el modelo como filtro automatizado sobre los informes trimestrales de las empresas en cartera y generar alertas cuando la media de probabilidad supere el umbral de 0,56.
- Herramientas de compliance internas: integrar el clasificador en un pipeline que marque documentos sospechosos antes de la revisión por el equipo legal, con el modelo actuando como capa de señalización y no de decisión.
- Construcción de datasets etiquetados: usar las puntuaciones del modelo para preetiquetar grandes volúmenes de informes y reducir el esfuerzo de anotación humana en proyectos de detección de fraude.
- Educación y formación en auditoría: emplear el modelo como ejemplo práctico de detección de señales lingüísticas de riesgo en textos financieros, con la advertencia explícita de sus limitaciones de validación.
- Prototipado rápido de sistemas de integridad financiera: al ser un modelo de 0,4 GB con licencia MIT, permite desplegar una primera versión funcional en infraestructura modesta antes de invertir en modelos mayores.

## Benchmarks y rendimiento

| Nivel | n | Accuracy | Macro-F1 |
|---|---|---|---|
| Fragmento (verificación) | 841 | 0,669 | 0,669 |
| Compañía (media P(fraude) > 0,56) | 17 | 0,706 | 0,664 |

| Métrica adicional | Valor |
|---|---|
| AUC en evaluación | 0,958 |
| AUC en verificación | 0,903 |
| Precisión de compañía, línea base (evaluación) | 0,82 |
| Precisión de compañía, corrección final (evaluación) | 0,85 |
| Matriz de confusión a nivel de compañía (verificación) | 9/9 no fraude correctas; 3/8 fraude detectadas |

No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109 millones de parámetros), inferior a 0,3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU permiten ejecutar el modelo con latencia baja.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1650 o inferiores, y en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, vLLM, TGI, ONNX Runtime y llama.cpp no aplica directamente (el formato es safetensors de BERT); Ollama requeriría conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU (miles de fragmentos por segundo en lote) y decenas por segundo en CPU, aunque son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Rendimiento documentado |
|---|---|---|---|---|---|
| fs-risk-scorer-bert | 109,5 M | 512 tokens | Clasificación fraude financiero | MIT | Macro-F1 0,669 (fragmento), 0,664 (compañía) |
| bert-base-uncased | 110 M | 512 tokens | Modelo base general | Apache 2.0 | No especializado en fraude; sin métricas de esta tarea |
| FinBERT | ~110 M | 512 tokens | Análisis de sentimiento financiero | Apache 2.0 | Orientado a sentimiento, no a detección de fraude |
| Modelos de clasificación financiera propietarios | no disponible | no disponible | Detección de riesgo | Propietaria | No disponible públicamente |

No se dispone de comparaciones directas con alternativas especializadas en detección de fraude en informes SEC dentro de la información proporcionada.

## Limitaciones y advertencias

- Conjunto de verificación de solo 17 compañías: una sola empresa representa aproximadamente 6 puntos porcentuales de precisión, por lo que las métricas tienen alta varianza.
- Solo se detectaron 3 de 8 compañías fraudulentas en verificación, con un umbral de 0,56 elegido sobre el conjunto de evaluación, demasiado estricto para compañías nuevas.
- Los informes fraudulentos son mucho más largos que los no fraudulentos (mediana aproximada de 270.000 frente a 10.000 palabras), por lo que el modelo puede estar explotando señales de tipo de documento en lugar de lenguaje fraudulento genuino.
- Sobreajuste a partir de la época 1 con solo 119 compañías de entrenamiento; el checkpoint guardado es el de la primera época.
- Ruido de etiqueta a nivel de fragmento: un fragmento inocuo de una compañía fraudulenta se etiqueta como fraude.
- El dataset de origen carece de respaldo en un artículo revisado por pares; solo existe un repositorio de investigación companion.
- No validado para uso real en auditoría; el propio autor lo declara como detector de riesgo lingüístico y no como verificador factual.
- Solo inglés; el preprocesado exige minúsculas, sin puntuación y sin stopwords, lo que limita su uso directo sobre texto sin normalizar.
- Licencia MIT permite uso comercial, pero la falta de validación en producción desaconseja su uso como única señal en decisiones de compliance o inversión.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de falsos positivos y falsos negativos con las tasas documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-risk-scorer-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- Repositorio companion de investigación: no disponible como enlace directo en la información proporcionada
- Artículo o paper asociado: no disponible
- Demo: no disponible
