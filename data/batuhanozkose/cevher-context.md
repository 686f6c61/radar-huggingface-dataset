# batuhanozkose/cevher-context

## Resumen

Cevher Context es un modelo de traduccion automatica ingles-turco desarrollado por batuhanozkose, afinado a partir de Helsinki-NLP/opus-mt-tc-big-en-tr. Su proposito es traducir documentos largos de caracter tecnico (prosa web, articulos enciclopedicos, manuales STEM, codigo cientifico, Markdown y LaTeX) de forma contextual y preservando la estructura del documento, a alto rendimiento y con un coste computacional reducido.

Con 237 millones de parametros (234.843.876 segun los metadatos del Hub) y una arquitectura Marian transformer encoder-decoder, el modelo emplea una ventana de contexto de 1024 tokens y una tecnica de "factorizacion de documento anclada al contexto": cada fragmento se traduce condicionado por el inicio del documento y los ultimos 96 tokens de la traduccion previa. Esto permite mantener coherencia entre fragmentos sin procesar el documento entero de una vez.

Es relevante porque, segun los datos del autor, supera a NLLB-200-distilled-600M en calidad (51,80 frente a 43,66 chrF++ en WMT24++ y 49,14 frente a 46,08 en WMT17) con un 61,5% menos de parametros, un 62% menos de disco en INT8 (233,5 MB) y aproximadamente 10 veces mas rendimiento en CPU. La licencia Apache 2.0 y el formato CTranslate2 INT8 lo hacen adecuado para despliegues de produccion economicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (seq2seq) |
| Parametros totales | 237M (234.843.876) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | INT8 (CTranslate2, 233,5 MB); int8_float16 en GPU |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y CTranslate2 (ct2-int8) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo Marian, derivado por fine-tuning de Helsinki-NLP/opus-mt-tc-big-en-tr. La innovacion principal es la "factorizacion de documento anclada al contexto": en lugar de alimentar una ventana ilimitada, cada fragmento `x_i` se traduce condicionado por dos anclas acotadas, el inicio del documento (`<head>`) y los ultimos 96 tokens de la traduccion turca previa generada por el propio modelo (`<ctx>`), lo que permite traducir documentos largos de forma secuencial manteniendo coherencia sin exceder la ventana de 1024 tokens.

El entrenamiento combina la entropia cruzada estandar con un objetivo de riesgo minimo de primer orden con tope suave (`lambda = 0.25`, `c = 2.0`) sobre filas cortas o divergentes, pensado para penalizar que el modelo se detenga antes de tiempo en fragmentos largos (objetivo anti-truncamiento). Se empleo micro-batching homogeneo de documentos y frases (`doc_ratio = 0.35`) en ventanas de 768 y 1024 tokens. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de texto ingles a turco con conciencia de contexto a nivel de documento.
- Traduccion de documentos tecnicos y de pretraining largos (prosa web, enciclopedias, libros STEM, codigo cientifico, Markdown, LaTeX).
- Preservacion de estructura: el autor reporta metricas de "len_ok" del 99,8%-100% y de "num_recall" de 1,000 en dominios de prosa, STEM y codigo.
- Preservacion de matematicas en linea, codigo y texto no latino (metricas de 1,000/1,000/1,000 en las pruebas internas).
- Traduccion por fragmentos encadenada (chunk-by-chunk) usando la salida previa como contexto.
- No es un modelo de chat ni de razonamiento general: no soporta tool calling ni agentes multi-paso.
- Capacidad multilingue limitada a los idiomas en y tr.

## Casos de uso

- Traduccion de corpus de pretraining en ingles al turco: el modelo esta disenado especificamente para traducir documentos largos de pretraining a alto rendimiento (mas de 10.000 tokens/s en una L4), preservando estructura y matematicas, lo que permite generar datasets turcos a escala.
- Localizacion de documentacion tecnica (Markdown, LaTeX): traduce manuales y papers manteniendo el marcado y las formulas, con metricas de preservacion de estructura reportadas superiores al 99% en dominios tecnicos.
- Traduccion de articulos enciclopedicos y prosa web: con la tecnica de anclaje de contexto, mantiene coherencia terminologica entre fragmentos consecutivos de un mismo documento.
- Traduccion de codigo cientifico y comentarios tecnicos: el modelo reporta una tasa de "pretraining_ok" del 99,1% en el dominio de codigo cientifico y tecnico.
- Servicio de traduccion en produccion con CTranslate2 INT8: al ocupar 233,5 MB y alcanzar mas de 10.000 tokens/s en GPU L4 y 104,5 tokens/s en CPU, es viable para servir traduccion en tiempo real en infraestructura modesta.
- Generacion de datasets paralelos ingles-turco para entrenar otros modelos: el throughput y la licencia Apache 2.0 permiten usarlo como generador masivo de pares de traduccion.
- Traduccion de libros de texto STEM: en el dominio de libros STEM y matematicas el autor reporta un 95,9% de "pretraining_ok" y un 100% de "len_ok".

## Benchmarks y rendimiento

