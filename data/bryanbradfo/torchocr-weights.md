# BryanBradfo/torchocr-weights

## Resumen

torchocr-weights es el repositorio de checkpoints preentrenados de torchocr, una libreria de OCR nativa en PyTorch con una API al estilo de torchvision. No se trata de un modelo unico, sino de una coleccion de pesos para distintas etapas de un pipeline OCR: deteccion de texto (DBNet con backbones ResNet18-VD y MobileNetV3-Large), reconocimiento de texto (CRNN con ResNet34-VD y SVTR-LCNet en variantes small y medium) y clasificacion de orientacion de pagina (PPLCNet x1.0). El autor es BryanBradfo y se distribuye bajo licencia Apache-2.0.

La relevancia del repositorio reside en que traslada a PyTorch pesos originalmente publicados para PaddleOCR (incluidos los reconocedores PP-OCRv6), junto con checkpoints entrenados especificamente sobre ICDAR-2015, Total-Text, MLT-2019, MJSynth, FUNSD y DocLayNet, y ofrece evaluaciones end-to-end reproducibles con scripts de referencia. Los tamanos van desde 0.60 M de parametros (DBNet MobileNetV3-Large 0.5) hasta 27.9 M (CRNN ResNet34-VD), lo que cubre desde despliegues en el borde hasta servidores.

