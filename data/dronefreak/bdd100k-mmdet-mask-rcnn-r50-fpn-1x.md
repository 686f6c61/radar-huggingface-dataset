# dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x

## Resumen

El modelo `dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x` es un checkpoint de segmentación de instancias basado en Mask R-CNN con backbone ResNet-50 y FPN, entrenado sobre el conjunto de datos BDD100K (Berkeley DeepDrive). Lo publica el usuario dronefreak como espejo del checkpoint original que Berkeley puso a disposición en 2021, con el objetivo de preservar los pesos, las predicciones de validación y un entorno reproducible que permita volver a ejecutar la inferencia. No es un modelo de lenguaje: es un detector-segmentador de visión por computador para escenas de conducción.

El modelo resuelve la tarea de segmentación de instancias en ocho clases de tráfico (peatón, jinete, coche, camión, autobús, tren, motocicleta y bicicleta), generando máscaras binarias y cajas delimitadoras por objeto. Su relevancia actual es principalmente de reproducibilidad y referencia: el zoo de SysCV lista una configuración equivalente cuyos pesos se perdieron, por lo que este espejo permite reproducir los resultados publicados por Berkeley (Mask AP 16,78 en validación) con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2, Python 3.10).

El checkpoint se guardó el 15 de junio de 2021 con mmdet 2.13.0 tras la época 12, tiene 44.061.952 parámetros y un tamaño de repositorio de 0,5 GB. La licencia es la de BDD100K, restringida a uso educativo, de investigación y sin ánimo de lucro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN con backbone ResNet-50 y FPN (Mask R-CNN, ICCV 2017) |
| Parametros totales | 44.061.952 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280 x 720) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | bdd100k (uso educativo, investigación y sin ánimo de lucro; enlace a LICENSE.txt en el repo) |
| Formato de pesos | safetensors (mismos tensores que el .pth original); configuración en config.json y original_config.py |

## Arquitectura y entrenamiento

Mask R-CNN es un detector de dos etapas que añade una rama de segmentación de máscaras a Faster R-CNN. El backbone es ResNet-50 inicializado desde `torchvision://resnet50`, con una Feature Pyramid Network que produce mapas de características multiescala. La entrada se redimensiona a 1280 x 720 manteniendo la relación de aspecto y se normaliza con media y desviación típica de ImageNet. La cabeza de máscaras genera una máscara binaria por instancia, además de la caja y la puntuación de clase.

El entrenamiento se realizó sobre el split de entrenamiento de segmentación de instancias de BDD100K (7.000 imágenes), durante 12 épocas (configuración 1x, 5.172 iteraciones), con SGD de tasa de aprendizaje 0,02, momento 0,9 y decaimiento de peso 0,0001, con reducciones de la tasa en las épocas 8 y 11, 2 imágenes por GPU y aumento de datos por volteo horizontal. No se documenta RLHF ni DPO, al no ser un modelo generativo de lenguaje. La verificación incluida en la model card compara las predicciones del espejo con las de Berkeley: en GPU, 999 de 1.000 imágenes coinciden en la lista de objetos (31.129 frente a 31.169 objetos, puntuaciones con diferencia menor que 2e-05) y 953 PNG de máscaras son idénticos píxel a píxel; en CPU, las 20 imágenes de validación probadas coinciden exactamente. El MD5 de los pesos es `16fb0eb7e6810480bb923e5ac9bf81fe` (Berkeley no publica ninguno).

## Capacidades

- Segmentación de instancias en escenas de conducción con ocho clases: peatón, jinete, coche, camión, autobús, tren, motocicleta y bicicleta.
- Detección de objetos con cajas delimitadoras y puntuaciones de confianza por instancia.
- Generación de máscaras binarias por objeto, exportables en formato COCO RLE mediante la opción `--json`.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y flujo de webcam (`infer.py` admite rutas de imagen, vídeo o índice de cámara).
- Umbral de puntuación configurable (`--score-thr`, por defecto 0,5) para filtrar detecciones mostradas y guardadas.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Análisis offline de vídeos de conducción: procesar grabaciones con `infer.py` para extraer máscaras y cajas por fotograma y volcar los resultados a JSON en formato COCO RLE, útil para construir datasets anotados o auditar escenas.
- Reproducción de resultados académicos: comparar las predicciones del espejo con las de Berkeley sobre el split de validación de BDD100K para validar pipelines de investigación con un entorno fijado y reproducible.
- Evaluación de sistemas de percepción: usar el modelo como referencia base (Mask AP 16,78 en validación) contra la que medir detectores más modernos en el mismo conjunto y protocolo.
- Prototipado de funciones ADAS: detectar y segmentar peatones, ciclistas y vehículos en imágenes de cámara frontal para experimentar con lógicas de alerta o frenada, siempre en fase de investigación.
- Docencia y formación en visión por computador: ejemplo completo de Mask R-CNN con MMDetection, pesos verificados y scripts de inferencia listos para usar en cursos.
- Análisis de escenas diurnas y nocturnas: la model card incluye un vídeo de demostración con clips de día y de noche, lo que permite estudiar el comportamiento del modelo en condiciones de iluminación distintas.
- Etiquetado asistido de datos de tráfico: generar máscaras preliminares sobre imágenes propias para acelerar la anotación manual, con revisión humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (AP en %; el split de validación de segmentación de instancias de BDD100K tiene 1.000 imágenes y el de test, 2.000):

