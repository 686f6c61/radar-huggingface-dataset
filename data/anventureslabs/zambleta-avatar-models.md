# anventureslabs/zambleta-avatar-models

## Resumen

Zambleta avatar models es una coleccion de modelos ligeros en formato TensorFlow Lite publicada por anventureslabs que implementa el paso de "avatar a partir de una foto" de la aplicacion Zambleta. No se trata de un modelo de lenguaje, sino de un conjunto de segmentadores y estilizadores de imagen pensados para ejecutarse exclusivamente en el dispositivo movil, sin subir la fotografia a ningun servidor. El repositorio agrupa cuatro artefactos: un segmentador de pelo, un segmentador multiclase de selfie en resolucion 256x256, un detector de cajas faciales y un par de modelos de estilizacion arbitraria de imagen.

Los modelos subyacentes proceden de MediaPipe (Google) y de Magenta, reempaquetados y cuantizados por el autor bajo licencia Apache-2.0. El tamano total del repositorio es practicamente nulo (0.0 GB) y cada fichero individual pesa entre 0.23 MB y 8.3 MB, lo que confirma un diseno orientado a inferencia en movil con pesos float16 e int8. La relevancia actual es la de un ejemplo de pipeline de vision por computador on-device para avatares, mas que la de un modelo fundacional.

No se dispone de informacion sobre arquitectura detallada, parametros, contexto ni idiomas, ya que el autor no documenta esos aspectos en la model card. La ficha se limita a lo que el repositorio declara explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de vision por computador de MediaPipe y Magenta (segmentacion y estilizacion), empaquetadas en TensorFlow Lite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin contexto de texto) |
| Tipos de cuantizacion | float16 (`selfie_multiclass_256x256_fp16.tflite`), int8 (`style_predict_quantized_256.tflite`, `style_transfer_quantized_dynamic.tflite`) y modelos sin cuantizar declarada (`hair_segmenter.tflite`, `blaze_face_short_range.tflite`) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`.tflite`) |

Desglose de ficheros declarado por el autor:

| Fichero | Funcion | Tamano |
|---|---|---|
| `hair_segmenter.tflite` | Mascara de pelo de MediaPipe | 0.78 MB |
| `selfie_multiclass_256x256_fp16.tflite` | Mascaras multiclase de pelo, piel, ropa y accesorios (pesos float16) | 8.3 MB |
| `blaze_face_short_range.tflite` | Caja facial de MediaPipe (solo caja) | 0.23 MB |
| `style_predict_quantized_256.tflite` | Prediccion de estilo de Magenta, int8 | 3.1 MB (junto con el siguiente) |
| `style_transfer_quantized_dynamic.tflite` | Transferencia de estilo arbitraria de Magenta, int8 | 3.1 MB (junto con el anterior) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: reempaqueta modelos preexistentes de MediaPipe y Magenta para su uso en el paso de generacion de avatar de Zambleta. `hair_segmenter.tflite` y `selfie_multiclass_256x256_fp16.tflite` son segmentadores semanticos de imagen de MediaPipe; el segundo opera sobre entradas de 256x256 y produce mascaras de varias clases (pelo, piel, ropa y accesorios) con pesos en float16. `blaze_face_short_range.tflite` es un detector de rostros de corto alcance que devuelve unicamente la caja delimitadora, sin landmarks.

La parte de estilizacion corresponde a Magenta: `style_predict_quantized_256.tflite` extrae un vector de estilo a partir de una imagen de referencia y `style_transfer_quantized_dynamic.tflite` aplica ese estilo a la imagen de entrada. Ambos estan cuantizados a int8, lo que reduce el peso y acelera la inferencia en CPU movil. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que no aplican a este tipo de modelos. El autor indica que la etiqueta `v1` es inmutable y que los cambios se publican en una etiqueta nueva, ademas de incluir un fichero `NOTICE` y un `manifest.json` con el sha256 y el tamano de cada fichero.

## Capacidades

