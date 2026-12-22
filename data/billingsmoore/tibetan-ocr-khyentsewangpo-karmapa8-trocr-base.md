# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-base

## Resumen

TrOCR-base adaptado para OCR de tibetano, desarrollado por J. Moore (billingsmoore) como parte de un estudio comparativo sobre evaluacion de OCR tibetano a nivel de silaba y palabra (arXiv:2611.21303). El modelo parte de `microsoft/trocr-base-stage1` (encoder BEiT-Base + decoder de 12 capas) y se ha ajustado completamente sustituyendo el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, con 281,6 millones de parametros totales.

Resuelve un problema de nicho pero critico: la digitalizacion de texto tibetano impreso, tanto tipografia moderna como xilografia, un escenario de bajos recursos donde los OCR genericos tienen un rendimiento muy pobre. Se entrena de forma conjunta sobre dos corpus del Buddhist Digital Resource Center (KhyentseWangpo, tipografia moderna, y Karmapa8, xilografia), con 34.648 lineas de entrenamiento y 3.852 de test.

Su relevancia radica en que ofrece metricas rigurosas (CER, SER y WER con varias segmentaciones, con intervalos bootstrap) y checkpoints cuantizados en 8 y 4 bits, lo que permite desplegarlo en hardware modesto para proyectos de preservacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (BEiT-Base encoder + decoder transformer de 12 capas, TrOCR) |
| Parametros totales | 281.620.224 (~281,6 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrada de imagen fija a 384x384; secuencia de salida limitada por el decoder) |
| Tipos de cuantizacion | FP32/FP16 nativo; 8-bit y 4-bit via bitsandbytes en tiempo de carga (no hay pesos separados) |
| Idiomas soportados | Tibetano (bo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un TrOCR-base completo: encoder visual BEiT-Base que procesa imagenes redimensionadas a 384x384 y un decoder transformer de 12 capas que genera la transcripcion caracter a caracter. Antes del ajuste fino se reemplazo el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos (`char_vocab.json`), redimensionando y reinicializando aleatoriamente `embed_tokens` y `output_projection`, mientras que el resto de pesos se conservaron del checkpoint base `microsoft/trocr-base-stage1`.

El ajuste fino se hizo de forma conjunta sobre KhyentseWangpo (tipografia moderna) y Karmapa8 (xilografia), con un split 90/10 agrupado por pagina de origen para evitar fuga de datos entre entrenamiento y test. El total es de 34.648 lineas de entrenamiento y 3.852 de test. Hiperparametros: 8.000 pasos, warmup del 12,5% (1.000 pasos), learning rate 2,5e-5, batch efectivo de 16 (2 x 8 de acumulacion de gradientes) con estados del optimizador AdamW en 8 bits, semilla 42. No se menciona RLHF ni DPO; es un ajuste fino supervisado de OCR.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre texto tibetano impreso, tanto tipografia moderna como xilografia.
- Transcripcion imagen-a-texto linea a linea con decodificacion greedy.
- Manejo de un vocabulario especifico de caracteres tibetanos, no subpalabras genericas.
- Inferencia en precision completa, 8 bits y 4 bits mediante bitsandbytes.
- Compatible con la libreria `transformers` y con endpoints de Hugging Face.
- No soporta tool calling, agentes, vision general mas alla de OCR, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de canon budista tibetano: procesar lotes de imagenes de paginas escaneadas de xilografias (como el corpus Karmapa8) y obtener transcripciones con CER del 4,06% en configuracion estandar, adecuado para revision humana posterior.
- Preservacion documental en archivos y bibliotecas: convertir fondos de texto tibetano tipografiado moderno (KhyentseWangpo) a texto buscable, aprovechando que el modelo se entreno especificamente sobre ese estilo.
- Construccion de corpus para NLP tibetano: generar transcripciones iniciales de gran volumen que luego se corrigen manualmente, con la ventaja de que el modelo ya esta adaptado al alfabeto tibetano y evita errores sistematicos de OCR multilenguaje.
- Investigacion academica en OCR de bajos recursos: usar el checkpoint como linea base reproducible (semilla 42, hiperparametros documentados, codigo de entrenamiento publico) para comparar nuevas tecnicas.
- Despliegue en entornos con recursos limitados: la variante de 8 bits apenas degrada el CER (0,0425 frente a 0,0406) y reduce el consumo de memoria, lo que permite ejecutarla en GPU de consumo para proyectos sin infraestructura dedicada.
- Integracion en pipelines de digitalizacion con `transformers`: el modelo sigue la API estandar image-to-text, por lo que se puede encadenar con deteccion de lineas y postprocesado usando el paquete `tibetan-wer` para control de calidad.

## Benchmarks y rendimiento

Resultados en el split de test (3.852 lineas), media macro por linea, con intervalos bootstrap del 95% (10.000 remuestreos) entre corchetes:

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,0406 [0,0373, 0,0455] | 0,0939 [0,0895, 0,1000] | 0,1271 [0,1223, 0,1330] | 0,2130 [0,2065, 0,2198] | 0,5384 [0,4533, 0,6344] |
| 8-bit | 0,0425 [0,0393, 0,0473] | 0,0983 [0,0940, 0,1041] | 0,1333 [0,1283, 0,1391] | 0,2202 [0,2139, 0,2268] | 0,5489 [0,4709, 0,6363] |
| 4-bit | 0,1402 [0,1261, 0,1629] | 0,2707 [0,2534, 0,2967] | 0,3323 [0,3181, 0,3516] | 0,4381 [0,4233, 0,4557] | 0,8808 [0,7860, 0,9851] |

SER se calcula sobre silabas delimitadas por tsheg; BoTok-SWER y BERT-SWER son tasas de error a nivel de palabra tras segmentar con botok y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentacion de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 lineas. No se han publicado en la informacion disponible resultados comparativos frente a los otros checkpoints del estudio (CRNN, Easter2.0, TrOCR-small, Qwen3-VL 4-bit QLoRA).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 0,6 GB de pesos mas activaciones; en 8 bits, alrededor de 0,3 GB; en 4 bits, en torno a 0,15-0,2 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, T4, L4). No requiere A100 ni H100.
- Cabe en GPU de consumo: si, practicamente en todas las GPU modernas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline image-to-text), endpoints de Hugging Face; para cuantizacion, bitsandbytes con `BitsAndBytesConfig(load_in_8bit=True)` o `load_in_4bit=True` con computo en fp16. No se documenta soporte de vLLM, llama.cpp ni Ollama (no son formatos GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento OCR tibetano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-base | 281,6 M | Imagen 384x384 | CER 0,0406 (estandar) | Apache 2.0 | Hugging Face |
| microsoft/trocr-base-stage1 (base) | ~334 M (vocabulario original) | Imagen 384x384 | No adaptado a tibetano; no disponible | MIT | Hugging Face |
| TrOCR-small (variante del mismo estudio) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Coleccion Tibetan OCR |
| Qwen3-VL 4-bit QLoRA (variante del mismo estudio) | No disponible | No disponible | No disponible en la informacion proporcionada | No disponible | Coleccion Tibetan OCR |

No se dispone de datos numericos de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente para tibetano; no es un OCR multilenguaje y fallara con otros alfabetos.
- El Gem-SWER es muy alto (0,5384 en estandar), lo que indica que la segmentacion en palabras mediante modelos generativos externos degrada mucho la evaluacion; conviene usar BoTok o el segmentador BERT para medir calidad real.
- La cuantizacion a 4 bits degrada notablemente el rendimiento (CER pasa de 0,0406 a 0,1402, mas del triple); la de 8 bits es casi equivalente al modelo completo.
- Riesgo de alucinacion en lineas con imagenes degradadas, ruido o tipografia no vista durante el entrenamiento; no hay mecanismo de confianza por caracter.
- El dataset Karmapa8 no declara licencia en su pagina, lo que puede afectar a la redistribucion de derivados aunque el modelo se publique como Apache 2.0.
- El modelo solo transcribe lineas ya recortadas; no incluye deteccion de layout ni de lineas, que debe hacerse con un pipeline previo.
- Entrada fija a 384x384: imagenes de alta resolucion se reescalan, lo que puede perder detalle en caracteres pequenos.
- Uso comercial permitido por la licencia Apache 2.0, pero se recomienda revisar la atribucion de datos (ODC-By v1.0 para KhyentseWangpo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-base
- Paper: https://arxiv.org/abs/2611.21303
- Coleccion Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Codigo de entrenamiento e inferencia: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo
- Dataset KhyentseWangpo: https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8: https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Paquete de evaluacion: https://pypi.org/project/tibetan-wer/
