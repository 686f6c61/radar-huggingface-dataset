# dronefreak/bdd100k-syscv-resnet34-4x-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-resnet34-4x-scene` es un clasificador de imágenes basado en ResNet-34 que asigna a cada fotograma de conducción una única etiqueta de escena entre siete posibles: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista. Lo publica el usuario dronefreak como espejo de los pesos originales del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo servidor `dl.cv.ethz.ch` está fuera de servicio; los pesos se recuperaron de una captura de Wayback Machine del 29 de enero de 2025 y se verificaron contra los MD5 originales.

El modelo resuelve una tarea de etiquetado de escena (scene tagging) dentro del ecosistema BDD100K, un benchmark de conducción autónoma con 100.000 imágenes. Es relevante para pipelines de percepción que necesitan un clasificador ligero de contexto de escena como paso previo o auxiliar de tareas más costosas (detección, segmentación, predicción de trayectorias). Con 21,3 millones de parámetros y un peso de repositorio de 0,2 GB, está pensado para inferencia rápida en GPU de consumo.

La arquitectura es una CNN ResNet-34 estándar con cabeza lineal de clasificación (LinearClsHead) sobre el framework MMClassification de OpenMMLab. El modelo no procesa lenguaje: es exclusivamente de visión por computador y no dispone de ventana de contexto textual ni de capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-34 (CNN) con LinearClsHead, framework MMClassification (mmcls) |
| Parametros totales | 21.305.287 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (solo se documentan pesos en safetensors; no se mencionan variantes GGUF, ONNX ni INT8) |
| Idiomas soportados | no disponible (el modelo no procesa texto) |
| Licencia | bdd100k (uso educativo, de investigacion y sin animo de lucro; la config de SysCV es Apache-2.0) |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; config en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

ResNet-34 es una red neuronal convolucional residual presentada en "Deep Residual Learning for Image Recognition" (CVPR 2016), con conexiones residuales que permiten entrenar redes profundas de forma estable. En este checkpoint, la columna vertebral se conecta a una cabeza lineal de clasificación de 7 clases (LinearClsHead) dentro de MMClassification 0.25.0. La entrada es un recorte central de 640 x 640 píxeles de la imagen completa, sin redimensionado, en RGB y normalizado con media y desviación estándar de ImageNet.

El entrenamiento se realizó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 48 épocas (configuración "4x"), con SGD (lr 0,1, momentum 0,9, weight decay 0,0001), decaimiento de la tasa de aprendizaje en las épocas 24 y 36, batch de 48 (4 GPU x 12 imágenes) y aumentación de datos consistente en recortes aleatorios de 640 x 640 y volteos horizontales. La configuración original no especifica inicialización del backbone (no hay pesos preentrenados de ImageNet fijados en el config). No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de visión.

## Capacidades

- Clasificación de escena de conducción en 7 clases: túnel, residencial, aparcamiento, indefinido, calle urbana, gasolinera y autopista.
- Procesamiento de imágenes individuales, carpetas de imágenes, archivos de vídeo y flujo de webcam mediante el script `infer.py` incluido en el repositorio.
- Salida de la etiqueta predicha y de las puntuaciones de todas las clases, exportable a JSON con `--json`.
- Inferencia rápida: 0,008 s/imagen en una RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,15 s/imagen con 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de visión-lenguaje: es un clasificador puro de imagen a etiqueta.

## Casos de uso

- Etiquetado previo de datasets de conducción: clasificar automáticamente fotogramas de vídeo o imágenes en las siete categorías de escena para organizar y filtrar grandes corpus antes de tareas de anotación manual más costosas.
- Contexto para sistemas ADAS: alimentar un módulo de percepción con la etiqueta de escena (por ejemplo, distinguir autopista de calle urbana) para ajustar umbrales de detección, planificación o políticas de asistencia al conductor.
- Segmentación de vídeos de flotas: procesar grabaciones de vehículos con `infer.py` sobre archivos de vídeo y generar un JSON con la etiqueta y las puntuaciones por fotograma, útil para analítica de rutas y auditoría.
- Enriquecimiento de pipelines de datos: usar la etiqueta de escena como característica adicional en modelos posteriores de predicción de comportamiento o de riesgo, ya que el coste de inferencia es de milisegundos por imagen.
- Detección de gasolineras y túneles en mapas: clasificar imágenes georreferenciadas para validar o completar puntos de interés en cartografía, dado que estas clases son específicas y poco frecuentes en datasets genéricos.
- Prototipado en GPU de consumo: desplegar el clasificador en una RTX 4070 SUPER o similar para demos en tiempo real con webcam o vídeo, gracias a su tamaño reducido (0,2 GB) y a su velocidad de inferencia.
- Filtrado de contenido en investigación: seleccionar subconjuntos de BDD100K por tipo de escena para experimentos controlados de percepción, con la ventaja de que el modelo reproduce exactamente las predicciones de referencia de SysCV.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuaciones de SysCV; precisión, exhaustividad y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,47 | 58,76 | 49,16 | 49,13 |
| test | 77,40 | 56,52 | 45,23 | 46,29 |

