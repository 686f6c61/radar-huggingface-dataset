# dronefreak/bdd100k-syscv-retinanet-r50-fpn-3x

## Resumen

RetinaNet R50-FPN 3x sobre BDD100K es un detector de objetos denso de una sola etapa, específicamente el checkpoint publicado por el equipo SysCV (ETH Zurich) en su zoo de modelos para el dataset de conducción BDD100K. El modelo detecta diez clases de escenas de tráfico (peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico) y está implementado con mmdetection 2.x. Esta ficha corresponde a un espejo (mirror) alojado por el usuario dronefreak, ya que el host original de SysCV (`dl.cv.ethz.ch`) está caído y los pesos se recuperaron de la Wayback Machine.

Arquitectónicamente es un RetinaNet clásico: backbone ResNet-50 preentrenado en ImageNet, cuello Feature Pyramid Network (FPN) y cabezas de clasificación y regresión con Focal Loss, la innovación que introdujo el paper original de 2017 para mitigar el desequilibrio de clases en detección densa. El modelo tiene 36,5 millones de parámetros, procesa imágenes a resolución nativa de 1280 x 720 sin redimensionar y no es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.

Su relevancia es práctica más que de frontera: es un baseline reproducible y verificado bit a bit contra las predicciones originales de SysCV, útil para investigación en detección en escenas de conducción, para comparativas de arquitecturas y para pipelines de visión embebida. La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro, lo que limita su despliegue comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RetinaNet (ResNet-50 + FPN, detector denso de una etapa) |
| Parámetros totales | 36.569.662 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 1280 x 720) |
| Tipos de cuantización | no disponible (solo pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (modelo de visión; las etiquetas de clase están en inglés) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro); config de SysCV Apache-2.0 |
| Formato de pesos | safetensors (también `.pth` original en `original/`), config.json, config de mmdetection |

## Arquitectura y entrenamiento

RetinaNet es un detector de una etapa que combina un backbone convolucional con una FPN para detectar objetos a múltiples escalas. El backbone es un ResNet-50 inicializado con pesos de ImageNet (`torchvision://resnet50`), sobre el que se construye la pirámide de características. Las cabezas de clasificación y regresión de cajas comparten pesos entre niveles y usan Focal Loss para el desequilibrio extremo entre anclas positivas y negativas, y una pérdida de regresión suave (smooth L1) para las cajas. El post-procesado aplica umbral de score 0,05, NMS con IoU 0,5 y un máximo de 100 cajas por imagen.

El entrenamiento se realizó sobre las 70.000 imágenes de entrenamiento de BDD100K durante 36 épocas (programa 3x), con SGD, learning rate 0,02, weight decay 0,0001, batch de 32 (8 GPUs x 4) y decaimientos en las épocas 24 y 33. Se usó aumento multi-escala con 6 escalas entre (1280, 600) y (1280, 720), y la entrada de inferencia es la resolución nativa 1280 x 720 en RGB con media y desviación típica de ImageNet. Una particularidad documentada es que las predicciones de SysCV provienen de mmdetection anterior a 2.18, que seleccionaba candidatos antes de NMS con una regla distinta (top 1.000 anclas por nivel según score de clase); el `infer.py` del espejo restaura esa regla para reproducir exactamente las cajas originales, aunque la red y el NMS no cambian.

## Capacidades

- Detección de objetos en imágenes RGB de escenas de conducción, con diez clases: peatón, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta, semáforo y señal de tráfico.
- Inferencia sobre imagen individual, carpeta de imágenes, vídeo y webcam mediante `infer.py`.
- Salida en formato BDD100K vía `--json out.json`, con umbral de score configurable (`--score-thr`, por defecto 0,3).
- Detección multi-escala gracias a la FPN, con objetos pequeños (APs 12,6), medianos (APm 37,1) y grandes (APl 51,7).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje; es exclusivamente visión por computador.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Investigación en detección de escenas de conducción: sirve como baseline reproducible para comparar nuevas arquitecturas o técnicas de aumento de datos sobre BDD100K, ya que las predicciones están verificadas bit a bit contra las de SysCV.
- Análisis offline de vídeo de tráfico: procesar grabaciones de dashcam o de tráfico urbano para extraer conteos de vehículos y peatones por fotograma, con 0,04 s/imagen en una RTX 4070 SUPER.
- Evaluación de robustez día/noche: el modelo se ha validado sobre clips diurnos y nocturnos de BDD100K, lo que permite estudiar la degradación del detector en condiciones de baja iluminación.
- Prototipado de sistemas ADAS en laboratorio: integrar el detector en un pipeline de percepción simulado para estudiar el comportamiento de la etapa de detección antes de invertir en modelos mayores.
- Etiquetado asistido (pre-anotación): usar las detecciones con umbral bajo (score 0,05) como propuestas iniciales para acelerar el etiquetado manual de nuevas imágenes de tráfico.
- Docencia en visión por computador: ejemplo completo y ejecutable de un detector de una etapa con mmdetection, con entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdetection 2.28.2) y CPU/GPU.
- Reproducción de resultados académicos: verificar cifras publicadas de RetinaNet sobre BDD100K sin depender del host caído de SysCV, gracias a la comprobación de MD5 de los pesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card), Box AP (%) sobre BDD100K, según SysCV:

