# billingsmoore/tibetan-ocr-all4-crnn

## Resumen

`billingsmoore/tibetan-ocr-all4-crnn` es un modelo de reconocimiento optico de caracteres (OCR) a nivel de linea para tibetan impreso y manuscrito, desarrollado por Jacob Moore y Paula Lauren en el marco de un estudio academico sobre evaluacion de OCR tibetano. Emplea una arquitectura CRNN clasica (CNN + BiLSTM + CTC, Shi et al., 2017) entrenada desde inicializacion aleatoria, con una modificacion clave: la altura de entrada se eleva a 64 px (frente a los 32 px del original) porque las silabas tibetanas apilan hasta cuatro componentes glificos en vertical.

El modelo destaca por su entrenamiento conjunto sobre cuatro corpus heterogeneos de escritura y soporte: KhyentseWangpo (tipografia moderna), Karmapa8 (impresion xilografica), Drutsa (manuscrito cursivo) y Betsug (manuscrito semicursivo), sumando 89.249 lineas de entrenamiento y 9.929 de test. Con solo 8,8 millones de parametros y un repositorio de 0,1 GB, obtiene un CER de 0,0224 y un SER de 0,0368 en el split de test conjunto.

Su relevancia radica en cubrir una lengua de bajos recursos con un modelo diminuto y de licencia Apache-2.0, publicando ademas codigo de entrenamiento, inferencia y los outputs de evaluacion, lo que facilita la reproducibilidad y el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + BiLSTM) con decodificacion CTC |
| Parametros totales | 8.799.669 (8,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR; entrada de imagen de 64x2048 px) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura CRNN publicada por Shi et al. (2017): un extractor convolucional que procesa la imagen de linea, una capa BiLSTM para modelar dependencias secuenciales y una cabeza CTC para alinear la secuencia de salida sin segmentacion previa. La unica desviacion respecto al diseno original es la altura de entrada de 64 px, motivada por la escritura tibetana, y las imagenes se redimensionan a 64x2048 px. No se parte de un modelo base: el entrenamiento arranca desde inicializacion aleatoria.

El entrenamiento es conjunto sobre cuatro datasets (KhyentseWangpo, Karmapa8, OCR-Drutsa y OCR-Betsug), cada uno dividido 90/10 agrupando por pagina de origen para evitar fuga de lineas entre entrenamiento y test (89.249 lineas de entrenamiento, 9.929 de test). Se ejecutan 16.000 pasos con warmup del 12,5 % (2.000 pasos), tasa de aprendizaje 1e-3, batch efectivo de 128 (16 x 8 de acumulacion de gradientes) y semilla 42. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas sobre cada ejemplo. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento de texto tibetano a nivel de linea en imagenes de 64x2048 px.
- Procesamiento de tipografia moderna, impresion xilografica y manuscritos cursivos y semicursivos.
- Decodificacion greedy con CTC sin necesidad de segmentacion manual previa.
- Salida de secuencia de caracteres alineada con el vocabulario `ctc_vocab.json` (caracter a id, blank = 0).
- Soporte de evaluacion a nivel de silaba (tsheg) y de palabra mediante los segmentadores botok y `KoichiYasuoka/tibetan-bert-base-upos`.
- No soporta tool calling, function calling, agentes, vision general, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion masiva de canon budista tibetano: el modelo convierte lineas escaneadas de xilografias (Karmapa8) en texto, permitiendo construir corpus de busqueda sobre colecciones de BDRC.
- Transcripcion de manuscritos cursivos: el entrenamiento conjunto con Drutsa y Betsug lo hace adecuado para catalogar documentos historicos semicursivos que los OCR genericos no toleran.
- Extraccion de texto para motores de busqueda y recuperacion: con un CER del 2,24 %, las lineas reconocidas pueden indexarse con una tasa de error baja para consultas en tibetano.
- Evaluacion comparativa de OCR tibetano: forma parte de un benchmark publico con metricas CER, SER, BoTok-SWER, BERT-SWER y Gem-SWER, util para contrastar nuevos modelos de la misma tarea.
- Despliegue en entornos con recursos limitados: con 8,8 M de parametros y un repo de 0,1 GB, puede ejecutarse en CPU o en GPU de gama baja en flujos de digitalizacion por lotes.
- Alimentacion de pipelines de anotacion humana asistida: las salidas del modelo sirven como preanotacion y los anotadores corrigen las lineas con mayor probabilidad de error.
- Investigacion en lenguas de bajos recursos: el codigo y los outputs de test publicados facilitan reproducir y extender experimentos de OCR tibetano.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `all4-joint` de test (9.929 lineas), macro-promediados por linea tras eliminar espacios iniciales y finales; intervalos bootstrap del 95 % (10.000 remuestreos) entre corchetes. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| CRNN (all4-joint) | 0,0224 [0,0212; 0,0240] | 0,0368 [0,0351; 0,0387] | 0,0520 [0,0499; 0,0543] | 0,1080 [0,1047; 0,1115] | 0,3058 [0,2560; 0,3593] |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K), que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los 8,8 M de parametros del modelo; no se especifica la precision de los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4060 o RTX 4090) es sobrada; tambien es viable en CPU para lotes por linea.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: carga directa con PyTorch y `safetensors.torch.load_file` en la clase `crnn.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un CRNN).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/tibetan-ocr-all4-crnn | 8,8 M | Imagen 64x2048 px | CER 0,0224; SER 0,0368 (all4-joint) | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan OCR | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | Hugging Face (coleccion enlazada) |
| Modelos OCR genericos multilingues (p. ej. Tesseract, TrOCR) | No disponible | No disponible | No evaluados en la informacion suministrada | No disponible | No disponible |

No se han facilitado datos comparativos de terceros en la informacion disponible; la comparativa con los checkpoints hermanos de la coleccion requiere consultar la coleccion enlazada.

## Limitaciones y advertencias

- Alcance unicamente tibetano (bo): no es un OCR multilingue ni sirve para otras escrituras.
- Rendimiento dependiente del estilo: los cuatro datasets cubren tipos concretos (moderno, xilografico, cursivo y semicursivo); estilos o caligrafias no representados pueden degradar el CER.
- Sensibilidad al segmentador en metricas de palabra: el error a nivel de palabra varia considerablemente segun el segmentador (0,052 con BoTok frente a 0,108 con BERT o 0,306 con Gemini), lo que advierte de que la evaluacion a nivel de palabra no es robusta al metodo de segmentacion.
- Metricas no verificadas: los resultados del model-index aparecen con `verified: false`; no proceden de una evaluacion independiente.
- Riesgo de error en lineas atipicas: al ser un modelo de 8,8 M parametros, no dispone de memoria de contexto ni de mecanismos de correccion semantica; las salidas deben validarse en textos de valor critico.
- Licencia Apache 2.0 permisiva para uso comercial, pero los datasets de entrenamiento tienen condiciones propias: KhyentseWangpo, OCR-Drutsa y OCR-Betsug son ODC-By v1.0 (requieren atribucion), mientras que Karmapa8 no declara licencia, lo que conviene revisar antes de un uso comercial.
- Carga no estandar: `crnn.py` importa `src.config` del codigo del estudio para la altura de entrada por defecto de 64, por lo que no se carga como modelo de Hugging Face Transformers.
- Sin pruebas de sesgo documentadas ni resultados de benchmarks fuera de la tarea OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-all4-crnn
- Paper: https://arxiv.org/abs/2611.21303
- Outputs de evaluacion en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion de checkpoints Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
