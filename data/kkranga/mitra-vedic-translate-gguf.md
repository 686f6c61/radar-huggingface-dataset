# kkranga/mitra-vedic-translate-gguf

## Resumen

`mitra-vedic-translate` es un ajuste fino QLoRA del modelo `buddhist-nlp/mitra-qwen35-translate` (9B parametros, licencia Apache-2.0), especializado en traduccion de sanscrito vedico a ingles. Lo publica el usuario `kkranga` en formato GGUF cuantizado a Q6_K, pensado para inferencia offline rapida en CPU o GPU. El modelo cubre literatura ritual vedica (Srauta, Grhya y Dharma Sutras, manuales prayoga de Baudhayana) y el canon de los cuatro Vedas (Samhitas, Brahmanas, Aranyakas y Upanishads principales).

El problema que resuelve es concreto: el modelo base rinde bien en sanscrito clasico y budista, pero pierde precision ante morfologia vedica arcaica, rubricas sutra elipticas y terminologia ritual tecnica como pracinaviti, paryuksana, aghara, sthalipaka o aupasana. Este ajuste adapta el modelo a ese dominio manteniendo el formato de prompt nativo de Mitra y una ranura opcional de glosario RAG.

Es relevante para investigadores en indologia, filologia y estudios vedicos que necesitan traducir corpus rituales de forma reproducible y local, sin depender de APIs comerciales, con control sobre el glosario y con pesos abiertos bajo licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen, segun tags del repo); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 3072 tokens (valor `num_ctx` del Modelfile incluido) |
| Tipos de cuantizacion | Q6_K (GGUF); el repo contiene una unica cuantizacion |
| Idiomas soportados | sa (sanscrito, en IAST), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (6,9 GB el archivo Q6_K; 7,4 GB el repo completo) |

## Arquitectura y entrenamiento

El modelo parte de `buddhist-nlp/mitra-qwen35-translate`, un modelo de 9B parametros con arquitectura transformer de la familia Qwen (segun los tags del repositorio). El ajuste se realizo con QLoRA usando Unsloth, TRL y PEFT, y los pesos resultantes se fusionaron a `bf16` antes de cuantizarse a `Q6_K`.

El dataset de entrenamiento consta de 49.976 pares sanscrito (IAST) a ingles, de los cuales 44.198 son de libro cerrado y 5.778 con glosario RAG. Se filtraron valores atipicos de ratio de longitud y problemas de limpieza de escritura, y se reservaron 2.000 pares de validacion. Tras 2 epocas, la `eval_loss` fue de 0,4954. La distribucion de dominio es: 27,6 % literatura ritual Baudhayana Srauta, Sulba y Prayoga; 22,8 % Grhyasutras, Dharmasutras y Manusmrti (con renderizados clasicos de Oldenberg, Buhler y Bloomfield normalizados a IAST estricto); 24,7 % las cuatro Samhitas (Rigveda, Taittiriya, Vajasaneyi, Atharvaveda Saunaka, incluyendo Whitney y Keith); 21,7 % Brahmanas y Aranyakas (Aitareya, Satapatha, Taittiriya, incluyendo Eggeling y Haug); 2,9 % Upanishads principales; y 0,3 % ejemplos sinteticos mixtos ingles+IAST y passthrough cortos.

## Capacidades

