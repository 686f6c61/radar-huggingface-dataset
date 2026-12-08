# dronefreak/bdd100k-syscv-vgg11-5x-224x224-scene

## Resumen

Este modelo es un clasificador de imágenes VGG-11 especializado en el etiquetado de escenas de conducción (scene tagging) sobre el conjunto de datos BDD100K. No es un modelo de lenguaje: es una red convolucional que asigna a cada fotograma una de siete etiquetas de escena (túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista). Procede del zoo de modelos de SysCV (ETH Zurich), y esta réplica en Hugging Face recupera los pesos originales desde la Wayback Machine porque el host de descarga de SysCV (`dl.cv.ethz.ch`) ya no está operativo.

La relevancia de esta ficha es doble. Por un lado, ofrece un checkpoint verificado y reproducible de un modelo clásico de visión por computador aplicado a conducción autónoma, con un pipeline de inferencia fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y un script `infer.py` que acepta imagen, carpeta, vídeo o webcam. Por otro, documenta con rigor las condiciones de licencia del dataset BDD100K, que restringen el uso a fines educativos, de investigación y sin ánimo de lucro.

El modelo tiene 128.795.015 parámetros (unos 128,8 millones) y un tamaño de repositorio de 1,0 GB. La entrada es una imagen RGB redimensionada por el lado corto a 256 píxeles y recortada al centro a 224 x 224. Alcanza un 77,22 % de Top-1 accuracy en validación según los resultados declarados por SysCV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VGG-11 (red convolucional) con ClsHead, en mmcls |
| Parámetros totales | 128.795.015 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224 x 224 px) |
| Tipos de cuantización | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BDD100K (`license: other`); uso educativo, de investigación y sin ánimo de lucro |
| Formato de pesos | safetensors (`model.safetensors`), equivalente a los tensores del `.pth` original |

## Arquitectura y entrenamiento

La arquitectura es una VGG-11 tal como se describe en el paper *Very Deep Convolutional Networks for Large-Scale Image Recognition* (ICLR 2015), adaptada como clasificador de escenas con una cabeza `ClsHead` de mmcls. El backbone no tiene inicialización preentrenada declarada en la configuración (`Backbone init: none set in the config`), por lo que se entrena desde cero sobre BDD100K.

El entrenamiento usa el split de entrenamiento de BDD100K (70.000 imágenes) durante 60 épocas (régimen 5x), con SGD de learning rate 0,01, momento 0,9 y weight decay 0,0001, con decaimiento del learning rate en las épocas 30 y 45. El batch es de 128 (4 GPU x 32 imágenes) y se aplican recortes aleatorios redimensionados a 224 x 224 y volteos horizontales. En inferencia, el lado corto se lleva a 256 (una imagen de 1280 x 720 pasa a 455 x 256) y se aplica un recorte central de 224 x 224, con normalización media y desviación estándar de ImageNet. La velocidad medida es de 0,005 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,05 s/imagen con 8 hilos de CPU.

## Capacidades

