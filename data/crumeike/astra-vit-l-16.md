# crumeike/astra-vit-l-16

## Resumen

ASTRA ViT-L/16 es un modelo de clasificación de imágenes basado en la arquitectura Vision Transformer (ViT-L/16) afinado por el autor crumeike (Robinson Umeike y colaboradores) para la evaluación de daños estructurales tras tornados a partir de imágenes de vista a pie de calle. El modelo clasifica cada imagen en uno de seis estados de daño definidos por la taxonomía IN-CORE, desde DS0 (sin daño) hasta DS5 (escombros), y se publica junto al artículo "ASTRA: Architectural Insights for Post-Tornado Damage Recognition" en Expert Systems with Applications (2026).

El modelo parte de la arquitectura ViT-L/16 de 303 millones de parámetros, con entrada de 224x224 píxeles y normalización ImageNet, y se ha afinado sobre el conjunto de datos Quad-State Tornado Damage (QSTD). Resuelve un problema concreto de respuesta ante desastres: automatizar la inspección de daños en edificios a partir de fotografías de calle, una tarea que tradicionalmente requiere evaluación humana sobre el terreno.

Es relevante por su enfoque en clasificación ordinal de daño (los estados DS0-DS5 tienen un orden natural) y por reportar resultados tanto en el conjunto de test de QSTD como en evaluación zero-shot sobre el conjunto TMTD, lo que permite evaluar su capacidad de generalización a otros eventos de tornado. El repositorio ocupa 2,4 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-L/16 (transformer de visión con parches de 16x16) |
| Parámetros totales | 303.307.782 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen; entrada 224x224 píxeles) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/int8) |
| Idiomas soportados | no aplica (clasificación de imagen; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer ViT-L/16 con resolución de entrada de 224x224 píxeles y normalización con media y desviación estándar de ImageNet. La cabeza de clasificación produce seis clases correspondientes a los estados de daño DS0 a DS5 de la taxonomía IN-CORE. La configuración de entrenamiento documentada incluye batch de 64, optimizador SGD con learning rate 0,001, sin weight decay, sin scheduler, pérdida de entropía cruzada, sin dropout, aumento de datos básico, 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `vit_l_16_20251016_052930`.

El afinamiento se realizó sobre el conjunto QSTD (Quad-State Tornado Damage), cuyos datos están pendientes de publicación, y la evaluación zero-shot se realizó sobre TMTD, un conjunto sobre el que el modelo no fue entrenado. No se documenta en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en un modelo de clasificación). No se describen innovaciones arquitectónicas adicionales más allá del uso estándar de ViT-L/16.

## Capacidades

- Clasificación de imágenes de vista a pie de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación ordinal del daño: la métrica "Ordinal Top-1 Acc." sugiere que el modelo se evalúa considerando la proximidad entre estados de daño.
- Generalización zero-shot a conjuntos de datos de otros tornados (evaluado sobre TMTD sin entrenamiento previo en él).
- No soporta tool calling ni function calling (es un clasificador de imagen, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües en el sentido de generación de texto; las etiquetas de salida están en inglés.
- No dispone de modo de razonamiento (thinking), visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Evaluación automatizada de daños tras un tornado: el modelo clasifica imágenes de calle en los seis estados IN-CORE, permitiendo priorizar inspecciones humanas en las zonas con daño DS3-DS5 y agilizar la respuesta de emergencia.
- Triaje de imágenes para aseguradoras: procesar lotes de fotografías de siniestros y asignar un estado de daño preliminar que oriente la peritación, reduciendo el volumen de revisión manual.
- Integración en plataformas de respuesta a desastres: el modelo puede incorporarse como servicio de clasificación por imagen en pipelines que reciben fotos de campo y generan mapas de daño agregados por zona.
- Investigación en ingeniería estructural y resiliencia: uso como línea base reproducible (licencia MIT, pesos públicos) para comparar arquitecturas ViT frente a otros enfoques en evaluación de daños.
- Validación cruzada entre eventos: gracias a su evaluación zero-shot sobre TMTD, sirve para estudiar la transferibilidad de modelos entrenados en un tornado a otros eventos distintos.
- Docencia y prototipado: al ser un ViT-L/16 estándar con pesos safetensors, es sencillo de cargar con PyTorch y de adaptar mediante fine-tuning a taxonomías de daño propias o a otros tipos de desastre (inundaciones, huracanes) con datos etiquetados.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 76,65 | 66,35 | 75,79 | 90,61 |
| TMTD (zero-shot) | 48,43 | 37,04 | 47,02 | 78,27 |

Los resultados de TMTD son zero-shot: el modelo no fue entrenado con imágenes de TMTD. No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en precisión completa (fp32) para los 303 millones de parámetros, más el espacio de activaciones para lotes de imágenes de 224x224.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp32; para entrenamiento o fine-tuning se recomiendan A100, H100 o RTX 4090 por el mayor throughput y memoria.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más, incluso para fine-tuning con lotes moderados.
- Opciones de despliegue: PyTorch nativo (carga vía `hub.load_model` del repositorio ASTRA o `transformers`/`timm`), TorchServe o servicios REST propios; no se documentan variantes GGUF para llama.cpp ni Ollama (no aplica a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de benchmarks de modelos comparables en la misma tarea (clasificación de daño por tornado con taxonomía IN-CORE). Como referencia arquitectónica, el modelo se basa en ViT-L/16, cuyos parámetros (303 M) y resolución de entrada (224x224) son los estándar de esa variante; sin embargo, no se aportan métricas de otros clasificadores para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA ViT-L/16 | 303 M | 224x224 px | Clasificación de daño por tornado (6 clases) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento cae notablemente en evaluación zero-shot sobre TMTD (accuracy 48,43 %, Macro-F1 37,04), lo que indica una generalización limitada a eventos de tornado no vistos durante el entrenamiento.
- El Macro-F1 en QSTD (66,35) es inferior al accuracy (76,65), lo que sugiere un rendimiento desigual entre clases, probablemente peor en las clases minoritarias (posible desbalance de clases en el dataset).
- Los conjuntos QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad completa de los resultados.
- No se documentan análisis de sesgos; al tratarse de imágenes de calle, puede verse afectado por sesgos geográficos, de iluminación, de calidad de imagen o de tipo de construcción.
- Riesgo de error en la clasificación ordinal: confusiones entre estados contiguos (por ejemplo DS2 y DS3) pueden tener consecuencias distintas según el uso, por lo que no debe sustituir la inspección humana en decisiones críticas.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y el autor no documenta limitaciones de responsabilidad específicas.
- Es un clasificador de imagen cerrado a seis clases; no admite entradas de texto ni otras modalidades, y las etiquetas de salida están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-vit-l-16
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Artículo (DOI): https://doi.org/10.1016/j.eswa.2026.133915
