# mobilint/deeplabv3plus_mobilenet_voc

## Resumen

`deeplabv3plus_mobilenet_voc` es un modelo de segmentación semántica de imágenes publicado por Mobilint, consistente en una implementación de DeepLabV3+ con backbone MobileNet entrenada y evaluada sobre el conjunto PASCAL VOC 2012. El modelo se distribuye en formato MXQv7, el formato propietario de Mobilint para su acelerador ARIES-RB, y está pensado para ejecutarse en el hardware de inferencia de borde de la compañía.

El modelo resuelve el problema de segmentación semántica píxel a píxel sobre las 21 clases de PASCAL VOC (incluido el fondo), con un mIoU de 0,70616 medido sobre las 1449 muestras de validación del dataset. Su relevancia radica en que es un artefacto verificado por el propio pipeline de release de Mobilint (release check 1.5.1), con hashes y protocolo de evaluación documentados, lo que facilita la reproducibilidad.

Se trata de un modelo pequeño (el artefacto MXQ ocupa aproximadamente 34,86 MB) orientado a despliegue en dispositivos de borde, no a un modelo de lenguaje. No se dispone de información sobre el número exacto de parámetros ni sobre el proceso de entrenamiento original más allá de la referencia al repositorio DeepLabV3Plus-Pytorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone MobileNet (segmentación semántica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; modos de ejecución single, multi, global4, global8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | MXQv7 (artefacto de 34 863 049 bytes, SHA-256 `5e7769b5ffdabc5b1dd53eb1e52b395bb44847ddbc275c8a973ad48e6643611c`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a DeepLabV3+, un modelo de segmentación semántica que combina un backbone convolucional (en este caso MobileNet) con un módulo ASPP (Atrous Spatial Pyramid Pooling) y un decoder que fusiona características de bajo y alto nivel para refinar los bordes de la segmentación. El modelo se deriva del repositorio de referencia `VainF/DeepLabV3Plus-Pytorch`.

No se dispone de información sobre el número de tokens o épocas de entrenamiento, la composición del dataset de entrenamiento ni sobre si se aplicó algún tipo de ajuste fino posterior. El artefacto publicado ha sido compilado y verificado con la toolchain de Mobilint (hash `2ce0bc8a4676`, release check 1.5.1, run `20261205T101839Z-c6e94d25`) y soporta los modos de ejecución `single`, `multi`, `global4` y `global8` del acelerador ARIES-RB. El porcentaje de retención de mIoU tras la compilación es del 99,347 %, lo que indica una pérdida mínima respecto al modelo de referencia.

## Capacidades

- Segmentación semántica de imágenes píxel a píxel sobre las 21 clases de PASCAL VOC 2012 (20 clases de objeto más fondo).
- Inferencia optimizada para el acelerador ARIES-RB de Mobilint mediante el formato MXQv7.
- Soporte de cuatro modos de ejecución en el hardware objetivo: `single`, `multi`, `global4` y `global8`.
- No incluye generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Segmentación de escenas en dispositivos de borde: el modelo puede ejecutarse en el acelerador ARIES-RB para segmentar imágenes en tiempo real en cámaras o sistemas embebidos, gracias a su tamaño reducido (aproximadamente 34,86 MB) y a los modos de ejecución optimizados del hardware.
- Automatización de anotación de datasets: puede utilizarse para pre-etiquetar máscaras semánticas sobre imágenes de dominios similares a PASCAL VOC, reduciendo el trabajo manual de anotación antes de una revisión humana.
- Análisis de imágenes en robótica móvil: la segmentación de clases como persona, vehículo, mobiliario o vegetación permite a un robot de interior identificar obstáculos y superficies transitables en tiempo real.
- Control de calidad en líneas de producción: el modelo puede segmentar objetos y regiones de interés en imágenes industriales para detectar defectos o verificar la presencia de componentes, siempre que el dominio esté próximo al de VOC.
- Sistemas de videovigilancia con privacidad: la segmentación de personas y vehículos permite aplicar máscaras de anonimización o activar alertas por presencia en zonas delimitadas sin necesidad de enviar vídeo a la nube.
- Prototipado de pipelines de visión en investigación: al estar publicado con licencia MIT y con hashes y protocolo de evaluación documentados, es adecuado como baseline reproducible para comparar modelos de segmentación en el hardware de Mobilint.
- Aplicaciones de realidad aumentada: la segmentación de primer plano y fondo permite superponer elementos virtuales respetando los contornos de los objetos segmentados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| PASCAL VOC 2012 | mIoU | 0,70616 | pascal-voc2012/val/all-1449 | 1449 |
| Retención tras compilación | mIoU (%) | 99,347 | pascal-voc2012 | 1449 |

Protocolo de evaluación: `pascal-voc2012/voc2012-crop513-miou@1`. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros backbones o datasets) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa aproximadamente 34,86 MB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: el modelo está compilado para el acelerador ARIES-RB de Mobilint; no se indica compatibilidad con GPU convencionales (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no disponible; el formato MXQv7 es específico del hardware de Mobilint.
- Opciones de despliegue: librería `mobilint` con el runtime de ARIES-RB; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mobilint/deeplabv3plus_mobilenet_voc | DeepLabV3+ / MobileNet | no disponible | no aplica | mIoU 0,70616 en VOC 2012 | MIT | Hugging Face (formato MXQv7) |
| DeepLabV3+ (referencia VainF/DeepLabV3Plus-Pytorch) | DeepLabV3+ / MobileNet | no disponible | no aplica | no disponible en la información | MIT (repositorio de origen) | GitHub |
| Otras variantes de DeepLabV3+ con backbone ResNet | DeepLabV3+ / ResNet | no disponible | no aplica | no disponible en la información | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El modelo está especializado en las 21 clases de PASCAL VOC 2012; su rendimiento fuera de ese dominio (clases no vistas, imágenes médicas, satelitales, etc.) no está garantizado.
- El artefacto está compilado en formato MXQv7 para el acelerador ARIES-RB de Mobilint; no es directamente ejecutable en GPU convencionales sin una conversión adicional no documentada.
- No se dispone de información sobre sesgos del modelo ni sobre el proceso de entrenamiento original, lo que limita la evaluación de riesgos.
- El mIoU de 0,70616 se ha medido con un protocolo concreto (`voc2012-crop513-miou@1`); resultados con otras resoluciones o protocolos pueden diferir.
- La licencia MIT permite uso comercial, pero el formato propietario MXQv7 puede condicionar la portabilidad a otros entornos.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- El tamaño del repositorio aparece como 0.0 GB en la información de Hugging Face, lo que puede indicar que los pesos no están alojados directamente en el repositorio o que la métrica no se ha actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3plus_mobilenet_voc
- Repositorio de referencia DeepLabV3Plus-Pytorch: https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta del modelo en el repositorio mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3plus_mobilenet_voc
