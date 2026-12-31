# ashmeera/pothole-detr

## Resumen

pothole-detr es un detector de baches de clase unica disenado para ortofotos cenitales de carretera capturadas con dron en la provincia de Gandaki (Nepal). El modelo lo ha desarrollado el usuario ashmeera y se publica en Hugging Face bajo la libreria lightly-train, con un pipeline de deteccion de objetos. La arquitectura es LT-DETR: un backbone ConvNeXt-Tiny de DINOv3 congelado al que se acopla un decodificador RT-DETRv2, lo que lo convierte en un detector tipo DETR optimizado para entrenamiento ligero y despliegue en inferencia.

Su relevancia actual radica en que combina un backbone de fundacion auto-supervisado (DINOv3) con un decodificador moderno de deteccion sin NMS, entrenado sobre imagenes a 1 cm/pixel reescaladas a 1024 px, de modo que el modelo opera a 2 cm por pixel. El repositorio ocupa 0,5 GB e incluye un checkpoint de LightlyTrain, un modelo ONNX en fp32 con entradas fijas de 1024x1024 y las licencias aplicables.

El caso de uso principal es el inventario automatico de dano en firmes a partir de ortomosaicos aereos, un escenario donde las herramientas genericas de deteccion suelen rendir mal por la escala y la verticalidad de la imagen. El modelo es pequeno y cabe en GPU de consumo, pero su licencia mixta (AGPL-3.0 y DINOv3) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LT-DETR: backbone DINOv3 ConvNeXt-Tiny congelado + decodificador RT-DETRv2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 1024x1024) |
| Tipos de cuantizacion | no disponible; se publica modelo ONNX en fp32 |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0-and-dinov3-license (doble licencia: AGPL-3.0 para el decodificador y DINOv3 License para el backbone) |
| Formato de pesos | checkpoint.pt (LightlyTrain), model.onnx (fp32), config.yaml |

Detalles adicionales de la entrada y salida del modelo ONNX:

| Aspecto | Valor |
|---|---|
| Entrada ONNX | `images` de forma [B, 3, 1024, 1024] normalizada a 0..1 |
| Salida ONNX `logits` | [B, 300, 1] |
| Salida ONNX `boxes` | [B, 300, 4], en formato cxcywh normalizado |
| Resolucion efectiva de entrenamiento | 1024 px tras reescalar chips de 2048 px a 1 cm/pixel, es decir, 2 cm/pixel |
| Clases | una unica clase: bache |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo sigue la plantilla LT-DETR de LightlyTrain 0.18.2: utiliza un backbone ConvNeXt-Tiny inicializado con DINOv3 y congelado durante el ajuste, y sobre sus caracteristicas entrena un decodificador RT-DETRv2 que produce directamente 300 cajas con sus puntuaciones, sin necesidad de supresion no maxima (NMS). El decodificador parte de los pesos COCO-pretrained de LT-DETR de LightlyTrain, y la arquitectura del decodificador procede de RT-DETR (Apache-2.0).

El entrenamiento se realizo sobre el dataset ashmeera/roadsurfacenepal (revision d9cf03f7f38079d24c16a93111880c152d05226b), dividido por grupos de carretera, en concreto el fold 5 de una validacion cruzada de cinco folds. Los conjuntos son: entrenamiento con 1995 chips (Kanthekhola; Kudule y Baglung; Pokhara), validacion con 1099 chips (Bihukot) y test con 380 chips (Tatopani y Pokhara Baglung Highway). Se entreno durante 30 epocas con learning rate 5e-4 y weight decay 3e-4, conservando la epoca con mejor mAP en IoU 0.25 sobre validacion.

Las imagenes de entrenamiento son chips de 2048 px a 1 cm/pixel reescalados a 1024 px, por lo que el modelo trabaja a 2 cm/pixel. La herramienta `pothole-detr predict` remuestrea cada ortofoto RGB de 8 bits en CRS metrico o Mercator a 2 cm antes de la deteccion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos de una sola clase: baches en ortofotos cenitales de carretera.
- Salida de hasta 300 cajas por imagen con puntuacion de confianza y coordenadas normalizadas cxcywh.
- Funcionamiento sobre ortomosaicos georreferenciados en CRS metrico o Mercator, con remuestreo automatico a 2 cm/pixel en la herramienta de prediccion.
- Inferencia en ONNX fp32 con forma de entrada fija [B, 3, 1024, 1024], adecuada para despliegue en servidor o en pipeline por lotes.
- Reentrenamiento y ajuste fino mediante `pothole-detr finetune` a partir del checkpoint de LightlyTrain.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingue.

## Casos de uso