Los checkpoints no se descargan manualmente: cada uno respalda un miembro de un enum `*_Weights`, y `torch.hub` recupera el fichero en el primer uso verificando el prefijo SHA-256 incrustado en el nombre. El repo ocupa 0.7 GB y la libreria asociada vive en GitHub (torchOCR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: DBNet (deteccion), CRNN y SVTR-LCNet (reconocimiento), PPLCNet (orientacion de pagina) |
| Parametros totales | 0.60 M a 27.9 M segun checkpoint (DBNet MobileNetV3-Large 0.5: 0.60 M; DBNet ResNet18-VD: 12.4 M; SVTR-LCNet small: 5.3 M; SVTR-LCNet medium: 19.2 M; CRNN ResNet34-VD: 27.9 M; PPLCNet x1.0: 1.68 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Los reconocedores PP-OCRv6 cubren chino, japones, ingles y 46 idiomas adicionales de escritura latina (18708 caracteres); el resto de checkpoints esta orientado a texto en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch) y un modelo de lenguaje de caracteres en JSON (`charlm6_scene-883dd7cd.json`) |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de modelos. La deteccion de texto usa DBNet (segmentacion de regiones de texto con mapa de probabilidad diferenciable), con backbone ResNet18-VD (12.4 M de parametros) o MobileNetV3-Large con factor de anchura 0.5 (0.60 M). El reconocimiento usa dos arquitecturas: CRNN con backbone ResNet34-VD y decodificacion CTC (27.9 M), y SVTR-LCNet en variantes small (5.3 M) y medium (19.2 M), esta ultima la opcion por defecto del pipeline. La orientacion de pagina se resuelve con un clasificador PPLCNet x1.0 de 1.68 M de parametros que predice 0, 90, 180 o 270 grados.

Los checkpoints proceden de dos fuentes. Los pesos PP-OCRv3, PP-OCRv6 y PP-OCR server v2 son conversiones directas de PaddleOCR (Apache-2.0) sin ajuste fino, decodificados de forma greedy en el caso de los reconocedores v6. Los checkpoints propios se entrenaron sobre ICDAR-2015, Total-Text, MLT-2019, MJSynth, FUNSD y DocLayNet. Los CRNN disponen de un modelo de lenguaje de caracteres de 6-gramas para beam search CTC (anchura 10), que eleva la precision de palabras de 0.750 a 0.799 en el checkpoint sintetico. No se documentan detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO, ya que son modelos de vision supervisados.

## Capacidades

- Deteccion de regiones de texto en imagenes de escenas, documentos escaneados y formularios (DBNet).
- Reconocimiento de lineas de texto con decodificacion CTC (CRNN) y con SVTR-LCNet.
- Lectura multilingue: los reconocedores PP-OCRv6 cubren chino, japones, ingles y 46 idiomas latinos con sus acentos (18708 caracteres).
- Clasificacion de orientacion de pagina en 0, 90, 180 y 270 grados, pensada para paginas de documento.
- Pipeline end-to-end imagen a texto mediante `OCRPipeline.from_pretrained`, que encadena deteccion, reconocimiento y postprocesado.
- Preprocesado, charset y decodificador encapsulados en cada enum de pesos (`weights.transforms()`, `weights.meta["postprocess"]`).
- Verificacion de integridad de pesos por prefijo SHA-256 en el nombre del fichero.
- No soporta tool calling, agentes ni razonamiento multi-paso: es una libreria de vision por computador.

## Casos de uso

- Digitalizacion de documentos escaneados: el pipeline con DBNet ResNet18-VD y SVTR-LCNet medium alcanza hmean end-to-end de 0.758 en FUNSD, adecuado para extraer texto de formularios y archivos administrativos.
- Correccion de orientacion en lotes de PDF: el clasificador PPLCNet logra 0.985 de accuracy en las 4999 paginas de test de DocLayNet, con solo 0.24% de paginas rectas giradas erroneamente al umbral 0.7, lo que permite normalizar escaneos antes del OCR.
- Lectura de texto en escenas urbanas: sobre ICDAR-2015 el pipeline alcanza 0.704 de hmean end-to-end con PP-OCRv6 medium, util para senalizacion, matricula o carteleria.
- Extraccion de texto curvo: en Total-Text el mismo pipeline llega a 0.609 de hmean, apropiado para logotipos, envases y rotulacion no rectilinea.
- Procesamiento en el borde o dispositivos con poca memoria: DBNet MobileNetV3-Large 0.5 (0.60 M) y SVTR-LCNet small (5.3 M) suman menos de 6 M de parametros, viables en CPU o GPUs de gama baja.
- Reconocimiento de texto en idiomas latinos con acentos: el SVTR-LCNet small alcanza 0.996 de precision en palabras francesas acentuadas, util para digitalizar documentos en frances, portugues o espanol.
- Integracion en pipelines de datos: la API al estilo torchvision (`weights=`, `transforms()`, `postprocess`) facilita incorporar OCR a flujos de preprocesado de datasets o sistemas de indexacion documental.

## Benchmarks y rendimiento

Deteccion (ICDAR-2015 test):

| Checkpoint | Parametros | P | R | hmean |
|---|---|---|---|---|
| DBNet ResNet18-VD ICDAR2015 | 12.4 M | 0.849 | 0.774 | 0.809 |
| DBNet MobileNetV3-Large 0.5 ICDAR2015 | 0.60 M | 0.785 | 0.689 | 0.734 |
| DBNet MobileNetV3-Large 0.5 PPOCR_V3_EN | 0.60 M | no disponible | no disponible | 0.441 |
| DBNet MobileNetV3-Large 0.5 PPOCR_V3_CH | 0.60 M | no disponible | no disponible | 0.422 |
| DBNet ResNet18-VD PPOCR_SERVER_V2 | 12.4 M | no disponible | no disponible | 0.414 |

Reconocimiento (protocolo de quads ground-truth):

| Checkpoint | Parametros | Word acc. | Total-Text | Notas |
|---|---|---|---|---|
| SVTR-LCNet medium PPOCR_V6 | 19.2 M | 0.862 | 0.878 | Frances acentuado 0.995 |
| SVTR-LCNet small PPOCR_V6 | 5.3 M | 0.832 | 0.860 | Frances acentuado 0.996 |
| CRNN ResNet34-VD MJSYNTH_ICDAR2015_TOTALTEXT_MLT19 | 27.9 M | 0.799 | 0.819 | Beam search + LM 6-gramas |
| CRNN ResNet34-VD ICDAR2015_TOTALTEXT_MLT19 | 27.9 M | 0.791 | 0.802 | Beam search + LM 6-gramas |
| CRNN ResNet34-VD ICDAR2015 | 27.9 M | 0.738 | no disponible | CER 0.101 |
| CRNN ResNet34-VD PPOCR_SERVER_V2 | 27.9 M | 0.665 | no disponible | no disponible |

Orientacion de pagina (DocLayNet test, 4999 paginas):

| Checkpoint | Parametros | Accuracy | A umbral 0.7 |
|---|---|---|---|
| PPLCNet x1.0 PPOCR_DOC_ORIENTATION | 1.68 M | 0.985 | 0.24% paginas rectas giradas; 97.5% paginas giradas corregidas |

End-to-end (deteccion DBNet ResNet18-VD ICDAR2015 + reconocedor):

| Test set | Deteccion hmean | CRNN v0.3 | CRNN v0.4 | PP-OCRv6 small | PP-OCRv6 medium |
|---|---|---|---|---|---|
| ICDAR-2015 | 0.809 | 0.649 | 0.665 | 0.690 | 0.704 |
| Total-Text | 0.696 | 0.585 | 0.585 | 0.601 | 0.609 |
| FUNSD | 0.826 | 0.715 | 0.722 | 0.750 | 0.758 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para todos los checkpoints individuales (maximo 27.9 M de parametros en CRNN ResNet34-VD); el pipeline completo con DBNet ResNet18-VD y SVTR-LCNet medium ronda los 32 M de parametros, holgadamente por debajo de 1 GB en precision completa.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1650 o superiores; A100 y H100 no son necesarias para el tamano del modelo, aunque aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer modernas e incluso en CPU para los checkpoints pequenos (MobileNetV3-Large 0.5 y SVTR-LCNet small).
- Opciones de despliegue: la libreria torchocr con `torch.hub` y `OCRPipeline.from_pretrained`; al ser pesos PyTorch estandar, pueden exportarse a TorchScript u ONNX segun la libreria, aunque no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de vision de este tamano).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torchocr-weights (DBNet ResNet18-VD + SVTR-LCNet medium) | 12.4 M + 19.2 M | no aplica | ICDAR-2015 end-to-end 0.704; FUNSD 0.758 | Apache-2.0 | Hugging Face + GitHub |
| PaddleOCR PP-OCRv6 | no disponible | no aplica | Referencia original de los pesos convertidos; mismos pesos sin ajuste fino | Apache-2.0 | PaddlePaddle |
| EasyOCR | no disponible | no aplica | no disponible | Apache-2.0 | PyPI |
| Tesseract | no disponible | no aplica | no disponible | Apache-2.0 | Repositorios del proyecto |

