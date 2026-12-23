# billingsmoore/trocr-base-tibetan-ocr-drutsa-betsug

## Resumen

TrOCR-base fine-tuneado para OCR de lineas de escritura tibetana manuscrita, tanto cursiva (Drutsa) como semicursiva (Betsug). Lo desarrolla Jacob Moore (usuario `billingsmoore`) como parte de un estudio academico sobre evaluacion a nivel de silaba y palabra en OCR tibetano, publicado en arXiv:2611.21303. El modelo parte de `microsoft/trocr-base-stage1` y se ha ajustado completamente sobre dos corpus curados por el Buddhist Digital Resource Center y publicados por OpenPecha.

La relevancia practica es directa: el tibetano es un idioma de bajos recursos con escasez de modelos OCR publicos, y este checkpoint ofrece una linea base reproducible, con vocabulario de caracteres tibetanos propio, codigo de entrenamiento e inferencia abiertos y evaluacion detallada con metricas a nivel de caracter, silaba y palabra. Con 281,6 millones de parametros y licencia Apache 2.0, es desplegable en GPU de consumo.

El modelo procesa imagenes de linea de texto a 384x384 y devuelve la transcripcion en caracteres tibetanos. No es un modelo conversacional ni multilingue: su unico proposito es el reconocimiento optico de caracteres en tibetano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (BEiT-Base como encoder + decoder transformer de 12 capas) |
| Parametros totales | 281.661.184 (281,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen 384x384; salida de longitud variable por linea) |
| Tipos de cuantizacion | 8-bit y 4-bit post-entrenamiento con bitsandbytes (cargados en tiempo de inferencia, sin pesos separados) |
| Idiomas soportados | Tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `generation_config.json`, `char_vocab.json`, `tokenizer_config.json`, `tokenizer.py` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR: un encoder de vision BEiT-Base que codifica la imagen de linea (redimensionada a 384x384 por el procesador del checkpoint base) y un decoder autorregresivo de 12 capas que genera la secuencia de caracteres. La modificacion clave respecto al checkpoint original es que el vocabulario de subpalabras del decoder se sustituye por un vocabulario de caracteres tibetanos: `embed_tokens` y `output_projection` se redimensionan y reinicializan aleatoriamente, mientras el resto de pesos se conserva antes del fine-tuning completo.

El entrenamiento se hizo conjuntamente sobre Drutsa (manuscrito cursivo) y Betsug (manuscrito semicursivo), con un split 90/10 agrupado por pagina de origen para evitar fuga de lineas de una misma pagina entre train y test. El conjunto resultante tiene 54.601 lineas de entrenamiento y 6.077 de test. Se ejecutaron 8.000 pasos con warmup del 12,5% (1.000 pasos), learning rate 2,5e-5, batch efectivo de 16 (2 x 8 con acumulacion de gradientes), optimizador AdamW con estados en 8 bits y semilla 42. El presupuesto de pasos se escala con el numero de datasets para mantener aproximadamente constante el numero de pasadas por ejemplo.

## Capacidades

- Reconocimiento optico de caracteres a nivel de linea sobre manuscrito tibetano cursivo (Drutsa) y semicursivo (Betsug).
- Transcripcion a caracteres tibetanos mediante un tokenizador propio (`TibetanCharTokenizer`) con vocabulario de caracteres.
- Inferencia en precision estandar, 8 bits y 4 bits con bitsandbytes, sin necesidad de checkpoints adicionales.
- Decodificacion greedy segun el script de inferencia publicado por el autor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general ni audio.
- No es multilingue: solo tibetano.

## Casos de uso

