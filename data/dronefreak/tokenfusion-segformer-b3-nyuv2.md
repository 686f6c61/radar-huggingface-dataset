# dronefreak/tokenfusion-segformer-b3-nyuv2

## Resumen

TokenFusion (SegFormer-B3) entrenado sobre NYUv2 es un modelo de segmentacion semantica RGB-D que combina una backbone SegFormer-B3 (MiT-B3) con el mecanismo de fusion de tokens multimodales propuesto en el paper "Multimodal Token Fusion for Vision Transformers" (CVPR 2022). Desarrollado originalmente por Yikai Wang, Xinghao Chen, Lele Cao, Wenbing Huang, Fuhun Sun y Yunhe Wang (Universidad de Tsinghua y Huawei Noah's Ark Lab), el modelo resuelve el problema de fusionar informacion de dos modalidades (imagen RGB y mapa de profundidad) dentro de un transformer de vision, sustituyendo tokens redundantes o poco informativos de una modalidad por tokens de la otra.

Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que redistribuye los pesos oficiales sin modificacion, anadiendo una copia en `model.safetensors` y un `config.json`. El checkpoint tiene 45,9 millones de parametros y esta pensado para segmentacion semantica densa de interiores sobre el dataset NYUv2, con 40 clases de escena interior.

Es relevante para desarrolladores que necesitan un baseline reproducible de segmentacion RGB-D con licencia MIT y pesos en formato safetensors, aunque conviene tener claro que no es un modelo generativo ni un LLM: es un segmentador especializado que requiere el codigo oficial para construirse y ejecutarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TokenFusion sobre backbone SegFormer-B3 (MiT-B3), transformer de vision con fusion de tokens multimodales |
| Parametros totales | 45.917.818 (45,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen RGB + profundidad) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; pesos en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch original (`model-best.pth.tar`) |

## Arquitectura y entrenamiento

La arquitectura parte de SegFormer-B3, un transformer jerarquico con encoder MiT-B3 que produce representaciones multiescala, y anade el modulo de TokenFusion del paper de CVPR 2022. Este modulo evalua la importancia de los tokens de cada modalidad (RGB y profundidad) y reemplaza los tokens menos informativos de una modalidad por los correspondientes de la otra, de forma que la red aprende a combinar informacion complementaria sin duplicar capacidad. El resultado es un segmentador denso que predice una mascara semantica por pixel.

El entrenamiento se realizo sobre NYUv2, un dataset de escenas interiores con anotaciones densas de 40 clases y mapas de profundidad asociados. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset mas alla de la referencia a NYUv2, y tampoco documenta el uso de RLHF, DPO ni tecnicas de alineacion (no aplicables a un modelo de vision supervisado). El repositorio incluye los argumentos de entrenamiento (`training/args.json`) y el log (`training/log.txt`) del release oficial, que son la fuente para reproducir el pipeline.

## Capacidades

- Segmentacion semantica densa RGB-D: asigna una clase a cada pixel de la imagen combinando color y profundidad.
- Fusion multimodal de tokens: aprovecha la profundidad para desambiguar regiones con apariencia visual similar (por ejemplo, superficies de distinto material con color parecido).
- Prediccion sobre 40 clases de escena interior del dataset NYUv2 (suelo, pared, mesa, silla, etc.).
- Inferencia por imagen individual o por lotes, siempre que se proporcione el par RGB + mapa de profundidad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la segmentacion.

## Casos de uso

- Robotica de interiores: el modelo segmenta la escena a partir del par RGB + profundidad de una camara RGB-D (tipo RealSense o Kinect) para que un robot movil identifique suelo transitable, obstaculos y superficies manipulables; la fusion de tokens mejora la separacion de objetos con color similar pero distinta geometria.
- Realidad aumentada: se puede usar para generar mascaras semanticas por frame y anclar contenido virtual sobre superficies concretas (suelo, mesa, pared) en aplicaciones de AR de interior, aprovechando la profundidad ya disponible en el dispositivo.
- Reconstruccion 3D semantica: integrado en un pipeline de SLAM denso, el modelo etiqueta cada pixel de las capturas y permite construir mapas 3D con clases por voxel para inventario o navegacion.
- Analisis de escenas de interior para accesibilidad: detectar y localizar elementos como escaleras, puertas o muebles en imagenes de viviendas para generar descripciones o alertas.
- Preprocesado para tareas downstream: usar las mascaras como entrada para modelos de deteccion, planificacion de agarre o estimacion de superficies libres en entornos domesticos.
- Benchmark y evaluacion de investigacion: sirve como baseline reproducible (pesos MIT, safetensors) para comparar nuevas tecnicas de fusion multimodal en segmentacion RGB-D sobre NYUv2.

## Benchmarks y rendimiento

Resultados reportados por los autores originales en la model card para NYUv2:

| Metrica | Valor |
|---|---|
| Pixel accuracy (%) | 78,7 |
| Mean accuracy (%) | 67,5 |
| Mean IoU (%) | 54,8 |

No se han publicado en la informacion disponible resultados adicionales (por ejemplo, comparativas por clase, latencia o throughput) ni mediciones independientes del espejo.

## Requisitos de hardware

- VRAM estimada para inferencia: con 45,9 M de parametros en FP32, el modelo ocupa aproximadamente 184 MB de pesos; sumando activaciones de una entrada tipica de segmentacion (por ejemplo 512x512), la inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes o alta resolucion se recomienda RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: el modelo requiere el codigo oficial de TokenFusion (https://github.com/yikaiw/TokenFusion) para construir la red; los pesos se cargan con PyTorch o con `safetensors.torch.load_file`. No hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento NYUv2 (mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenFusion SegFormer-B3 (este) | 45,9 M | RGB + profundidad | 54,8 | MIT | Hugging Face (espejo) y repo oficial |
| SegFormer-B3 RGB solo | ~47 M | RGB | no disponible en la informacion | MIT (original) | Hugging Face / repo oficial |
| Otras variantes TokenFusion (p. ej. backbone B2/B4) | no disponible | RGB + profundidad | no disponible | MIT | repo oficial |

No se dispone en la informacion proporcionada de cifras comparativas verificadas frente a otros segmentadores RGB-D (por ejemplo, variantes de CMX, Gemini o DepthAware CNN) sobre NYUv2, por lo que la comparativa cuantitativa queda limitada a los datos del propio modelo.

## Limitaciones y advertencias

- Es un espejo no oficial: los pesos son identicos a los del release original, pero el mantenimiento y el soporte dependen del autor del espejo, no de los autores originales.
- Requiere el codigo oficial para construir la arquitectura; no es un modelo plug-and-play con `transformers` ni con pipelines estandar de Hugging Face.
- Entrenado exclusivamente en NYUv2 (escenas interiores de 40 clases); el rendimiento fuera de ese dominio (exteriores, otras camaras, otras distribuciones de profundidad) no esta validado.
- Depende de la calidad del mapa de profundidad de entrada; una profundidad ruidosa o ausente degrada la segmentacion.
- Riesgo de confusion entre clases visualmente similares y de errores en bordes de objetos, habitual en segmentacion densa.
- No se documentan sesgos especificos ni evaluaciones de robustez; al ser un modelo de vision supervisado, puede heredar sesgos del dataset NYUv2 (entornos y geografias concretas).
- Licencia MIT permite uso comercial, pero conviene citar el trabajo original y verificar los terminos del dataset NYUv2 para usos derivados.
- No apto para tareas generativas, de lenguaje ni de razonamiento; su uso en produccion debe limitarse a segmentacion RGB-D.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/tokenfusion-segformer-b3-nyuv2
- Paper: https://arxiv.org/abs/2204.08721
- Codigo oficial: https://github.com/yikaiw/TokenFusion
- Dataset (espejo): https://huggingface.co/datasets/dronefreak/NYUv2