| Split | AP | AP50 | AP75 | APs | APm | APl |
|---|---|---|---|---|---|---|
| val | 30,9 | 55,4 | 29,4 | 12,6 | 37,1 | 51,7 |
| test | 30,2 | no disponible | no disponible | no disponible | no disponible | no disponible |

AP por clase en val:

| Peatón | Ciclista | Coche | Camión | Autobús | Tren | Motocicleta | Bicicleta | Semáforo | Señal |
|---|---|---|---|---|---|---|---|---|---|
| 32,4 | 24,4 | 50,2 | 45,2 | 47,4 | 0,0 | 22,4 | 25,2 | 23,9 | 38,0 |

Nota: la métrica AP val (30,91) figura como `verified: false` en el model-index; la model card indica que las predicciones se verificaron contra las de SysCV (mismas 1.989 cajas y scores en 20 imágenes de val) y que el MD5 de los pesos coincide.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 36,5 M de parámetros en fp32 (unos 146 MB de pesos); con activaciones a 1280 x 720 la inferencia cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: RTX 4070 SUPER medida a 0,04 s/imagen; cualquier GPU NVIDIA con CUDA 11.8 (el entorno fija torch 2.0.1 y mmcv-full 1.7.2). Para lotes grandes, A100 o H100 reducen la latencia por imagen.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 8 GB de VRAM; también hay entorno CPU (`env/requirements-cpu.txt`).
- CPU: 1,1 s/imagen con 8 hilos.
- Opciones de despliegue: mmdetection 2.28.2 con el `infer.py` incluido; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: 0,04 s/imagen en RTX 4070 SUPER (TF32 desactivado) y 1,1 s/imagen en CPU de 8 hilos; el throughput escala con el tamaño de lote y la GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/entrada | AP BDD100K val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (RetinaNet R50-FPN 3x) | RetinaNet, una etapa | 36,5 M | 1280 x 720 | 30,9 | BDD100K (no comercial) | Hugging Face (espejo) |
| FCOS R50-FPN (zoo SysCV) | FCOS, una etapa sin anclas | no disponible en la información | 1280 x 720 | no disponible en la información | BDD100K / Apache-2.0 (config) | Zoo SysCV (host caído) |
| Faster R-CNN R50-FPN (zoo SysCV) | Detector de dos etapas | no disponible en la información | 1280 x 720 | no disponible en la información | BDD100K / Apache-2.0 (config) | Zoo SysCV (host caído) |

No se dispone de cifras de los modelos alternativos del zoo de SysCV en la información proporcionada; la comparativa numérica queda por tanto limitada al modelo de esta ficha. Para una comparación rigurosa habría que consultar la tabla del zoo de SysCV en GitHub.

## Limitaciones y advertencias

- Licencia BDD100K: solo permite uso educativo, de investigación y sin ánimo de lucro; el uso comercial está restringido y requiere revisar `LICENSE.txt`.
- Clase tren con AP 0,0 en val: el modelo no detecta trenes de forma fiable, probablemente por escasez de ejemplos en el conjunto de entrenamiento.
- Rendimiento modesto en objetos pequeños (APs 12,6) y en clases minoritarias (motocicleta 22,4, bicicleta 25,2, semáforo 23,9): no es adecuado para aplicaciones de seguridad crítica sin un detector complementario.
- Riesgo de falsos positivos y negativos en escenas congestionadas; la selección de candidatos previa a NMS difiere de mmdetection 2.18+ y puede cambiar un pequeño porcentaje de cajas si no se usa el `infer.py` incluido.
- Dependencia de un entorno antiguo (mmdetection 2.x, mmcv-full 1.7.2, torch 2.0.1): la integración en stacks modernos requiere adaptación.
- Es un modelo de visión exclusivamente: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento; no debe presentarse como un modelo de lenguaje.
- El espejo depende de la Wayback Machine para los pesos originales; la disponibilidad futura del host de SysCV no está garantizada.
- No se documentan sesgos demográficos o geográficos más allá de los propios del dataset BDD100K (escenas de conducción de EE. UU.), por lo que la generalización a otras regiones no está validada.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-3x
- Repositorio del zoo de modelos de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/det
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/det/configs/det/retinanet_r50_fpn_3x_det_bdd100k.py
- Paper de RetinaNet (Focal Loss): https://arxiv.org/abs/1708.02002
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687 (referencia del dataset; no enlazado en la model card)
- Licencia: https://huggingface.co/dronefreak/bdd100k-syscv-retinanet-r50-fpn-3x/blob/main/LICENSE.txt
