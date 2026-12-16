# mobilint/deeplabv3plus_resnet101_cityscapes

## Resumen

`deeplabv3plus_resnet101_cityscapes` es un modelo de segmentación semántica de imágenes publicado por Mobilint, derivado de la implementación de DeepLabV3+ con backbone ResNet-101 del repositorio VainF/DeepLabV3Plus-Pytorch y entrenado sobre el conjunto de datos Cityscapes. El modelo se distribuye en formato ONNX y en formato propietario MXQv7 (carpeta `aries-rb/`), orientado a la ejecución en el hardware y toolchain de Mobilint (plataforma ARIES-RB).

Su relevancia práctica radica en que proporciona un artefacto ya compilado y verificado (release check 1.5.1) con una métrica reproducible de mIoU de 0,75696 sobre 500 muestras de validación de Cityscapes, junto con un hash SHA-256 y un JSON de metadatos que documentan el protocolo de evaluación. Está pensado para tareas de segmentación semántica en escenarios urbanos (clases de Cityscapes: carretera, vehículos, peatones, edificios, vegetación, etc.).

La licencia es MIT, lo que facilita su integración en productos comerciales, aunque el formato MXQv7 y los modos de ejecución (`single`, `multi`, `global4`, `global8`) están ligados al ecosistema de Mobilint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone ResNet-101 (segmentación semántica) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (se distribuye en ONNX y MXQv7; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX y MXQv7 (carpeta `aries-rb/`); tamaño del repositorio 0,1 GB; artefacto MXQ de 132.972.500 bytes |
| Tarea | Segmentación semántica de imágenes (`image-segmentation`) |
| Modos de ejecución soportados | `single`, `multi`, `global4`, `global8` |
| Dataset de evaluación | Cityscapes (500 muestras de validación) |
| SHA-256 del artefacto MXQ | `651034cc2c64d94d4295521efe0c7f7babc6ea09c48f1b1da0b796e2f358cb37` |

## Arquitectura y entrenamiento

DeepLabV3+ es una arquitectura de segmentación semántica que combina un codificador (backbone ResNet-101 con convoluciones dilatadas y un módulo ASPP — Atrous Spatial Pyramid Pooling) con un decodificador ligero que fusiona características de bajo y alto nivel para refinar los bordes de la segmentación. En esta variante, el backbone es ResNet-101, lo que aporta mayor capacidad que las versiones con ResNet-50 o MobileNet.

El modelo procede del repositorio `VainF/DeepLabV3Plus-Pytorch` y está entrenado sobre Cityscapes, un dataset de conducción urbana con anotaciones densas por píxel. La model card no detalla el número de tokens, la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de ajuste fino adicionales; únicamente documenta la evaluación de release check 1.5.1 ejecutada con el toolchain `2ce0bc8a4676` sobre el conjunto `cityscapes/val/all-500`, con protocolo `cityscapes/cityscapes-miou@1`.

Como innovación destacable en la distribución, el artefacto MXQv7 incluye metadatos de retención de precisión (`retention_percent` de mIoU = 99,3255 %), lo que indica que la compilación al formato de Mobilint conserva prácticamente toda la precisión del modelo original.

## Capacidades

- Segmentación semántica densa por píxel sobre imágenes de escenas urbanas (clases de Cityscapes).
- Generación de máscaras de segmentación a resolución de entrada mediante el decodificador de DeepLabV3+.
- Ejecución en cuatro modos de núcleo (`single`, `multi`, `global4`, `global8`) que permiten adaptar el particionado de cómputo al hardware ARIES-RB.
- Exportación a ONNX para integración en pipelines de inferencia estándar.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de pensamiento (*thinking*) ni capacidades de audio.

## Casos de uso

- Conducción autónoma y ADAS: segmentar la escena urbana (carretera, carriles, vehículos, peatones, señales) para alimentar módulos de percepción y planificación de trayectorias; el modelo está entrenado específicamente sobre Cityscapes, el estándar de este dominio.
- Análisis de vídeo de tráfico: procesar fotogramas de cámaras de vigilancia urbana para cuantificar ocupación de calzada, flujo de peatones y presencia de obstáculos, aprovechando los modos `multi`/`global4`/`global8` para escalar el throughput en hardware ARIES-RB.
- Mapeo y cartografía automática: extraer máscaras de edificios, vegetación y vías a partir de ortofotos o imágenes de dron para actualizar bases de datos geoespaciales.
- Control de calidad en inspección de infraestructuras: segmentar elementos de la vía (asfalto, marcas viales, aceras) en imágenes capturadas por vehículos de inspección para detectar degradaciones.
- Investigación en visión por computador: servir como baseline reproducible de DeepLabV3+/ResNet-101 con métrica documentada (mIoU 0,75696) para comparar variantes de backbone o estrategias de cuantización.
- Integración en pipelines ONNX: desplegar el modelo exportado en servidores con ONNX Runtime para prototipado rápido antes de migrar a la compilación MXQv7 en dispositivo.
- Segmentación de escenas para robótica móvil en entornos exteriores: usar las máscaras como entrada a módulos de navegación basada en coste por clase de terreno.

## Benchmarks y rendimiento

| Dataset | Métrica | Valor | Muestras | Protocolo |
|---|---|---|---|---|
| Cityscapes (val) | mIoU | 0,75696 | 500 | `cityscapes/cityscapes-miou@1` |
| Cityscapes (val) | Retención de mIoU tras compilación MXQ | 99,3255 % | 500 | release check 1.5.1 |

No se han publicado en la información disponible resultados adicionales (por ejemplo, por clase, IoU de clases individuales, ni comparativas con otros backbones) más allá del mIoU global indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto MXQ ocupa 132.972.500 bytes (aproximadamente 127 MiB), por lo que la huella de pesos es reducida y el consumo dominante será el de las activaciones de ResNet-101 a la resolución de entrada.
- GPU recomendadas: el modelo está orientado a la plataforma ARIES-RB de Mobilint; para ejecución ONNX genérica se recomienda una GPU con al menos 4-8 GB de VRAM (no confirmado en la documentación).
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060/4060 o superiores, dado el tamaño del artefacto, aunque no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: runtime de Mobilint (formato MXQv7, modos `single`/`multi`/`global4`/`global8`) y ONNX Runtime para el export ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Contexto | mIoU Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| deeplabv3plus_resnet101_cityscapes (Mobilint) | ResNet-101 | no disponible | no aplica | 0,75696 (500 muestras) | MIT | Hugging Face (ONNX + MXQv7) |
| DeepLabV3+ ResNet-101 (VainF/DeepLabV3Plus-Pytorch) | ResNet-101 | no disponible | no aplica | no disponible en esta ficha | MIT (repositorio origen) | GitHub |
| DeepLabV3+ ResNet-50 (misma familia) | ResNet-50 | no disponible | no aplica | no disponible en esta ficha | MIT | GitHub |
| DeepLabV3+ MobileNet (misma familia) | MobileNet | no disponible | no aplica | no disponible en esta ficha | MIT | GitHub |

La comparativa se limita a variantes de la misma familia porque la información proporcionada no incluye resultados de otros modelos de segmentación (por ejemplo, SegFormer, Mask2Former o HRNet) para contrastar.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre Cityscapes, por lo que su rendimiento fuera de escenas urbanas de conducción (interiores, imágenes aéreas, dominios médicos) no está garantizado y probablemente degrade.
- No se documentan sesgos específicos, pero al derivar de un dataset de conducción urbana europea puede presentar sesgo hacia condiciones de iluminación, climatología y tipos de vía presentes en Cityscapes.
- Riesgo de alucinación en el sentido de segmentaciones incorrectas en clases poco representadas o en píxeles ambiguos; no hay métricas por clase publicadas que permitan acotarlo.
- La licencia MIT permite uso comercial, pero el formato MXQv7 y los modos de ejecución están ligados al toolchain de Mobilint; el uso fuera de esa plataforma requiere el export ONNX y validar la precisión resultante.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún nula y ausencia de validación comunitaria.
- No se detallan los tipos de cuantización aplicados en el artefacto MXQ, por lo que la precisión en otros niveles de cuantización no está caracterizada.
- La model card no documenta la resolución de entrada esperada ni el preprocesado exacto (normalización, redimensionado), datos necesarios para reproducir el mIoU reportado.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/deeplabv3plus_resnet101_cityscapes
- Repositorio de origen (DeepLabV3Plus-Pytorch): https://github.com/VainF/DeepLabV3Plus-Pytorch
- Carpeta de artefactos MXQ en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/semantic_segmentation/deeplabv3plus_resnet101_cityscapes