Verificación del espejo: en GPU (CUDA 11.8, RTX 4070 SUPER, TF32 desactivado) sobre las 10.000 imágenes de validación, el modelo produce la misma etiqueta que las predicciones de referencia de SysCV para todas las imágenes, con puntuaciones de clase dentro de 3e-06 y una top-1 accuracy del 77,47 %. En CPU, sobre 20 imágenes de validación, las etiquetas coinciden y las puntuaciones quedan dentro de 5e-07. El MD5 de los pesos (`9aec0093816f654fd79d344c187ff4c2`) coincide con el fichero MD5 de SysCV.

## Requisitos de hardware

- VRAM estimada: muy baja; con 21,3 millones de parámetros en FP32 el modelo ocupa aproximadamente 85 MB de pesos, por lo que cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: RTX 4070 SUPER (medida por el autor: 0,008 s/imagen), así como cualquier GPU NVIDIA con CUDA 11.8; también funciona en CPU (0,15 s/imagen con 8 hilos).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en hardware integrado para uso por lotes.
- Opciones de despliegue: el repositorio incluye un entorno fijado con `uv` (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10) y el script `infer.py` para imagen, carpeta, vídeo y webcam. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de visión.
- Latencia y throughput: 0,008 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG (unas 125 imágenes/s) y 0,15 s/imagen en CPU con 8 hilos (unas 6,7 imágenes/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este checkpoint se distingue de otros clasificadores de escena genéricos por estar entrenado específicamente sobre BDD100K con la taxonomía de 7 clases de SysCV y por reproducir exactamente las predicciones de referencia de ese zoo de modelos, algo que no ofrecen clasificadores genéricos de ImageNet. Frente a backbones más grandes (ResNet-50, ViT), ResNet-34 ofrece un coste de inferencia menor y un tamaño de pesos de 0,2 GB, a cambio de una precisión macro moderada (F1 de 49,13 en validación).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bdd100k-syscv-resnet34-4x-scene | 21,3 M | no aplica | Top-1 77,47 (val) | bdd100k (uso no comercial) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia BDD100K restringe el uso a fines educativos, de investigación y sin ánimo de lucro; el uso comercial requiere revisar los términos del fichero `LICENSE.txt` y contactar con los titulares de BDD100K.
- El modelo solo asigna una etiqueta de escena; no detecta objetos, no segmenta, no estima profundidad ni genera texto. No debe presentarse como un modelo multimodal.
- La precisión macro es moderada (F1 de 49,13 en validación), lo que indica un rendimiento desigual entre clases; la clase `undefined` y las clases poco frecuentes (gasolinera, túnel) pueden concentrar errores.
- La entrada se recorta al centro de la imagen a 640 x 640 sin redimensionar, por lo que escenas cuyo contenido relevante quede fuera del recorte central pueden clasificarse de forma incorrecta.
- El modelo se entrenó exclusivamente con datos de BDD100K (conducción en entornos predominantemente estadounidenses), lo que puede introducir sesgos geográficos y de condiciones de iluminación o climatología no representadas.
- No se han documentado evaluaciones de sesgo, robustez ante condiciones adversas ni calibración de probabilidades; las puntuaciones de clase deben tratarse con cautela en producción.
- El repositorio depende de versiones fijadas antiguas (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0), lo que puede complicar su integración en entornos modernos.
- El servidor original de SysCV está fuera de servicio; este espejo depende de una captura de Wayback Machine, por lo que la trazabilidad futura descansa en la verificación MD5 documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-4x-scene
- Repositorio de modelos BDD100K de SysCV (tagging): https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Config original de SysCV: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/resnet34_4x_scene_tag_bdd100k.py
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-syscv-resnet34-4x-scene/blob/main/LICENSE.txt
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Dataset BDD100K en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
