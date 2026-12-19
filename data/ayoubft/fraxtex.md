# ayoubft/fraXteX

## Resumen

fraXteX es un conjunto de modelos de segmentación de fracturas geológicas en imágenes de afloramientos rocosos, publicado por el usuario ayoubft en Hugging Face. Incluye cuatro arquitecturas de referencia (U-Net, SegFormer y SAM 2) entrenadas sobre el dataset FraXet, un benchmark abierto para cartografía automática de fracturas en geología estructural. Los modelos realizan segmentación píxel a píxel y devuelven un mapa de probabilidad de fractura en el rango [0, 1].

El repositorio publica dos modalidades de entrada de forma deliberada: modelos de 4 canales que combinan RGB con un modelo digital de elevaciones (DEM) y modelos de 3 canales que usan solo RGB, para escenarios donde no hay DEM disponible. Los tamaños van de 21,87 M a 33,12 M de parámetros, con ventanas de 256×256 o 512×512 píxeles según el modelo. Se distribuyen en formato ONNX (con variantes FP16 para Core ML en Apple Silicon) y checkpoints de PyTorch.

La relevancia actual es acotada pero clara: se trata de modelos especializados de nicho, no de un modelo de propósito general. Su valor está en servir como líneas base reproducibles y comparables dentro del framework FraXet, con contrato de entrada embebido en los metadatos de cada fichero ONNX y una licencia dual por fichero (MIT para U-Net y SegFormer, Apache-2.0 para SAM 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net, SegFormer (decoder `smp` sobre ResNet-34) y SAM 2.1 hiera-tiny |
| Parametros totales | 31,03 M (U-Net), 21,87 M (SegFormer), 33,12 M (SAM 2) |
| Parametros activos | no aplica (no son modelos MoE) |
| Longitud de contexto | no aplica (modelos de visión); ventana de entrada 256×256 o 512×512 píxeles |
| Tipos de cuantizacion | FP32 y FP16 (esta última solo para Core ML / Neural Engine) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT para U-Net y SegFormer; Apache-2.0 para SAM 2 (licencia dual por fichero, `mit-and-apache-2.0`) |
| Formato de pesos | ONNX (runtime `onnxruntime`) y checkpoints PyTorch (`.pt`) |

Detalle por fichero:

| Fichero | Arquitectura | Modalidad | Canales de entrada | Backbone | Parámetros | Tile | Preprocesado |
|---|---|---|---|---|---|---|---|
| `rgbdem/unet-rgbdem.onnx` | U-Net | RGB + DEM | 4 | desde cero, `init_features=64` | 31,03 M | 256×256 fijo | externo |
| `rgbdem/segformer-rgbdem.onnx` | SegFormer | RGB + DEM | 4 | decoder `smp` sobre ResNet-34 (ImageNet) | 21,87 M | 256×256 fijo, batch 1 | externo |
| `rgb/unet-rgb.onnx` | U-Net | RGB | 3 | desde cero, `init_features=64` | 31,03 M | múltiplo de 16 | en el grafo |
| `rgb/sam2-rgb.onnx` | SAM 2 | RGB | 3 | SAM 2.1 hiera-tiny, fine-tuning extremo a extremo | 33,12 M total | 512×512 fijo, batch 1 | en el grafo |

## Arquitectura y entrenamiento

Los cuatro modelos son redes de segmentación semántica binaria (fractura / no fractura) que emiten un mapa sigmoide de un solo canal. La U-Net se entrena desde cero con `init_features=64`; el SegFormer usa un decoder de `segmentation_models_pytorch` sobre un backbone ResNet-34 preentrenado en ImageNet; y el SAM 2 parte de un encoder SAM 2.1 hiera-tiny afinado de extremo a extremo. El dataset de entrenamiento es FraXet, publicado en Zenodo, y los modelos funcionan como líneas base del framework de benchmarking homónimo que compara filtros clásicos, CNN y transformers para cartografía de fracturas.

No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si hubo técnicas de ajuste adicionales como RLHF o DPO (no aplicables a un modelo de segmentación). Sí se documenta un trabajo de ingeniería relevante: los grafos de SegFormer y SAM 2 fueron reescritos para que Core ML ejecute el grafo completo (batch fijado a 1, aritmética de formas plegada con `onnxsim`, `Resize` con `sizes` constante convertido a `scales`, downsample bilineal por 2 sustituido por `AveragePool` 2×2 y `Reshape` de rango 6 reducidos a rango 5, que es el límite de Core ML). Los pesos y el cómputo no cambian: en CPU la salida coincide con la exportación original con una diferencia de hasta 5e-6.

Cada fichero `.onnx` incorpora su contrato de entrada como metadatos embebidos (15 claves comunes, incluida `citation.doi`), de modo que el contrato viaja con el fichero aunque se separe de la model card.

## Capacidades

- Segmentación píxel a píxel de fracturas en imágenes de afloramientos rocosos, con salida de probabilidad en [0, 1].
- Dos modalidades de entrada: RGB + DEM (4 canales) y solo RGB (3 canales).
- Preprocesado integrado en el grafo para los modelos RGB; preprocesado externo para los modelos RGB + DEM.
- Ejecución en `onnxruntime`, con soporte de Core ML (Neural Engine) mediante variantes FP16 y grafos reescritos.
- Metadatos de contrato de entrada y cita embebidos en cada fichero ONNX.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, multilingüismo ni modos de pensamiento: es un modelo puramente de visión.

## Casos de uso

- Cartografía estructural automatizada: procesar ortofotos de afloramientos en tiles de 256×256 o 512×512 y componer el mapa de probabilidad de fractura para obtener una máscara binaria tras umbralizar a 0,5. La U-Net RGB admite tiles de cualquier múltiplo de 16, lo que facilita adaptarse a la resolución de la imagen.
- Integración con datos de dron o fotogrametría: los modelos `rgbdem` aprovechan el DEM generado por fotogrametría junto a la ortofoto para mejorar la separación de fracturas en relieves con sombras, un caso frecuente en levantamientos de campo.
- Línea base reproducible en investigación: usar los cuatro modelos como referencia en experimentos de segmentación de fracturas y comparar contra filtros clásicos o CNN propias dentro del framework FraXet.
- Despliegue en campo sobre portátil Apple Silicon: las variantes FP16 con Core ML ejecutan la U-Net en 7,5 ms por tile de 256×256 (frente a 338 ms en CPU FP32), lo que permite procesar imágenes de varios megapíxeles en tiempos interactivos sin GPU dedicada.
- Segmentación asistida de alta calidad con SAM 2: para imágenes de 512×512 donde se prioriza la calidad de la máscara sobre la latencia, el modelo SAM 2 afinado ofrece segmentación extremo a extremo con 650 ms por tile en Core ML (M3 Pro).
- Análisis de densidad y orientación de fracturas: a partir del mapa de probabilidad por píxel se pueden derivar estadísticas de densidad, longitud y orientación de trazas para estudios de fracturación, siempre con revisión humana de los umbrales.
- Filtrado previo en pipelines de geología digital: usar el mapa de probabilidad como etapa de cribado para priorizar qué zonas de un levantamiento requieren interpretación manual detallada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (IoU, F1, etc.) en la información disponible. Los únicos datos de rendimiento disponibles son medidas de latencia y fidelidad de las variantes ONNX/Core ML en un Apple M3 Pro (onnxruntime 1.32, `CoreMLExecutionProvider`, `MLProgram`, `ALL`), por parche de 256×256:

| Modelo | Configuración | Latencia (ms) | IoU a 0,5 frente a FP32 en CPU |
|---|---|---|---|
| `unet-rgb` | FP32, CPU | 338 | 1 |
| `unet-rgb` | FP32, Core ML | 24 | 1,000 |
| `unet-rgb` | FP16, Core ML | 7,5 | 0,997 (`unet-rgbdem`: 0,999) |
| `segformer-rgbdem` | FP32, CPU | 48,5 | — |
| `segformer-rgbdem` | FP32, Core ML | 11,5 | igual que CPU |
| `segformer-rgbdem` | FP16, Core ML | 5,0 | 0,999 |
| `sam2-rgb` | CPU | 1490 | — |
| `sam2-rgb` | Core ML | 650 | igual que CPU |

Notas: FP16 no aporta ganancia en el execution provider de CPU; la build Core ML de SAM 2 tarda unos 50 s por sesión, por lo que solo compensa en imágenes grandes. El SegFormer pasa de 44,6 ms a 11,5 ms en Core ML tras reescribir el grafo.

## Requisitos de hardware

- VRAM estimada: los modelos son pequeños (21,87 M a 33,12 M de parámetros; ficheros FP16 de 44 a 62 MB), por lo que caben holgadamente en cualquier GPU de consumo. No se proporcionan cifras exactas de VRAM en la información disponible.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte ONNX Runtime (CUDA o Core ML) es suficiente. Las medidas publicadas son de CPU y de Neural Engine en un Apple M3 Pro.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de los pesos.
- Opciones de despliegue: `onnxruntime` (CPU, CUDA, Core ML), Core ML / Neural Engine en Apple Silicon mediante las variantes FP16, y PyTorch con los checkpoints `.pt`.
- Latencia y throughput: ver tabla de benchmarks. En M3 Pro, U-Net FP16 Core ML 7,5 ms/tile, SegFormer FP16 Core ML 5,0 ms/tile y SAM 2 Core ML 650 ms/tile de 512×512.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto de entrada y licencia entre los propios modelos del repositorio:

| Modelo | Parámetros | Entrada | Tile | Licencia | Formato |
|---|---|---|---|---|---|
| U-Net RGB | 31,03 M | 3 canales | múltiplo de 16 | MIT | ONNX, PyTorch |
| U-Net RGB+DEM | 31,03 M | 4 canales | 256×256 fijo | MIT | ONNX, PyTorch |
| SegFormer RGB+DEM | 21,87 M | 4 canales | 256×256 fijo, batch 1 | MIT | ONNX, PyTorch |
| SAM 2 RGB | 33,12 M | 3 canales | 512×512 fijo, batch 1 | Apache-2.0 | ONNX, PyTorch |

Frente a alternativas externas de segmentación genérica (SAM 2 original, Mask2Former, etc.), no hay datos comparativos publicados en la información disponible; el propio repositorio se presenta como benchmark frente a filtros clásicos y CNN dentro de FraXet.

## Limitaciones y advertencias

- Modelo de nicho: solo segmenta fracturas en imágenes de afloramientos rocosos; no es un modelo de propósito general ni un modelo de lenguaje.
- Riesgo de alucinación en el sentido de falsos positivos de segmentación: la salida es una probabilidad por píxel y requiere umbralización y, en producción, revisión humana.
- Dependencia de la modalidad: los modelos `rgbdem` necesitan un DEM alineado con la imagen y preprocesado externo; los modelos `rgb` no aprovechan información de relieve.
- Restricciones de tile: los modelos `rgbdem` y SAM 2 exigen 256×256 o 512×512 fijos y batch 1; la U-Net RGB admite múltiplos de 16.
- Licencia dual por fichero: MIT para U-Net y SegFormer, Apache-2.0 para SAM 2 (contiene una copia afinada del encoder SAM 2.1 de Meta). Es necesario revisar `LICENSE.md` antes de uso comercial.
- Las variantes FP16 solo son útiles en Core ML; en CPU no aportan ganancia y pueden degradar ligeramente la salida (IoU 0,997 en U-Net RGB).
- La build Core ML de SAM 2 tiene un coste de inicialización de sesión de unos 50 s, lo que la hace inadecuada para peticiones aisladas.
- No se dispone de información sobre sesgos del dataset, cobertura geográfica de FraXet ni evaluación en dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ayoubft/fraXteX
- Dataset FraXet (Zenodo): https://doi.org/10.5281/zenodo.17866853
- Repositorio GitLab: https://gitlab.com/fraxtex/fractex2D.pt
- Organización GitLab fraXteX: https://gitlab.com/fraxtex
- Demo (Hugging Face Spaces): https://ayoubft-fractex2d-tuto.hf.space
- Paper (Solid Earth, 2026): https://doi.org/10.5194/se-17-1087-2026
- DOI de cita embebido en metadatos: 10.5194/egusphere-2026-1097
