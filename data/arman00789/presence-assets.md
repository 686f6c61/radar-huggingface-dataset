# arman00789/presence-assets

## Resumen

Presence assets es un repositorio de artefactos ONNX publicado por el usuario arman00789 en Hugging Face, no un modelo de lenguaje. Contiene dos modelos de vision por computador empaquetados para su uso en una aplicacion web progresiva (PWA) llamada Presence: un detector de rostros (YuNet) y un extractor de embeddings faciales (SFace). Ambos proceden del repositorio upstream `opencv/opencv_zoo` y se redistribuyen aqui con verificacion de integridad por tamano y SHA-256.

El proposito del repositorio es servir como origen inmutable de assets binarios: la API de Presence entrega un manifiesto autoritativo y el navegador descarga los ficheros directamente, comprobando su hash antes de cachearlos en IndexedDB. El autor insiste en fijar las URLs al SHA de commit completo de 40 caracteres en lugar de a `resolve/main`, para garantizar reproducibilidad.

Por tanto, esta ficha describe un paquete de assets de inferencia (deteccion y reconocimiento facial en el navegador mediante `onnxruntime-web`), no un modelo generativo. No hay parametros de lenguaje, contexto, tokenizador ni capacidades de generacion de texto. El tamano total del repositorio es de 0.0 GB segun los metadatos, aunque los dos ficheros ONNX suman aproximadamente 38,9 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes neuronales convolucionales ONNX: YuNet (deteccion de rostros) y SFace (reconocimiento facial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin cuantizar declarada) |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | other a nivel de repo; componentes individuales: YuNet MIT, SFace Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), con ficheros de configuracion JSON y textos de licencia |

Detalle de los assets:

| Asset | Version | Upstream | Licencia | Bytes | SHA-256 |
|---|---|---|---|---|---|
| `face_detection_yunet.onnx` | 2026may | `opencv/opencv_zoo` @ `48b10fa505aeb51fbd127fc60a5c660040e823b7` | MIT | 229738 | `ebafce4e3c118d6554634be5c27ab333b4c047a9a8c3faf1d7cf93101c22f0f0` |
| `face_recognition_sface.onnx` | 2021dec | `opencv/opencv_zoo` @ `48b10fa505aeb51fbd127fc60a5c660040e823b7` | Apache-2.0 | 38696353 | `0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79` |

## Arquitectura y entrenamiento

`face_detection_yunet.onnx` es una reexportacion con entrada dinamica del modelo `face_detection_yunet_2023mar.onnx`; los pesos son identicos. La entrada dinamica permite elegir resoluciones multiplos de 32 (por ejemplo 320x320 en movil) en lugar de la entrada fija 640x640 del fichero original. La red produce salidas en tres strides (8, 16 y 32) con tensores `cls_*`, `obj_*`, `bbox_*` y `kps_*`. La puntuacion se calcula como `sqrt(clamp(cls) * clamp(obj))`, las cajas como `cx = (col + bbox[0]) * stride` y `w = exp(bbox[2]) * stride`, y los landmarks como `(kps + (col, row)) * stride`. Los valores por defecto son confianza 0.6, NMS 0.3 y top-k 5000. El orden de landmarks es: ojo derecho, ojo izquierdo, punta de nariz, comisura derecha y comisura izquierda de la boca.

`face_recognition_sface.onnx` recibe un recorte RGB alineado de 112x112 en formato NCHW float32 (escala 1.0, sin resta de media, con intercambio de canales) y devuelve un embedding de 128 valores en la salida `fc1`, que se normaliza L2 antes del emparejamiento. El emparejamiento se hace por similitud coseno, con umbrales por defecto de OpenCV de 0.363 (coseno) y 1.128 (distancia L2 normalizada). No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, por lo que esos datos no estan disponibles.

## Capacidades

- Deteccion de rostros en imagenes con cajas delimitadoras y cinco puntos de referencia faciales (landmarks).
- Extraccion de embeddings faciales de 128 dimensiones para comparacion y verificacion de identidad.
- Ejecucion en navegador mediante `onnxruntime-web` y WebAssembly, con cache en IndexedDB.
- Verificacion de integridad de assets por tamano y SHA-256 antes de su uso.
- Entrada de deteccion dinamica con resoluciones multiplos de 32 para adaptacion a dispositivos moviles.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No incorpora comprobacion de vivacidad (liveness); el autor advierte que la deteccion y el reconocimiento por si solos no ofrecen resistencia a suplantacion.

