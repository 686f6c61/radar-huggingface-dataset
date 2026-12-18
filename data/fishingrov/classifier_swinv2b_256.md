# FishingROV/classifier_swinv2b_256

## Resumen

`FishingROV/classifier_swinv2b_256` es un clasificador de imágenes basado en Swin Transformer V2-B, desarrollado por el proyecto independiente FishingROV para taxonomía de vieiras (5 clases: dead, king, queen, recessed y not a scallop) sobre recortes cuadrados de 224 px. Forma parte de un pipeline de detección y clasificación pensado para vídeo submarino de arrastre (drop-down video) recogido en campañas de muestreo de pesquerías.

El modelo se entrenó con el dataset público de Zenodo de un estudio de la Universidad de St Andrews y UHI Shetland sobre identificación de *Pecten maximus* en hábitats marinos naturales, con particiones disjuntas por estación. Es un clasificador puro: no realiza detección, sino que clasifica recortes (ROIs) generados por un detector YOLO previo.

El autor lo mantiene público como salida de investigación provisional y no como herramienta validada de evaluación de stocks. La model card retira las métricas anteriores por problemas de representatividad del conjunto de evaluación y remite a fishingrov.com, donde se indica una puntuación de detección (F1) de en torno al 50 % en imágenes de test con fondo marino vacío incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2-B (timm) |
| Parametros totales | no disponible (SwinV2-B, del orden de 88 M según la arquitectura base de Liu et al. 2022) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT para los pesos; datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (PyTorch con pickle) y TorchScript; el autor indica que las versiones nuevas de FishingROV son safetensors y ONNX |

## Arquitectura y entrenamiento

Swin Transformer V2-B es un transformer jerárquico con atención por ventanas desplazadas que procesa la imagen como parches y construye mapas de características multiescala. El modelo parte de pesos preentrenados en ImageNet (Liu et al. 2022) y se afina para clasificación de 5 clases sobre recortes cuadrados centrados en cajas anotadas por humanos, con padding si es necesario y redimensionado a 224 px. Los negativos se muestrean lejos de las cajas ground truth. No se aplicó aumento de datos.

El conjunto de entrenamiento (`DS-CLS224`, `classifier_data`) deriva del dataset público de Zenodo doi:10.5281/zenodo.10156830: el split de entrenamiento usa las estaciones de los ficheros de entrenamiento de Zenodo y el de validación las estaciones de los ficheros de test, con separación por estación para evitar fuga de información. Las clases se adaptaron a dead, king, queen, recessed y not a scallop. No se documentan detalles de optimizador, épocas, tasa de aprendizaje ni técnicas de regularización en la información disponible.

## Capacidades

- Clasificación de imágenes en 5 clases de taxonomía de vieiras sobre recortes de 224x224 px.
- Clasificación de recortes negativos (fondo marino sin vieira) mediante la clase "not a scallop".
- Integración con `timm` y con el pipeline detector (YOLO) → recorte → clasificador descrito por el autor.
- No realiza detección de objetos ni segmentación.
- No tiene capacidades de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de otro tipo (visión más allá de la clasificación de recortes).

## Casos de uso