- Segmentacion de pelo a partir de una imagen de rostro o selfie.
- Segmentacion multiclase de selfie en 256x256: pelo, piel, ropa y accesorios.
- Deteccion de caja facial de corto alcance (solo bounding box, sin puntos clave).
- Extraccion de estilo y transferencia de estilo arbitraria sobre imagenes.
- Inferencia totalmente on-device: la fotografia no se sube a ningun servidor.
- Ejecucion en movil mediante el runtime de TensorFlow Lite.
- No incluye generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Generacion de avatares en aplicaciones moviles: el pipeline combina `blaze_face_short_range.tflite` para localizar el rostro y `selfie_multiclass_256x256_fp16.tflite` para separar pelo, piel y ropa, lo que permite recortar y recomponer la silueta del usuario sin salir del telefono.
- Edicion de retratos con mascara de pelo: `hair_segmenter.tflite`, con solo 0.78 MB, permite aplicar cambios de color o filtros solo sobre el cabello en tiempo real en dispositivos de gama media.
- Filtros de realidad aumentada: la caja facial de `blaze_face_short_range.tflite` (0.23 MB) sirve para anclar overlays o efectos sobre la cara con un coste computacional minimo.
- Estilizacion artistica de fotos: el par de modelos de Magenta permite aplicar el estilo de una imagen de referencia a un selfie, util para funciones de "avatar artistico" o generacion de avatares con estetica personalizada.
- Aplicaciones con requisitos de privacidad: al ejecutarse solo en el dispositivo, encaja en escenarios donde la normativa o la politica de privacidad impiden enviar imagenes de menores o datos biometricos a la nube.
- Prototipado rapido en Android e iOS: los ficheros TFLite se integran directamente con las APIs de MediaPipe Tasks, lo que reduce el tiempo de puesta en marcha de demos de segmentacion y estilizacion.
- Procesamiento por lotes en el borde: al ser modelos de pocos megabytes, pueden desplegarse en dispositivos con recursos limitados para preprocesar imagenes antes de enviarlas a un servicio mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; son modelos para CPU movil y GPU integrada. El fichero mas grande es de 8.3 MB, por lo que la huella de memoria es de decenas de megabytes en tiempo de ejecucion.
- GPU recomendadas: no se requieren GPU de escritorio; el objetivo es la NPU, la GPU integrada o la CPU de un telefono. Para pruebas en escritorio basta con cualquier CPU moderna.
- Cabe en cualquier dispositivo movil actual: el conjunto completo de ficheros suma aproximadamente 12.4 MB.
- Opciones de despliegue: runtime de TensorFlow Lite, MediaPipe Tasks (Android, iOS, web) y LiteRT. No aplican vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| zambleta-avatar-models | Segmentacion y estilizacion TFLite | ~12.4 MB en total | Apache-2.0 | Hugging Face (53 descargas) |
| MediaPipe Selfie Segmentation | Segmentacion de selfie | no disponible | Apache-2.0 | MediaPipe / Google |
| MediaPipe Hair Segmentation | Segmentacion de pelo | no disponible | Apache-2.0 | MediaPipe / Google |
| Magenta style transfer | Transferencia de estilo | no disponible | Apache-2.0 | Magenta / Google |

La comparativa es limitada porque el repositorio es esencialmente un reempaquetado de los modelos de MediaPipe y Magenta; las alternativas reales son los artefactos originales de esas librerias, no modelos independientes.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- La model card no documenta sesgos, tasas de error ni condiciones de evaluacion de los segmentadores.
- El detector facial devuelve solo la caja del rostro, sin landmarks ni malla facial, lo que limita su uso para efectos que requieran puntos clave.
- La segmentacion multiclase esta fijada a 256x256, por lo que la precision en imagenes de alta resolucion dependera del reescalado.
- No se declaran idiomas ni soporte multilingue porque no procesa texto.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a `NOTICE` y `manifest.json` para las fuentes y atribuciones de cada fichero; conviene revisarlos antes de redistribuir.
- El repositorio tiene un tamano declarado de 0.0 GB y solo 53 descargas, lo que sugiere un uso muy limitado y poca validacion externa.
- No se publican resultados de benchmarks ni comparativas de rendimiento frente a los modelos originales de MediaPipe.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anventureslabs/zambleta-avatar-models
- MediaPipe (Google): https://ai.google.dev/edge/mediapipe/solutions/guide
- Magenta (Google): https://magenta.tensorflow.org/
- TensorFlow Lite / LiteRT: https://ai.google.dev/edge/litert
