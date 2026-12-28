# Helsinki-NLP/opus-mt-bg-es

## Resumen

`Helsinki-NLP/opus-mt-bg-es` es un modelo de traduccion automatica neuronal especializado en la direccion bulgaro a espanol, desarrollado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS-MT. Forma parte de la familia de modelos entrenados para el reto Tatoeba y cubre el par de idiomas `bul` → `spa` (codigos ISO 639-2), con un modelo independiente por direccion y sin capacidad multilingue: cada fichero resuelve un unico par linguistico.

La arquitectura es un transformer seq2seq tipo Marian, el marco de traduccion de codigo abierto de la Universidad de Helsinki, con preprocesamiento basado en normalizacion y tokenizacion SentencePiece con vocabularios separados de 32 000 unidades para origen y destino. El modelo se entrena sobre corpus paralelos agregados del ecosistema OPUS y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual es practica mas que investigadora: con apenas 0,9 GB de peso en el repositorio y una inferencia ligera, permite desplegar traduccion bulgaro-espanol en entornos con recursos limitados o como componente de pipelines documentales, sin depender de APIs externas. No obstante, su fecha de entrenamiento (julio de 2020) implica que no incorpora las mejoras de las familias NMT posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por frases; el limite lo marca la segmentacion de frases de entrada) |
| Tipos de cuantizacion | no disponible oficialmente; compatible con cuantizacion dynamic INT8 en PyTorch y conversion a otros formatos por terceros |
| Idiomas soportados | bulgaro (bg) como origen; espanol (es) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/checkpoints de transformers) y TensorFlow; conversiones a CTranslate2/ONNX no oficiales |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian transformer, un encoder-decoder clasico de atencion completa entrenado especificamente para traduccion. La tokenizacion usa SentencePiece con dos vocabularios independientes de 32 000 tokens (`spm32k,spm32k`), uno para el lado bulgaro y otro para el espanol, tras un paso de normalizacion del texto de entrada. Los modelos OPUS-MT de esta generacion se entrenan con corpus paralelos agregados de OPUS y el reto Tatoeba, y se convierten posteriormente al formato Hugging Face `transformers` (el port se realizo en agosto de 2020 segun los metadatos de la model card).

La model card indica el entrenamiento el 3 de julio de 2020 (`train_date: 2020-07-03`). No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron pasos de RLHF o DPO; los modelos OPUS-MT de esta epoca emplean entrenamiento supervisado estandar sobre corpus paralelos filtrados, sin ajuste por preferencias humanas. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal: es un transformer denso convencional.

## Capacidades

- Traduccion de texto bulgaro a espanol, tanto en una sola frase como en multiples segmentos procesados independientemente.
- Manejo de alfabeto cirilico de entrada (bulgaro) y salida en alfabeto latino (espanol).
- Generacion seq2seq con decodificacion autoregresiva; admite parametros de generacion como `num_beams`, `temperature` o `length_penalty`.
- Soporte de preprocesamiento integrado (normalizacion + SentencePiece) mediante el tokenizador de `transformers`.
- Compatible con la API de `Text2TextGenerationPipeline` de `transformers` y con endpoints compatibles.
- No soporta tool calling ni function calling.
- No soporta razonamiento agente ni multi-step reasoning.
- No es un modelo de chat ni admite instrucciones en lenguaje natural.
- No dispone de modo de pensamiento (etiquetas think no presentes) ni capacidad de vision o audio.
- Sin capacidad multilingue: solo traduce del bulgaro al espanol; no cubre la direccion inversa ni otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica bulgara a espanol en pipelines batch: el modelo procesa segmentos de texto de forma independiente, lo que permite integrarlo en scripts de conversion de documentos (PDF, DOCX) para traducir manuales o fichas de producto antes de su publicacion.
- Atencion al cliente multilingue en tiendas con clientela bulgara: se puede usar como componente de traduccion en un sistema de tickets donde el texto bulgaro del usuario se traduce al espanol para el equipo de soporte, aprovechando su ejecucion local sin coste por llamada.
- Subtitulado y localizacion de contenido audiovisual: traduccion de guiones y transcripciones bulgaras a espanol en flujos de postproduccion, donde la latencia es menos critica y el modelo puede ejecutarse por segmentos de subtitulo.
- Traduccion de resenas y feedback de usuarios: en plataformas con mercados en Bulgaria, se puede traducir automaticamente reseñas y comentarios a espanol para analitica de sentimiento o monitorizacion de marca.
- Enriquecimiento de corpus paralelos para investigacion: investigadores en lingüistica computacional o aprendizaje automatico pueden usar el modelo para generar traducciones sinteticas que, tras filtrado y validacion, amplien datasets bilingues bulgaro-espanol.
- Traduccion integrada en herramientas de navegador o extensiones: al ocupar un repo de 0,9 GB y ejecutarse con recursos modestos, puede servir de backend de traduccion offline en extensiones o aplicaciones de escritorio, reduciendo la dependencia de servicios en la nube.
- Soporte a la comunicacion en entornos de asistencia publica: traduccion de comunicaciones oficiales búlgaras a español en contextos administrativos o sanitarios, donde la privacidad exige procesamiento local y no subir textos a APIs externas.

