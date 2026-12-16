# mobilint/deeplabv3plus_resnet50_voc

## Resumen

`deeplabv3plus_resnet50_voc` es un modelo de segmentación semántica de imágenes publicado por Mobilint en Hugging Face. Se trata de una implementación de DeepLabV3+ con backbone ResNet-50, entrenada sobre el conjunto de datos PASCAL VOC 2012, y exportada en formato ONNX/MXQ para su despliegue en el runtime propietario `aries-rb` de Mobilint. El modelo original proviene del repositorio público DeepLabV3Plus-Pytorch de VainF.

El modelo resuelve la tarea de segmentación semántica densa: asigna a cada píxel de una imagen una clase semántica entre las 21 categorías de PASCAL VOC (20 clases de objeto más fondo). Es relevante porque Mobilint lo distribuye como artefacto listo para inferencia en su toolchain, con métricas de validación verificadas (mIoU de 0,77063 sobre 1.449 muestras de validación) y un formato compilado (MXQv7) optimizado para sus aceleradores.

El tamaño del repositorio es de aproximadamente 0,1 GB, con un artefacto principal de 60.070.814 bytes. No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un modelo de visión) ni los idiomas soportados, ya que se trata de un modelo de segmentación de imágenes y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone ResNet-50 (segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (formato compilado MXQv7) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto compilado para runtime aries-rb); también se referencia ONNX en las tags |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura DeepLabV3+, que combina un backbone ResNet-50 para la extracción de características con un módulo ASPP (Atrous Spatial Pyramid Pooling) para capturar contexto multi-escala y un decoder que fusiona características de bajo y alto nivel para refinar los bordes de la segmentación. Esta arquitectura es estándar en segmentación semántica y está diseñada para producir mapas de segmentación densos a resolución de píxel.

El modelo se entrenó sobre PASCAL VOC 2012, un conjunto de datos con 21 clases semánticas. La evaluación reportada por el autor se realizó sobre el conjunto de validación completo (1.449 muestras) con un protocolo de recorte de 513 píxeles y métrica mIoU, obteniendo 0,77063. No se dispone de información sobre el número de épocas, la composición exacta del dataset de entrenamiento, el uso de aumentos de datos ni si se aplicaron técnicas de ajuste fino adicionales. El artefacto se compiló con el toolchain de Mobilint (hash `2ce0bc8a4676`) en la release 1.5.1, con un porcentaje de retención de mIoU del 99,81 % respecto al modelo de referencia, lo que indica una pérdida mínima de precisión tras la compilación.

## Capacidades

- Segmentación semántica densa de imágenes con 21 clases (20 clases de objeto de PASCAL VOC más fondo).
- Inferencia en modo único (`single`) y en modos multi-core o multi-dispositivo (`multi`, `global4`, `global8`) según el runtime `aries-rb`.
- Ejecución compilada en formato MXQv7 para aceleradores de Mobilint.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general (VQA), tool calling, agentes ni capacidades multilingües, al ser un modelo exclusivamente de segmentación de imágenes.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Segmentación de escenas en visión por computador: el modelo asigna una clase semántica a cada píxel de una imagen, adecuado para pipelines de análisis de escenas urbanas o naturales con las 20 clases de PASCAL VOC (persona, vehículo, animal, mobiliario, etc.).
- Preprocesado para sistemas de conducción autónoma o robótica: la segmentación densa permite separar carretera, vehículos, peatones y obstáculos a nivel de píxel, sirviendo como entrada a módulos de planificación o detección.
- Edición y retoque de imágenes asistido: el mapa de segmentación permite aplicar máscaras por clase para reemplazar fondos, aplicar efectos selectivos o recortar objetos concretos.
- Análisis de imágenes médicas o industriales (con reentrenamiento): aunque el modelo está entrenado en VOC, su arquitectura es reutilizable como base para ajuste fino en dominios específicos donde se requiera segmentación por clases.
- Control de calidad en líneas de producción: segmentación de piezas y defectos en imágenes industriales tras adaptación del modelo a las clases del dominio.
- Investigación en segmentación semántica: el modelo sirve como línea base reproducible con métricas verificadas (mIoU 0,77063) para comparar arquitecturas o técnicas de compilación.
- Despliegue en dispositivos con aceleradores Mobilint: el formato MXQv7 y los modos `single`/`multi`/`global4`/`global8` permiten ejecutar la inferencia en hardware específico con la retención de precisión documentada (99,81 %).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|
| mIoU | 0,77063 | PASCAL VOC 2012 (val) | 1.449 |
| Retención de mIoU tras compilación | 99,81 % | PASCAL VOC 2012 (val) | 1.449 |

Protocolo: `pascal-voc2012/voc2012-crop513-miou@1`, evaluación sobre `pascal_voc2012/val/all-1449`. No se han publicado otros resultados de benchmarks (como precisión por clase, IoU por categoría o tiempos de inferencia) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El artefacto MXQv7 ocupa 60.070.814 bytes (aproximadamente 57 MB), lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está compilado para el runtime `aries-rb` de Mobilint, orientado a sus propios aceleradores; no se indica compatibilidad con GPUs comerciales como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime `aries-rb` de Mobilint (modos `single`, `multi`, `global4`, `global8`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | mIoU (VOC 2012 val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deeplabv3plus_resnet50_voc (Mobilint) | DeepLabV3+ / ResNet-50 | no disponible | no aplica | 0,77063 | MIT | Hugging Face (formato MXQv7) |
| DeepLabV3Plus-Pytorch (VainF, referencia) | DeepLabV3+ / ResNet-50 | no disponible | no aplica | no disponible en la información | no disponible | GitHub |
| Otras alternativas de segmentación semántica (p. ej. PSPNet, FCN) | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas más allá de la referencia al repositorio original de VainF, del que deriva este modelo.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre PASCAL VOC 2012 (21 clases); su rendimiento fuera de ese dominio o con clases no presentes en VOC no está garantizado.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el comportamiento en condiciones de iluminación, oclusión o resoluciones distintas a las del protocolo de evaluación (recorte de 513 píxeles).
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones incorrectas en píxeles ambiguos o clases poco representadas.
- La licencia MIT permite uso comercial, pero el formato MXQv7 y el runtime `aries-rb` son específicos de Mobilint; la portabilidad a otros entornos de ejecución no está documentada.
- El artefacto está compilado para un toolchain concreto (release 1.5.1, hash `2ce0bc8a4676`); cambios de versión del runtime pueden afectar a la compatibilidad.
- No se especifican requisitos de hardware ni tiempos de inferencia, lo que dificulta la planificación de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3plus_resnet50_voc
- Repositorio original DeepLabV3Plus-Pytorch: https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3plus_resnet50_voc
