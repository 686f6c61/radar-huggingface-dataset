# Jubinganga/musclog-text-reader

## Resumen

`Jubinganga/musclog-text-reader` es un repositorio de Hugging Face creado por el usuario Jubinganga que empaqueta los modelos ONNX de PaddleOCR (PP-OCRv4 para deteccion y reconocimiento de texto, y PP-OCR v2.0 para clasificacion de angulo) junto con la lista de caracteres `ppocr_keys_v1.txt`. No es un modelo entrenado por el autor: se trata de una copia sin modificar de los ficheros que se distribuyen en la libreria `@gutenye/ocr-react-native` version 1.4.9, originalmente desarrollados por los autores de PaddlePaddle bajo licencia Apache 2.0.

El pipeline declarado es `image-to-text` y el caso de uso documentado es la aplicacion movil Musclog, que descarga estos ficheros en iOS para leer etiquetas de informacion nutricional mediante la camara del telefono. El repositorio se publico el 1 de enero de 2027, tiene un tamano de 0.0 GB segun la plataforma, cero descargas y cero likes, lo que indica que es un artefacto de redistribucion mas que un modelo con comunidad activa.

Su relevancia practica es acotada: sirve como espejo verificable (la model card incluye hashes SHA-256 de cada fichero) de un conjunto OCR concreto y ligero para despliegue en movil o en entornos sin acceso a los repositorios originales de PaddleOCR. No aporta mejoras tecnicas sobre PaddleOCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos PaddleOCR PP-OCRv4 det/rec y PP-OCR v2.0 cls; la model card no detalla la topologia interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el reconocimiento se realiza por cajas de texto detectadas, no sobre secuencias de tokens con ventana declarada) |
| Tipos de cuantizacion | No disponible (los ficheros ya se distribuyen en formato ONNX inferencia) |
| Idiomas soportados | No disponible en la model card; los ficheros originales PP-OCRv4 en version `ch_` estan orientados a chino e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`ch_PP-OCRv4_det_infer.onnx`, `ch_PP-OCRv4_rec_infer.onnx`, `ch_ppocr_mobile_v2.0_cls_infer.onnx`) y lista de caracteres en texto plano (`ppocr_keys_v1.txt`) |

Ficheros y hashes SHA-256 declarados:

| Fichero | SHA-256 |
|---|---|
| `ch_PP-OCRv4_det_infer.onnx` | `30a86f5731181461d08021402766601e4302a9b9b9666be8aff402696339cdff` |
| `ch_PP-OCRv4_rec_infer.onnx` | `06b3e6af6c59a1ba5d53790ed8c2e4b2de389870b6cf5a97f349f3412cb269c0` |
| `ch_ppocr_mobile_v2.0_cls_infer.onnx` | `491843a3c65de46295864c6815e41127eaa812c4dac1e19c6850ec49da9d3640` |
| `ppocr_keys_v1.txt` | `28b2362ad4ab2dc38769aa72feb535e3a9ddb3fd2a7585a05920e6393b1dc7f7` |

## Arquitectura y entrenamiento

El conjunto se compone de tres modelos PaddleOCR mas un diccionario de caracteres: un detector de texto (`det`) PP-OCRv4, un reconocedor (`rec`) PP-OCRv4 responsabilizado de transcribir cada caja detectada y un clasificador de angulo PP-OCR v2.0 (`cls`) que decide si una caja requiere rotacion de 180 grados antes del reconocimiento. La lista `ppocr_keys_v1.txt` mapea los indices de salida del reconocedor con los caracteres del alfabeto.

Los datos de entrenamiento, el numero de tokens o imagenes procesadas, el regimen de preentrenamiento y cualquier etapa de ajuste (RLHF, DPO u otras) no se detallan en la model card. Tampoco se documenta ninguna innovacion tecnica propia: el repositorio declara explicitamente que los ficheros son los ONNX incluidos en `@gutenye/ocr-react-native` 1.4.9, sin cambios. Cualquier informacion sobre el entrenamiento debe consultarse en los repositorios de PaddlePaddle y PaddleOCR.

## Capacidades

- Deteccion de regiones de texto en imagenes (modelo `det` PP-OCRv4).
- Reconocimiento optico de caracteres sobre las cajas detectadas (modelo `rec` PP-OCRv4).
- Clasificacion de orientacion de texto para corregir lineas invertidas (modelo `cls` PP-OCR v2.0).
- Conversion imagen a texto mediante el pipeline `image-to-text` declarado en la model card.
- Ejecucion mediante ONNX, sin dependencia de frameworks de inferencia de alto nivel.
- Uso como recurso offline en aplicaciones moviles: la model card indica que Musclog descarga los ficheros en iOS.
- No se declara soporte de tool calling, razonamiento multi-paso ni capacidad de agente.
- No se declara soporte multilingue explicito; los nombres de fichero `ch_` sugieren los alfabetos de PP-OCRv4 en version china (habitualmente chino e ingles).