| Modelo / ejecución | Mask AP val | Box AP val | Mask AP test | Box AP test |
|---|---|---|---|---|
| Berkeley, reportado | 16,78 | no disponible | 14,99 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 16,24 | 22,34 | 14,86 | 19,59 |

Desglose por clase en validación (Mask AP): peatón 27,9; jinete 5,9; coche 44,2; camión 21,4; autobús 22,2; tren 0,0; motocicleta 7,3; bicicleta 5,3. La model card advierte de que los ficheros de puntuaciones de Berkeley no están etiquetados y su AP coincide con la escala del Mask AP de SysCV, no con el Box AP, por lo que se listan como Mask AP. El valor de 16,78 figura como no verificado en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 44 millones de parámetros y entrada de 1280 x 720, el consumo es moderado y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: la model card reporta 0,125 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) con el entorno CUDA 11.8 y TF32 desactivado.
- CPU: 1,94 s/imagen con 8 hilos de CPU; existe un fichero `env/requirements-cpu.txt` para ejecución sin GPU.
- Cabe en GPU de consumo: sí, el rendimiento medido corresponde a una RTX 4070 SUPER.
- Opciones de despliegue: MMDetection 2.28.2 con mmcv-full 1.7.2 y torch 2.0.1 (Python 3.10); el script `infer.py` incluido cubre imagen, carpeta, vídeo y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Throughput estimado: aproximadamente 8 imágenes por segundo en RTX 4070 SUPER y 0,5 imágenes por segundo en CPU de 8 hilos, según las cifras de la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | Mask AP val (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (espejo de Berkeley) | Mask R-CNN R-50-FPN 1x | 44,06 M | imagen 1280 x 720 | 16,78 | bdd100k (solo investigación) | Hugging Face, pesos verificados |
| SysCV zoo, misma configuración | Mask R-CNN R-50-FPN 1x | no disponible | imagen 1280 x 720 | 16,24 | no disponible | Pesos perdidos según la model card |
| Otros detectores de BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con otras arquitecturas (por ejemplo, variantes de YOLO o Swin) sobre BDD100K, por lo que la comparativa se limita a las dos ejecuciones documentadas de la misma configuración.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro; no permite uso comercial sin autorización adicional.
- Mask AP global bajo (16,78 en validación): clases como tren (0,0), bicicleta (5,3), jinete (5,9) y motocicleta (7,3) tienen un rendimiento muy pobre, lo que limita su uso en producción real.
- Entrenado solo con 7.000 imágenes y 12 épocas: capacidad limitada para generalizar a condiciones, cámaras o geografías distintas de las de BDD100K.
- Riesgo de falsos negativos y positivos en escenas nocturnas, con oclusión o con objetos pequeños; la propia model card muestra clips de día y de noche, pero no ofrece métricas desagregadas por condición.
- No es un modelo de lenguaje: no genera texto, no razona y no admite tool calling; cualquier uso conversacional o agéntico queda fuera de su alcance.
- El valor de Mask AP de Berkeley figura como no verificado en el model-index y procede de ficheros de puntuaciones sin etiquetar.
- En la verificación en GPU se observaron 27.937 píxeles distintos en total respecto a las máscaras de Berkeley, con causa desconocida; en CPU la coincidencia fue exacta.
- El repositorio es un espejo de un checkpoint de 2021; no hay garantía de mantenimiento ni de actualizaciones del autor original.
- Dependencia de versiones antiguas y fijadas (torch 2.0.1, mmcv-full 1.7.2, mmdet 2.28.2, Python 3.10), lo que puede complicar la integración en entornos modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x/blob/main/LICENSE.txt
- Paper de Mask R-CNN (ICCV 2017): https://arxiv.org/abs/1703.06870
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Origen de los pesos originales de Berkeley (referenciado en la model card): http://128.32.162.150/bdd100k/models/mmdet/
- Vídeo de demostración: https://huggingface.co/dronefreak/bdd100k-mmdet-mask-rcnn-r50-fpn-1x/resolve/main/assets/demo_banner.mp4
