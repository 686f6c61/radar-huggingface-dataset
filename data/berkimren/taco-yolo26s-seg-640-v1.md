# berkimren/taco-yolo26s-seg-640-v1

## Resumen

`taco-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario `berkimren`. Su propósito es detectar y segmentar residuos y basura en imágenes del mundo real, cubriendo las 60 categorías del conjunto de datos TACO (Trash Annotations in Context). El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a 640 píxeles durante hasta 100 épocas en una sola GPU.

Se trata de un baseline experimental más que de un detector listo para producción: el propio autor advierte que las métricas son bajas (mAP@50 de caja del 16,7 % y mAP@50-95 del 12,8 %). Su interés radica en servir como punto de partida reproducible para tareas de visión por computador orientadas a medio ambiente, con una licencia AGPL-3.0 derivada del uso de Ultralytics.

El modelo se distribuye a través de Hugging Face con la librería `ultralytics`, un tamaño de repositorio de 0,0 GB (pesos ligeros) y 21 descargas registradas. No se declaran idiomas soportados porque la tarea es puramente visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (red neuronal convolucional de detección y segmentación de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de imagen, sin componente lingüístico) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | `.pt` (formato nativo de Ultralytics/PyTorch, archivo `best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red convolucional de una sola etapa diseñada para detección de objetos y segmentación de instancias. La variante "S" (small) reduce el número de canales y capas respecto a las variantes M/L/X, lo que la hace adecuada para inferencia en tiempo real o en GPUs de gama media. La resolución de entrenamiento e inferencia es de 640 píxeles.

El ajuste fino parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 épocas sobre una única GPU en la plataforma EVREN. El conjunto de datos es `berkimren/taco-litter-exif-fixed-coco`, una versión revisada del dataset TACO (Proença y Simões, 2020) con 1.500 imágenes y 4.784 anotaciones distribuidas en 60 categorías de residuos. En esta versión se ha horneado la orientación EXIF en los píxeles y se han aplanado las carpetas por lotes en una única carpeta `images`; el dataset no incluye partición (split) predefinida. No se documenta el uso de técnicas como RLHF, DPO o aumentos de datos específicos más allá del pipeline estándar de Ultralytics.

## Capacidades

- Detección de objetos y segmentación de instancias sobre imágenes RGB de escenas reales con residuos.
- Clasificación en 60 categorías de basura (latas, botellas, bolsas, cartones, colillas, vidrio, plásticos, etc.).
- Inferencia a resolución fija de 640 píxeles con el pipeline estándar de Ultralytics (`model.predict`).
- Salida con cajas delimitadoras y máscaras de instancia por objeto detectado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking mode), visión de vídeo nativa ni audio.

## Casos de uso

- **Monitorización de residuos en espacios públicos**: el modelo puede procesar fotogramas de cámaras fijas o móviles para localizar y segmentar basura en aceras, parques o playas, generando mapas de puntos calientes de acumulación de residuos.
- **Auditoría de limpieza urbana**: integrado en un pipeline de inspección, permite cuantificar la presencia de residuos por categoría (por ejemplo, colillas o botellas) en lotes de imágenes capturadas por operarios municipales, siempre que se acepte su precisión limitada como filtro preliminar.
- **Clasificación automática en plantas de reciclaje**: como componente de un sistema de visión en cinta transportadora, puede segmentar objetos reciclables (latas, botellas, cartones) y servir de base para un clasificador posterior o para reentrenamiento con datos propios.
- **Investigación en visión por computador medioambiental**: el modelo funciona como baseline reproducible para comparar arquitecturas YOLO o estrategias de aumento de datos sobre el dataset TACO, gracias a que el autor publica métricas por clase y el dataset de entrenamiento.
- **Aplicaciones móviles de citizen science**: al ser un modelo "small" y ligero, puede desplegarse en dispositivos con GPU modesta o en el borde (edge) para que usuarios fotografíen residuos y obtengan una etiqueta automática aproximada.
- **Generación de datasets etiquetados de forma semi-automática**: las máscaras predichas pueden usarse como preanotaciones para revisión humana en proyectos de etiquetado de residuos, acelerando la creación de nuevos conjuntos de datos.
- **Prototipos de robótica de recogida**: en un robot móvil de limpieza, el modelo puede proporcionar la localización aproximada de residuos para que un brazo o aspirador planifique la recogida, aunque la baja precisión exige validación adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 16,7 % | 16,5 % |
| mAP@50-95 | 12,8 % | 12,3 % |
| Precision | 29,1 % | 28,7 % |
| Recall | 22,4 % | 22,0 % |