- Clasificación de recortes en pipelines de vídeo submarino: el modelo recibe las cajas generadas por un detector YOLO y asigna una de las 5 clases a cada ROI, permitiendo contar y categorizar vieiras en fotogramas de campañas de arrastre.
- Análisis de campañas de muestreo de pesquerías: procesamiento por lotes de los recortes extraídos de vídeo drop-down para obtener recuentos preliminares por clase (king, queen, dead, recessed) que un analista revisa después.
- Filtrado de falsos positivos del detector: la clase "not a scallop" permite descartar recortes que el detector propuso pero que no corresponden a vieiras, reduciendo el ruido antes de la revisión humana.
- Investigación en biología marina: clasificación automática de especímenes en hábitats naturales para estudios de distribución y estado de poblaciones de *Pecten maximus*, siempre con validación humana.
- Etiquetado asistido para construir nuevos datasets: el clasificador preetiqueta recortes de nuevas estaciones que luego se corrigen manualmente, acelerando la anotación.
- Prototipado de sistemas ROV: integración como componente de clasificación en un pipeline de visión a bordo o en tierra para embarcaciones con ROV, con la salvedad de que los resultados son propuestas a verificar.
- Monitorización medioambiental: seguimiento de la proporción de vieiras muertas o recesadas frente a individuos vivos en series de vídeo, como indicador preliminar que requiere confirmación por especialistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card retira explícitamente las métricas anteriores por estar medidas sobre conjuntos con pocos fotogramas de fondo vacío o sobre recortes que no reflejan fotogramas completos de campaña. El único dato público que el autor cita es una puntuación de detección (F1) de aproximadamente el 50 % en imágenes de test retenidas, con fondo marino vacío incluido, publicada en fishingrov.com y referida al pipeline completo, no a este clasificador aislado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un SwinV2-B de ~88 M de parámetros en fp32 el peso ronda los 350 MB, y el repositorio ocupa 0,3 GB, por lo que la inferencia en fp32 o fp16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes pequeños; el autor menciona una RTX 3090 en el pipeline detector → recorte → clasificador.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4070, RTX 4090, entre otras, con margen amplio.
- Opciones de despliegue: `timm`/PyTorch (formato `.pt` o TorchScript); el autor indica que las versiones nuevas de FishingROV usan safetensors y ONNX, pero este checkpoint concreto no los incluye. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como alternativas de la misma categoría (clasificación de imágenes con backbone transformer) podrían considerarse otros modelos de `timm` como SwinV2-T/S, ConvNeXt o ViT-B, pero no hay resultados comparativos medidos sobre este dataset en la información disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FishingROV/classifier_swinv2b_256 | no disponible (~88 M según SwinV2-B) | imagen 224x224 px | F1 de detección ~50 % (pipeline completo, según fishingrov.com) | MIT (pesos), CC BY 4.0 (datos) | Hugging Face |
| SwinV2-B ImageNet (timm) | ~88 M | imagen 256x256 px (configuración base) | no disponible en este dominio | Apache-2.0 (código timm); términos de ImageNet para pesos | timm / Hugging Face |
| Otros clasificadores de `timm` (p. ej. ConvNeXt, ViT) | variable | imagen variable | no disponible en este dominio | variable según checkpoint | timm / Hugging Face |

## Limitaciones y advertencias

- Modelo provisional de investigación: el autor lo describe como salida temprana, no como pipeline actual ni herramienta validada de evaluación de stocks.
- Solo clasifica recortes; no detecta objetos ni procesa fotogramas completos por sí solo.
- Entrenado únicamente con la distribución de las campañas de St Andrews; la generalización a otras zonas, cámaras o condiciones de iluminación es desconocida.
- La clase "king" es la más débil y se esperan confusiones en casos límite.
- Riesgo de alucinación/clasificación errónea: el autor recomienda tratar cualquier salida como una propuesta a revisar por una persona.
- Las métricas anteriores se retiraron por problemas de representatividad del conjunto de evaluación; no hay cifras fiables por clase publicadas en la card.
- Los ficheros `.pt` y TorchScript usan pickle de Python y pueden ejecutar código al cargarse: cargarlos solo desde el repositorio oficial.
- Licencia de pesos MIT, pero los datos de entrenamiento son CC BY 4.0 y exigen mantener la atribución de la sección de créditos en cualquier reutilización.
- Los pesos parten de SwinV2 preentrenado en ImageNet, cuyos términos son de uso en investigación; no está claro si se trasladan a los pesos afinados, por lo que conviene revisarlos para uso comercial.
- El proyecto no está afiliado ni respaldado por los autores del dataset, sus instituciones, NatureScot ni Marine Scotland.

## Enlaces

- Hugging Face: https://huggingface.co/FishingROV/classifier_swinv2b_256
- Web del proyecto: https://fishingrov.com
- Dataset de origen (Zenodo): https://doi.org/10.5281/zenodo.10156830
- Artículo PLOS ONE: https://doi.org/10.1371/journal.pone.0327824
- Informe de campaña (Scottish Marine and Freshwater Science): https://doi.org/10.7489/12365-1
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
