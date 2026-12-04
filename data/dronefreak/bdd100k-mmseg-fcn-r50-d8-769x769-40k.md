# dronefreak/bdd100k-mmseg-fcn-r50-d8-769x769-40k

## Resumen

El modelo `dronefreak/bdd100k-mmseg-fcn-r50-d8-769x769-40k` es un checkpoint de segmentación semántica de imágenes de escenas de conducción entrenado sobre el conjunto de datos BDD100K. Se trata de un espejo del checkpoint publicado por Berkeley en 2021, que aplica la arquitectura Fully Convolutional Network (FCN) con backbone ResNet-50-D8 sobre 19 clases de la anotación `sem_seg` de BDD100K. El autor del repositorio, dronefreak, lo redistribuye junto con las predicciones de validación originales, un entorno de dependencias fijado y un script de inferencia.

No es un modelo de lenguaje ni un modelo generativo: es un modelo puramente discriminativo de visión por computador, orientado a la predicción densa de etiquetas por píxel en imágenes de tráfico urbano. Su relevancia radica en ser una referencia reproducible y verificable de un baseline clásico de segmentación semántica para conducción autónoma, con pesos en formato `safetensors`, configuración de mmsegmentation almacenada y métricas de validación auditadas.

El checkpoint fue entrenado durante 40.000 iteraciones con recortes de 769x769 píxeles sobre las 7.000 imágenes del split de entrenamiento de BDD100K, y reporta un mIoU de 60,87 en validación y 52,88 en test según las cifras publicadas por Berkeley. El modelo tiene 49.554.566 parámetros y un tamaño de repositorio de 0,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (Fully Convolutional Network) con backbone ResNet-50-D8 |
| Parametros totales | 49.554.566 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280x720 con ventana deslizante de recortes 769x769 y stride 513) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (uso educativo, investigación y sin ánimo de lucro) |
| Formato de pesos | safetensors (mismos tensores que el `.pth` original), más configuración mmseg |

## Arquitectura y entrenamiento

La arquitectura es una FCN clásica propuesta en "Fully Convolutional Networks for Semantic Segmentation" (CVPR 2015), con un backbone ResNet-50 v1c inicializado desde `open-mmlab://resnet50_v1c` y un módulo de decodificación con dilatación 8 (D8) para preservar resolución espacial. La cabeza de segmentación produce 19 clases semánticas de BDD100K (road, sidewalk, building, vegetation, etc.). El entrenamiento se realizó con mmsegmentation 0.14.1+2603216, SGD con learning rate 0.01, momentum 0.9, weight decay 0.0005, política de learning rate polinómica, 2 imágenes por GPU, 40.000 iteraciones, reescalado a 1281x721 con ratio 0.5-2.0, recortes de 769x769 y volteos horizontales.

No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable al tratarse de un modelo discriminativo. La innovación técnica destacable del repositorio no está en el modelo en sí, sino en el trabajo de verificación: el autor recomputa las métricas sobre las predicciones originales de Berkeley, detecta discrepancias entre el fichero de puntuaciones y las predicciones (por ejemplo, valores de IoU asignados a nombres de clase barajados) y documenta diferencias de píxel del 0,41% en GPU y 0,49% en CPU respecto a las predicciones de referencia, sin causa conocida.

## Capacidades

- Segmentación semántica densa por píxel sobre 19 clases de escenas de conducción (carretera, acera, edificio, vegetación, vehículos, peatones, señales, etc.).
- Procesamiento de imágenes individuales, carpetas de imágenes, vídeos y flujo de webcam mediante el script `infer.py` incluido.
- Generación opcional de máscaras PNG con identificadores de clase (0-18) mediante el flag `--masks`.
- Inferencia con ventana deslizante sobre entradas de 1280x720 con recortes de 769x769 y stride 513.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión generativa, audio o texto.

## Casos de uso

- Segmentación de escenas urbanas para investigación en conducción autónoma: el modelo etiqueta píxeles de carretera, acera, vehículos y peatones sobre imágenes de BDD100K, sirviendo como baseline reproducible para comparar nuevos métodos de segmentación.
- Evaluación comparativa de arquitecturas de segmentación: al ser un checkpoint con métricas auditadas (mIoU 60,87 en val), permite contrastar el rendimiento de modelos propios bajo el mismo protocolo de validación de 1.000 imágenes.
- Preprocesado para pipelines de percepción: las máscaras de clase generadas pueden alimentar módulos posteriores de detección de obstáculos o planificación de trayectorias en prototipos de vehículos autónomos.
- Análisis de vídeo de tráfico: `infer.py` acepta ficheros de vídeo y procesa fotogramas consecutivos, útil para estudiar la estabilidad temporal de la segmentación en secuencias diurnas y nocturnas.
- Docencia y divulgación en visión por computador: el entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmsegmentation 0.30.0, Python 3.10) y el script de inferencia facilitan reproducir el modelo en aulas y talleres sin resolver dependencias manualmente.
- Verificación y auditoría de checkpoints públicos: el repositorio incluye las predicciones originales de Berkeley y utilidades de comparación, lo que permite auditar la fidelidad de pesos y resultados de modelos redistribuidos.
- Demostración en tiempo real con webcam: la inferencia sobre cámara (0,119 s/imagen en una RTX 4070 SUPER) posibilita prototipos interactivos de segmentación en directo.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre BDD100K (19 clases), mIoU en porcentaje:

