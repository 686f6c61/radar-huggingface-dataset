# dronefreak/bdd100k-mmseg-danet-r50-d8-769x769-40k

## Resumen

DANet con backbone ResNet-50-D8 es un modelo de segmentación semántica de escenas de conducción entrenado sobre el conjunto de datos BDD100K. Lo publica el grupo de Berkeley como parte de su zoo de modelos de 2021, y esta ficha corresponde a un espejo (mirror) alojado en Hugging Face por el usuario dronefreak, que reproduce el checkpoint original junto con sus predicciones de validación, el entorno fijado y un script de inferencia. El modelo resuelve la tarea de asignar una de 19 clases (carretera, acera, coche, persona, señal de tráfico, etc.) a cada píxel de una imagen o fotograma de vídeo capturado desde un vehículo.

La arquitectura es DANet (Dual Attention Network for Scene Segmentation, CVPR 2019), una red convolucional con dos módulos de atención posicional y de canal que se aplican sobre las características del backbone. El backbone es ResNet-50 con dilatación 8 (D8), lo que mantiene una resolución espacial mayor en las capas profundas. El checkpoint se entrenó durante 40.000 iteraciones con recortes de 769x769 píxeles y contiene 49.904.428 parámetros.

Su relevancia actual es la de un punto de referencia reproducible: es un espejo verificado de un modelo clásico de segmentación para conducción autónoma, con licencia BDD100K (solo uso educativo, de investigación y sin ánimo de lucro), lo que lo hace útil para comparativas académicas y para validar pipelines de mmsegmentation, no para despliegues comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DANet (Dual Attention Network) con backbone ResNet-50-D8; convolucional con atención posicional y de canal |
| Parámetros totales | 49.904.428 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen 1280x720 con ventana deslizante de recortes 769x769 y stride 513 |
| Tipos de cuantización | no disponible (el autor no documenta cuantizaciones; pesos en safetensors y .pth) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | bdd100k (uso educativo, de investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el .pth original) |
| Clases de salida | 19 clases de segmentación semántica |
| Tarea | image-segmentation / semantic-segmentation |
| Librería | mmseg (mmsegmentation 0.30.0, mmcv-full 1.7.2, torch 2.0.1, Python 3.10) |
| Tamaño del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

DANet combina un backbone convolucional ResNet-50-v1c con dos módulos de atención: uno posicional, que modela dependencias espaciales entre todas las posiciones de la imagen, y otro de canal, que pondera la importancia de cada mapa de características. La variante D8 (dilatación 8) reduce el stride en las últimas etapas para conservar resolución espacial, algo crítico en segmentación densa. La cabeza de segmentación produce 19 clases, con el orden definido en el `config.json` del repositorio.

El entrenamiento se realizó sobre el split `sem_seg train` de BDD100K (7.000 imágenes) durante 40.000 iteraciones, con SGD (lr 0.005, momentum 0.9, weight decay 0.0005), política de learning rate poly, 1 imagen por GPU, reescalado a 1281x721 con ratio 0.5-2.0, recortes de 769x769 y volteos. El backbone se inicializó desde `open-mmlab://resnet50_v1c`. No se documenta uso de RLHF ni de técnicas de alineación, algo esperable en un modelo de visión. La inferencia se hace con ventana deslizante sobre la imagen completa (1280x720) usando recortes de 769x769 con stride 513, normalización con media y desviación estándar de ImageNet.

## Capacidades

- Segmentación semántica densa de escenas de conducción en 19 clases (carretera, acera, edificio, muro, valla, poste, señal de tráfico, semáforo, vegetación, terreno, cielo, persona, ciclista, coche, camión, autobús, tren, motocicleta, bicicleta).
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante el script `infer.py` incluido.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante el flag `--masks`.
- Inferencia en GPU (CUDA 11.8) y en CPU, con entornos de dependencias separados.
- Carga de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Investigación en segmentación semántica para conducción: sirve como baseline reproducible de DANet sobre BDD100K para comparar nuevas arquitecturas con la misma configuración de entrenamiento y el mismo conjunto de validación.
- Validación de pipelines de mmsegmentation: el repositorio incluye el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0) y un `infer.py` que permite comprobar que una instalación reproduce los resultados esperados antes de integrar otros modelos.
- Etiquetado asistido de datos de conducción: el modelo puede generar máscaras preliminares sobre nuevos fotogramas para que anotadores humanos las corrijan, reduciendo el coste de crear datasets propios de segmentación.
- Análisis de escenas diurnas y nocturnas: el banner de demostración del autor muestra mapas de clases sobre clips de validación de día y de noche, lo que permite evaluar el comportamiento del modelo en condiciones de iluminación variables.
- Docencia y experimentación con mecanismos de atención: al ser una implementación de referencia de DANet, es adecuado para estudiar el efecto de los módulos de atención posicional y de canal en tareas densas.
- Prototipado de sistemas ADAS en entorno académico: la inferencia a 0,137 s/imagen en una RTX 4070 SUPER permite procesar secuencias de vídeo en tiempo casi real para demostraciones y pruebas de concepto.
- Verificación de espejos de checkpoints: el repositorio documenta la comparación pixel a pixel con las predicciones originales de Berkeley (0,27 % de píxeles distintos en GPU), lo que lo convierte en una referencia para auditar la fidelidad de copias de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index y model card), sobre BDD100K con 19 clases; validación de 1.000 imágenes y test de 2.000:

