# Jens-Duttke/Depth-NPU-ONNX

## Resumen

Depth-NPU-ONNX es un repositorio de modelos de estimación de profundidad monoculares reescritos para ejecutarse en la NPU (unidad de procesamiento neuronal) de procesadores Qualcomm Snapdragon mediante el execution provider QNN de ONNX Runtime. Lo publica Jens-Duttke como recopilación de conversiones de modelos de terceros, no como un modelo propio entrenado desde cero.

El repositorio incluye dos variantes: Depth Anything V2 Small a 252x252 (26 MB) y MiDaS v2.1 Small a 256x256 (18 MB). La conversión aplica cuantización de pesos a 8 bits y de activaciones a 16 bits, dejando las entradas y salidas del grafo en float32, porque las NPU de Snapdragon más antiguos solo operan con enteros. La relevancia actual reside en que permite ejecutar estimación de profundidad en dispositivos móviles sin GPU dedicada, con un coste de compilación inicial que puede llegar a unos 2 minutos en el caso de Depth Anything V2 Small.

Ambos modelos producen profundidad inversa relativa (valores altos indican cercanía). La licencia es por fichero: Apache-2.0 para la variante Depth Anything V2 Small y MIT para MiDaS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de estimación de profundidad monocular (Depth Anything V2 Small y MiDaS v2.1 Small originales), reescrita para NPU con nodos compatibles con QNN |
| Parametros totales | No disponible (tamaño de fichero: 26 MB para Depth Anything V2 Small, 18 MB para MiDaS v2.1 Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de imagen) |
| Tipos de cuantizacion | Pesos en 8 bits, activaciones en 16 bits, entradas y salidas en float32 |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Por fichero: Apache-2.0 (da-v2-small-npu-252.onnx) y MIT (midas-v21-small-npu-256.onnx) |
| Formato de pesos | ONNX (ficheros .onnx) |
| Entrada | `pixel_values` [1, 3, 252, 252] RGB normalizado ImageNet (Depth Anything V2 Small); `input_image` [1, 3, 256, 256] RGB en [0, 1] (MiDaS) |
| Salida | `predicted_depth` [1, 252, 252] (Depth Anything V2 Small); `output_depth` [1, 256, 256] (MiDaS) |
| Runtime | ONNX Runtime con execution provider QNN; también funciona en el provider CPU |

## Arquitectura y entrenamiento

Los modelos originales son redes de estimación de profundidad monocular de tipo transformer/CNN según la familia (Depth Anything V2 Small y MiDaS v2.1 Small). El autor no entrena ningún modelo: reescribe los grafos ONNX originales para que las operaciones sean compatibles con la NPU de Qualcomm Snapdragon a través de ONNX Runtime QNN. Como las NPU de Snapdragon más antiguos solo computan en enteros, los pesos se cuantizan a 8 bits y las activaciones a 16 bits, mientras que las entradas y salidas del grafo se mantienen en float32. Los operadores que la NPU no admite en enteros de 16 bits se sustituyen por otros equivalentes. El tamaño de entrada queda fijo en ambos modelos.

No se dispone de información sobre el entrenamiento de los modelos originales en la información proporcionada (número de tokens, composición del dataset, uso de RLHF/DPO, etc.). El autor indica que la conversión se probó en un único dispositivo, una tableta con Snapdragon 888, y que otros Snapdragon no han sido evaluados.

## Capacidades

- Estimación de profundidad monocular a partir de una única imagen RGB.
- Salida de profundidad inversa relativa (valores altos = objetos cercanos), no profundidad métrica absoluta.
- Ejecución en NPU de Qualcomm Snapdragon mediante ONNX Runtime QNN.
- Ejecución alternativa en el provider CPU de ONNX Runtime.
- Entrada de tamaño fijo: 252x252 para Depth Anything V2 Small y 256x256 para MiDaS.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Realidad aumentada en móvil: estimar la profundidad de la escena a partir de la cámara del dispositivo para colocar objetos virtuales con oclusión básica, aprovechando la ejecución en NPU de Snapdragon sin cargar la GPU.
- Desenfoque de fondo (efecto bokeh) en aplicaciones de cámara: usar el mapa de profundidad inversa para separar primer plano y fondo en tiempo real en una tableta o móvil con Snapdragon 888 o similar.
- Segmentación asistida por profundidad en apps de edición de fotos: ordenar píxeles por cercanía para aplicar máscaras o efectos selectivos sin necesidad de modelos de segmentación adicionales.
- Detección de obstáculos en robótica ligera o vehículos de bajo coste: integrar el modelo ONNX en un pipeline con ONNX Runtime sobre hardware embebido con NPU Qualcomm para obtener un mapa de profundidad aproximado a baja resolución.
- Escaneo 3D aproximado en aplicaciones de captura: generar mapas de profundidad por fotograma para reconstrucción superficial o medición relativa en escenas controladas.
- Prototipado en escritorio con el provider CPU: validar el pipeline de profundidad en un PC antes de desplegar en dispositivo móvil, ya que los mismos ficheros funcionan en CPU y en NPU.
- Comparación de calidad entre variantes: usar los dos modelos incluidos para evaluar el compromiso entre precisión (Depth Anything V2 Small) y tamaño/velocidad (MiDaS) en una aplicación concreta.