- Digitalizacion de manuscritos tibetanos de bibliotecas y archivos: el modelo transcribe lineas segmentadas de textos cursivos y semicursivos, adecuado para fondos historicos donde no existen modelos OCR publicos para esta escritura.
- Procesamiento de colecciones del Buddhist Digital Resource Center: al estar entrenado sobre Drutsa y Betsug, encaja directamente con los fondos de BDRC y permite pipelines de digitalizacion masiva con revision humana posterior.
- Investigacion en OCR de bajos recursos: sirve como linea base reproducible (codigo, datos y metricas publicados) para comparar nuevas tecnicas de reconocimiento en tibetano.
- Evaluacion comparativa de metricas: el modelo se puede usar junto al paquete `tibetan-wer` para medir CER, SER y SWER en nuevos corpus y contrastar con otros checkpoints de la coleccion del autor.
- Despliegue en GPU de consumo para prototipado: con 281,6 M de parametros y cuantizacion de 8 bits cabe en tarjetas modestas, lo que facilita pruebas locales de pipelines OCR sin infraestructura de datacenter.
- Extraccion de texto para busqueda y catalogacion: transcripcion de lineas para indexar catalogos y fichas de manuscritos tibetanos en sistemas de busqueda textual.
- Fine-tuning posterior sobre un dominio concreto: al estar bajo Apache 2.0 y con codigo de entrenamiento abierto, se puede reajustar sobre un estilo caligrafico o una coleccion especifica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test conjunto Drutsa + Betsug (6.077 lineas), con intervalos de confianza bootstrap del 95% (10.000 remuestreos) entre corchetes. SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentacion con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas. Las metricas se calcularon con el paquete `tibetan-wer`. Los resultados no estan verificados (`verified: false`).

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,1427 [0,1342; 0,1528] | 0,1860 [0,1810; 0,1911] | 0,2330 [0,2273; 0,2388] | 0,3267 [0,3202; 0,3333] | 0,7367 [0,6307; 0,8677] |
| 8-bit | 0,1456 [0,1388; 0,1526] | 0,1905 [0,1855; 0,1956] | 0,2379 [0,2323; 0,2437] | 0,3302 [0,3238; 0,3368] | 0,7756 [0,6578; 0,9137] |
| 4-bit | 0,2199 [0,2117; 0,2288] | 0,3100 [0,3036; 0,3164] | 0,3740 [0,3673; 0,3809] | 0,4561 [0,4491; 0,4630] | 0,9307 [0,8333; 1,0432] |

La cuantizacion a 8 bits degrada ligeramente las metricas (CER de 0,1427 a 0,1456), mientras que 4 bits produce un deterioro notable (CER 0,2199, SER 0,3100).

## Requisitos de hardware

- VRAM estimada en precision estandar (fp32): aproximadamente 1,1 GB de pesos; en fp16, unos 0,56 GB, mas activaciones y memoria del encoder de vision.
- VRAM estimada en 8 bits: alrededor de 0,3 GB de pesos; en 4 bits, alrededor de 0,15 GB.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM libre para la configuracion estandar en fp16; RTX 3060, RTX 4090, A100 o H100 sobran para inferencia por lotes. Cabe en GPU de consumo de gama media y baja.
- Opciones de despliegue: `transformers` (libreria principal, con `TibetanCharTokenizer` propio), endpoints compatibles del Hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/trocr-base-tibetan-ocr-drutsa-betsug | 281,6 M | imagen 384x384 | CER 0,1427 en test conjunto | Apache 2.0 | Hugging Face |
| microsoft/trocr-base-stage1 (base sin fine-tuning tibetano) | ~334 M (checkpoint base) | imagen 384x384 | no disponible para tibetano; vocabulario no tibetano | MIT (checkpoint base) | Hugging Face |
| Otros checkpoints de la coleccion Tibetan OCR del autor | no disponible | no disponible | no disponible | no disponible | Coleccion en Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de OCR tibetano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con dos estilos de manuscrito (Drutsa cursivo y Betsug semicursivo); el rendimiento en escritura impresa, uchen u otros estilos no esta evaluado.
- Solo soporta tibetano; no hay capacidades multilingues ni de vision general.
- Riesgo de alucinacion en lineas degradadas, borrosas o con ruido: como modelo generativo autorregresivo puede producir caracteres plausibles pero incorrectos.
- La cuantizacion a 4 bits degrada sustancialmente las metricas (CER 0,2199 frente a 0,1427); para uso en produccion se recomienda precision estandar o, como mucho, 8 bits.
- Las metricas declaradas no estan verificadas (`verified: false`) y provienen del propio autor.
- Los datasets de entrenamiento (OCR-Drutsa y OCR-Betsug) estan bajo ODC-By v1.0, que exige atribucion; el modelo en si es Apache 2.0.
- El tokenizador es personalizado (`tokenizer.py`); hay que cargarlo con `trust_remote_code` o replicar la clase, lo que anade una dependencia de codigo del repositorio.
- Requiere segmentacion previa de lineas: el modelo trabaja linea a linea, no sobre paginas completas.
- Uso en produccion recomendado con revision humana, dado el caracter de investigacion del checkpoint y la ausencia de evaluacion en dominios distintos al de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/trocr-base-tibetan-ocr-drutsa-betsug
- Paper: https://arxiv.org/abs/2611.21303
- Salidas de evaluacion en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Coleccion Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset OCR-Drutsa: https://huggingface.co/datasets/openpecha/OCR-Drutsa
- Dataset OCR-Betsug: https://huggingface.co/datasets/openpecha/OCR-Betsug
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Paquete de metricas: https://pypi.org/project/tibetan-wer/
