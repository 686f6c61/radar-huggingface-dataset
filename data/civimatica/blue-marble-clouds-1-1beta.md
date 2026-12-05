# Civimatica/blue-marble-clouds-1.1beta

## Resumen

Blue Marble Clouds 1.1 beta es un modelo de segmentación de imágenes orientado a la teledetección, desarrollado por Civimatica (autor Harsh Kumar) para la detección de nubes y sombras de nubes en imágenes del satélite Sentinel-2. El modelo clasifica cada píxel de una tesela de 512x512 en cuatro clases: cielo despejado, nube gruesa, nube fina y sombra de nube. Se distribuye en dos tamaños, small (2,40 M de parámetros) y medium (13,46 M), y está pensado para ejecutarse íntegramente en int8 sobre la NPU Qualcomm Dragonwing QCS8275 integrada en la placa Arduino VENTUNO Q, lo que lo sitúa en el segmento de edge AI para observación de la Tierra.

La relevancia del modelo radica en su enfoque de despliegue extremo: con un tamaño int8 de 2,86 MB (small) y 14,58 MB (medium), y latencias de 5,5 ms y 10,7 ms respectivamente en la NPU objetivo, permite filtrar nubes a bordo de plataformas de bajo consumo antes de transmitir datos. Esta versión 1.1 beta solo incluye los tamaños en los que supera a los modelos 1.0 publicados previamente, manteniendo la misma arquitectura y formato de entrada/salida que la versión anterior.

El modelo se publica bajo licencia Apache-2.0, contiene datos modificados de Copernicus Sentinel, y se distribuye en múltiples formatos (ONNX fp32, ONNX int8, DLC compilado para QNN y safetensors para ajuste fino), lo que facilita tanto la inferencia en producción como la reutilización para entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de segmentación de imágenes; detalles de capas no publicados) |
| Parametros totales | 2,40 M (small) / 13,46 M (medium) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de teselas de 512x512 píxeles) |
| Tipos de cuantizacion | fp32, int8 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), DLC (Qualcomm QNN para QCS8275) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo de segmentación de imágenes con entrada de 13 bandas Sentinel-2 L1C (B01 a B12, incluyendo B8A y B10) y salida de 4 canales de logits (cielo despejado, nube gruesa, nube fina, sombra de nube). El repositorio incluye un archivo `models.py` con la clase `BlueMarble` que define la arquitectura, pero la información proporcionada no especifica si se trata de una U-Net, un transformer de visión u otra familia. La entrada debe tener dimensiones múltiplos de 16 y se normaliza con medias y desviaciones estándar por banda publicadas en la model card.

En cuanto al entrenamiento, la información disponible menciona que los resultados se promedian sobre 3 ejecuciones de entrenamiento (columnas con media ± desviación estándar), lo que sugiere un proceso de entrenamiento repetido para medir estabilidad. Se evaluó sobre el split de test oficial CloudSEN12+ L1C de alta calidad (975 imágenes) y sobre Landsat-8 Biome en modo zero-shot. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, algo esperable en un modelo de segmentación. La innovación técnica destacable es la compilación completa del grafo a la NPU QCS8275: 129/129 operaciones en la NPU para small y 223/223 para medium, sin fallback a CPU.

## Capacidades

- Segmentación semántica de nubes y sombras de nubes en imágenes Sentinel-2 L1C con 13 bandas espectrales.
- Clasificación por píxel en 4 clases: cielo despejado, nube gruesa, nube fina y sombra de nube.
- Inferencia en int8 completamente en NPU Qualcomm QCS8275 (Arduino VENTUNO Q) con latencias de 5,5 ms (small) y 10,7 ms (medium) por tesela de 512x512.
- Ejecución en CPU/GPU mediante ONNX Runtime con pesos fp32 o int8.
- Capacidad zero-shot sobre otras misiones: se reporta evaluación en Landsat-8 Biome con F1 de nube de 90,7 (small) y 91,4 (medium), aunque esta métrica se usó también para seleccionar entre 1.0 y 1.1, por lo que no es un test completamente virgen.
- Ajuste fino posible a partir de los pesos safetensors y el `config.json` incluidos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente de visión).

## Casos de uso

- Filtrado de nubes a bordo de satélites y plataformas de bajo consumo: el modelo cabe en 2,86 MB (small) y ejecuta en 5,5 ms en la NPU QCS8275, lo que permite descartar teselas nubladas antes de la downlink y ahorrar ancho de banda.
- Preprocesamiento de pipelines de índices de vegetación (NDVI, NDWI): la máscara de nubes y sombras permite enmascarar píxeles no válidos antes de calcular índices sobre series temporales Sentinel-2.
- Monitorización agrícola de alta frecuencia: integrado en estaciones terrestres o drones con NPU, filtra automáticamente imágenes no útiles para seguimiento de cultivos.
- Control de calidad en catálogos de imágenes: re-scoring automático de productos Sentinel-2 para detectar teselas con cobertura nubosa superior a un umbral configurable.
- Detección de sombras de nubes para corrección atmosférica: la clase 3 (sombra de nube) permite identificar píxeles afectados por sombra proyectada, útil en correcciones radiométricas.
- Despliegue en edge para respuesta a emergencias: en incendios o inundaciones, un dispositivo con Arduino VENTUNO Q puede priorizar la transmisión de teselas despejadas sobre zonas de interés en tiempo casi real.
- Investigación en teledetección: los pesos safetensors y el script `evaluate.py` permiten reproducir los benchmarks y servir de base para ajuste fino en nuevas misiones o sensores.

