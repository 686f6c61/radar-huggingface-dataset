# dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-3x

## Resumen

Mask R-CNN R-50-FPN 3x sobre BDD100K es un checkpoint de segmentación de instancias para escenas de conducción, publicado originalmente por el grupo de Berkeley en 2021 y espejado en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es un detector-segmentador de visión por computador que identifica y delimita ocho clases de objetos viales (peatón, ciclista, coche, camión, autobús, tren, motocicleta y bicicleta) sobre imágenes de 1280 x 720.

El modelo emplea la arquitectura clásica Mask R-CNN con backbone ResNet-50 y cuello FPN, entrenado con el schedule 3x (36 épocas, 15.516 iteraciones) sobre las 7.000 imágenes del split de entrenamiento de segmentación de instancias de BDD100K. El checkpoint ocupa 0,5 GB y contiene 44.061.952 parámetros en formato safetensors, con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2) y un script `infer.py` que permite ejecutarlo sobre imágenes, vídeo o webcam.

Su relevancia actual es la de un artefacto de referencia reproducible: el espejo incluye las predicciones originales de Berkeley sobre validación, verificación bit a bit (954 de 1.000 PNG idénticos en GPU) y métricas declaradas (Mask AP 20,01 en validación). Resulta útil como línea base para tareas de percepción en conducción autónoma y para reproducir resultados académicos, no como sistema de producción moderno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con backbone ResNet-50 y FPN (Mask R-CNN, ICCV 2017) |
| Parámetros totales | 44.061.952 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 1280 x 720, keep ratio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (visión; etiquetas de clase en inglés) |
| Licencia | BDD100K (educational, research and not-for-profit use) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuración en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

Mask R-CNN es un detector de dos etapas que añade una rama de segmentación de máscaras a Faster R-CNN: una RPN propone regiones, RoIAlign extrae características alineadas y dos cabezas predicen cajas, clases y máscaras por instancia. El backbone es ResNet-50 inicializado desde `torchvision://resnet50`, con FPN para multi-escala. La entrada se procesa a 1280 x 720 manteniendo la relación de aspecto, con normalización ImageNet.

El entrenamiento usó el split `ins_seg` de BDD100K (7.000 imágenes) durante 36 épocas (15.516 iteraciones, schedule 3x), SGD con lr 0,02, momentum 0,9 y weight decay 0,0001, con decaimientos en las épocas 24 y 33, 2 imágenes por GPU, entrenamiento multi-escala (6 escalas entre 1280 x 600 y 1280 x 720) y volteos. No se documenta RLHF ni ajuste por preferencias (no aplica). El checkpoint se guardó el 15 de junio de 2021 con mmdet 2.13.0.

## Capacidades

- Detección de objetos y segmentación de instancias en escenas de conducción para 8 clases: pedestrian, rider, car, truck, bus, train, motorcycle y bicycle.
- Salida de cajas, puntuaciones de confianza y máscaras en formato COCO RLE mediante `--json out.json`.
- Inferencia sobre imagen individual, carpeta de imágenes, fichero de vídeo y webcam (`infer.py 0 --show`).
- Umbral de confianza configurable (`--score-thr`, por defecto 0,5) para filtrar objetos mostrados y guardados.
- Ejecución en GPU (CUDA 11.8) y en CPU (requirements específicos para cada caso).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Línea base académica para segmentación de instancias en conducción: permite reproducir el Mask AP 20,01 de Berkeley sobre el split de validación con predicciones originales incluidas, útil para comparar nuevos métodos contra una referencia verificada.
- Anotación asistida de datasets de tráfico: generar máscaras y cajas preliminares sobre imágenes de 1280 x 720 para que anotadores humanos las revisen, reduciendo el coste de etiquetado en las 8 clases viales.
- Análisis offline de vídeo de dashcam: procesar ficheros de vídeo con `infer.py drive.mov` para extraer trayectorias y conteos de peatones, ciclistas y vehículos por fotograma.
- Prototipado de percepción en vehículos a escala reducida: validar pipelines de detección-segmentación antes de migrar a modelos más modernos, gracias a su velocidad de 0,118 s/imagen en RTX 4070 SUPER.
- Investigación en condiciones diurnas y nocturnas: el demo incluido cubre clips de día y de noche, lo que permite estudiar la degradación del modelo según iluminación con un umbral de score fijo.
- Docencia y formación en visión por computador: el repositorio incluye entorno fijado y script de inferencia, lo que facilita reproducir un pipeline completo de mmdetection sin resolver dependencias.
- Auditoría de privacidad en datasets: usar el modelo para localizar rostros y matrículas potencialmente identificables en material de conducción antes de su publicación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card). AP en porcentaje; el split de validación de BDD100K ins_seg tiene 1.000 imágenes y el de test 2.000.

