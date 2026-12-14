# crumeike/astra-efficientnet-b6

## Resumen

ASTRA EfficientNet-B6 es un modelo de clasificación de imágenes especializado en la evaluación de daños estructurales en edificios tras el paso de un tornado, a partir de imágenes de vista a pie de calle. Lo desarrolla un equipo académico liderado por Robinson Umeike y publicado en la revista *Expert Systems in Applications* (2026) bajo el marco del proyecto ASTRA (Architectural Insights for Post-Tornado Damage Recognition). El modelo parte de la arquitectura EfficientNet-B6 preentrenada y se afina sobre el conjunto de datos Quad-State Tornado Damage (QSTD) para predecir seis estados de daño según la taxonomía IN-CORE (DS0 a DS5).

El problema que resuelve es la clasificación automática y estandarizada del grado de daño en edificaciones tras un desastre natural, una tarea que tradicionalmente requiere inspección visual humana y que resulta crítica para la respuesta de emergencias, la evaluación de pérdidas y la planificación de la reconstrucción. Su relevancia radica en que aplica una taxonomía ordinal reconocida (IN-CORE) y reporta métricas de rendimiento tanto en el conjunto de test como en un escenario de transferencia zero-shot a otro conjunto de datos (TMTD), lo que permite valorar su capacidad de generalización.

El modelo tiene 40,97 millones de parámetros, procesa imágenes redimensionadas a 224x224 píxeles y se distribuye en formato safetensors con licencia MIT, lo que facilita su uso comercial y su integración en pipelines de evaluación de daños. No es un modelo de lenguaje ni multimodal generativo: es un clasificador de imágenes puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B6 (CNN, familia EfficientNet) |
| Parametros totales | 40.973.966 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional EfficientNet-B6, una variante de la familia EfficientNet que escala de forma compuesta la profundidad, anchura y resolución de la red. El modelo parte de pesos preentrenados en ImageNet y se afina para la tarea de clasificación de daños con seis clases ordinales (DS0 a DS5). La entrada se redimensiona a 224x224 píxeles y se normaliza con la media y desviación estándar de ImageNet. La cabeza de clasificación produce seis logits, y los índices de clase siguen el orden de etiquetas DS0 a DS5.

El entrenamiento se realizó sobre el conjunto QSTD con los siguientes hiperparámetros: optimizador Adam, learning rate 0,0001, weight decay 0, batch size 64, función de pérdida cross-entropy, sin scheduler, dropout 0, aumento de datos básico, 100 épocas con paciencia de 10 y semilla 42. La ejecución se identifica como `efficientnet_b6_20250602_031100`. No se documenta el número exacto de imágenes de entrenamiento ni la composición del dataset, que según la model card está pendiente de publicación. Tampoco se indica si hubo técnicas de regularización adicionales, balanceo de clases o ajuste ordinal específico, pese a que se reporta una métrica de "Ordinal Top-1 Accuracy".

## Capacidades

- Clasificación de imágenes de vista a pie de calle en seis estados de daño estructural (DS0 sin daño, DS1 leve, DS2 moderado, DS3 extenso, DS4 completo, DS5 escombros) según la taxonomía IN-CORE.
- Evaluación de daños post-tornado en edificaciones, orientada a respuesta ante desastres y evaluación de pérdidas.
- Transferencia zero-shot a otros conjuntos de datos de daños (evaluado en TMTD sin entrenamiento previo en ese dominio).
- Salida de clase única (clasificación multiclase), no detección de objetos ni segmentación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión generativa; es un clasificador puro.
- No dispone de modo "thinking" ni capacidades de audio.

## Casos de uso