## Benchmarks y rendimiento

| Benchmark | small 1.0 → 1.1 (fp32) | small 1.0 → 1.1 (int8) | medium 1.0 → 1.1 (fp32) | medium 1.0 → 1.1 (int8) |
|---|---|---|---|---|
| CloudSEN12 test (4-class) | 73,9 → 74,4 (+0,5) | 73,2 → 73,8 (+0,6) | 74,1 → 74,2 (+0,1) | 73,7 → 74,1 (+0,4) |
| Landsat-8 Biome zero-shot (F1 nube, 3 runs) | 88,6 ± 0,1 → 90,7 ± 0,6 | no disponible | 91,2 ± 0,6 → 91,4 ± 0,3 | no disponible |
| Validación (mIoU, 3 runs) | 75,4 ± 0,2 → 75,5 ± 0,3 | no disponible | 75,7 ± 0,3 → 75,8 ± 0,1 | no disponible |
| Latencia VENTUNO Q (ms) | 5,5 → 5,5 | 5,5 → 5,5 | 10,7 → 10,7 | 10,7 → 10,7 |

Notas: CloudSEN12 test se evaluó sobre el split oficial CloudSEN12+ L1C de alta calidad (975 imágenes). La métrica Landsat-8 Biome se usó también para seleccionar entre 1.0 y 1.1, por lo que no es un test independiente. El mIoU esperado para medium es 74,15 (fp32) y 74,05 (int8) según el script de reproducción.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el modelo small int8 ocupa 2,86 MB y el medium int8 14,58 MB. En fp32, aproximadamente 9,6 MB (small) y 54 MB (medium) de pesos, más activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) ejecuta el modelo con holgura vía ONNX Runtime; el objetivo principal es la NPU Qualcomm QCS8275 (Arduino VENTUNO Q).
- Cabe en cualquier GPU consumer e incluso en CPU: la inferencia es viable en Raspberry Pi o dispositivos embebidos con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), runtime QNN con el archivo `.dlc` en la NPU QCS8275, y toolchains propias de NPU a partir del ONNX int8.
- Latencia medida en Arduino VENTUNO Q (Qualcomm AI Hub): 5,5 ms (small) y 10,7 ms (medium) por tesela de 512x512. Las 129/129 y 223/223 operaciones se ejecutan en la NPU sin fallback a CPU. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | CloudSEN12 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Blue-Marble-Clouds-small-1.1beta | 2,40 M | 512x512, 13 bandas | 74,4 fp32 / 73,8 int8 | Apache-2.0 | Hugging Face |
| Blue-Marble-Clouds-medium-1.1beta | 13,46 M | 512x512, 13 bandas | 74,2 fp32 / 74,1 int8 | Apache-2.0 | Hugging Face |
| Blue-Marble-Clouds 1.0 (referencia del autor) | no disponible | 512x512, 13 bandas | 73,9 / 74,1 (small/medium, fp32) | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos de segmentación de nubes de terceros (por ejemplo, CloudSEN12 baselines o modelos Sentinel-2 de otras organizaciones). Los únicos puntos de comparación publicados son las versiones 1.0 del propio autor.

## Limitaciones y advertencias

- Estado beta: la versión 1.1 solo cubre los tamaños small y medium; para el resto de tamaños debe usarse la versión 1.0.
- Modelo de visión puro: no procesa lenguaje, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- Entrada rígida: requiere 13 bandas Sentinel-2 L1C con dimensiones múltiplos de 16; para otros sensores, las bandas ausentes deben ponerse a 0 tras la normalización, lo que puede degradar el rendimiento.
- Preprocesamiento dependiente de la línea de base: el recorte `dn - 1000` solo aplica a productos de 2022 en adelante (processing baseline 04.00+); usarlo con productos anteriores introduce sesgo.
- Riesgo de alucinación: en segmentación se traduce en falsos positivos/negativos de nube, especialmente en escenas con nieve, arena o superficies brillantes confundibles con nubes. No se publican análisis específicos de sesgo por tipo de superficie.
- El benchmark Landsat-8 Biome no es un test virgen: se usó para seleccionar entre 1.0 y 1.1, por lo que sus cifras están optimistamente sesgadas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo contiene datos modificados de Copernicus Sentinel; conviene revisar los términos de atribución de Copernicus para productos derivados.
- Sin datos publicados de sesgos geográficos, estacionales o por sensor más allá de Sentinel-2 y Landsat-8.
- No se especifican límites de resolución espacial más allá de la nativa de Sentinel-2 (10-60 m según banda).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Civimatica/blue-marble-clouds-1.1beta
- Versión 1.0: https://huggingface.co/Civimatica/blue-marble-clouds
- Perfil del autor en Hugging Face: https://huggingface.co/Civimatica
- Qualcomm AI Hub (perfilado on-device): https://aihub.qualcomm.com
- Arduino VENTUNO Q: https://www.arduino.cc
- Copernicus Sentinel-2: https://sentinel.esa.int/web/sentinel/missions/sentinel-2
- CloudSEN12 dataset: https://cloudsen12.github.io