Algunas clases destacan por encima de la media: Food Can (AP@50 68,9 %), Clear plastic bottle (50,7 %), Six pack rings (50,2 %) y Metal lid (49,8 %). En el extremo opuesto, numerosas categorías presentan AP@50 de 0,0 % (Battery, Glass cup, Pizza box, Food waste, Spread tub, Tupperware, Paper straw, Scrap metal, Toilet tube, Other plastic cup, Carded blister pack, Plastified paper bag, Aluminium blister pack, Other plastic container). El autor califica explícitamente el modelo como baseline y no como detector terminado.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la información proporcionada. Por el tamaño "small" de YOLO26S-SEG a 640 px, la inferencia cabe holgadamente en GPUs de consumo, pero no se publican cifras exactas.
- **GPU recomendadas**: no se especifican. El entrenamiento se realizó en una sola GPU en la plataforma EVREN sin detallar el modelo.
- **GPU de consumo**: el formato `.pt` de Ultralytics y la variante "small" sugieren compatibilidad con GPUs consumer (por ejemplo, RTX 3060 o superiores), aunque no hay confirmación en la documentación.
- **Opciones de despliegue**: el uso documentado es mediante la librería `ultralytics` en Python (`YOLO(...).predict(...)`). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia cualitativa, el modelo pertenece a la familia Ultralytics YOLO (variantes S/M/L/X con licencia AGPL-3.0), pero no se aportan métricas de otros modelos YOLO ni de alternativas de segmentación sobre TACO en la documentación proporcionada.

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taco-yolo26s-seg-640-v1 | no disponible | 640 px | mAP@50 16,7 % (box) | AGPL-3.0 | Hugging Face |
| Alternativas YOLO de Ultralytics | no disponible | 640 px | no disponible | AGPL-3.0 | Hugging Face / GitHub |
| Otros detectores sobre TACO | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- **Rendimiento bajo**: mAP@50 de 16,7 % y recall del 22,4 %; el propio autor lo describe como baseline y no como detector finalizado. No es apto para producción sin reentrenamiento o ajuste adicional.
- **Clases sin detección**: 14 de las 60 categorías presentan AP@50 de 0,0 %, lo que implica que el modelo no reconoce esos tipos de residuos.
- **Riesgo de falsos positivos y negativos**: la precisión del 29,1 % indica una proporción elevada de detecciones incorrectas; en aplicaciones críticas debe combinarse con verificación humana.
- **Restricciones de licencia**: los pesos están bajo AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- **Licencia de los datos**: las anotaciones son CC BY 4.0, pero las fotografías originales provienen de fuentes de licencia abierta; debe verificarse la licencia de cada imagen individual en el proyecto TACO antes de reutilizarla.
- **Resolución fija**: el modelo está entrenado a 640 px; el rendimiento puede degradarse con imágenes de mayor resolución o con objetos muy pequeños.
- **Sesgos del dataset**: TACO contiene escenas del mundo real con una distribución de clases desigual; las categorías poco representadas (las que aparecen con AP 0 %) están claramente infrarrepresentadas.
- **Sin partición documentada**: el dataset de entrenamiento no incluye split, por lo que la reproducibilidad de la evaluación depende de cómo se haya dividido internamente.
- **Sin información de cuantización ni despliegue en edge**: no se documentan formatos exportados ni requisitos de hardware verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/taco-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/taco-litter-exif-fixed-coco
- Paper TACO (DOI): https://doi.org/10.48550/arXiv.2003.06975
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/taco-yolo26s-seg-640-v1
- Librería Ultralytics: no se proporciona enlace en la información disponible.