## Casos de uso

- Lectura de etiquetas nutricionales en aplicaciones moviles: es el uso documentado, ya que Musclog descarga estos ONNX en iOS para extraer el texto de la etiqueta con la camara. El formato ONNX y el equipamiento PP-OCR mobile encajan con inferencia en dispositivo.
- Escaneo de documentos en apps sin conectividad: al no requerir servicio remoto, la tuberia det+cls+rec puede ejecutarse localmente para digitalizar facturas, recibos o notas manuscritas simples.
- Extraccion de texto en pipelines de vision por computador: el detector y el reconocedor pueden integrarse en procesos batch que precisen OCR ligero antes de un postprocesado con reglas o modelos de lenguaje.
- Verificacion de integridad de artefactos: los hashes SHA-256 publicados permiten comprobar que los ONNX descargados coinciden con la copia de referencia en entornos de produccion con requisitos de cadena de suministro.
- Digitalizacion de carteles y paneles informativos en dispositivos de bajo consumo: el respaldo ONNX movil de PaddleOCR reduce requisitos de memoria respecto a alternativas basadas en transformadores grandes.
- Pruebas comparativas de OCR: al ser ficheros exactos de una version concreta de PaddleOCR, sirven para reproducir resultados de PP-OCRv4 en un conjunto de imagenes controlado.
- Aplicaciones en region con alfabeto chino o ingles: por la version `ch_` de los modelos, encaja en escenarios donde esos sean los idiomas dominantes del texto fotografiado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Los modelos PP-OCR en formato ONNX movil estan pensados para inferencia en CPU y en dispositivos moviles, pero no se proporcionan cifras concretas de memoria.
- GPU recomendadas: no disponible. No se documentan requisitos de GPU ni se especifica si se ha probado en A100, H100 o RTX 4090.
- Ejecucion en GPU de consumo: no disponible; el caso de uso documentado es iOS, lo que sugiere ejecucion en movil, aunque no se confirma explicitamente.
- Opciones de despliegue: inferencia mediante runtime ONNX (por ejemplo, ONNX Runtime) al ser ficheros `.onnx`; el repositorio `@gutenye/ocr-react-native` es la integracion referenciada. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que en general no aplican a esta familia de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan datos de rendimiento de este repositorio ni de alternativas, por lo que la comparativa se limita a caracteristicas conocidas de la familia PaddleOCR frente a otras soluciones OCR genericas.

| Modelo | Tipo | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|
| `Jubinganga/musclog-text-reader` (PP-OCRv4 det/rec + cls v2.0) | OCR clasico en ONNX | Apache 2.0 | ONNX | Hugging Face, repo de 0.0 GB |
| PaddleOCR PP-OCRv4 original | OCR clasico | Apache 2.0 | Paddle / ONNX | Repositorio oficial de PaddlePaddle |
| `@gutenye/ocr-react-native` 1.4.9 | Paquete con los mismos ONNX | Apache 2.0 | ONNX | npm / GitHub |
| Otras soluciones OCR basadas en transformadores | OCR con modelo neural | Variable segun proyecto | Variable | No evaluadas en esta informacion |

No se dispone de datos de benchmarks para comparar calidad de reconocimiento entre estas opciones.

## Limitaciones y advertencias

- El repositorio es una redistribucion sin modificaciones de ficheros de terceros; no hay contribucion tecnica original que justifique preferirlo frente a los artefactos oficiales de PaddleOCR.
- La model card no detalla idiomas soportados de forma explicita; los nombres `ch_` apuntan a la version china de PP-OCRv4, habitual en chino e ingles, con posibles limitaciones en castellano y otros alfabetos.
- No se publican metricas de precision, recall ni tasas de error sobre ningun conjunto de datos.
- Riesgo de alucinacion no aplica en el sentido de un modelo generativo, pero el OCR puede producir reconocimientos incorrectos de caracteres, especialmente con imagenes borrosas, rotadas o con tipografias deformadas.
- Los hashes SHA-256 permiten verificar integridad, pero no hay firma ni atestacion adicional.
- Uso comercial: la licencia Apache 2.0 permite uso comercial siempre que se cumplan sus condiciones de atribucion y avisos de licencia; conviene conservar la atribucion a los autores de PaddlePaddle.
- El dato de tamano de repositorio mostrado por Hugging Face (0.0 GB) no permite estimar el peso real de los ONNX; debe comprobarse tras la descarga.
- Cero descargas y cero likes en la plataforma implican ausencia de validacion comunitaria del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jubinganga/musclog-text-reader
- PaddleOCR (repositorio oficial): https://github.com/PaddlePaddle/PaddleOCR
- Paquete que contiene los ONNX originales: https://github.com/gutenye/ocr
- Aplicacion Musclog: https://github.com/blopa/musclog-app