- Inventario de baches a partir de ortomosaicos de dron: alimentar el modelo ONNX con teselas de 1024 px remuestreadas a 2 cm/pixel para obtener cajas por tesela, proyectarlas de vuelta al CRS original y construir un mapa de dano del firme. Encaja porque el modelo fue entrenado exactamente con esa escala y ese tipo de imagen cenital.
- Planificacion de mantenimiento vial: usar las detecciones agregadas por tramo de carretera para priorizar reparaciones y estimar superficies afectadas, aprovechando que la salida incluye cajas normalizadas y un umbral de confianza ajustable.
- Monitorizacion temporal de carreteras: repetir la inferencia sobre vuelos realizados en campanas distintas para detectar aparicion o crecimiento de baches comparando detecciones entre fechas.
- Revision de calidad post-vuelo: ejecutar el modelo como filtro automatico sobre las ortofotos recien generadas y marcar tramos con densidad de baches para revision humana, reduciendo el volumen de imagen que debe inspeccionarse manualmente.
- Ajuste a una nueva region: reentrenar con `pothole-detr finetune` sobre bloques etiquetados de la nueva zona y recalibrar el umbral de confianza, dado que en los cinco folds el mejor umbral oscilo entre 0,22 y 0,35.
- Integracion en pipelines geoespaciales: el modelo ONNX con salida determinista de cajas normalizadas permite encadenarlo a herramientas de SIG que reproyecten detecciones y las crucen con la red viaria.
- Investigacion sobre deteccion de dano en firmes con backbones de fundacion: la combinacion DINOv3 congelado y RT-DETRv2 sirve como linea base reproducible sobre el dataset publico roadsurfacenepal, con particion por grupos de carretera documentada.

## Benchmarks y rendimiento

Las cajas se emparejan uno a uno en IoU 0,25 con evaluacion COCO. El umbral de confianza se elige por mejor F2 en validacion y luego se aplica a las carreteras de test.

| Modelo | Umbral | Precision | Recall | F2 | mAP25 |
|---|---|---|---|---|---|
| Este modelo, carreteras de test | 0,307 | 0,608 | 0,734 | 0,705 | 0,731 |
| Media de los cinco folds, cada fold sobre su grupo de carretera reservado | 0,22 a 0,35 | 0,55 | 0,69 | 0,652 | 0,668 |

No hay resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un detector de objetos especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,5 GB de repositorio en fp32 y un backbone ConvNeXt-Tiny, la huella de inferencia es pequena y previsiblemente cabe en GPU de consumo, aunque no se publican cifras verificadas.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (por ejemplo GPU NVIDIA con CUDA) deberia poder ejecutar el modelo, sin que la model card lo confirme.
- Cabe en GPU de consumo: si, por el tamano del repositorio, sin datos de VRAM medidos.
- Opciones de despliegue: ONNX Runtime para `model.onnx` (fp32, entrada [B, 3, 1024, 1024]); LightlyTrain y la herramienta `pothole-detr` del repositorio GitHub para entrenamiento, ajuste fino y prediccion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia arquitectonica, el propio repositorio cita RT-DETR (Apache-2.0) como origen del decodificador y LightlyTrain LT-DETR (AGPL-3.0) como origen de los pesos del decodificador, pero no se ofrecen metricas de esos modelos frente a pothole-detr en el dataset de baches.

| Modelo | Categoria | Parametros | Contexto | Rendimiento en el dataset | Licencia |
|---|---|---|---|---|---|
| pothole-detr | Detector de baches (LT-DETR) | no disponible | no aplica | F2 0,705 y mAP25 0,731 en test | AGPL-3.0 + DINOv3 |
| RT-DETR | Detector general | no disponible | no aplica | no disponible | Apache-2.0 |
| LT-DETR COCO-pretrained | Detector general (LightlyTrain) | no disponible | no aplica | no disponible | AGPL-3.0 |

## Limitaciones y advertencias

- Sesgos por dominio: el modelo fue entrenado exclusivamente con ortofotos cenitales de dron de Gandaki Province (Nepal); no hay evidencia de generalizacion a otras regiones, a imagenes oblicuas, a fotografia a nivel de calle ni a otro tipo de vehiculo o sensor.
- Escala estricta: el modelo asume 2 cm/pixel tras remuestreo; usar imagenes a otra escala o sin remuestrear reducira la precision.
- Solapamiento de chips: los chips se solapan al 50 %, de modo que un bache cerca del borde puede contarse mas de una vez; es necesario un paso de fusion o deduplicacion.
- Precision en ortofotos completas: las metricas se miden en chips a lo largo de la carretera; en ortofotos completas con tejados y campos la precision puede ser inferior.
- Umbral dependiente de la zona: el mejor umbral oscilo entre 0,22 y 0,35 en los cinco folds, por lo que una nueva area deberia calibrar su propio umbral con unos bloques etiquetados; se recomienda 0,307 como punto de partida.
- Clase unica: no distingue tipos de dano ni severidad, solo bache.
- Riesgo de alucinacion: no aplica como tal, pero puede producir falsos positivos en superficies oscuras o texturas irregulares; requiere validacion humana sobre los resultados.
- Licencia restrictiva para produccion: los pesos combinan la DINOv3 License (backbone, con sus propias restricciones sobre obras derivadas) y la AGPL-3.0 del decodificador (pesos LT-DETR), que exige una licencia comercial para uso en entornos comerciales segun el aviso de LightlyTrain. Es imprescindible revisar ambas antes de cualquier despliegue comercial.
- Datos de entrenamiento bajo CC BY 4.0, independiente de la licencia de los pesos.
- No hay informacion sobre latencia, throughput ni requisitos de hardware medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashmeera/pothole-detr
- Dataset: https://huggingface.co/datasets/ashmeera/roadsurfacenepal
- Repositorio de codigo (entrenamiento, ajuste fino y prediccion): https://github.com/Ashmeeradahal/pothole-detr
- LightlyTrain: https://github.com/lightly-ai/lightly-train
- Licencia LightlyTrain: https://docs.lightly.ai/train/stable/index.html#license
- Licencia DINOv3: https://huggingface.co/ashmeera/pothole-detr/blob/main/LICENSE-DINOv3.md
- RT-DETR: https://github.com/lyuwenyu/RT-DETR
