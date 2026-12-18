# batuhanozkose/cevher-context

## Resumen

Cevher Context es un modelo de traduccion automatica ingles-turco desarrollado por batuhanozkose, afinado a partir del modelo base Helsinki-NLP/opus-mt-tc-big-en-tr (arquitectura Marian, familia de modelos seq2seq de Helsinki-NLP). Con 234,8 millones de parametros, esta disenado especificamente para traducir documentos tecnicos largos y corpus de preentrenamiento (prosa web, articulos enciclopedicos, libros de texto STEM, codigo cientifico, Markdown y LaTeX) preservando la estructura del documento y manteniendo coherencia entre fragmentos.

Su propuesta diferencial es un mecanismo de "factorizacion de documento anclada en contexto": cada fragmento se traduce condicionado por dos anclas acotadas (la apertura del documento y los ultimos 96 tokens de la traduccion turca previa generada por el propio modelo), lo que evita ventanas de contexto ilimitadas y mantiene la ventana total en 1024 tokens. Ademas, incorpora un objetivo de minimo riesgo anti-truncamiento durante el ajuste fino para penalizar finalizaciones prematuras en fragmentos largos.

Es relevante ahora porque ofrece un rendimiento superior a NLLB-200-distilled-600M en benchmarks con referencias humanas (WMT24++ y WMT17) con un 61,5 % menos de parametros y un 62 % menos de espacio en disco en cuantizacion INT8 (233,5 MB), con un rendimiento de ~10.500 tokens/s en una GPU NVIDIA L4 y 104,5 tokens/s en CPU. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (base: Helsinki-NLP/opus-mt-tc-big-en-tr) |
| Parametros totales | 234.843.876 (~237M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ventana de entrenamiento 768/1024; ancla de contexto de 96 tokens) |
| Tipos de cuantizacion | CTranslate2 INT8 (233,5 MB); int8_float16 para GPU; safetensors en precision completa |
| Idiomas soportados | Ingles (en) y turco (tr), direccion en->tr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 (ct2-int8) |

## Arquitectura y entrenamiento

El modelo parte de Helsinki-NLP/opus-mt-tc-big-en-tr, un transformer encoder-decoder de la familia Marian orientado a traduccion. Sobre esa base se realizo un ajuste fino con dos innovaciones tecnicas principales. La primera es la factorizacion de documento anclada en contexto: en lugar de alimentar una ventana de documento sin limites, cada fragmento `x_i` se traduce condicionado por la apertura del documento `h` y por los ultimos 96 tokens de la traduccion turca previa `y_{i-1}` generada por el modelo, mediante una plantilla con etiquetas estructurales `head`, `ctx` y `translate`. La segunda es un objetivo de minimo riesgo anti-truncamiento que suma a la entropia cruzada un termino de primer orden suavemente acotado (`lambda = 0.25`, `c = 2.0`) sobre filas cortas o divergentes, penalizando que el modelo se detenga antes de tiempo en fragmentos largos.

El entrenamiento empleo micro-batching homogeneo de documentos y frases (`doc_ratio = 0.35`) sobre ventanas de 768 y 1024 tokens. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO. El modelo se distribuye con una version optimizada en CTranslate2 INT8 que incluye vocabulario y tokenizador compartidos.

## Capacidades

- Traduccion automatica de ingles a turco en un unico sentido (en->tr).
- Traduccion de documentos largos por fragmentos con coherencia inter-fragmento gracias al ancla de contexto de 96 tokens.
- Preservacion de estructura de documento: Markdown, LaTeX, matematicas en linea, codigo y texto no latino (segun los datos del autor, recall de 1.000 en estas categorias en todos los dominios evaluados).
- Traduccion de dominios tecnicos y cientificos: prosa web, articulos enciclopedicos, libros de texto STEM, codigo cientifico y razonamiento STEM de formato largo.
- Decodificacion por lotes de alto rendimiento con CTranslate2 (`beam_size=2`, `max_batch_size=8192` tokens).
- No dispone de tool calling, function calling, modo de razonamiento explicito, vision, audio ni capacidades de agente. Es un modelo puramente de generacion de texto para traduccion.

## Casos de uso

