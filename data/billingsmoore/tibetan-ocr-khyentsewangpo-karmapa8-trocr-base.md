# billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-base

## Resumen

TrOCR-base adaptado a OCR de texto tibetano a nivel de línea, desarrollado por billingsmoore. Parte de `microsoft/trocr-base-stage1` y se ha ajustado completamente con dos corpus del Buddhist Digital Resource Center (BDRC): KhyentseWangpo (tipografía moderna) y Karmapa8 (impresión xilográfica). El resultado es un modelo encoder-decoder vision-language especializado en una lengua de bajos recursos.

La particularidad técnica principal es la sustitución del vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, con reinitialización aleatoria de `embed_tokens` y `output_projection`. El modelo tiene 281,6 M de parámetros y se distribuye en safetensors con licencia Apache 2.0, lo que facilita su uso en investigación y en producción.

Es relevante porque publica una evaluación detallada no solo en CER sino también en métricas a nivel de sílaba y palabra (SER, BoTok-SWER, BERT-SWER) y compara configuraciones estándar, 8-bit y 4-bit, algo poco habitual en OCR de lenguas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (BEiT-Base como encoder + decoder transformer de 12 capas) |
| Parametros totales | 281.620.224 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (OCR a nivel de línea; entrada de imagen fijada a 384x384 por el procesador del checkpoint base) |
| Tipos de cuantizacion | Post-entrenamiento con bitsandbytes: 8-bit y 4-bit (fp16 compute); no hay pesos cuantizados separados |
| Idiomas soportados | Tibetano (código `bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~1,1 GB de repositorio) |

Datos adicionales del repositorio: `config.json`, `generation_config.json`, `tokenizer_config.json`, `tokenizer.py` (`TibetanCharTokenizer`), `char_vocab.json`, `meta.json`, `history.json`. Librería: transformers. Pipeline: image-to-text.

## Arquitectura y entrenamiento

Se trata de un TrOCR-base estándar: encoder de visión BEiT-Base y decoder transformer de 12 capas, con decodificación autorregresiva. Antes del fine-tuning se sustituye el vocabulario de subpalabras del decoder por un vocabulario de caracteres tibetanos, redimensionando y reinicializando aleatoriamente `embed_tokens` y `output_projection`, mientras se conservan el resto de pesos. Las imágenes se redimensionan a 384x384 mediante el procesador del checkpoint base.

El entrenamiento se realizó de forma conjunta sobre KhyentseWangpo (texto tipográfico moderno) y Karmapa8 (impresión xilográfica), con partición 90/10 agrupada por página de origen para evitar fuga de datos entre entrenamiento y test. Total: 34.648 líneas de entrenamiento y 3.852 líneas de test. Hiperparámetros: 8.000 pasos, warmup del 12,5% (1.000 pasos), learning rate 2,5e-5, batch efectivo 16 (2 x acumulación de 8), optimizador AdamW en 8-bit, semilla 42. El presupuesto de pasos se escala con el número de datasets para mantener aproximadamente constante el número de pasadas por ejemplo. No se menciona RLHF ni DPO: es un fine-tuning supervisado.

## Capacidades

- OCR a nivel de línea de texto tibetano tipográfico moderno y de impresión xilográfica.
- Salida de texto en caracteres tibetanos mediante un vocabulario de caracteres específico (`TibetanCharTokenizer`).
- Generación autoregresiva con decodificación greedy (así se documenta en el script de inferencia del bundle).
- Evaluación con métricas específicas del idioma: CER, SER (sobre sílabas delimitadas por tsheg) y word error rates tras segmentación (BoTok-SWER, BERT-SWER).
- Ejecución en precisión completa, 8-bit o 4-bit sin necesidad de pesos adicionales (cuantización en carga con bitsandbytes).
- No dispone de tool calling, agentes, visión general fuera de OCR de línea ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de canon budista xilográfico: el modelo está entrenado expresamente sobre Karmapa8, una colección de impresión xilográfica, por lo que es adecuado para proyectos de preservación de textos tibetanos históricos línea a línea.
- Digitalización de ediciones tipográficas modernas: el componente KhyentseWangpo lo hace apropiado para publicaciones contemporáneas en tibetano con tipografía estándar.
- Evaluación comparativa de motores de OCR para lenguas de bajos recursos: se puede usar como línea base con métricas SER y SWER ya reportadas frente a otros sistemas en la misma colección del autor.
- Integración en pipelines de digitalización de bibliotecas (por ejemplo BDRC u otras colecciones): con 281,6 M de parámetros y ~1,1 GB de pesos puede ejecutarse en una sola GPU de gama media, segmentando páginas en líneas y aplicando el modelo por línea.
- Investigación en tokenización de lenguas de bajos recursos: el checkpoint y su tokenizador de caracteres sirven para estudiar el efecto de vocabularios de caracteres frente a subpalabras en lenguas sin espacios (el artículo compara SER y SWER).
- Despliegue en entornos con VRAM limitada: las configuraciones 8-bit y 4-bit están cuantificadas y evaluadas en el artículo, de modo que un despliegue con poca memoria puede optar por 8-bit (caída moderada de precisión) o 4-bit (caída notable, a considerar solo si el recurso es crítico).
- Extracción de líneas de texto para alimentar buscadores o corpus anotados: las salidas se pueden segmentar con herramientas como `botok` o modelos BERT tibetanos para obtener unidades léxicas comparables.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente). Split de test de KhyentseWangpo + Karmapa8 (joint print), 3.852 líneas, promediado macro por línea tras eliminar espacios al inicio y al final; intervalos bootstrap al 95% (10.000 remuestreos) entre corchetes.

| Configuracion | CER | SER | BoTok-SWER | BERT-SWER | Gem-SWER |
|---|---|---|---|---|---|
| standard | 0,0406 [0,0373; 0,0455] | 0,0939 [0,0895; 0,1000] | 0,1271 [0,1223; 0,1330] | 0,2130 [0,2065; 0,2198] | 0,5384 [0,4533; 0,6344] |
| 8-bit | 0,0425 [0,0393; 0,0473] | 0,0983 [0,0940; 0,1041] | 0,1333 [0,1283; 0,1391] | 0,2202 [0,2139; 0,2268] | 0,5489 [0,4709; 0,6363] |
| 4-bit | 0,1402 [0,1261; 0,1629] | 0,2707 [0,2534; 0,2967] | 0,3323 [0,3181; 0,3516] | 0,4381 [0,4233; 0,4557] | 0,8808 [0,7860; 0,9851] |

Notas del autor: SER se calcula sobre sílabas delimitadas por tsheg; BoTok-SWER y BERT-SWER emplean segmentación con `botok` y con `KoichiYasuoka/tibetan-bert-base-upos`; Gem-SWER usa segmentación de Gemini 2.5 Flash Lite sobre un subconjunto aleatorio de 500 líneas. Las tasas se calcularon con el paquete `tibetan-wer`. El modelo index de la model card solo declara la configuración estándar (CER 0,0406; SER 0,0939; BoTok-SWER 0,1271).

No se han publicado en la información disponible resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K (no aplican a un modelo de OCR).

## Requisitos de hardware

- Inferencia en precisión completa: 281,6 M de parámetros en fp32 implican ~1,1 GB de pesos, más activaciones y memoria del procesador de imagen; con fp16, ~0,56 GB de pesos.
- Inferencia en 8-bit: aproximadamente la mitad del peso en memoria respecto a fp16 (~0,28 GB de pesos); medido por el autor con `BitsAndBytesConfig(load_in_8bit=True)`.
- Inferencia en 4-bit: aproximadamente ~0,14 GB de pesos, con cómputo en fp16; el autor reporta una degradación de precisión considerable (CER 0,1402 frente a 0,0406).
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, así como en CPU para procesamiento por lotes de baja urgencia.
- GPU de datacenter (A100, H100, L40S) recomendadas solo para procesar grandes volúmenes de líneas en paralelo; no son necesarias por tamaño del modelo.
- Opciones de despliegue: transformers con pipeline `image-to-text`; el autor proporciona script de inferencia en `billingsmoore/tibetan-ocr-khyentsewangpo-bundle`. Para cuantización en carga, bitsandbytes. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (el modelo tiene componentes de visión y tokenizador propio, lo que limita esas rutas).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados de modelos competidores sobre el mismo conjunto de test con las mismas métricas (CER, SER, BoTok-SWER, BERT-SWER, Gem-SWER). La comparación interna entre configuraciones de cuantización es la siguiente:

| Modelo / configuracion | Parametros | Contexto/Ventana | CER | SER | Licencia |
|---|---|---|---|---|---|
| TrOCR-base tibetano (standard) | 281,6 M | No disponible (imagen 384x384) | 0,0406 | 0,0939 | Apache 2.0 |
| TrOCR-base tibetano (8-bit) | 281,6 M (cuantizado en carga) | Igual que standard | 0,0425 | 0,0983 | Apache 2.0 |
| TrOCR-base tibetano (4-bit) | 281,6 M (cuantizado en carga) | Igual que standard | 0,1402 | 0,2707 | Apache 2.0 |
| Modelos alternativos de OCR tibetano | No disponible | No disponible | No disponible | No disponible | No disponible |

La colección del autor (Tibetan OCR collection) agrupa otros checkpoints del mismo trabajo, pero sus resultados comparativos no figuran en la información disponible.

## Limitaciones y advertencias

- Alcance estricto: OCR a nivel de línea en tibetano; no es un modelo de propósito general, ni de traducción, ni de visión general.
- El vocabulario del decoder es de caracteres tibetanos; cualquier texto fuera de ese inventario o con glifos no contemplados degradará la salida.
- El modelo se entrenó sobre dos colecciones (KhyentseWangpo y Karmapa8) con una partición agrupada por página; el rendimiento en otras fuentes tipográficas o xilográficas no está validado en la información disponible.
- Riesgo de alucinación en líneas muy degradadas, manuscritos o ruido visual: no hay evaluación documentada fuera de los corpora de entrenamiento/test.
- La cuantización a 4-bit multiplica el error (CER ~0,14 frente a ~0,04); debe evitarse en producción salvo que la restricción de memoria lo exija y se acepte la pérdida.
- Sesgos: los datos provienen del Buddhist Digital Resource Center, por lo que el dominio es fundamentalmente budista; la distribución lingüística está sesgada hacia registros religiosos y ediciones de esos autores.
- Licencia del modelo Apache 2.0, pero el dataset Karmapa8 no declara licencia en su página, según indica la propia model card; conviene revisar los términos de los datos antes de usos comerciales de gran escala.
- Métricas del model-index marcadas como `verified: false`; los intervalos de confianza son bootstrap del autor y no de una evaluación independiente.
- El paquete `tibetan-wer`, `botok` y el modelo `KoichiYasuoka/tibetan-bert-base-upos` son dependencias para reproducir las métricas; no son parte del checkpoint.
- El código de inferencia publicado usa decodificación greedy; no se documentan resultados con búsqueda por haz u otras estrategias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-karmapa8-trocr-base
- Artículo: J. Moore y P. Lauren, "Syllable- and Word-Level Evaluation of Tibetan OCR", arXiv:2611.21303 (2026): https://arxiv.org/abs/2611.21303
- Salidas de evaluación en test: https://huggingface.co/datasets/billingsmoore/tibetan-ocr-eval-outputs
- Colección Tibetan OCR: https://huggingface.co/collections/billingsmoore/tibetan-ocr-6b297ea7e97adc100710d74d
- Código de entrenamiento e inferencia (bundle): https://huggingface.co/billingsmoore/tibetan-ocr-khyentsewangpo-bundle
- Dataset KhyentseWangpo (BDRC): https://huggingface.co/datasets/BDRC/KhyentseWangpo
- Dataset Karmapa8 (BDRC): https://huggingface.co/datasets/BDRC/Karmapa8
- Modelo base: https://huggingface.co/microsoft/trocr-base-stage1
- Paquete `tibetan-wer`: https://pypi.org/project/tibetan-wer/
- Segmentador BERT tibetano: https://huggingface.co/KoichiYasuoka/tibetan-bert-base-upos