- Traduccion de sanscrito vedico (IAST) a ingles, con enfasis en prosa ritual, sutras, prayogas y mantras canonicos.
- Soporte de glosario RAG opcional mediante inyeccion de pares termino-definicion en el prompt, recomendado para textos rituales.
- Formato de prompt nativo de Mitra, con dos variantes: libro cerrado y con glosario.
- Acepta entrada en IAST; se incluye un conversor determinista Devanagari a IAST (`scripts/deva-to-iast`).
- Capacidad conversacional (tag `conversational` del repo) y endpoints compatibles.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de manuales prayoga y paddhatis: el modelo esta ajustado especificamente en literatura ritual de Baudhayana, por lo que puede traducir rubricas sutra elipticas y terminologia tecnica que el modelo base tiende a confundir.
- Edicion critica de corpus vedicos: para filologos que digitalizan Samhitas, Brahmanas y Aranyakas, el modelo permite generar traducciones preliminares en lote con el CLI incluido (`scripts/sanskrit-translate-local`), con checkpointing por pagina y reanudacion.
- Traduccion asistida con glosario controlado: en proyectos con terminologia ritual normalizada, se puede inyectar el glosario de 267 terminos Srauta/Grhya/Prayoga incluido para forzar consistencia terminologica entre pasajes.
- Procesamiento de PDFs escaneados: combinado con `buddhist-nlp/mitra-sanskrit-ocr-gguf` (recomendado por el autor), forma un pipeline OCR + traduccion ejecutable en local para ediciones del siglo XIX.
- Docencia e investigacion en indologia: permite a estudiantes e investigadores obtener traducciones de referencia de pasajes vedicos sin depender de servicios en la nube, con pesos abiertos y reproducibles.
- Despliegue offline en entornos sin internet: al ser GGUF Q6_K de 6,9 GB, puede ejecutarse en un portatil o estacion de trabajo sin GPU mediante Ollama o llama.cpp, util en archivos, bibliotecas o trabajos de campo.
- Evaluacion comparativa de traduccion sanscrita: sirve como linea base ajustada al dominio para experimentos de evaluacion de traduccion automatica de lenguas clasicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de evaluacion es la `eval_loss` de 0,4954 sobre 2.000 pares de validacion tras 2 epocas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K pesa 6,9 GB; con overhead de contexto (3072 tokens) se estima un consumo de aproximadamente 8-10 GB de VRAM o RAM.
- GPU recomendadas: cualquier GPU con 10 GB o mas de VRAM (RTX 3080 10GB, RTX 4080, RTX 4090, A10, L4, A100, H100). En GPUs de 8 GB no cabe el Q6_K completo con contexto; habria que recurrir a cuantizaciones menores no incluidas en este repo.
- Cabe en GPU de consumo: si, en RTX 3080/4080/4090 y equivalentes con 10 GB o mas. Tambien es viable en CPU con suficiente RAM (16 GB o mas) gracias al formato GGUF.
- Opciones de despliegue: Ollama (`ollama run hf.co/kkranga/mitra-vedic-translate-gguf:Q6_K` o importacion local con el `Modelfile` incluido), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI, que no consumen GGUF directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| `kkranga/mitra-vedic-translate-gguf` | ~9B | 3072 tokens | Sanscrito vedico a ingles | Apache-2.0 | GGUF Q6_K |
| `buddhist-nlp/mitra-qwen35-translate` (modelo base) | ~9B | no disponible | Sanscrito clasico y budista a ingles | Apache-2.0 | no disponible |
| `buddhist-nlp/mitra-sanskrit-ocr-gguf` | no disponible | no disponible | OCR de sanscrito (tarea complementaria) | no disponible | GGUF |

El modelo base es la alternativa directa: comparte arquitectura, tamano y licencia, pero no esta ajustado al dominio vedico ritual, por lo que rinde peor en morfologia arcaica y terminologia tecnica. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico entre ambos.

## Limitaciones y advertencias

- Sensibilidad al OCR: el modelo espera entrada IAST o Devanagari limpia; errores de OCR en conjunciones o signos vocalicos (frecuentes en litografias del siglo XIX) degradan la calidad de la traduccion. Para PDFs escaneados se recomienda emparejarlo con `buddhist-nlp/mitra-sanskrit-ocr-gguf`.
- Tamano de fragmento: funciona mejor con fragmentos de aproximadamente 400-550 caracteres, respetando fronteras de frase o verso (`|` y `||`).
- Alcance de dominio: esta ajustado a ritual vedico, sutras, prayogas y prosa/mantras canonicos; no esta optimizado para kavya clasico ornamentado ni comentarios sastra.
- Contexto limitado a 3072 tokens, insuficiente para documentos largos sin troceado.
- Riesgo de alucinacion en terminos rituales poco representados en el dataset; el uso del glosario RAG mitiga este riesgo en textos Srauta/Grhya/Prayoga.
- Solo traduce en direccion sanscrito a ingles; no se documenta soporte inverso ni otros idiomas.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones heredadas del modelo base y las fuentes de los textos traducidos (obras del siglo XIX en dominio publico).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kkranga/mitra-vedic-translate-gguf
- Modelo base: https://huggingface.co/buddhist-nlp/mitra-qwen35-translate
- Modelo OCR complementario: `buddhist-nlp/mitra-sanskrit-ocr-gguf` (referenciado en la model card, sin URL explicita en la informacion disponible)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.