- Traduccion de corpus de preentrenamiento: el modelo esta disenado para traducir grandes volumenes de texto ingles a turco manteniendo la estructura del documento, con tasas validadas de exito estricto (`pretraining_ok`) del 87,3 % en prosa web, 95,9 % en libros STEM y 99,1 % en codigo cientifico, a ~10.500 tokens/s en una L4.
- Localizacion de documentacion tecnica: puede traducir guias, manuales y documentacion de API en Markdown o LaTeX fragmento a fragmento, usando el ancla de contexto para mantener terminologia y estilo coherentes a lo largo del documento.
- Traduccion de libros de texto y material educativo STEM: el modelo conserva formulas matematicas en linea y notacion tecnica (recall de 1.000 en los datos del autor) y mantiene ratios de longitud entre 0,75 y 1,35 en el 100 % de los fragmentos STEM evaluados.
- Traduccion de articulos enciclopedicos y contenido web: adecuado para pipelines de traduccion masiva de contenido editorial donde se requiere una ventana de 1024 tokens y procesamiento por lotes en CPU o GPU.
- Procesamiento en entornos sin GPU: con CTranslate2 INT8 (233,5 MB) alcanza 104,5 tokens/s en CPU y 263,3 tokens/s de origen en un pipeline optimizado con 2 vCPU Haswell AVX2, lo que permite desplegarlo en servidores modestos.
- Traduccion de codigo y documentacion cientifica: los datos del autor reportan un 99,1 % de `pretraining_ok` y recall de 1.000 en codigo en linea, lo que lo hace util para traducir comentarios y documentacion de repositorios.
- Servicio de traduccion de baja latencia en produccion: con ~10.600 tokens/s en una sola GPU L4 y soporte de CTranslate2, es viable como microservicio de traduccion en tiempo casi real para flujos de documentos.

## Benchmarks y rendimiento

| Modelo | Parametros | Disco (INT8) | docs chrF++ (interno) | wmt24pp chrF++ (humano) | wmt17 chrF++ (humano) | docs len_ratio | Velocidad (CT2 INT8) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NLLB-200-distilled-600M (baseline) | 615M | ~615 MB | 24,07 | 43,49 | 46,08 | 0,53 | no disponible |
| NLLB-200-distilled-600M (balanced) | 615M | ~615 MB | 36,73 | 43,66 | no disponible | 1,10 | no disponible |
| Cevher Context | 237M | 233,5 MB | 41,93 | 51,80 | 49,14 | 0,82 | 104,5 tok/s (CPU) · 10,6k tok/s (L4) |

Notas de evaluacion del autor: `wmt24pp` (200 filas) y `wmt17` (200 filas) se evaluan contra referencias humanas en turco; `docs` (39 fragmentos de documentos internos de preentrenamiento en ingles, decodificados secuencialmente usando la salida previa del modelo como contexto) se evalua contra una referencia generada por un profesor Qwen3-32B. La velocidad en CPU se midio en `wmt24pp` con `beam_size=2` y `ct2-int8/`.

Rendimiento en corpus de preentrenamiento interno (CTranslate2 `int8_float16`, `beam_size=2`, `max_batch_size=8192`):

| Dominio | pretraining_ok estricto | len_ok (0,75-1,35) | num_recall mediano | Matematicas / Codigo / No latino en linea | Velocidad L4 |
|---|---:|---:|---:|---:|---:|
| Prosa enciclopedica y web | 87,3 % | 99,8 % | 1,000 | 1,000 / 1,000 / 1,000 | ~10,4k tok/s |
| Libros STEM y matematicas | 95,9 % | 100,0 % | 1,000 | 1,000 / 1,000 / 1,000 | ~10,6k tok/s |
| Codigo cientifico y tecnico | 99,1 % | 100,0 % | 1,000 | 1,000 / 1,000 / 1,000 | ~10,8k tok/s |
| Razonamiento STEM largo | 100,0 % | 100,0 % | 0,964 | 1,000 / 1,000 / 1,000 | ~10,2k tok/s |

Rendimiento en CPU (2 vCPU, Haswell AVX2, ocho documentos tecnicos, cache de segmentos en frio, INT8, `beam_size=2`):

