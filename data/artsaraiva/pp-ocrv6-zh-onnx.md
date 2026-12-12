# artsaraiva/pp-ocrv6-zh-onnx

## Resumen

PP-OCRv6 Chinese OCR Pack (ONNX) es un paquete de inferencia OCR publicado por el usuario artsaraiva que agrupa dos redes ONNX procedentes de PaddleOCR: un detector de lineas de texto DBNet (`PP-OCRv6_tiny_det`) de 1,78 MB y un reconocedor CTC de lineas (`PP-OCRv6_small_rec`) de 21,16 MB, acompanados de un diccionario plano `dict.txt` con 18.708 entradas. No contiene pesos originales: ambos ficheros ONNX son copias byte a byte de las exportaciones oficiales de PaddlePaddle, empaquetadas para que la aplicacion Android Yomu pueda leer texto chino simplificado y tradicional sin depender de un parser YAML.

El objetivo del paquete es de ingenieria de distribucion, no de investigacion: fija revisiones concretas de los modelos upstream (commits `2ba1506c` para el detector y `b8f84f0b` para el reconocedor), garantiza integridad mediante hashes SHA-256 y simplifica el diccionario de caracteres a UTF-8 separado por lineas. Es relevante para desarrolladores que necesiten un pipeline OCR chino ligero, ejecutable en CPU via onnxruntime y con licencia Apache-2.0, especialmente en escenarios de traduccion de manga y manhua.

La arquitectura subyacente es la clasica de PaddleOCR: deteccion de cajas de texto con DBNet y reconocimiento por CTC sobre un vocabulario de 18.708 clases mas blank y espacio final. No es un modelo generativo ni un transformer multimodal; es un par de CNN especializadas en vision por computador con salida de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector DBNet (segmentacion de lineas) + reconocedor CTC (CNN + capa de clasificacion) |
| Parametros totales | no disponible (el paquete solo publica tamanos en bytes: 1.780.590 B detector, 21.159.378 B reconocedor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no secuencial); entrada detector `[N, 3, H, W]` variable, reconocedor `[N, 3, 48, W]` |
| Tipos de cuantizacion | no disponible (ficheros ONNX sin cuantizar declarada; el tag `base_model:quantized` apunta al reconocedor upstream, pero la card no detalla el esquema) |
| Idiomas soportados | chino (simplificado y tradicional) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`det.onnx`, `rec.onnx`) + `dict.txt` UTF-8 |

## Arquitectura y entrenamiento

El detector `det.onnx` implementa DBNet: recibe una imagen BGR normalizada con media ImageNet `[0.485, 0.456, 0.406]` y desviacion `[0.229, 0.224, 0.225]`, y devuelve un mapa de probabilidad `[N, 1, H, W]` del que se extraen cajas mediante umbrales `thresh=0.2`, `box_thresh=0.4` y `unclip_ratio=1.4`. El reconocedor `rec.onnx` recibe recortes de linea de altura fija 48 y anchura variable, normalizados a `[-1, 1]`, y emite una matriz `[N, T, 18710]` donde el indice 0 es blank, 1..18708 corresponden a las lineas de `dict.txt` y 18709 al espacio final.

No se publican datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que el paquete es un espejo de pesos upstream y la card no reproduce esa informacion. La innovacion tecnica del empaquetado es la extraccion del `character_dict` desde `inference.yml` a un `dict.txt` plano, lo que elimina la dependencia de un parser YAML en la app cliente y evita roturas si PaddlePaddle reorganiza ficheros aguas arriba. No hay decodificacion especulativa ni atencion lineal: son modelos convolucionales clasicos de OCR.

## Capacidades

- Deteccion de lineas de texto en imagenes (DBNet) con salida de cajas y mapa de probabilidad.
- Reconocimiento de texto chino simplificado y tradicional, mas caracteres latinos e ingleses presentes en el diccionario.
- Pipeline image-to-text completo: deteccion + reconocimiento + decodificacion CTC.
- Ejecucion via onnxruntime, sin dependencia de PaddlePaddle en tiempo de inferencia.
- Integracion en aplicaciones Android (caso de uso declarado: app Yomu) y en cualquier entorno con onnxruntime (CPU, GPU, movil).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.
- No soporta vision general (no describe imagenes), solo localizacion y transcripcion de texto.

## Casos de uso

