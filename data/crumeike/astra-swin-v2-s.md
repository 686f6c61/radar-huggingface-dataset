# crumeike/astra-swin-v2-s

## Resumen

ASTRA Swin-V2-S es un modelo de clasificación de imágenes basado en la arquitectura Swin Transformer V2 Small, ajustado por el autor crumeike sobre el conjunto de datos Quad-State Tornado Damage (QSTD) para la evaluación de daños estructurales en edificios tras el paso de tornados. El modelo clasifica imágenes de vista a pie de calle (street-view) en una de seis categorías de estado de daño según la taxonomía IN-CORE, desde edificios intactos (DS0) hasta escombros (DS5). Se publica junto con el artículo científico "ASTRA: Architectural Insights for Post-Tornado Damage Recognition", aparecido en Expert Systems with Applications en 2026.

La relevancia del modelo radica en su aplicación directa a la respuesta ante desastres: permite automatizar la evaluación de daños a partir de fotografías tomadas a nivel de calle, lo que puede acelerar la inspección posterior a un tornado y la asignación de recursos de recuperación. El modelo cuenta con aproximadamente 49 millones de parámetros, un tamaño de entrada de 224x224 píxeles y una licencia MIT que facilita su uso comercial y su integración en sistemas de gestión de emergencias.

A pesar de su carácter especializado, el modelo muestra una precisión del 76,05 % en el conjunto de prueba QSTD y del 51,82 % en el conjunto TMTD en régimen zero-shot, lo que indica una capacidad de generalización moderada a dominios no vistos. Es un modelo de nicho, con cero descargas y cero likes en el momento de la ficha, orientado a investigadores y equipos de respuesta ante desastres más que a un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 Small (swin_v2_s) |
| Parametros totales | 49.082.160 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors, PyTorch |
| Pipeline | image-classification |
| Tamano del repositorio | 0,4 GB |
| Numero de clases | 6 (DS0 a DS5) |
| Normalizacion de entrada | media y desviacion estandar de ImageNet |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Swin Transformer V2 en su variante Small, un transformer jerárquico con atención por ventanas desplazadas que procesa imágenes de 224x224 píxeles. Se trata de un ajuste fino (fine-tuning) de un backbone Swin-V2-S preentrenado, reorientado a la clasificación de seis estados de daño estructural. La cabeza de clasificación produce seis logits correspondientes a las etiquetas DS0 (sin daño), DS1 (leve), DS2 (moderado), DS3 (extenso), DS4 (completo) y DS5 (escombros), siguiendo la taxonomía IN-CORE.

El entrenamiento se realizó sobre el conjunto QSTD con los siguientes hiperparámetros: tamaño de entrada 224, batch de 64, optimizador SGD con learning rate 0,001, sin weight decay, sin scheduler, función de pérdida de entropía cruzada, sin dropout, aumento de datos básico, 100 épocas con paciencia de 10 y semilla 42. La ejecución lleva el identificador `swin_v2_s_20250609_043948`. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset, y los conjuntos QSTD y TMTD están pendientes de publicación según la model card. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de clasificación de imágenes.

## Capacidades