| Pipeline | Tokens de origen/s | Aceleracion |
|---|---:|---:|
| Pipeline CTranslate2 anterior | 178,8 | 1,00x |
| Quality (hilos y lotes ajustados, reutilizacion de segmentos, decodificacion adaptativa) | 263,3 | 1,47x |
| Quality + SentencePiece directo | 280,5 | 1,57x |
| Quality + filtrado de vocabulario destino (tokenizador HF) | 322,4 | 1,80x |

El autor advierte que las dos ultimas mediciones prueban optimizaciones individuales por separado y no establecen rendimiento sostenido de corpus ni calidad con referencia humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 237M de parametros en precision completa rondaria ~1 GB, y en CTranslate2 INT8 el modelo ocupa 233,5 MB en disco.
- GPU recomendadas: el autor valida rendimiento en NVIDIA L4 (~10,6k tokens/s). Para GPU NVIDIA compatibles con CTranslate2 se recomienda `device="cuda"` con `compute_type="int8_float16"`. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, por el tamano del modelo (237M parametros, 233,5 MB en INT8), aunque no hay mediciones publicadas en tarjetas consumer concretas.
- Opciones de despliegue: CTranslate2 (recomendado por el autor, con directorio `ct2-int8/` que incluye vocabulario y tokenizador), libreria transformers (safetensors), y por compatibilidad con el formato, potencialmente llama.cpp u Ollama no estan documentados por el autor. El modelo es compatible con endpoints.
- Latencia y throughput: 104,5 tokens/s en CPU (wmt24pp, `beam_size=2`, CT2 INT8); 263,3 tokens de origen/s en pipeline Quality con 2 vCPU Haswell AVX2; ~10,2k-10,8k tokens/s en una NVIDIA L4 segun dominio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ wmt24pp | chrF++ wmt17 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Cevher Context | 237M | 1024 tokens | 51,80 | 49,14 | Apache 2.0 | Hugging Face (transformers, CTranslate2) |
| NLLB-200-distilled-600M (baseline) | 615M | no disponible | 43,49 | 46,08 | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| NLLB-200-distilled-600M (balanced) | 615M | no disponible | 43,66 | no disponible | CC-BY-NC 4.0 (no comercial) | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-en-tr (base) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

Cevher Context supera a NLLB-200-distilled-600M en wmt24pp (+8,1 chrF++) y en wmt17 (+3,06 chrF++) con un 61,5 % menos de parametros, y en traduccion de documentos por fragmentos (+5,2 chrF++ en `docs` frente a la variante balanced). Ademas, su licencia Apache 2.0 permite uso comercial, a diferencia de la licencia no comercial de NLLB-200.

## Limitaciones y advertencias

- Direccionalidad unica: solo traduce de ingles a turco; no soporta tr->en ni otros pares de idiomas.
- Cobertura linguistica limitada a en y tr; no es un modelo multilingue.
- Ventana de contexto de 1024 tokens: los documentos deben fragmentarse y el contexto entre fragmentos se limita a la apertura del documento y 96 tokens de la traduccion previa, por lo que la coherencia a muy largo plazo puede degradarse.
- Riesgo de alucinacion y truncamiento: aunque el objetivo anti-truncamiento reduce finalizaciones prematuras, el autor reporta tasas de exito estricto inferiores al 100 % en prosa web (87,3 %) y libros STEM (95,9 %), lo que implica que una fraccion de fragmentos no supera los criterios de calidad.
- Las metricas `docs` se evaluan contra una referencia generada por un modelo profesor (Qwen3-32B), no contra referencias humanas, lo que limita la comparabilidad.
- Las mediciones de CPU de las optimizaciones individuales (SentencePiece directo, filtrado de vocabulario) no establecen rendimiento sostenido ni calidad con referencia humana, segun el propio autor.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni numero de tokens de entrenamiento.
- El modelo tiene un uso muy bajo en el Hub (80 descargas, 1 like en el momento de la consulta), lo que reduce la evidencia externa de calidad en produccion.
- Requiere instalar `ctranslate2>=4.5` y `transformers>=4.51,<4.58` para el ejemplo de inferencia en CPU; no se documentan versiones compatibles para otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/batuhanozkose/cevher-context
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Repositorio oficial de CTranslate2: https://github.com/OpenNMT/CTranslate2
- Repositorio oficial de transformers: https://github.com/huggingface/transformers
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales del autor.