- Clasificación de imágenes en siete clases de escena de conducción: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista.
- Etiquetado por fotograma en vídeo: `infer.py` procesa archivos de vídeo y devuelve la etiqueta y todas las puntuaciones de clase por fotograma.
- Salida estructurada en JSON con la etiqueta predicha y las puntuaciones de todas las clases (`--json out.json`).
- Inferencia sobre imagen individual, carpeta de imágenes, vídeo o webcam (`python infer.py 0 --show`).
- Ejecución en GPU (entorno CUDA 11.8) y en CPU (entorno CPU alternativo).
- Carga de pesos con `torch.load(weights_only=True)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Etiquetado automático de escenas en datasets de conducción: el modelo asigna una etiqueta de escena a cada imagen de BDD100K con un 77,22 % de Top-1 en validación, lo que permite enriquecer metadatos de grandes colecciones de imágenes sin anotación manual.
- Filtrado y segmentación de clips de vídeo por tipo de escena: procesando un vídeo con `infer.py`, se obtiene la etiqueta por fotograma y se pueden aislar tramos de autopista, túnel o calle urbana para su posterior análisis.
- Preprocesado para pipelines de percepción: la etiqueta de escena sirve como señal contextual para seleccionar o priorizar módulos downstream (por ejemplo, detección de obstáculos distinta en autopista frente a aparcamiento).
- Análisis de cobertura de datasets: al clasificar imágenes de validación se puede medir la distribución de escenas y detectar desequilibrios antes de entrenar otros modelos.
- Prototipado rápido en investigación: con 0,005 s/imagen en una RTX 4070 SUPER, es viable iterar sobre miles de imágenes en minutos para experimentos de visión.
- Demostraciones interactivas con webcam: el modo `python infer.py 0 --show` permite visualizar la etiqueta de escena en tiempo real, útil para validar el comportamiento del modelo en entornos controlados.
- Reproducción de resultados de SysCV: el espejo incluye predicciones y puntuaciones de validación archivadas, lo que permite verificar la equivalencia del checkpoint con el original.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (procedentes de los ficheros de puntuaciones de SysCV; no verificados de forma independiente en esta ficha):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,22 | 54,77 | 39,29 | 43,58 |
| test | 77,01 | 50,14 | 37,80 | 41,60 |

Precision, recall y F1 son medias macro sobre las siete clases (incluida `undefined`). El autor documenta además una verificación propia: sobre las 10.000 imágenes de validación en GPU (RTX 4070 SUPER, CUDA 11.8, TF32 desactivado) obtiene la misma etiqueta que las predicciones de SysCV para todas las imágenes, con puntuaciones de clase dentro de 3e-06, y un Top-1 del 77,22 %. En CPU, sobre 20 imágenes de validación, las etiquetas coinciden con puntuaciones dentro de 8e-07. El MD5 de los pesos (`14741a7e986db5b34b96004c55cae086`) coincide con el fichero MD5 de SysCV.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 128,8 millones de parámetros en FP32 los pesos ocupan aproximadamente 0,5 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: el autor valida en una RTX 4070 SUPER; por tamaño, cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: el repositorio proporciona `infer.py` con entornos fijados (`env/requirements-cu118.txt` para GPU y `env/requirements-cpu.txt` para CPU). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,005 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG), equivalente a unas 200 imágenes/s; 0,05 s/imagen con 8 hilos de CPU, equivalente a unas 20 imágenes/s.

## Comparativa con modelos similares

No se dispone de información sobre otros modelos comparables en la documentación proporcionada. El zoo de modelos de SysCV incluye otras variantes de etiquetado de escenas sobre BDD100K, pero sus especificaciones y resultados no se detallan en esta ficha.

| Modelo | Parámetros | Contexto | Top-1 (BDD100K val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (VGG-11 scene) | 128,8 M | no aplica | 77,22 | BDD100K (uso no comercial) | Hugging Face (espejo) |
| Otras variantes SysCV | no disponible | no aplica | no disponible | Apache-2.0 (config) | Repositorio SysCV (host caído) |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K limita el uso a fines educativos, de investigación y sin ánimo de lucro; no se permite uso comercial sin autorización.
- Riesgo de error en clases poco representadas: la precisión y el recall macro (54,77 y 39,29 en validación) son notablemente inferiores al Top-1, lo que indica un rendimiento desigual entre las siete clases; la clase `undefined` y las minoritarias pueden confundirse con frecuencia.
- Dependencia de la distribución de BDD100K: el modelo está entrenado exclusivamente con imágenes de conducción de ese dataset, por lo que su generalización a otras cámaras, países o condiciones de iluminación no está documentada.
- Sin capacidades de texto ni multilingües: no procesa lenguaje natural, tool calling ni razonamiento; cualquier caso de uso que requiera esas funciones queda fuera de su alcance.
- Entrada fija: el pipeline asume redimensionado del lado corto a 256 y recorte central de 224 x 224; imágenes con relaciones de aspecto muy distintas pueden perder información relevante en los bordes.
- Pesos recuperados de un espejo: el host original de SysCV está caído y los pesos provienen de una captura de la Wayback Machine del 29 de enero de 2025; aunque el MD5 coincide con el original, la cadena de custodia depende de esa copia archivada.
- Entorno fijado y antiguo: requiere torch 2.0.1, mmcv-full 1.7.2 y mmcls 0.25.0 sobre Python 3.10, lo que puede complicar la integración en stacks modernos.
- Sin datos de sesgo demográfico ni geográfico más allá de la composición del dataset BDD100K, que no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg11-5x-224x224-scene
- Licencia del modelo: https://huggingface.co/dronefreak/bdd100k-syscv-vgg11-5x-224x224-scene/blob/main/LICENSE.txt
- Zoo de modelos SysCV (etiquetado): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Configuración original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/vgg11_5x_224x224_scene_tag_bdd100k.py
- Paper de VGG (arXiv 1409.1556): https://arxiv.org/abs/1409.1556
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
