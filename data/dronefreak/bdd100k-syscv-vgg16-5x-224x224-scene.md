# dronefreak/bdd100k-syscv-vgg16-5x-224x224-scene

## Resumen

El modelo `dronefreak/bdd100k-syscv-vgg16-5x-224x224-scene` es un clasificador de imágenes basado en VGG-16 que asigna a cada fotograma una única etiqueta de escena de conducción entre siete categorías: túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera y autopista. Lo publica el usuario dronefreak como espejo de un checkpoint del zoo de modelos de BDD100K mantenido por SysCV (ETH Zurich), cuyo host original `dl.cv.ethz.ch` está fuera de servicio; los pesos se recuperaron de una captura de la Wayback Machine del 29 de enero de 2025 y se verificaron contra los ficheros MD5 y las predicciones de validación publicadas por SysCV.

Se trata de un modelo puramente de visión por computador, no de un modelo de lenguaje: no procesa texto ni mantiene conversaciones. Su función es el etiquetado de escena (*scene tagging*) dentro del conjunto de tareas de BDD100K, un benchmark de conducción autónoma con 100.000 imágenes anotadas. Con 134.289.223 parámetros y una entrada de 224×224 píxeles tras redimensionar el lado corto a 256, es un modelo compacto y rápido, pensado para integrarse en pipelines de percepción de vehículos o en herramientas de etiquetado y análisis de vídeo.

Su relevancia actual es principalmente práctica y de reproducibilidad: al ser un espejo verificado de un checkpoint que ya no se puede descargar desde su origen, permite a investigadores y desarrolladores reproducir exactamente los resultados del zoo de SysCV con un entorno fijado (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0) y un script de inferencia incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VGG-16 (red convolucional profunda, ICLR 2015) con cabeza de clasificación ClsHead de mmcls |
| Parámetros totales | 134.289.223 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantización | no disponible (pesos en safetensors de precisión completa; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de clasificación visual, sin capacidades lingüísticas) |
| Licencia | BDD100K (educational, research and not-for-profit use); la configuración de SysCV es Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), equivalente al `.pth` original; configuración en `config.json` y `original_config.py` |

## Arquitectura y entrenamiento

La arquitectura es una VGG-16 estándar adaptada a clasificación de escenas con mmclassification: un backbone convolucional VGG-16 seguido de una cabeza de clasificación lineal sobre 7 clases. La entrada se normaliza con la media y desviación típica de ImageNet en RGB. El preprocesado de inferencia redimensiona el lado corto a 256 píxeles (una imagen 1280×720 pasa a 455×256) y recorta un cuadrado central de 224×224.

El entrenamiento se realizó sobre las 70.000 imágenes del split de entrenamiento de BDD100K durante 60 épocas (la variante "5x" del zoo de SysCV), con SGD de momento 0,9, learning rate 0,01, weight decay 0,0001, decaimiento del learning rate en las épocas 30 y 45, batch de 128 (4 GPU × 32 imágenes) y aumentación consistente en recortes aleatorios redimensionados a 224×224 y volteos horizontales. La configuración original no especifica inicialización del backbone (no se fija un checkpoint preentrenado en ImageNet en el config). No se documenta en la información disponible ningún proceso de RLHF, DPO ni ajuste posterior; es un clasificador supervisado convencional.

La innovación técnica destacable no está en el modelo en sí, sino en el proceso de recuperación: el espejo incluye el fichero MD5 de SysCV, las predicciones y puntuaciones de validación archivadas, y verifica que los pesos cargan de forma estricta en la configuración original. La verificación reportada cubre las 10.000 imágenes de validación en GPU (RTX 4070 SUPER, TF32 desactivado) con coincidencia exacta de etiquetas y puntuaciones dentro de 1e-06, y 20 imágenes en CPU con coincidencia dentro de 4e-07.

## Capacidades

- Clasificación de escena de conducción: asigna una etiqueta entre 7 clases (túnel, residencial, aparcamiento, indefinida, calle urbana, gasolinera, autopista) a cada imagen o fotograma.
- Procesamiento de imágenes sueltas, carpetas de imágenes, vídeos y webcam mediante el script `infer.py` incluido.
- Salida de puntuaciones por clase: la opción `--json` escribe la etiqueta y todas las puntuaciones de clase por imagen o fotograma.
- Inferencia rápida: 0,007 s/imagen en RTX 4070 SUPER (incluyendo decodificación JPEG) y 0,09 s/imagen en 8 hilos de CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo exclusivamente visual.
- No tiene capacidades multilingües ni modos de pensamiento (*thinking*): no procesa lenguaje.

## Casos de uso

