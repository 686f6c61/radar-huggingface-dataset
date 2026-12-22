# billingsmoore/tibetan-ocr-all4-crnn

## Resumen

`tibetan-ocr-all4-crnn` es un checkpoint de investigacion de reconocimiento optico de caracteres (OCR) para tibetano (བོད་ཡིག), desarrollado por J. Moore (usuario `billingsmoore`) en el marco de un estudio de evaluacion publicado en arXiv:2611.21303. Se trata de una red CRNN clasica (CNN + BiLSTM con decodificacion CTC) de 8,8 millones de parametros, entrenada desde inicializacion aleatoria para leer lineas de texto tibetano impreso y manuscrito a partir de imagenes.

El modelo se entrena de forma conjunta sobre cuatro corpus: KhyentseWangpo (tipografia moderna), Karmapa8 (xilografia), Drutsa (caligrafia cursiva) y Betsug (caligrafia semicursiva), sumando 89.249 lineas de entrenamiento y 9.929 de test. Su relevancia radica en que sirve como referencia reproducible y como linea base para OCR en una lengua de bajos recursos, no como modelo de produccion: el propio autor lo describe explicitamente como un checkpoint de investigacion.

La innovacion tecnica principal es el ajuste de altura de entrada a 64 px (frente a los 32 px de la arquitectura CRNN original), necesario porque las pilas de glifos tibetanos pueden apilar hasta cuatro componentes verticales. Las imagenes de linea se redimensionan a 64x2048 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM + CTC), segun Shi et al. 2017 |
| Parametros totales | 8.799.669 (8,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (OCR de lineas; entrada de imagen 64x2048 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el estudio evalua variantes de otros modelos en 8 y 4 bits, no de este checkpoint) |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) + `ctc_vocab.json` y `crnn.py` |
| Tamano del repositorio | 0,1 GB |
| Entrada | imagen de linea 64x2048 px |
| Decodificacion | CTC greedy |

## Arquitectura y entrenamiento

La arquitectura es una CRNN estandar: extractor convolucional (CNN) seguido de capas recurrentes bidireccionales LSTM y una cabeza CTC para alinear secuencias de caracteres sin segmentacion previa. Se entrena desde inicializacion aleatoria (sin modelo base) durante 16.000 pasos con un 12,5 % de warmup (2.000 pasos), tasa de aprendizaje 1e-3, batch efectivo de 128 (16 x 8 de acumulacion de gradiente) y semilla 42. La unica desviacion respecto a la publicacion original es la altura de entrada de 64 px en lugar de 32 px, motivada por el apilamiento vertical de glifos en tibetano.

Los datos de entrenamiento son la concatenacion de cuatro corpus divididos 90/10 agrupados por pagina de origen, de modo que ninguna pagina aporta lineas a ambos splits: KhyentseWangpo (tipografia moderna), Karmapa8 (xilografia), OCR-Drutsa (manuscrito cursivo) y OCR-Betsug (manuscrito semicursivo). El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo. No se menciona RLHF ni DPO: es un entrenamiento supervisado puro con perdida CTC.

## Capacidades

- Reconocimiento optico de caracteres sobre imagenes de linea en tibetano, tanto texto impreso como manuscrito (cursivo y semicursivo).
- Transcripcion linea a linea con decodificacion CTC greedy.
- Manejo de pilas de glifos verticales de hasta cuatro componentes gracias a la entrada de 64 px de altura.
- Evaluacion a nivel de caracter (CER), silaba (SER) y palabra tras segmentacion (BoTok-SWER, BERT-SWER, Gem-SWER).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general ni audio: es un modelo especializado de image-to-text.
- Capacidad multilingue limitada al tibetano (`bo`).

## Casos de uso