- Evaluación rápida de daños tras un tornado: el modelo clasifica imágenes de calle en uno de los seis estados IN-CORE, permitiendo priorizar inspecciones humanas en las zonas con daño extenso o completo (DS3-DS4) y agilizar la asignación de recursos de emergencia.
- Triaje de imágenes en plataformas de crowdsourcing: integrado en un pipeline que recibe fotos ciudadanas georreferenciadas, el modelo etiqueta automáticamente el grado de daño y filtra las imágenes que requieren revisión experta, reduciendo la carga de los analistas.
- Estimación de pérdidas y seguros: las aseguradoras pueden usar la clasificación ordinal para una primera estimación del grado de afectación de edificaciones a partir de imágenes de campo, complementando las inspecciones presenciales.
- Planificación de la reconstrucción: los ayuntamientos y agencias de gestión de desastres pueden agregar las predicciones por zona para identificar áreas con daño severo y priorizar la reconstrucción.
- Investigación en resiliencia estructural: el modelo sirve como línea base reproducible (licencia MIT, pesos públicos) para comparar nuevas arquitecturas de evaluación de daños en el marco del proyecto ASTRA.
- Monitorización post-evento en series temporales de imágenes: al ser un clasificador ligero (40,97 M de parámetros), puede ejecutarse sobre lotes de imágenes de vista a pie de calle recogidas en campañas de campo para generar mapas de daño por manzana o calle.
- Evaluación zero-shot en nuevos eventos: dado su rendimiento en TMTD sin entrenamiento previo, puede desplegarse como primer filtro en tornados de los que no se dispone de datos etiquetados, con revisión humana posterior.

## Benchmarks y rendimiento

| Evaluación | Accuracy | Macro-F1 | Weighted-F1 | Ordinal Top-1 Acc. |
|---|---|---|---|---|
| QSTD test | 76,53 | 64,52 | 75,33 | 90,73 |
| TMTD (zero-shot) | 45,26 | 32,42 | 43,92 | 69,24 |

Los resultados de TMTD son zero-shot: el modelo no se entrenó con imágenes de ese conjunto. No se han publicado en la información disponible comparaciones con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 para los 40,97 M de parámetros más activaciones de una imagen a 224x224; en FP16 se reduce a la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas modernas son suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada de los últimos años y en muchas integradas.
- Opciones de despliegue: PyTorch nativo (carga vía `hub.load_model` del repositorio ASTRA), exportación a ONNX o TorchScript para servir con TensorRT, ONNX Runtime o TorchServe; también es viable en CPU para lotes pequeños.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser una CNN de 40,97 M de parámetros con entrada 224x224, se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASTRA EfficientNet-B6 | 40,97 M | 224x224 px | Clasificación de daño post-tornado (6 clases IN-CORE) | MIT | Hugging Face |
| EfficientNet-B6 (ImageNet) | ~43 M | 528x528 px (nativo) | Clasificación genérica ImageNet | Apache 2.0 (según implementación) | Amplia |
| ResNet-50 | ~25,6 M | 224x224 px | Clasificación genérica ImageNet | BSD/Apache según implementación | Amplia |

No se dispone en la información proporcionada de comparativas con otros modelos especializados en evaluación de daños post-desastre (por ejemplo, variantes entrenadas en xBD o similares), por lo que la comparación se limita a arquitecturas base genéricas.

## Limitaciones y advertencias

- Rendimiento limitado en transferencia zero-shot: la accuracy cae del 76,53 % en QSTD al 45,26 % en TMTD, y el Macro-F1 del 64,52 al 32,42, lo que indica una generalización débil a nuevos eventos y dominios visuales.
- Desbalanceo de clases probable: la diferencia entre accuracy (76,53) y Macro-F1 (64,52) sugiere que las clases minoritarias (posiblemente DS5 escombros o DS1 leve) se predicen peor.
- Sesgos de dominio: entrenado únicamente en el conjunto QSTD (tornados en una región concreta de EE. UU.); puede degradarse en otras geografías, tipologías constructivas, condiciones de iluminación o ángulos de cámara.
- Riesgo de clasificación errónea en imágenes ambiguas o de baja calidad; no se documenta calibración de probabilidades ni umbrales de confianza.
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento; su uso está restringido a clasificación de imágenes.
- Los datasets QSTD y TMTD están pendientes de publicación, lo que dificulta la reproducibilidad completa del entrenamiento y la evaluación independiente.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre el cumplimiento de normativas sectoriales (seguros, emergencias).
- El modelo no detecta ni localiza edificios individuales: clasifica la imagen completa, por lo que imágenes con varios edificios pueden producir etiquetas ambiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crumeike/astra-efficientnet-b6
- Repositorio de código ASTRA: https://github.com/crumeike/ASTRA
- Paper (DOI): https://doi.org/10.1016/j.eswa.2026.133915