- Etiquetado automático de datasets de conducción: dado un conjunto de imágenes de vehículo, el modelo asigna la etiqueta de escena a cada una, lo que permite filtrar, estratificar o preanotar datos antes de una revisión humana. Es adecuado porque reproduce exactamente las predicciones de referencia de SysCV sobre BDD100K.
- Análisis de vídeo de flotas o dashcams: procesando fotograma a fotograma con `infer.py` se obtiene la secuencia de escenas de un trayecto (por ejemplo, urbana → autopista → túnel), útil para segmentar grabaciones o auditar rutas. La velocidad de 0,007 s/imagen en una RTX 4070 SUPER permite procesar vídeo a tiempo real.
- Enrutado contextual en sistemas ADAS: la etiqueta de escena puede condicionar qué submódulo de percepción o planificación se activa (por ejemplo, tratar de forma distinta un aparcamiento y una autopista). El modelo es ligero (134 M de parámetros) y cabe en el presupuesto de cómputo de un vehículo o de un servidor de borde.
- Control de calidad de datasets: comparar las etiquetas del modelo con las anotaciones humanas de un dataset propio para detectar imágenes mal etiquetadas o escenas ambiguas, aprovechando que las puntuaciones por clase están disponibles en la salida JSON.
- Investigación en reproducibilidad: servir como referencia verificada del zoo de SysCV para replicar experimentos de *scene tagging* sobre BDD100K cuando el host original no está disponible, con un entorno fijado y MD5 comprobado.
- Demos y prototipos de visión: integrar el modelo en una aplicación de cámara o webcam (`infer.py 0 --show`) para mostrar en vivo la etiqueta de escena, útil para validar ideas antes de invertir en un modelo mayor.
- Prefiltrado en pipelines de anotación de datos para conducción autónoma: seleccionar automáticamente imágenes de una clase concreta (por ejemplo, gasolineras o túneles) de un corpus masivo antes de pasarlas a anotadores humanos, reduciendo el coste de muestreo.

## Benchmarks y rendimiento

Resultados declarados por el autor (procedentes de los ficheros de puntuación de SysCV; precisión, exhaustividad y F1 son medias macro sobre las 7 clases, incluida `undefined`):

| Split | Top-1 accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| val | 77,57 | 53,46 | 39,44 | 43,90 |
| test | 77,23 | 52,42 | 38,85 | 43,31 |

El dato de validación (77,57 %) está marcado como no verificado en el model-index, aunque la model card describe una verificación propia sobre las 10.000 imágenes de validación con coincidencia exacta respecto a las predicciones de SysCV.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 134 M de parámetros en precisión completa el modelo ocupa aproximadamente 0,5 GB en memoria, por lo que cualquier GPU consumer con 4 GB o más es suficiente.
- GPU recomendadas: el autor verifica en una RTX 4070 SUPER; cualquier GPU NVIDIA con CUDA 11.8 (entorno `env/requirements-cu118.txt`) sirve. Para lotes grandes, A100 o H100 no son necesarias pero acelerarían el throughput.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 4 GB de VRAM; también existe un entorno CPU (`env/requirements-cpu.txt`).
- Opciones de despliegue: el repositorio incluye `infer.py` con entornos fijados para GPU (CUDA 11.8) y CPU; la librería es mmcls 0.25.0 con mmcv-full 1.7.2 y torch 2.0.1. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: 0,007 s/imagen en RTX 4070 SUPER incluyendo decodificación JPEG (unas 140 imágenes/s); 0,09 s/imagen en 8 hilos de CPU (unas 11 imágenes/s).

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de *scene tagging* sobre BDD100K del zoo de SysCV (por ejemplo, variantes ResNet u otras arquitecturas) ni de sus métricas, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Arquitectura | Parámetros | Contexto/entrada | Top-1 (BDD100K val) | Licencia |
|---|---|---|---|---|---|
| Este modelo (VGG-16, 5x, 224) | VGG-16 | 134,3 M | imagen 224×224 | 77,57 | BDD100K (solo investigación) |
| Otras variantes del zoo SysCV | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: la licencia BDD100K permite únicamente uso educativo, de investigación y sin ánimo de lucro; el uso comercial no está autorizado sin permiso adicional.
- Una sola etiqueta por imagen: el modelo asigna una única clase de escena entre 7, sin detección de objetos, segmentación ni múltiples etiquetas simultáneas.
- Rendimiento desequilibrado entre clases: la precisión y el recall macro (53,46 % y 39,44 % en validación) son notablemente inferiores al top-1, lo que indica que las clases minoritarias (probablemente túnel, gasolinera o aparcamiento) se predicen mal frente a las dominantes.
- Clase `undefined`: una de las siete clases es "indefinida", lo que puede absorber imágenes ambiguas y reducir la utilidad práctica de la etiqueta en escenas poco claras.
- Dominio limitado: entrenado exclusivamente con BDD100K (imágenes de conducción en entornos urbanos y de autopista); el rendimiento fuera de ese dominio (otras geografías, condiciones meteorológicas extremas, cámaras no automovilísticas) no está documentado.
- Sin capacidades lingüísticas ni de razonamiento: no debe emplearse para tareas de texto, diálogo, código o agentes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de clasificación errónea en escenas ambiguas o con oclusión; conviene usar las puntuaciones por clase para umbralizar.
- Dependencia de un entorno antiguo: requiere versiones fijadas (torch 2.0.1, mmcv-full 1.7.2, mmcls 0.25.0, Python 3.10), lo que puede complicar la integración en stacks modernos.
- Procedencia de los pesos: recuperados de la Wayback Machine; aunque el autor verifica el MD5 y las predicciones contra SysCV, la fuente original ya no está operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-syscv-vgg16-5x-224x224-scene
- Configuración original de SysCV en GitHub: https://github.com/SysCV/bdd100k-models/blob/0935a8a3eb4c7442efdce2a8ce4b93fbe585be15/tagging/configs/scene/vgg16_5x_224x224_scene_tag_bdd100k.py
- Zoo de modelos de tagging de SysCV: https://github.com/SysCV/bdd100k-models/tree/main/tagging
- Paper de VGG (Very Deep Convolutional Networks for Large-Scale Image Recognition, ICLR 2015): https://arxiv.org/abs/1409.1556
- Dataset BDD100K en Hugging Face: https://huggingface.co/dronefreak/BDD100K
- Licencia BDD100K del repositorio: https://huggingface.co/dronefreak/bdd100k-syscv-vgg16-5x-224x224-scene/blob/main/LICENSE.txt