- Digitalizacion de fondos bibliograficos tibetanos: el modelo transcribe lineas de xilografias y tipografia moderna (Karmapa8, KhyentseWangpo) con CER de 0,0224 en el test del estudio, adecuado para pipelines de preservacion digital de colecciones BDRC.
- Reconocimiento de manuscritos cursivos y semicursivos: entrenado sobre Drutsa y Betsug, puede emplearse como primer paso de transcripcion de documentos historicos tibetanos, siempre con revision humana posterior.
- Linea base reproducible para investigacion en OCR de bajos recursos: al publicarse con codigo, vocabulario y script de inferencia, permite replicar el estudio arXiv:2611.21303 y comparar nuevas arquitecturas contra una referencia fija.
- Evaluacion de metricas a nivel de silaba y palabra: combinado con el paquete `tibetan-wer`, sirve para medir calidad de transcripciones en proyectos de corpus tibetanos.
- Etiquetado asistido de datasets: puede generar transcripciones preliminares sobre imagenes no anotadas para acelerar la creacion de nuevos corpus, con validacion manual.
- Integracion en herramientas de busqueda sobre archivos escaneados: al producir texto plano por linea, se puede indexar el resultado en motores de busqueda de colecciones tibetanas.
- Prototipado de pipelines de OCR en entornos con pocos recursos: con 8,8 M de parametros y un repositorio de 0,1 GB, la inferencia es viable en CPU o GPU modesta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (9.929 lineas), macro-promediados por linea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentacion con botok y `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas. Metricas calculadas con el paquete `tibetan-wer`.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN | 0,0224 [0,0212; 0,0240] | 0,0368 [0,0351; 0,0387] | 0,0520 [0,0499; 0,0543] | 0,1080 [0,1047; 0,1115] | 0,3058 [0,2560; 0,3593] |

El autor advierte que estos resultados corresponden a su propio conjunto de test y que cabe esperar mas errores en otros libros, manos, escrituras o escaneos. Las metricas del model-index estan marcadas como no verificadas (`verified: false`).

## Requisitos de hardware

- VRAM estimada: muy baja; con 8,8 M de parametros en float32 los pesos ocupan aproximadamente 35 MB, mas el estado de activaciones de la CNN/BiLSTM sobre imagenes de 64x2048 px.
- GPU recomendadas: cualquier GPU consumer sirve; cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100. Tambien es viable en CPU para lotes pequeños.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con >= 2 GB de VRAM.
- Opciones de despliegue: no hay integracion declarada con vLLM, llama.cpp, Ollama ni TGI; el autor proporciona `crnn.py` y un script `inference.py` en el repositorio `billingsmoore/tibetan-ocr-khyentsewangpo`, y los pesos se cargan con `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El estudio compara el CRNN con Easter2.0, TrOCR-small, TrOCR-base (cada uno en version estandar, 8 bits y 4 bits) y Qwen3-VL en QLoRA de 4 bits, todos ellos publicados en la coleccion Tibetan OCR del mismo autor. No se proporcionan en la informacion disponible los valores numericos de esos modelos, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto/entrada | CER en el estudio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-ocr-all4-crnn | 8,8 M | imagen 64x2048 px | 0,0224 | Apache 2.0 | Hugging Face (checkpoint de investigacion) |
| Easter2.0 (variantes del estudio) | no disponible | no disponible | no disponible | no disponible | coleccion Tibetan OCR |
| TrOCR-small / TrOCR-base (variantes del estudio) | no disponible | no disponible | no disponible | no disponible | coleccion Tibetan OCR |
| Qwen3-VL 4-bit QLoRA | no disponible | no disponible | no disponible | no disponible | coleccion Tibetan OCR |

## Limitaciones y advertencias

- Checkpoint de investigacion, no modelo de produccion: el autor lo publica para reproducir y verificar el estudio, no como el mejor OCR tibetano disponible.
- Rendimiento dependiente del dominio: entrenado sobre cuatro corpus concretos; cabe esperar mas errores en otros libros, manos, escrituras o calidades de escaneo.
- Riesgo de alucinacion bajo en el sentido generativo (es un modelo discriminativo CTC), pero puede producir transcripciones erroneas o caracteres espurios en imagenes degradadas.
- Sesgos de dominio: la distribucion de entrenamiento esta dominada por materiales BDRC y OpenPecha; tipografias, escrituras regionales o documentos modernos fuera de esa distribucion pueden degradar la precision.
- Limitacion de idioma: solo tibetano (`bo`); no transcribe otras lenguas ni mezclas.
- Entrada restringida a lineas: no procesa paginas completas ni layout; requiere segmentacion previa en lineas de 64x2048 px.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento tienen condiciones propias (KhyentseWangpo, OCR-Drutsa y OCR-Betsug bajo ODC-By v1.0; Karmapa8 sin licencia declarada en su pagina), lo que conviene revisar antes de uso comercial.
- Validacion recomendada: evaluar siempre sobre datos propios antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-crnn
- Paper: https://arxiv.org/abs/2611.21303 (J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", 2026)
- Coleccion Tibetan OCR (32 checkpoints): https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete de metricas: https://pypi.org/project/tibetan-wer/
