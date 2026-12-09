# meryyzgn/berturk-elektrik-siniflandirma

## Resumen

BERTurk-elektrik-siniflandirma es un modelo de clasificación de texto en turco obtenido mediante fine-tuning de `dbmdz/bert-base-turkish-cased` sobre títulos de productos eléctricos de comercio electrónico. Lo desarrolla Meryem Yazğan (usuario `meryyzgn` en Hugging Face) y se acompaña de una publicación en la conferencia ICAIRA 2026. Su función concreta es asignar un título de producto (por ejemplo, "Schneider 40A Kontaktör") a una de las 19 categorías de producto eléctrico definidas por los autores.

El modelo resuelve un problema acotado de taxonomía automática en catálogos de e-commerce: la categorización manual de títulos cortos, ruidosos y multilingües (marcas, unidades, códigos de modelo) que caracterizan este dominio. Se trata de un BERT base en variante cased, con 110,6 millones de parámetros, contexto estándar de BERT (512 tokens, aunque el ejemplo de uso trunca a 64) y pesos en formato safetensors.

Su relevancia es limitada y muy específica: no es un modelo generativo ni un asistente, sino un clasificador de dominio restringido, con licencia MIT y un rendimiento reportado de 92,26 % de accuracy y 91,22 % de macro F1 en el conjunto de evaluación del paper. Resulta útil como referencia para pipelines de clasificación de producto en turco, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base, cased), fine-tuning para clasificación de secuencias |
| Parametros totales | 110.632.724 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite arquitectónico de BERT; el ejemplo de uso trunca a 64) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas, no documentada por el autor) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | dbmdz/bert-base-turkish-cased |
| Tarea (pipeline) | text-classification |
| Numero de clases | 19 en los experimentos del paper; 20 en el dataset completo del repositorio (una clase con una sola muestra) |
| Tamano del repositorio | 0,4 GB |
| Descargas / likes | 3 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estándar en variante cased, preentrenado en turco por dbmdz y ajustado con una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`). No hay innovaciones arquitectónicas: es un encoder bidireccional con atención completa, sin decodificación especulativa, atención lineal ni mecanismos híbridos.

El fine-tuning se realizó sobre títulos de producto eléctrico recolectados mediante web scraping de cuatro plataformas de comercio electrónico. El paper reporta experimentos con 11.159 productos distribuidos en 19 categorías; el dataset completo publicado en el repositorio contiene 11.160 productos en 20 categorías, una de ellas con una única muestra. Los resultados se presentan como media ± desviación estándar sobre 5 semillas. No se documentan en la información disponible detalles sobre hiperparámetros, número de épocas, composición exacta del dataset ni uso de técnicas de aumento de datos.

## Capacidades

- Clasificación de texto en turco: asigna un título de producto eléctrico a una de las categorías del conjunto de entrenamiento.
- Salida de logits por clase, convertibles en probabilidades mediante softmax para obtener un nivel de confianza.
- Procesamiento de textos cortos (títulos de producto), típicamente por debajo de 64 tokens.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No dispone de tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Multilingüismo limitado al turco; no se documenta rendimiento en otros idiomas.
- No incorpora modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Categorización automática de catálogos de e-commerce: dado un título como "Schneider 40A Kontaktör", el modelo devuelve el índice de categoría y la confianza, lo que permite etiquetar productos nuevos sin intervención manual.
- Enriquecimiento de fichas de producto: integrado en un pipeline de ingesta, asigna categoría a títulos provenientes de scraping de múltiples plataformas, reduciendo el trabajo de taxonomía.
- Detección de errores de categorización: comparar la predicción del modelo con la categoría declarada por el vendedor para marcar discrepancias y revisarlas.
- Filtrado y segmentación de inventario: agrupar productos por categoría para generar informes de stock o para alimentar motores de búsqueda facetada.
- Moderación de listados: identificar títulos que no encajan en ninguna categoría esperada y derivarlos a revisión humana.
- Baseline para investigación: servir como punto de comparación en experimentos de clasificación de texto turco, dado que el paper compara el modelo con un SVM lineal de n-gramas de caracteres.
- Prototipado rápido: al ser un modelo de 110 millones de parámetros con licencia MIT, se puede desplegar en CPU para validar una taxonomía antes de invertir en un sistema mayor.

## Benchmarks y rendimiento

Resultados reportados en el paper (media ± desviación estándar sobre 5 semillas) para el conjunto de evaluación de 11.159 productos en 19 categorías:

| Modelo | Accuracy (%) | Macro F1 (%) |
|---|---|---|
| BERTurk fine-tuned (este modelo) | 92,26 ± 0,64 | 91,22 ± 2,03 |
| SVM lineal con n-gramas de caracteres | 92,84 ± 0,38 | no disponible |

El paper indica que la diferencia entre ambos modelos no es estadísticamente significativa. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos, más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer.
- En fp16: alrededor de 0,25 GB de pesos; la cuantización a int8 reduciría aún más el consumo, aunque no está documentada por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100). También es viable en CPU para lotes pequeños.
- Cabe en GPU consumer sin problema; incluso en Raspberry Pi o entornos CPU modestos para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, TorchScript, Hugging Face Inference Endpoints, FastAPI con transformers. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por título en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meryyzgn/berturk-elektrik-siniflandirma | 110,6 M | 512 | Clasificación de títulos eléctricos en turco | MIT | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M | 512 | Modelo base turco (MLM) | MIT | Hugging Face |
| SVM lineal con n-gramas de caracteres (paper) | no aplica | no aplica | Clasificación de títulos eléctricos en turco | no disponible | Código en GitHub del autor |

La comparación con otros clasificadores turcos de propósito general no está disponible en la información proporcionada. El competidor directo identificado es el SVM lineal del propio paper, con accuracy ligeramente superior pero sin diferencia estadísticamente significativa.

## Limitaciones y advertencias

- Entrenado exclusivamente con títulos de productos eléctricos; su uso fuera de ese dominio producirá predicciones sin sentido.
- Las categorías del dataset están fuertemente desbalanceadas, lo que puede sesgar las predicciones hacia las clases mayoritarias y degradar el rendimiento en clases con pocas muestras.
- Una de las clases del dataset completo contiene una única muestra, lo que hace inviable su aprendizaje fiable.
- Riesgo de alucinación en el sentido de asignar con alta confianza una categoría incorrecta cuando el título es ambiguo o contiene términos fuera del vocabulario de entrenamiento; se recomienda umbral de confianza y revisión humana.
- Solo soporta turco; títulos con marcas o términos en otros idiomas pueden degradar el rendimiento.
- El límite de contexto es de 512 tokens, aunque los títulos de producto suelen ser mucho más cortos; textos largos se truncan.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el paper según indica el autor.
- No hay métricas publicadas de latencia, throughput ni comportamiento en producción; el modelo tiene muy pocas descargas (3) y ningún like, por lo que no cuenta con validación comunitaria.
- La fecha de creación del repositorio (2026-06-29) y la del paper (ICAIRA 2026) son posteriores a la fecha habitual de referencia; verificar la vigencia de los enlaces antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meryyzgn/berturk-elektrik-siniflandirma
- Paper en IEEE Xplore: https://ieeexplore.ieee.org/document/11768857
- DOI del paper: https://doi.org/10.1109/ICAIRA72375.2026.11768857
- Código y datos en GitHub: https://github.com/meryemyazgan/berturk-elektrik-siniflandirma
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
