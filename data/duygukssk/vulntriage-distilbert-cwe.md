# duygukssk/vulntriage-distilbert-cwe

## Resumen

Vulntriage-distilbert-cwe es un modelo de clasificación de texto publicado en Hugging Face por el usuario duygukssk. El identificador del repositorio sugiere que se trata de un clasificador orientado al triaje de vulnerabilidades (vuln triage) con etiquetas correspondientes a debilidades de seguridad del catálogo CWE (Common Weakness Enumeration), aunque la model card no documenta explícitamente esta finalidad. El modelo no cuenta con documentación técnica publicada por el autor: la model card es la plantilla automática de Hugging Face sin rellenar.

El modelo se basa en la arquitectura DistilBERT, una versión destilada de BERT que reduce el número de capas y parámetros manteniendo buena parte del rendimiento del modelo original en tareas de comprensión del lenguaje. Con 66.963.469 parámetros y un tamaño de repositorio de 0,3 GB, está pensado para inferencia ligera y despliegue en entornos con recursos limitados. Su pipeline declarado es text-classification y los pesos están en formato safetensors.

La relevancia de esta ficha es limitada por la ausencia de información: no hay métricas, datos de entrenamiento, licencia ni idiomas declarados. Aun así, el modelo puede ser útil como punto de partida para tareas de clasificación de debilidades de seguridad, siempre que el usuario valide su comportamiento con datos propios antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.963.469 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens por diseño, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; compatible con cuantización dinámica estándar de PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento a partir de BERT-base, que reduce el tamaño a aproximadamente la mitad y mantiene en torno al 97 % del rendimiento de BERT en las tareas evaluadas en el paper original (Sanh et al., 2019). El modelo está configurado para clasificación de texto, presumiblemente con una cabeza de clasificación sobre el token CLS y un número de etiquetas no documentado.

No hay información publicada sobre el proceso de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicó ajuste fino supervisado, RLHF o DPO. Tampoco se documentan hiperparámetros, régimen de precisión ni infraestructura de cómputo. El nombre del repositorio sugiere un ajuste fino sobre datos de vulnerabilidades etiquetadas con CWE, pero esta hipótesis no está confirmada por el autor.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que el modelo asigna una etiqueta a una secuencia de entrada.
- Presunta clasificación de debilidades de seguridad (CWE): el identificador del repositorio apunta a esta tarea, aunque no está documentada.
- Inferencia ligera: con 67 M de parámetros, puede ejecutarse en CPU con latencias bajas para lotes pequeños.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (no declaradas).

## Casos de uso

- Triaje automático de hallazgos de seguridad: clasificar descripciones de vulnerabilidades en categorías CWE para priorizar la revisión manual en un pipeline de gestión de vulnerabilidades. Adecuado por su tamaño reducido y su orientación presumible a esta tarea, aunque requiere validación previa.
- Etiquetado de informes de bug bounty: procesar textos de reportes y asignar una categoría de debilidad para enrutarlos al equipo correspondiente.
- Filtrado previo en analizadores estáticos: usar el modelo como segunda capa de clasificación sobre las alertas generadas por herramientas SAST, reduciendo falsos positivos antes de la revisión humana.
- Enriquecimiento de bases de conocimiento de seguridad: clasificar entradas de CVE o avisos para completar metadatos de CWE de forma automática.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, puede integrarse en servicios serverless o contenedores pequeños donde un LLM no sería viable.
- Prototipado rápido de clasificadores de texto: servir como línea base para experimentar con ajuste fino adicional sobre dominios específicos de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 270 MB para los pesos, más overhead de activaciones; en fp16 aproximadamente 135 MB.
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050, RTX 4090, así como en CPU.
- GPU recomendadas para producción: T4, L4 o A10 para lotes grandes; para uso individual basta CPU.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el tag text-embeddings-inference está presente), ONNX Runtime y cuantización dinámica de PyTorch. No se documenta compatibilidad con vLLM ni llama.cpp.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| duygukssk/vulntriage-distilbert-cwe | 66,9 M | no disponible | Clasificación de texto (presunta CWE) | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Clasificación/MLM genérico | Apache 2.0 | Hugging Face |
| CodeBERT | 125 M | 512 tokens | Comprensión de código | MIT | Hugging Face |
| GraphCodeBERT | 125 M | 512 tokens | Comprensión de código | MIT | Hugging Face |

La comparación con distilbert-base-uncased es la más directa por arquitectura y tamaño; CodeBERT y GraphCodeBERT son alternativas orientadas a código fuente que podrían ser más adecuadas si la entrada son fragmentos de código y no descripciones textuales. No hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre sesgos, datos de entrenamiento ni evaluación.
- Riesgo alto de alucinación o clasificación errónea en dominios no representados en el ajuste fino, que se desconoce.
- Licencia no declarada: no se puede garantizar el uso comercial ni la redistribución. Es imprescindible contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: no se puede asumir soporte multilingüe; probablemente esté entrenado solo en inglés, pero no está confirmado.
- Longitud de contexto no documentada; si sigue la configuración estándar de DistilBERT, se limita a 512 tokens, insuficiente para informes de vulnerabilidad largos.
- Sin métricas publicadas: no se puede estimar su precisión real en la tarea de triaje de CWE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/duygukssk/vulntriage-distilbert-cwe
- Paper de DistilBERT (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019): https://arxiv.org/abs/1910.09700