| Modelo / ejecución | Mask AP val | Box AP val | Mask AP test | Box AP test |
|---|---|---|---|---|
| Berkeley, reportado | 20,01 | no disponible | 17,26 | no disponible |
| SysCV zoo, misma config (ejecución distinta) | 19,88 | 25,93 | 17,46 | 22,32 |

Mask AP por clase en validación (Berkeley): pedestrian 30,6; rider 11,1; car 46,2; truck 26,2; bus 26,4; train 0,0; motorcycle 13,0; bicycle 6,5.

Verificación del espejo: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 off) sobre las 1.000 imágenes de validación se obtienen 27.180 objetos, idénticos a los de Berkeley, con puntuaciones dentro de 2e-05 y 954 PNG de máscara idénticos bit a bit (49 píxeles de diferencia en total). En CPU, sobre 20 imágenes, 509 objetos coincidentes y 19 PNG idénticos (1 píxel de diferencia). MD5 de los pesos: `c5b093d8fb7a9e405c09e047a63c3c75`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 44 millones de parámetros y entrada 1280 x 720, el checkpoint cabe holgadamente en GPUs de consumo, aunque el pico de memoria depende del tamaño de lote y de las activaciones durante la inferencia.
- GPU recomendadas: el autor valida en RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 y al menos 8 GB de VRAM debería ser suficiente para lotes pequeños.
- GPU de consumo: sí, cabe en tarjetas de gama media-alta (RTX 4070 SUPER verificada); no se documentan requisitos mínimos exactos.
- Opciones de despliegue: entorno mmdetection fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2, Python 3.10) con `infer.py`; también hay requirements para CPU. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia: 0,118 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG; 1,88 s/imagen en CPU con 8 hilos. Throughput estimado en GPU: aproximadamente 8,5 imágenes por segundo con lote de una imagen; no se publican cifras con lotes mayores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Mask AP val (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mask R-CNN R-50-FPN 3x (Berkeley, este espejo) | 44,1 M | 1280 x 720 | 20,01 | BDD100K (solo investigación) | Hugging Face, safetensors |
| Mask R-CNN R-50-FPN 3x (SysCV zoo, misma config) | no disponible | 1280 x 720 | 19,88 | no disponible | pesos perdidos según la model card |
| Otros modelos de segmentación de instancias sobre BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con la ejecución de SysCV del mismo config; no se aportan datos de alternativas como Mask2Former, QueryInst o Segment Anything aplicadas a BDD100K.

## Limitaciones y advertencias

- Licencia BDD100K: uso educativo, de investigación y sin ánimo de lucro; el uso comercial requiere autorización expresa y no está cubierto por la licencia del espejo.
- Mask AP global modesto (20,01 en validación) y muy desigual por clase: train 0,0 y bicycle 6,5 frente a car 46,2, lo que refleja el desbalance del dataset y hace el modelo poco fiable para clases minoritarias.
- Sin datos de sesgo más allá del desbalance por clase; al entrenarse solo con BDD100K, hereda la distribución geográfica y de condiciones del dataset (principalmente escenas de EE. UU. y otras regiones recogidas por Berkeley).
- Riesgo de falsos negativos y positivos en condiciones de baja iluminación, oclusión o clases raras; el umbral por defecto de 0,5 puede no ser adecuado para todas las clases.
- No es un modelo generativo: no hay riesgo de alucinación textual, pero sí de detecciones espurias con puntuaciones altas en escenas fuera de distribución.
- Entorno muy fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2): actualizar dependencias puede romper la carga de pesos o la reproducibilidad.
- Diferencias mínimas no explicadas en la verificación (49 píxeles en GPU, 1 píxel en CPU) respecto a las predicciones originales de Berkeley; el autor desconoce la causa.
- El score de Berkeley se etiqueta como mask AP por coincidencia de escala con SysCV, no por confirmación explícita; la métrica no está verificada (`verified: false`).
- No apto para decisiones de seguridad en tiempo real sin validación adicional: no se documentan pruebas de robustez adversarial ni de dominio cruzado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-3x
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-3x/blob/main/LICENSE.txt
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Paper de Mask R-CNN (ICCV 2017): https://arxiv.org/abs/1703.06870
- Paper de BDD100K (CVPR 2020): https://arxiv.org/abs/1805.04687
- Repositorio de mmdetection: https://github.com/open-mmlab/mmdetection
- Pesos originales de Berkeley (referenciados en la model card): http://128.32.162.150/bdd100k/models/mmdet/
- Demo banner (vídeo): https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-3x/resolve/main/assets/demo_banner.mp4
