# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-crnn

## Resumen

`tibetan-ocr-khyentsewangpo-karmapa8-crnn` es un modelo de reconocimiento optico de caracteres (OCR) a nivel de linea para tibetano impreso, tanto tipografico moderno como xilografico. Lo desarrolla Jacob Moore (usuario `billingsmoore`) junto con Paula Lauren, y se publica bajo licencia Apache 2.0 con pesos en formato safetensors.

Tecnicamente es una CRNN clasica (CNN + BiLSTM + decodificacion CTC, siguiendo Shi et al. 2017) entrenada desde inicializacion aleatoria, con 8,8 millones de parametros y una unica modificacion respecto al diseno original: la altura de entrada se eleva a 64 px (frente a 32 px) porque las silabas tibetanas apilan hasta cuatro componentes glificos en vertical. Las imagenes de linea se redimensionan a 64x2048 px y se decodifican de forma voraz con CTC.

Su relevancia esta en el dominio: el tibetano es un idioma de bajos recursos y la evaluacion estandar de OCR suele ser fragil con escrituras no segmentadas. El modelo se entrena de forma conjunta sobre dos corpus del Buddhist Digital Resource Center (uno tipografico moderno y otro xilografico), y viene acompanado de un articulo que propone metricas a nivel de silaba y palabra (SER, BoTok-SWER, BERT-SWER, Gem-SWER) en lugar de solo CER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: CNN + BiLSTM con decodificacion CTC (Shi et al., 2017), altura de entrada 64 px |
| Parametros totales | 8.777.610 (8,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de linea de 64x2048 px, salida de transcripcion de linea |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La red es una CRNN de dos etapas: un extractor convolucional que produce una secuencia de rasgos a partir de la imagen de linea y una pila bidireccional de LSTM que modela el contexto horizontal, seguida de una capa de salida con funcion de perdida CTC. La decodificacion en inferencia es voraz (greedy), sin modelo de lenguaje externo. El vocabulario de caracteres se distribuye en `ctc_vocab.json`, con el indice 0 reservado para el token blank.

El entrenamiento parte de inicializacion aleatoria, sin modelo base, durante 8.000 pasos con un 12,5 % de warmup (1.000 pasos), tasa de aprendizaje 1e-3, tamano de lote efectivo 128 (16 x 8 de acumulacion de gradiente) y semilla 42. Los datos son 34.648 lineas de entrenamiento y 3.852 de test, procedentes de KhyentseWangpo (tipografia moderna) y Karmapa8 (xilografia), cada uno dividido 90/10 agrupando por pagina de origen, de modo que ninguna pagina aporta lineas a ambos conjuntos. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo. No se mencionan RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Reconocimiento de texto tibetano a nivel de linea sobre texto tipografico y xilografico, con transcripcion a caracteres Unicode tibetanos.
- Manejo de glifos apilados verticalmente gracias a la altura de entrada de 64 px.
- Generalizacion entre dos dominios de impresion distintos (moderno y bloque de madera) mediante entrenamiento conjunto.
- Evaluacion con metricas especificas para escritural segmentada por tsheg: CER, SER (silabas), BoTok-SWER y BERT-SWER (palabras).
- Inferencia por decodificacion voraz CTC con el paquete `tibetan-wer` para el calculo de errores.
- No dispone de tool calling, modo de razonamiento, vision general, audio ni capacidades de agente: es un modelo de OCR especializado y de un solo proposito.

## Casos de uso

- Digitalizacion de canon budista tibetano: procesar colecciones de BDRC y similares linea a linea y obtener transcripciones con CER inferior al 1 %, suficiente para indexacion y recuperacion frente a la revision manual completa.
- Reconocimiento de xilografias historicas: la inclusion de Karmapa8 en el entrenamiento permite atacar impresos de bloque de madera, un dominio donde los OCR genericos fallan por la irregularidad de la tinta y el desgaste.
- Construccion de corpus para investigacion linguistica: al entrenarse sobre datos BDRC, las transcripciones encajan con la anotacion de syllabification de tsheg y alimentan analisis morfologicos y de frecuencia silabica.
- Integracion en pipelines de preservacion digital: el modelo es pequeno (8,8 M de parametros, repo de 0,1 GB) y puede ejecutarse en CPU en un servidor modesto, por lo que encaja en procesos por lotes de digitalizacion masiva.
- Sistema de doble revision en edicion academica: usar el OCR como primera pasada y comparar la salida con transcripciones humanas para localizar discrepancias con las metricas de la paper (SER, BoTok-SWER).
- Evaluacion comparativa de OCR tibetano: los autores publican las salidas de test en `billingsmoore/tibetan-ocr-eval-outputs`, de modo que el modelo sirve como linea base reproducible para nuevos sistemas de OCR tibetano.
- Aplicaciones de busqueda sobre textos tibetanos escaneados: combinando el modelo con un indice de texto completo se puede consultar un archivo de imagenes sin transcripcion previa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test conjunto KhyentseWangpo + Karmapa8 (3.852 lineas), macro-averaged por linea tras eliminar espacios al inicio y al final; intervalos bootstrap al 95 % (10.000 remuestreos) entre corchetes. SER es sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error por palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite en un subconjunto aleatorio de 500 lineas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0.0096 [0.0074, 0.0126] | 0.0226 [0.0199, 0.0260] | 0.0308 [0.0277, 0.0348] | 0.0722 [0.0679, 0.0769] | 0.2099 [0.1580, 0.2694] |

No se han publicado en la informacion disponible resultados de estos mismos benchmarks para modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,8 M de parametros el peso en fp32 ocupa unos 35 MB y en fp16 unos 18 MB, mas el coste de activaciones de las imagenes de 64x2048 px.
- GPU recomendadas: no hay recomendaciones publicadas en la model card; por tamano cabe en practicamente cualquier GPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer actual e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: inferencia directa con PyTorch cargando `model.safetensors` mediante `safetensors.torch.load_file` en la clase de `crnn.py`, y el script `inference.py` del repositorio `billingsmoore/tibetan-ocr-khyentsewangpo-bundle`. No se mencionan exportaciones a ONNX, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en el mismo test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-khyentsewangpo-karmapa8-crnn | 8,8 M | imagen de linea 64x2048 px | CER 0.0096; SER 0.0226 | Apache 2.0 | Hugging Face |
| Otras configuraciones del mismo estudio (CRNN individuales por corpus, etc.) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | coleccion `billingsmoore/tibetan-ocr` en Hugging Face |
| Otros sistemas de OCR tibetano | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

Las salidas del test para todas las configuraciones comparadas en el articulo se publican en `billingsmoore/tibetan-ocr-eval-outputs`, pero los valores concretos de modelos alternativos no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio limitado: esta entrenado unicamente con KhyentseWangpo y Karmapa8, ambos del ambito BDRC; la precision puede degradarse con otras fuentes, estilos caligraficos (por ejemplo, manuscritos cursivos) o ruido de escaneo distinto.
- Modelo de un solo idioma (`bo`): no reconoce texto en otros idiomas ni mezcla con alfabetos latinos, y no genera traduccion.
- Sin modelo de lenguaje ni correccion posterior: la decodificacion es voraz CTC, por lo que los errores localizados no se corrigen con contexto.
- Longitud de linea fijada por la redimensionada a 64x2048 px: lineas mucho mas largas o de aspecto muy distinto pueden verse comprimidas.
- Riesgo de alucinacion estructural: como cualquier OCR, puede insertar o eliminar silabas en zonas de baja calidad o manchas; los intervalos bootstrap del CER (0.0074-0.0126) indican variabilidad no trivial entre subconjuntos.
- Restriccion de licencia de datos: los pesos son Apache 2.0, pero KhyentseWangpo se distribuye bajo ODC-By v1.0 (requiere atribucion) y la pagina de Karmapa8 no declara licencia, lo que conviene verificar antes de un uso comercial de los datos derivados.
- Los resultados de benchmark estan marcados como no verificados (`verified: false`) en el model-index.
- Requisito practico: `crnn.py` importa `src.config` del codigo del estudio para fijar la altura de entrada por defecto de 64 px, por lo que hay que disponer del bundle de codigo para cargar el modelo correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-crnn
- Articulo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 — https://arxiv.org/abs/2611.21303
- Salidas de evaluacion: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion completa de checkpoints: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo (BDRC): https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8 (BDRC): https://huggingface.co/datasets/BDRC/Karmapa8
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