| Modelo | Parametros | Disco (INT8) | docs chrF++ (interno) | wmt24pp chrF++ (humano) | wmt17 chrF++ (humano) | docs len_ratio | Velocidad (CT2 INT8) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NLLB-200-distilled-600M (baseline) | 615M | ~615 MB | 24,07 | 43,49 | 46,08 | 0,53 | no disponible |
| NLLB-200-distilled-600M (balanced) | 615M | ~615 MB | 36,73 | 43,66 | no disponible | 1,10 | no disponible |
| Cevher Context | 237M | 233,5 MB | 41,93 | 51,80 | 49,14 | 0,82 | 104,5 tok/s (CPU) · 10,6k tok/s (L4) |

Nota de transparencia del autor: `wmt24pp` (200 filas) y `wmt17` (200 filas) se evaluan contra referencias humanas en turco; `docs` (39 fragmentos de documentos internos de pretraining en ingles, decodificados secuencialmente usando la salida previa como `<ctx>`) se evalua contra una referencia del modelo profesor Qwen3-32B. La velocidad en CPU se mide sobre `wmt24pp` con `beam_size=2` y `ct2-int8/`.

Rendimiento en el corpus interno de pretraining (CTranslate2 `int8_float16`, `beam_size=2`, `max_batch_size=8192` tokens):

| Dominio | pretraining_ok estricto | len_ok (0,75-1,35) | num_recall mediano | Math / Code / No latino | Velocidad L4 |
|---|---:|---:|---:|---:|---:|
| Prosa enciclopedica y web | 87,3% | 99,8% | 1,000 | 1,000 / 1,000 / 1,000 | ~10,4k tok/s |
| Libros STEM y matematicas | 95,9% | 100,0% | 1,000 | 1,000 / 1,000 / 1,000 | ~10,6k tok/s |
| Codigo cientifico y tecnico | 99,1% | 100,0% | 1,000 | 1,000 / 1,000 / 1,000 | ~10,8k tok/s |
| Razonamiento STEM largo | 100,0% | 100,0% | 0,964 | 1,000 / 1,000 / 1,000 | ~10,2k tok/s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 233,5 MB en CTranslate2 INT8; en GPU con `int8_float16` el consumo es minimo (del orden de unos pocos cientos de MB).
- GPU recomendadas: NVIDIA L4 (el autor reporta 10,6k tokens/s); cualquier GPU con soporte CUDA puede ejecutarlo dado su tamano reducido.
- Cabe en cualquier GPU de consumo: incluso tarjetas de gama baja o integradas pueden ejecutarlo; tambien funciona en CPU a 104,5 tokens/s.
- Opciones de despliegue: CTranslate2 (recomendado, INT8/int8_float16), transformers (safetensors), y en general cualquier runtime compatible con Marian/CTranslate2.
- Latencia y throughput estimados: ~10.200-10.800 tokens/s en una sola L4 GPU segun dominio; 104,5 tokens/s en CPU con `beam_size=2`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (wmt24pp chrF++) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Cevher Context | 237M | 1024 tokens | 51,80 | Apache 2.0 | Hugging Face (batuhanozkose/cevher-context) |
| NLLB-200-distilled-600M | 615M | no disponible en la informacion | 43,66 (balanced) | CC-BY-NC 4.0 (uso no comercial) | Hugging Face (facebook/nllb-200-distilled-600M) |
| Helsinki-NLP/opus-mt-tc-big-en-tr | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |

El modelo base Helsinki-NLP/opus-mt-tc-big-en-tr no dispone de datos de benchmark en la informacion proporcionada; Cevher Context es un fine-tuning de ese modelo con contexto de documento y objetivo anti-truncamiento. NLLB-200-distilled-600M es el principal punto de comparacion del autor, con mayor tamano, menor calidad reportada en WMT24++ y WMT17 y una licencia mas restrictiva para uso comercial.

## Limitaciones y advertencias

- Solo traduce de ingles a turco; no soporta otros pares de idiomas ni direccion inversa turco-ingles.
- Ventana de contexto de 1024 tokens: los documentos largos deben traducirse por fragmentos encadenados con la tecnica `<head>`/`<ctx>`; no procesa documentos completos de una sola pasada.
- Riesgo de alucinacion y truncamiento en fragmentos largos: el autor introduce un objetivo anti-truncamiento precisamente porque la entropia cruzada estandar no penaliza detenerse pronto; aun asi, en prosa enciclopedica el `pretraining_ok` estricto cae al 87,3%.
- En el dominio de razonamiento STEM largo el `num_recall` mediano baja a 0,964, lo que indica perdida ocasional de elementos numericos.
- La evaluacion `docs` se compara contra una referencia generada por Qwen3-32B, no contra referencias humanas, por lo que debe interpretarse con cautela.
- No es un modelo conversacional ni de proposito general: no tiene modo chat, tool calling ni capacidades de vision o audio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Helsinki-NLP/opus-mt-tc-big-en-tr debe verificarse por separado en cuanto a sus terminos.
- El modelo tiene muy poca traccion en el Hub (51 descargas, 1 like en el momento de la consulta), por lo que la validacion independiente es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanozkose/cevher-context
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-tr
- Baseline de comparacion: https://huggingface.co/facebook/nllb-200-distilled-600M