La comparacion cuantitativa con EasyOCR o Tesseract no esta disponible en la informacion proporcionada; los unicos datos de referencia son los propios checkpoints convertidos de PaddleOCR, que en el protocolo end-to-end rinden por debajo de los pesos propios (0.219 en ICDAR-2015 para los convertidos frente a 0.704 del mejor pipeline).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto libre, razonamiento, codigo ni tool calling.
- Los reconocedores PP-OCRv6 proceden de PaddleOCR, que no publica sus datos de entrenamiento, por lo que no puede descartarse solapamiento con los conjuntos de test.
- Los detectores convertidos desde PaddleOCR (PPOCR_V3_EN, PPOCR_V3_CH, PPOCR_SERVER_V2) ofrecen hmean muy bajo en ICDAR-2015 (0.41-0.44) porque producen cajas a nivel de linea y el benchmark evalua palabras; no deben interpretarse como su precision real en documentos.
- El clasificador de orientacion esta pensado para paginas de documento, no para fotos de escena; su peor rendimiento se da en manuales (0.973) y leyes (0.979).
- Los CRNN no pueden representar caracteres como `â ç ê ë î ï ô ö ù û` por limitaciones de charset, con precision maxima de 0.732 en palabras francesas acentuadas frente a 0.996 del SVTR-LCNet small.
- El umbral `min_text_score` debe ajustarse: sin el, el reconocedor v0.3 baja de 0.649 a 0.621 en ICDAR-2015.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a OCR, pero si riesgos de lectura erronea en texto de baja calidad).
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos convertidos de PaddleOCR y las condiciones de los datasets de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/BryanBradfo/torchocr-weights
- Repositorio GitHub de la libreria: https://github.com/BryanBradfo/torchOCR
- Script de evaluacion de orientacion: `references/orientation/evaluate.py` (en el repositorio)
- Script de evaluacion de reconocimiento en frances: `references/recognition/french_accents.py` (en el repositorio)
- Script de evaluacion end-to-end: `references/end2end/evaluate.py` (en el repositorio)
- PaddleOCR (origen de los pesos convertidos): no se proporciona URL en la informacion disponible.