## Benchmarks y rendimiento

El autor publica una métrica propia de calidad: la proporción de pares de puntos ordenados incorrectamente en profundidad, medida en 14 fotos no usadas para la cuantización, con el provider CPU de ONNX Runtime y comparando Depth Anything V2 Small a 518 píxeles.

| Modelo | Pares en orden incorrecto |
|---|---|
| Depth Anything V2 Small (NPU-ONNX, 252 px) | 3,1 % |
| Depth Anything V2 Small original (518 px) | 3,1 % |
| MiDaS v2.1 Small (NPU-ONNX, 256 px) | 8,9 % |
| MiDaS v2.1 Small original | 7,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de estimación de profundidad.

## Requisitos de hardware

- VRAM estimada: no disponible; los ficheros ocupan 26 MB y 18 MB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no aplica; el objetivo es la NPU de Qualcomm Snapdragon. Funciona también en CPU.
- Compatibilidad con GPU de consumo: no es el caso de uso; puede ejecutarse en CPU de escritorio vía ONNX Runtime.
- Dispositivo probado: tableta con Snapdragon 888. Otros Snapdragon no han sido evaluados.
- Tiempo de compilación inicial del grafo en dispositivo: aproximadamente 4 segundos para MiDaS y cerca de 2 minutos para Depth Anything V2 Small.
- Opciones de despliegue: ONNX Runtime con execution provider QNN (NPU) o provider CPU.
- Latencia y throughput en inferencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Depth Anything V2 Small (NPU-ONNX) | No disponible (26 MB) | 252x252 fija | Apache-2.0 | Hugging Face, ONNX |
| MiDaS v2.1 Small (NPU-ONNX) | No disponible (18 MB) | 256x256 fija | MIT | Hugging Face, ONNX |
| Depth Anything V2 Small original (onnx-community) | No disponible | 518x518 | Apache-2.0 | Hugging Face, ONNX |
| ZipDepth y Depth Anything V1 Small (conversiones NPU del mismo autor) | No disponible | No disponible | Por fichero | Hugging Face, carpeta `npu` |

La comparativa se limita a las variantes incluidas y a los originales de los que derivan, ya que no se dispone de datos de otros modelos de profundidad en la información proporcionada.

## Limitaciones y advertencias

- La salida es profundidad inversa relativa, no métrica; no sirve para medir distancias absolutas sin calibración.
- El tamaño de entrada es fijo (252x252 o 256x256), lo que limita la resolución del mapa de profundidad.
- La conversión solo se ha probado en un dispositivo con Snapdragon 888; el comportamiento en otros Snapdragon es desconocido.
- La primera sesión compila el grafo en el dispositivo y puede tardar hasta unos 2 minutos en Depth Anything V2 Small, lo que afecta al arranque en producción.
- La cuantización introduce una degradación medible en MiDaS (8,9 % frente a 7,9 % del original), aunque en Depth Anything V2 Small la métrica se mantiene igual que el original.
- La licencia es por fichero y debe respetarse individualmente (Apache-2.0 y MIT); no hay una licencia única para el repositorio.
- No se dispone de información sobre sesgos del modelo original ni sobre su comportamiento en escenas fuera de distribución.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jens-Duttke/Depth-NPU-ONNX
- Modelo original Depth Anything V2 Small (onnx-community): https://huggingface.co/onnx-community/depth-anything-v2-small
- Modelo original MiDaS (julienkay/sentis-MiDaS): https://huggingface.co/julienkay/sentis-MiDaS
- Conversiones NPU de ZipDepth: https://huggingface.co/Jens-Duttke/ZipDepth-ONNX
- Conversiones NPU de Depth Anything V1 Small: https://huggingface.co/Jens-Duttke/Depth-Anything-1-ONNX