## Benchmarks y rendimiento

Datos publicados en la model card para el conjunto de evaluacion Tatoeba:

| Testset | BLEU | chr-F |
|---|---|---|
| Tatoeba-test.bul.spa | 49.1 | 0.661 |

La model card tambien registra una penalizacion por brevedad (`brevity_penalty`) de 0.992 y una longitud de referencia de 1783.0. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que no son aplicables a un modelo de traduccion.

Nota: el BLEU de 49.1 corresponde a un conjunto de evaluacion relativamente pequeno (referencia de 1783 tokens), por lo que debe interpretarse con cautela como indicador de calidad general en dominios distintos del evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: del orden de 1 a 2 GB, coherente con un repositorio de 0,9 GB de pesos; en FP16 o INT8 la huella baja a menos de 1 GB (estimacion, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva, incluidas GTX 1050 Ti, GTX 1650, RTX 2060, RTX 3060, RTX 4090; tambien funciona en GPU de datacenter como T4, A10, A100 o H100, aunque estas ultimas estan sobredimensionadas para el modelo.
- Cabe en GPU consumer sin problemas; tambien puede ejecutarse en CPU con latencias aceptables para procesamiento por lotes.
- Opciones de despliegue: `transformers` (PyTorch y TensorFlow), `Text2TextGenerationPipeline`, servidores de inferencia con soporte de modelos seq2seq como TGI, CTranslate2 (conversion no oficial), ONNX Runtime y llama.cpp no lo soporta nativamente al no ser un modelo GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Dado el tamano reducido, en GPU consumer se espera un throughput alto por lotes, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Direccion | Arquitectura | Contexto | Benchmark publicado | Licencia | Repo |
|---|---|---|---|---|---|---|
| Helsinki-NLP/opus-mt-bg-es | bg → es | Marian transformer | no disponible | BLEU 49.1 en Tatoeba-test.bul.spa | Apache 2.0 | 0,9 GB |
| Helsinki-NLP/opus-mt-es-bg | es → bg | Marian transformer | no disponible | no disponible en esta ficha | Apache 2.0 | no disponible |
| Helsinki-NLP/opus-mt-mul-en | multilingue → ingles | Marian transformer | no disponible | no disponible en esta ficha | Apache 2.0 | no disponible |
| Modelos NLLB-200 de Meta | multilingue (incluye bg y es) | Transformer denso y MoE segun variante | hasta 512 tokens | publicados por Meta, no en esta ficha | CC-BY-NC 4.0 (variantes grandes) o Apache 2.0 segun version | no disponible |

La comparativa se limita a modelos OPUS-MT y NLLB porque no se dispone en la informacion proporcionada de otros modelos especializados bulgaro-espanol con datos verificables. La ventaja de `opus-mt-bg-es` frente a NLLB es la licencia Apache 2.0 sin restricciones y su ligereza; su desventaja es la ausencia de cobertura multilingue y una calidad potencialmente inferior a la de modelos mas recientes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card, pero al entrenarse sobre corpus OPUS y Tatoeba el modelo puede reflejar sesgos de genero, nacionalidad o dominio presentes en las fuentes.
- Riesgo de alucinacion: en traduccion automatica el fenomeno equivalente es la generacion de contenido no presente en el original (omisiones, adiciones o traducciones inventadas) cuando la entrada es ambigua, muy larga o contiene terminologia fuera de dominio.
- Limitaciones de contexto y de idioma: no traduce en la direccion opuesta (espanol → bulgaro); exclusivamente cubre bulgaro → espanol. El modelo opera por frases, por lo que entradas muy largas pueden degradar la coherencia interoracional.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones de campo de uso.
- Caveat para produccion: el modelo tiene fecha de entrenamiento de julio de 2020 y no se ha actualizado en el repositorio de Hugging Face desde su creacion, por lo que puede quedarse atras frente a NMT mas modernas en calidad, dominio y cobertura terminologica. Para textos legales, medicos o muy tecnicos se recomienda validacion humana o el uso de modelos especializados.
- El modelo no acepta prompts conversacionales; debe usarse como un traductor puro y respetar los pasos de preprocesamiento (normalizacion + SentencePiece) para obtener el rendimiento reportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-bg-es
- Model card oficial: https://huggingface.co/Helsinki-NLP/opus-mt-bg-es/blob/main/README.md
- README OPUS del par bul-spa: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/bul-spa/README.md
- Repositorio Tatoeba-Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- Pesos originales: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-spa/opus-2020-07-03.zip
- Conjunto de test: https://object.pouta.csc.fi/cloud/None
- Puntuaciones de evaluacion: https://object.pouta.csc.fi/Tatoeba-MT-models/bul-spa/opus-2020-07-03.eval.txt
- Articulo OPUS-MT (Democratizing neural machine translation with OPUS-MT): https://doi.org/10.1007/s10579-023-09704-w