- Clasificación de imágenes de vista a pie de calle en seis estados de daño estructural (DS0 a DS5) según la taxonomía IN-CORE.
- Evaluación de daños post-tornado en edificios a partir de fotografías.
- Generalización zero-shot a dominios no vistos (evaluado en TMTD sin entrenamiento previo en ese conjunto).
- Clasificación ordinal: además de la clase predicha, el modelo permite evaluar la precisión top-1 ordinal, que mide si la predicción cae en la clase correcta o en una adyacente.
- No soporta tool calling ni function calling (es un modelo de visión, no de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión adicional, audio ni otras capacidades especiales más allá de la clasificación de imágenes.

## Casos de uso

- Evaluación automatizada de daños tras un tornado: el modelo clasifica fotografías de fachadas tomadas a pie de calle en los seis estados IN-CORE, lo que permite generar inventarios de daños a gran escala sin inspección manual inicial. Es adecuado por su entrenamiento específico en el dataset QSTD y su precisión del 76 % en prueba.
- Triaje de recursos de emergencia: a partir de la distribución de clases predichas en una zona, los equipos de respuesta pueden priorizar áreas con mayor proporción de DS3-DS5 (daño extenso, completo o escombros) para la asignación de ayudas y maquinaria.
- Integración en aplicaciones móviles de inspección ciudadana: dado su tamaño compacto (49 M de parámetros, 0,4 GB de repo), puede desplegarse en servidores modestos o en el borde para clasificar imágenes enviadas por inspectores o ciudadanos durante la fase de respuesta.
- Apoyo a la evaluación de daños en seguros: las aseguradoras pueden usar el modelo como primer filtro para clasificar reclamaciones con fotografías de vista a pie de calle, derivando solo los casos ambiguos a peritaje humano.
- Investigación en visión por computador para desastres: el modelo sirve como línea base reproducible (semilla 42, hiperparámetros documentados) para comparar nuevas arquitecturas o estrategias de aumento de datos en la tarea de evaluación de daños por tornado.
- Monitorización de recuperación a largo plazo: comparando clasificaciones de la misma ubicación en distintos momentos, se puede seguir la evolución del estado de los edificios desde escombros hasta reconstrucción, siempre que se disponga de imágenes georreferenciadas repetidas.
- Generación de datasets etiquetados: el modelo puede preetiquetar grandes volúmenes de imágenes de vista a pie de calle para su posterior revisión humana, acelerando la creación de nuevos conjuntos de datos de daños.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 76,05 | 63,12 | 74,76 | 90,61 |
| TMTD (zero-shot) | 51,82 | 36,70 | 47,70 | 83,95 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de ese conjunto. No se han publicado en la información disponible comparaciones con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 para un único lote de imagen de 224x224, dado el tamaño de 49 M de parámetros (aproximadamente 200 MB de pesos en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1650 en adelante) e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime tras exportación, o el código ASTRA del repositorio del autor (`python main.py --hf_model crumeike/astra-swin-v2-s`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que son herramientas orientadas a modelos de lenguaje.
- Latencia y throughput estimados: no disponible en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU (cientos de imágenes por segundo en lotes), pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA Swin-V2-S | 49,08 M | Imagen 224x224 | Clasificación de daños post-tornado (6 clases) | MIT | Hugging Face (0 descargas) |
| Swin-V2-S preentrenado (ImageNet) | ~49 M | Imagen 224x224 | Clasificación genérica de imágenes (1000 clases) | MIT (según versión) | Ampliamente disponible |
| ResNet-50 | ~25,6 M | Imagen 224x224 | Clasificación genérica de imágenes | BSD-3 | Ampliamente disponible |
| ViT-B/16 | ~86 M | Imagen 224x224 | Clasificación genérica de imágenes | Apache 2.0 (según versión) | Ampliamente disponible |

La comparación con modelos genéricos es limitada porque ASTRA Swin-V2-S está especializado en una tarea de nicho (evaluación de daños por tornado) y no existen en la información disponible modelos comparables entrenados específicamente en QSTD o TMTD. El modelo parte del backbone Swin-V2-S, por lo que su arquitectura y coste computacional son equivalentes a los de la versión preentrenada en ImageNet, pero su rendimiento solo es evaluable en la tarea de daños.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la clasificación de daños por tornado en imágenes de vista a pie de calle; no es un modelo generalista y su uso fuera de ese dominio producirá predicciones sin sentido.
- La generalización zero-shot a otros conjuntos es limitada: en TMTD la accuracy cae al 51,82 % y el Macro-F1 al 36,70 %, lo que indica un rendimiento moderado en dominios no vistos.
- El Macro-F1 en QSTD (63,12) es notablemente inferior a la accuracy (76,05), lo que sugiere un desequilibrio de clases y un rendimiento desigual entre las seis categorías de daño.
- Riesgo de alucinación en sentido figurado: el modelo puede asignar una clase de daño con alta confianza a imágenes ambiguas, mal iluminadas o con oclusión, sin mecanismo de abstención.
- No se documentan sesgos demográficos ni geográficos, pero al entrenarse en un dataset específico (QSTD, tornado de cuatro estados) puede no representar bien tipologías constructivas de otras regiones.
- Los conjuntos QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad completa y la auditoría del entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la exactitud de las evaluaciones de daño.
- No dispone de mecanismos de calibración de incertidumbre ni de explicabilidad documentados; para uso en decisiones críticas se recomienda supervisión humana.
- El repositorio tiene cero descargas y cero likes, por lo que no hay evidencia de uso en producción ni de validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-swin-v2-s
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Artículo científico (DOI): https://doi.org/10.1016/j.eswa.2026.133915