| Modelo / ejecución | mIoU val | mIoU test |
|---|---|---|
| Berkeley, reportado | 60,87 | 52,88 |
| Predicciones de val de Berkeley, recomputadas aquí | 60,97 | no disponible |
| Esta copia (GPU) | 61,04 | no disponible |
| SysCV zoo, misma configuración (ejecución distinta) | 59,87 | 52,59 |

El autor advierte que las filas recomputadas usan las 1.000 máscaras de validación del release `sem_seg` de 2018 con una única matriz de confusión sobre todas las imágenes, y que los ficheros de puntuaciones de Berkeley presentan nombres de clase barajados. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 49,5 millones de parámetros en precisión completa, el modelo ocupa aproximadamente 200 MB en pesos, por lo que cabe holgadamente en cualquier GPU consumer con al menos 4 GB de VRAM.
- GPU recomendadas: RTX 4070 SUPER verificada por el autor (0,119 s/imagen incluyendo decodificación JPEG); cualquier GPU NVIDIA con CUDA 11.8 es válida. También existe un entorno CPU (`env/requirements-cpu.txt`).
- Cabe en GPU consumer: sí, en cualquier GPU moderna con soporte CUDA; el autor verificó también inferencia en CPU con 8 hilos (3,90 s/imagen).
- Opciones de despliegue: mmsegmentation 0.30.0 con mmcv-full 1.7.2 y PyTorch 2.0.1, mediante el script `infer.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 0,119 s/imagen en RTX 4070 SUPER (GPU, con decodificación JPEG) y 3,90 s/imagen en CPU con 8 hilos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / entrada | mIoU val BDD100K | Licencia |
|---|---|---|---|---|---|
| Este modelo (Berkeley 2021, espejo) | FCN + ResNet-50-D8 | 49,5 M | 1280x720, ventana 769x769 | 60,87 (reportado) | BDD100K (solo investigación) |
| SysCV zoo, misma configuración | FCN + ResNet-50-D8 | no disponible | misma configuración | 59,87 | no disponible |
| Otras arquitecturas de segmentación en BDD100K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos comparativos de otras arquitecturas (DeepLabV3+, SegFormer, etc.) sobre BDD100K, por lo que la comparativa se limita a la ejecución alternativa de SysCV con la misma configuración.

## Limitaciones y advertencias

- Licencia BDD100K: restringida a uso educativo, de investigación y sin ánimo de lucro; no se permite uso comercial sin autorización adicional.
- Modelo puramente discriminativo de visión: no genera texto, no razona, no soporta agentes ni tool calling; cualquier expectativa de modelo de lenguaje es inaplicable.
- Sesgos del dataset: BDD100K está sesgado hacia escenas de conducción en entornos urbanos y condiciones de captura concretas; el rendimiento puede degradarse en dominios distintos (otras geografías, climatología extrema, cámaras diferentes).
- Riesgo de error por píxel: el mIoU de 60,87 en validación implica una precisión limitada; las máscaras no deben usarse como única fuente de verdad en sistemas de seguridad crítica.
- Discrepancias documentadas: el autor reporta diferencias del 0,41% (GPU) y 0,49% (CPU) de píxeles respecto a las predicciones de Berkeley, y advierte de nombres de clase barajados en los ficheros de puntuaciones originales; la causa es desconocida.
- Sin verificación de identidad de pesos: Berkeley no publica MD5 del checkpoint original; el autor solo aporta el MD5 de su copia (`eae248323cd5ba74a235c2acd2fc813d`).
- No se documentan variantes cuantizadas ni optimizaciones para despliegue en producción a gran escala.
- Idiomas: no aplica, al no procesar texto.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/bdd100k-mmseg-fcn-r50-d8-769x769-40k
- Dataset asociado: https://huggingface.co/datasets/dronefreak/BDD100K-Semantic-Segmentation
- Licencia BDD100K: https://huggingface.co/dronefreak/bdd100k-mmseg-fcn-r50-d8-769x769-40k/blob/main/LICENSE.txt
- Paper de la arquitectura (FCN, CVPR 2015): https://arxiv.org/abs/1411.4038
- Repositorio original de pesos de Berkeley (referenciado en la model card): http://128.32.162.150/bdd100k/models/mmseg/
- Paper de BDD100K (CVPR 2020): citado en la model card, sin enlace directo en la información disponible