- Traduccion de manga y manhua: el pipeline detecta y transcribe los globos de texto chino en cada pagina; el texto reconocido se pasa despues a un modelo de traduccion. El detector `tiny` y el reconocedor `small` mantienen el coste computacional bajo para procesar cientos de paginas en movil.
- Digitalizacion de documentos chinos escaneados: extraccion de lineas de texto de facturas, formularios o libros para su indexacion o busqueda, con despliegue en CPU via onnxruntime.
- Lectura asistida en Android: integracion en apps de lectura que necesiten OCR offline sin enviar imagenes a la nube, gracias al tamano reducido (23 MB totales) y a la licencia Apache-2.0.
- Preprocesado para pipelines de traduccion automatica: el OCR genera el texto de entrada que alimenta un modelo de traduccion zh-en o zh-es, separando claramente la fase de vision de la fase de lenguaje.
- Extraccion de subtitulos incrustados en videos o capturas de pantalla en chino: el detector localiza las lineas y el reconocedor las transcribe para su post-procesado.
- Archivo y catalogacion de colecciones de comics: generacion de transcripciones buscables para bibliotecas digitales, con hashes SHA-256 que permiten verificar la integridad de los ficheros en cada despliegue.
- Prototipado rapido de OCR en entornos embebidos: al ser ONNX puro, se puede ejecutar en Raspberry Pi, Jetson o navegador via onnxruntime-web sin recompilar PaddlePaddle.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia; los pesos suman unos 23 MB, por lo que el consumo dominante es el de las activaciones segun el tamano de imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte onnxruntime (CUDA o TensorRT); para el detector `tiny` y el reconocedor `small` una GTX 1650 o superior es mas que suficiente. En CPU, un procesador moderno de 4 nucleos basta para uso interactivo.
- Cabe en GPU consumer: si, en cualquier GPU consumer con al menos 2 GB de VRAM; tambien en moviles Android de gama media mediante onnxruntime-mobile.
- Opciones de despliegue: onnxruntime (Python, C++, Java, Android, web), con posibles aceleraciones via CUDA EP, TensorRT EP o NNAPI en Android. No requiere vLLM, llama.cpp ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del numero de lineas por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 Chinese OCR Pack (ONNX) | DBNet + CTC | ~23 MB (det + rec) | zh, en | Apache-2.0 | Hugging Face (espejo) |
| PaddleOCR PP-OCRv6 upstream (`PP-OCRv6_tiny_det_onnx`, `PP-OCRv6_small_rec_onnx`) | DBNet + CTC | identico (mismos ficheros) | zh, en | Apache-2.0 | Hugging Face (oficial) |
| Tesseract OCR (chi_sim / chi_tra) | OCR clasico (LSTM) | variable, decenas de MB por idioma | multilingue | Apache-2.0 | Repos oficiales |
| EasyOCR | Deteccion + reconocimiento (CRAFT + CRNN) | cientos de MB | multilingue | Apache-2.0 | PyPI / GitHub |

La comparativa con Tesseract y EasyOCR es orientativa: no se dispone de benchmarks publicados en la informacion proporcionada para cuantificar diferencias de precision o velocidad. La ventaja principal de este paquete frente a los upstream es la fijacion de revisiones y el diccionario plano; frente a Tesseract, el pipeline PaddleOCR suele manejar mejor chino en escenas no documentales (manga, capturas), aunque no hay datos verificables aqui.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no razona y no soporta conversacion ni tool calling.
- Solo cubre chino (simplificado y tradicional) e ingles; otros idiomas no estan soportados por el diccionario.
- El reconocedor asume lineas horizontales de altura 48; texto vertical, curvo o muy rotado puede degradar la precision, algo relevante en manga con globos irregulares.
- Riesgo de errores en caracteres poco frecuentes, tipografias estilizadas o bajo contraste; no hay metricas publicadas para cuantificar la tasa de error.
- No contiene pesos originales: es un espejo de PaddlePaddle; cualquier mejora o correccion debe venir del upstream.
- La licencia Apache-2.0 permite uso comercial, pero el autor del paquete no ofrece garantias y la responsabilidad de los pesos recae en los autores upstream (PaddlePaddle).
- El tag `base_model:quantized` sugiere que el reconocedor upstream podria estar cuantizado, pero la card no detalla el esquema; conviene verificar la precision en el caso de uso concreto antes de produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/artsaraiva/pp-ocrv6-zh-onnx
- Modelo base detector: https://huggingface.co/PaddlePaddle/PP-OCRv6_tiny_det_onnx/tree/2ba1506c0380b8f0b03dd142459aac66d4421f6c
- Modelo base reconocedor: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx/tree/b8f84f0b80c529de40b4fbb3544b84fa7233a513
- Repositorio de la app Yomu: https://github.com/artsaraiva/yomu
