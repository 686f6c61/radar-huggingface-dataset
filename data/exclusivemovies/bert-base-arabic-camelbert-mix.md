# ExclusiveMovies/bert-base-arabic-camelbert-mix

## Resumen

CAMeLBERT-Mix (`bert-base-arabic-camelbert-mix`) es un modelo de lenguaje basado en la arquitectura BERT preentrenado por CAMeL Lab sobre una mezcla de tres variantes del arabe: arabe estandar moderno (MSA), arabe dialectal (DA) y arabe clasico (CA). El modelo forma parte de la coleccion CAMeLBERT, presentada en el articulo "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (2021), y esta disenado para servir como base de ajuste fino en tareas de procesamiento del lenguaje natural en arabe.

Con 109 millones de parametros, una ventana de contexto de 512 tokens y un vocabulario WordPiece de 30.000 tokens entrenado especificamente sobre 167 GB de texto arabe (17.300 millones de palabras), el modelo cubre simultaneamente registros formales, dialectales y clasicos. Esta orientacion mixta lo hace especialmente relevante para aplicaciones que deben procesar texto arabe heterogeneo sin mantener modelos separados por variante.

La ficha corresponde a una copia alojada en el espacio `ExclusiveMovies/bert-base-arabic-camelbert-mix`, con licencia Apache 2.0 y pesos en formatos PyTorch, TensorFlow, JAX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 109.081.344 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16 segun framework) |
| Idiomas soportados | arabe (MSA, dialectal: egipcio, golfo, levantino; arabe clasico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT-base original de Google: 12 capas de transformer encoder, atencion multi-cabeza y embeddings WordPiece. Se entreno con la implementacion original de BERT y los hiperparametros del BERT-base en ingles, salvo ajustes en el preprocesamiento y la tokenizacion. El preentrenamiento se realizo sobre una TPU cloud v3-8 durante un millon de pasos: los primeros 90.000 con batch de 1.024 y el resto con batch de 256. La longitud de secuencia fue de 128 tokens en el 90 % de los pasos y de 512 en el 10 % restante, con whole word masking y factor de duplicacion 10.

Los datos de entrenamiento combinan tres corpus: MSA (Arabic Gigaword Fifth Edition, Abu El-Khair Corpus, OSIAN, Wikipedia arabe y OSCAR sin barajar), DA (coleccion de datos dialectales descrita en el articulo) y CA (OpenITI version 2020.1.2), sumando 167 GB y 17.300 millones de palabras. El preprocesamiento elimino caracteres invalidos, normalizo espacios, descarto lineas sin caracteres arabes, elimino diacriticos y kashida con CAMeL Tools y segmento en frases mediante heuristicas. El tokenizador WordPiece se entreno sobre el dataset completo con vocabulario de 30.000 tokens, sin minusculas ni eliminacion de acentos. No se aplico RLHF ni DPO; el modelo es exclusivamente preentrenado con objetivos de masked language modeling y next sentence prediction.

## Capacidades

- Relleno de mascaras (masked language modeling) en arabe en sus tres variantes.
- Prediccion de siguiente frase (next sentence prediction).
- Extraccion de representaciones contextuales para clasificacion, NER, POS tagging y analisis de sentimiento tras ajuste fino.
- Identificacion de dialecto arabe (egipcio, golfo, levantino) y distincion entre MSA, DA y CA.
- Clasificacion de poesia arabe clasica.
- Procesamiento de texto arabe sin diacriticos ni kashida (normalizacion aplicada en entrenamiento).
- No soporta generacion autoregresiva, tool calling, agentes, vision ni audio.

## Casos de uso

- Identificacion de dialecto en redes sociales: ajustando una cabeza de clasificacion sobre las representaciones del modelo se puede etiquetar automaticamente texto de Twitter o foros como egipcio, golfo o levantino, aprovechando que el preentrenamiento incluye las tres variantes dialectales.
- Reconocimiento de entidades nombradas (NER) en prensa arabe: el modelo sirve como encoder base para un etiquetador token a token, con la ventaja de haber visto tanto MSA periodistico (Gigaword, OSCAR) como dialecto.
- Analisis de sentimiento en resenas y comentarios: ajuste fino sobre un dataset etiquetado permite clasificar polaridad en texto coloquial y formal sin cambiar de modelo.
- Etiquetado morfosintactico (POS tagging) en corpus mixtos: util para pipelines de analisis linguistico que procesan tanto articulos de Wikipedia como textos dialectales.
- Clasificacion de poesia clasica: el componente CA (OpenITI) permite distinguir genero poetico o autor en corpus de literatura arabe historica.
- Busqueda semantica y recuperacion de documentos arabes: las representaciones del modelo pueden indexarse para similitud semantica en bases documentales que mezclan registros clasico y moderno.
- Filtrado y normalizacion de corpus para otros entrenamientos: el modelo puede puntuar calidad o coherencia de frases arabes en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo asociado (arXiv:2103.06678) reporta evaluaciones en tareas como NER, POS tagging, identificacion de dialecto, analisis de sentimiento y clasificacion de poesia, pero los valores numericos no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (109 M parametros x 4 bytes) mas activaciones; en fp16 alrededor de 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha entrenado en TPU v3-8, pero la inferencia corre sin problemas en GPUs consumer.
- Cabe en GPUs consumer: si, incluidas GTX 1050, RTX 3060, RTX 4090 y GPUs integradas con al menos 2 GB.
- Opciones de despliegue: Hugging Face Transformers (PyTorch, TensorFlow, JAX), ONNX Runtime, y exportacion a llama.cpp no aplica (no es un modelo generativo GGUF). Para serving se puede usar TorchServe, FastAPI con Transformers o TGI en modo encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un BERT-base de 109 M parametros en GPU moderna se espera del orden de milisegundos por secuencia de 128 tokens, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Variantes de arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-Mix (este) | 109 M | 512 | MSA + DA + CA | Apache 2.0 | Hugging Face (copia ExclusiveMovies) |
| CAMeLBERT-MSA | 109 M | 512 | MSA | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-DA | 109 M | 512 | DA | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-CA | 109 M | 512 | CA | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| AraBERT v2 | ~136 M | 512 | MSA | Apache 2.0 | Hugging Face (aubmindlab) |

La diferencia principal frente a las variantes individuales de CAMeLBERT es la cobertura simultanea de los tres registros; frente a AraBERT, el modelo de CAMeL Lab incorpora dialecto y clasico en el mismo preentrenamiento, mientras que AraBERT se centra en MSA. No se dispone de comparativas numericas de rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre corpus web y literarios puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir predicciones de mascara poco fiables en dominios alejados del corpus de entrenamiento.
- Limitaciones de contexto: ventana maxima de 512 tokens; textos mas largos requieren truncado o segmentacion.
- Limitaciones de idioma: solo arabe; no se garantiza rendimiento en otras lenguas ni en transliteraciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las licencias de los corpus originales (Gigaword, OSCAR, OpenITI) si se redistribuyen datos derivados.
- Caveats para produccion: es un modelo encoder-only, no un generador; requiere ajuste fino para tareas concretas. La copia en `ExclusiveMovies` tiene 0 descargas y 0 likes, por lo que se recomienda verificar la integridad de los pesos frente al repositorio original `CAMeL-Lab/bert-base-arabic-camelbert-mix`. Requiere `transformers>=3.5.0` para descarga automatica.

## Enlaces

- Hugging Face (copia): https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-mix
- Hugging Face (original): https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Articulo: https://arxiv.org/abs/2103.06678
- Codigo de ajuste fino: https://github.com/CAMeL-Lab/CAMeLBERT
- Implementacion original de BERT: https://github.com/google-research/bert
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- OpenITI: https://zenodo.org/record/3891466
- Arabic Gigaword Fifth Edition: https://catalog.ldc.upenn.edu/LDC2011T11
- Abu El-Khair Corpus: http://www.abuelkhair.net/index.php/en/arabic/abu-el-khair-corpus
- OSCAR corpus: https://oscar-corpus.com/
- Wikipedia arabe (archivo): https://archive.org/details/arwiki-20190201
