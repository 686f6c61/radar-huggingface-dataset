# ipartzix/leafscan-efficientnet-b0

## Resumen

LeafScan AI es un clasificador de imagenes de hojas basado en EfficientNet-B0 preentrenado en ImageNet y afinado por el usuario ipartzix para detectar 19 clases de enfermedades y estados sanos en cultivos de maiz, patata, arroz, tomate y trigo. El modelo se distribuye a traves de Hugging Face con el pipeline `image-classification` y se entrena sobre el dataset LeafScanAI, compuesto por 22.169 imagenes fusionadas de PlantVillage y del dataset Mendeley "15 Crop and 45 Disease".

La relevancia practica del modelo reside en su tamano reducido (EfficientNet-B0 es una CNN compacta de aproximadamente 5,3 millones de parametros) y en su licencia permisiva CC-BY-4.0, lo que facilita su despliegue en entornos agricolas con recursos limitados, como dispositivos moviles o sistemas embebidos. El autor reporta una precision del 96,38% y un macro-F1 de 0,9560 sobre un conjunto de test de 3.234 imagenes.

No obstante, el repositorio no contiene pesos publicados (tamano 0.0 GB) ni resultados de benchmarks comparativos frente a otros modelos, y la propia model card advierte de que las imagenes provienen de entornos controlados y semiconcontrolados, por lo que el rendimiento en fotos de campo reales no ha sido validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, preentrenada en ImageNet) |
| Parametros totales | no disponible (EfficientNet-B0 estandar: ~5,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea EfficientNet-B0, una red neuronal convolucional que escala profundidad, anchura y resolucion de forma compuesta mediante bloques MBConv con atencion squeeze-and-excitation. Se parte de pesos preentrenados en ImageNet y se realiza un ajuste fino para clasificacion de 19 clases de hojas sanas y enfermas en cinco cultivos.

El entrenamiento se llevo a cabo sobre el dataset LeafScanAI tras eliminar 614 imagenes duplicadas exactas mediante hash MD5, con una division estratificada 70/15/15 (15.088 imagenes de entrenamiento, 3.233 de validacion y 3.234 de test). Se uso perdida de entropia cruzada ponderada por clase, optimizador AdamW con tasa de aprendizaje 1e-3 y weight decay 1e-4, planificador ReduceLROnPlateau, 12 epocas y tamano de lote 32. Las tecnicas de aumento de datos incluyeron recorte redimensionado aleatorio, volteo horizontal y rotacion de 15 grados, con entrada de 224x224 y normalizacion ImageNet. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo discriminativo de vision.

## Capacidades

- Clasificacion de imagenes de hojas en 19 clases (sanas y enfermas) para maiz, patata, arroz, tomate y trigo.
- Inferencia sobre imagenes RGB de 224x224 con normalizacion ImageNet.
- Deteccion de enfermedades foliares especificas, con especial debilidad documentada en Rice Brown Spot (F1 0,798, recall 0,707).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (es un modelo de vision sin componente textual).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Aplicacion movil de diagnostico agricola: el modelo puede clasificar una foto de hoja tomada con el movil y devolver la clase de enfermedad o estado sano, aprovechando el bajo coste computacional de EfficientNet-B0 para inferencia en dispositivo.
- Monitorizacion en invernadero: integrado en un sistema de camaras fijas que captura imagenes periodicas de cultivos de tomate o patata y alerta al agricultor cuando aparece una clase enferma.
- Triaje en estaciones de campo: despliegue en Raspberry Pi o dispositivos similares para clasificar muestras de hojas recogidas manualmente, dado el reducido numero de parametros del modelo.
- Filtrado previo en pipelines de analisis de imagenes aereas o de dron: el modelo puede actuar como primera etapa para descartar imagenes sin hojas o clasificar rapidamente parcelas de arroz, maiz o trigo.
- Herramienta educativa y de extension agraria: aplicacion web que permite a tecnicos y estudiantes subir una imagen y obtener la clase predicha junto con la confianza, para formacion en fitopatologia.
- Generacion de alertas tempranas en cooperativas: procesamiento por lotes de imagenes enviadas por agricultores para agregar estadisticas de incidencia por cultivo y region, siempre que se valide antes el rendimiento en campo real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy (test, 3.234 imagenes) | 96,38% |
| Macro-F1 (test) | 0,9560 |
| F1 clase mas debil (Rice Brown Spot) | 0,798 |
| Recall clase mas debil (Rice Brown Spot) | 0,707 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de EfficientNet-B0 (~5,3 M de parametros) se estima un consumo inferior a 1 GB en precision FP32, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse en CPU y en GPU de gama baja, pero no se documentan recomendaciones.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, aunque no se aporta confirmacion en la model card.
- Opciones de despliegue: no disponibles; al ser un modelo PyTorch con pipeline `image-classification`, seria desplegable con TorchServe, ONNX Runtime o via Hugging Face Inference, pero no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeafScan AI (EfficientNet-B0) | no disponible (~5,3 M estandar) | 224x224 px | Accuracy 96,38%, macro-F1 0,9560 | cc-by-4.0 | Repositorio HF sin pesos publicados (0.0 GB) |
| EfficientNet-B0 ImageNet | ~5,3 M | 224x224 px | No aplica a clasificacion de enfermedades | Apache 2.0 (segun implementacion) | Ampliamente disponible |
| Otros clasificadores de enfermedades foliares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma tarea especifica.

## Limitaciones y advertencias

- Las imagenes de entrenamiento y test provienen de entornos controlados y semiconcontrolados; el rendimiento en fotos de campo reales no ha sido validado, lo que supone un riesgo importante para uso en produccion agricola.
- El repositorio figura con 0.0 GB y no se confirma la disponibilidad de pesos entrenados; sin pesos, el modelo no es utilizable directamente.
- Riesgo de alucinacion o clasificacion erronea en clases poco representadas: Rice Brown Spot presenta F1 0,798 y recall 0,707, lo que indica confusiones frecuentes.
- Sesgos potenciales derivados de la composicion del dataset (PlantVillage y Mendeley) y de la distribucion de clases, no documentados en detalle.
- Limitacion de dominio: solo cubre cinco cultivos (maiz, patata, arroz, tomate, trigo) y 19 clases; no generaliza a otras especies ni a condiciones de iluminacion o fondo no vistas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero no se documentan terminos adicionales del autor.
- No se documentan requisitos de atribucion especificos ni avisos sobre datos personales en las imagenes del dataset.
- No se han publicado benchmarks comparativos ni validacion externa, por lo que las metricas reportadas deben considerarse preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ipartzix/leafscan-efficientnet-b0
- Dataset LeafScanAI: https://huggingface.co/datasets/ipartzix/LeafScanAI
- Dataset PlantVillage (referenciado): no disponible como enlace en la informacion proporcionada
- Dataset Mendeley "15 Crop and 45 Disease" (referenciado): no disponible como enlace en la informacion proporcionada
- Archivos auxiliares mencionados (classification_report.txt, confusion_matrix.png): no disponibles como enlaces directos en la informacion proporcionada