## Casos de uso

- Verificacion de identidad en una PWA: el detector localiza el rostro y el reconocedor genera el embedding que se compara con el registrado, todo en el navegador sin enviar imagenes al servidor.
- Control de acceso a una aplicacion web: la comparacion por similitud coseno con umbral 0.363 permite decidir si el rostro capturado corresponde al usuario autenticado.
- Kiosco de fichaje o presencia: el nombre del repositorio (Presence) sugiere un uso de registro de presencia; la deteccion en 320x320 reduce coste en dispositivos de gama baja.
- Preprocesado en el cliente para pipelines de vision: la salida de landmarks y cajas puede alimentar modulos posteriores de alineacion o analisis sin depender de un backend.
- Cache offline de assets: la verificacion por hash e IndexedDB permite reutilizar los modelos entre sesiones y reducir descargas en conexiones lentas.
- Prototipado de reconocimiento facial con OpenCV: los ficheros son compatibles con el ecosistema `opencv_zoo`, lo que facilita experimentar fuera del navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que ambos modelos cargan y se ejecutan bajo ONNX Runtime (CPU) con las formas documentadas, y que la validacion en navegador (CORS, descarga por streaming, verificacion SHA-256, reutilizacion en IndexedDB e inicializacion con `onnxruntime-web`) esta pendiente.

## Requisitos de hardware

- VRAM estimada: no disponible; los modelos suman unos 38,9 MB en disco y son aptos para ejecucion en CPU.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en CPU y en navegador via WebAssembly.
- Cabe en GPU de consumo: si, dado el reducido tamano, aunque no se documentan requisitos minimos.
- Opciones de despliegue: `onnxruntime-web` (navegador), ONNX Runtime en CPU, y potencialmente OpenCV DNN por compatibilidad con `opencv_zoo`.
- Latencia y throughput: no disponibles; la model card no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YuNet (este repo) | Deteccion facial | Imagen dinamica multiplo de 32 | Cajas, scores, 5 landmarks | MIT | ONNX en este repo y `opencv_zoo` |
| SFace (este repo) | Reconocimiento facial | 112x112 RGB | Embedding 128-D | Apache-2.0 | ONNX en este repo y `opencv_zoo` |
| Alternativas tipo MTCNN / RetinaFace / ArcFace | Deteccion y reconocimiento | Variable | Cajas / embeddings | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento ni de parametros de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural.
- La deteccion y el reconocimiento facial no aportan resistencia a suplantacion; se requiere una comprobacion de vivacidad validada aparte, y los retos de parpadeo o movimiento de cabeza no se consideran suficientes por si solos.
- La validacion en navegador esta pendiente: CORS a traves de la redireccion de almacenamiento, progreso de descarga, verificacion SHA-256, reutilizacion en IndexedDB e inicializacion con el build desplegado de `onnxruntime-web`/WASM.
- La licencia a nivel de repositorio es "other"; el uso comercial debe atenerse a las licencias individuales (MIT para YuNet, Apache-2.0 para SFace) y a la atribucion correspondiente.
- El autor advierte de no apuntar produccion a `resolve/main`; deben usarse URLs inmutables con el SHA de commit de 40 caracteres.
- Riesgo de sesgos y de falsos positivos o negativos en el reconocimiento no documentado; no se publican metricas de precision ni evaluaciones por demografia.
- El repositorio no incluye los ficheros de `onnxruntime-web`/WASM, que deben aportarse desde el build de la PWA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/arman00789/presence-assets
- YuNet upstream: https://github.com/opencv/opencv_zoo/tree/main/models/face_detection_yunet
- SFace upstream: https://github.com/opencv/opencv_zoo/tree/main/models/face_recognition_sface
- Commit upstream referenciado: `48b10fa505aeb51fbd127fc60a5c660040e823b7`
- Commit de assets fijado: `e193b3a092e54fba8faade3034ed4465f1ed3527`