| Métrica | mIoU val (%) | mIoU test (%) |
|---|---|---|
| Berkeley, reportado | 59,95 | 53,91 |
| Predicciones de validación de Berkeley, recalculadas aquí | 60,05 | no disponible |
| Esta copia (GPU) | 60,07 | no disponible |

Notas del autor: las filas recalculadas usan las 1.000 máscaras de validación del release sem_seg de 2018 con una única matriz de confusión sobre todas las imágenes; las predicciones propias de Berkeley dan un valor distinto de su fichero de puntuaciones por causa desconocida. Además, los ficheros de puntuaciones de Berkeley listan los valores por clase en el orden estándar bajo nombres de clase desordenados (por ejemplo, el valor bajo `bicycle` es el IoU de coche).

Verificación de fidelidad: en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) sobre las 1.000 imágenes de validación, 0 mapas de clase son idénticos píxel a píxel a las predicciones de Berkeley y el 0,27 % de los píxeles difieren; en CPU, sobre 20 imágenes, el 0,35 % de los píxeles difieren. MD5 de los pesos: `dad393af092c6801ba027519dd855de4` (Berkeley no publica ninguno).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 49,9 M de parámetros en fp32 (unos 200 MB de pesos) y recortes de 769x769, la huella de activaciones es moderada y cabe holgadamente en GPUs de consumo actuales.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER; cualquier GPU NVIDIA con soporte CUDA 11.8 y al menos 8 GB de VRAM debería ser suficiente. Para lotes grandes o vídeo de alta resolución se recomiendan A100 o H100.
- Cabe en GPU de consumo: sí, el autor lo ejecuta en una RTX 4070 SUPER.
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2 y torch 2.0.1 (GPU o CPU), mediante el `infer.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: 0,137 s/imagen en RTX 4070 SUPER (incluida la decodificación JPEG), equivalente a unas 7,3 imágenes por segundo; 4,75 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Conjunto | mIoU val | Licencia |
|---|---|---|---|---|---|
| Este modelo (DANet R50-D8, 40k iter) | DANet + ResNet-50-D8 | 49,9 M | BDD100K | 59,95 (reportado) | bdd100k (solo investigación) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de otros modelos de segmentación sobre BDD100K para establecer una comparativa numérica fiable; el autor indica además que el zoo de SysCV no contiene ningún modelo con esta configuración.

## Limitaciones y advertencias

- Licencia BDD100K: uso exclusivamente educativo, de investigación y sin ánimo de lucro; no está permitido el uso comercial sin autorización adicional.
- Modelo entrenado solo con 7.000 imágenes de entrenamiento de BDD100K; el rendimiento en dominios distintos (otras ciudades, cámaras, condiciones meteorológicas extremas) puede degradarse notablemente.
- El mIoU en test (53,91 %) es unos 6 puntos inferior al de validación, lo que indica cierta brecha de generalización.
- Existen discrepancias no explicadas entre las predicciones de esta copia y las de Berkeley (0,27 % de píxeles distintos en GPU) y entre las puntuaciones reportadas y las recalculadas; conviene no tratar el valor 59,95 como una cifra exacta.
- Los ficheros de puntuaciones originales de Berkeley tienen los nombres de clase desordenados, lo que puede inducir a error si se reutilizan sin corregirlos.
- Modelo puramente visual: no procesa texto, no soporta instrucciones en lenguaje natural ni capacidades de agente.
- Riesgo de errores en clases poco representadas o de aspecto similar (por ejemplo, camión frente a autobús, o motocicleta frente a bicicleta), habitual en segmentación semántica de escenas de tráfico.
- El repositorio incluye un vídeo de demostración; el autor declara haber revisado fotograma a fotograma que no hubiera matrículas legibles ni rostros identificables, pero el uso de imágenes de conducción puede implicar obligaciones de privacidad según la jurisdicción.
- El entorno está fijado a versiones antiguas (torch 2.0.1, mmcv-full 1.7.2, Python 3.10), lo que puede complicar la integración en stacks modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-danet-r50-d8-769x769-40k
- Licencia (LICENSE.txt): https://huggingface.co/dronefreak/bdd100k-mmseg-danet-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Paper de DANet (CVPR 2019): https://arxiv.org/abs/1809.02983
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Checkpoint original de Berkeley (referenciado en la model card): http://128.32.162.150/bdd100k/models/mmseg/
- Paper de BDD100K (CVPR 2020): citado en la model card, sin enlace directo proporcionado
- Repositorio de mmsegmentation: no incluido en la información proporcionada
