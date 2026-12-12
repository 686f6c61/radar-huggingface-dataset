# batuhanturkyilmaz/turkish_BPE-32k-baseline

## Resumen

`batuhanturkyilmaz/turkish_BPE-32k-baseline` es un tokenizador byte-level BPE para turco con un vocabulario de 32.768 tokens (8 de ellos especiales), publicado por batuhanturkyilmaz bajo licencia Apache-2.0. No es un modelo de lenguaje: es el componente de tokenizacion que sirve como linea base del tokenizador `turkish_superBPE-32k` del mismo autor, que reutiliza las primeras 29.491 fusiones de este BPE y anade tokens que abarcan varias palabras.

Su relevancia es metodologica: se publica para que la comparacion con SuperBPE sea verificable. Sobre el corpus de evaluacion interno del proyecto (50 MB en 9 categorias) obtiene una fertilidad de 1,616 tokens por palabra y 4,98 bytes por token, frente a 1,510 y 5,33 del SuperBPE, que necesita un 6,5 % menos de tokens. El tokenizador incorpora normalizacion NFC, un pre-tokenizador especifico para turco (`tr-pretok-v1`) que preserva los sufijos tras apostrofo y agrupa numeros de tres en tres.

Se entrena sobre 703.590 documentos (2,0 GB) de texto turco, con un fuerte peso de TurMix (76,1 %) y de foros de `turkish-nlp-suite` (23,0 %). Esta pensado como referencia para quien entrene modelos en turco y quiera medir el impacto del diseno del tokenizador en la longitud de secuencia y el coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (libreria `tokenizers` 0.23.3) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | `tokenizer.json` (formato de la libreria `tokenizers`) |
| Tamano de vocabulario | 32.768 tokens (8 especiales incluidos) |
| Normalizacion | NFC, sin conversion a minusculas |
| Pre-tokenizador | `tr-pretok-v1` (regex especifica para turco) |
| Semilla de entrenamiento | 42 |
| Frecuencia minima de par | 2 |

## Arquitectura y entrenamiento

El tokenizador es un BPE a nivel de byte entrenado con la libreria `tokenizers` 0.23.3, con frecuencia minima de par 2, normalizacion NFC y sin conversion a minusculas. El pre-tokenizador `tr-pretok-v1` aplica una regex que mantiene unidos los sufijos turcos tras apostrofo (`'dan`, `'te`), adjunta un espacio inicial a palabras, numeros y secuencias de simbolos, y divide los numeros en grupos de como maximo tres digitos. El texto se tokeniza a nivel de byte, por lo que la cobertura de caracteres es completa y el round-trip es del 100,0 %.

El corpus de entrenamiento son 703.590 documentos (2,0 GB) procedentes de siete fuentes: `AdaMLLab/TurMix` (489.088 documentos, 1,5 GB, 76,1 %), `turkish-nlp-suite/ForumSohbetleri` (129.372 documentos, 453,4 MB, 23,0 %), y cinco conjuntos menores de resenas de producto, dialogos y analisis de sentimiento que suman menos del 1 %. Es exactamente el mismo texto que la etapa 1 del tokenizador SuperBPE, lo que permite aislar el efecto de la estrategia de fusion multi-palabra. No hay entrenamiento neuronal, RLHF ni DPO: es un artefacto puramente estadistico de fusion de pares de bytes.

## Capacidades

- Segmentacion de texto turco en subpalabras con cobertura completa a nivel de byte (sin caracteres fuera de vocabulario).
- Preservacion de sufijos tras apostrofo como unidad de tokenizacion (`İstanbul'dan`, `Ankara'ya`).
- Agrupacion controlada de numeros en bloques de hasta tres digitos.
- Normalizacion NFC integrada en el propio tokenizador.
- Round-trip exacto: la decodificacion reproduce el texto original (100,0 % en la evaluacion del autor).
- Vocabulario de tokens especiales para对话: `pad`, `unk`, `bos`, `eos`, `system`, `user`, `assistant` y `endofturn`.
- No anade BOS/EOS automaticamente (sin post-procesador) y no incluye plantilla de chat.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un tokenizador, no un modelo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en turco desde cero: sirve como tokenizador de referencia para fijar el tamano de vocabulario y comparar la longitud de secuencia frente a alternativas como TURNA o `turkish-gpt2-large`.
- Reproduccion de experimentos de investigacion sobre tokenizacion: al publicarse junto a SuperBPE, permite verificar de forma independiente la mejora del 6,5 % en numero de tokens sobre el corpus del proyecto.
- Analisis de fertilidad y coste de inferencia: con 1,616 tokens por palabra y 4,98 bytes por token en el corpus interno, permite estimar presupuesto de contexto y coste por peticion antes de entrenar.
- Preprocesamiento de corpus turcos para tareas de PLN: clasificacion de sentimiento, analisis de resenas de producto o dialogos, dado que el vocabulario cubre registros de foro, resena y conversacion.
- Construccion de pipelines de evaluacion de tokenizadores: el script `public_benchmark/public_benchmark.py` descarga conjuntos abiertos (FLORES-101, WMT24++, UD Turkish) y mide cualquier tokenizador con el mismo procesamiento.
- Base para tokenizadores de dominio: al ser Apache-2.0 y byte-level, se puede extender con fusiones adicionales sobre corpus especializados (legal, medico, tecnico) sin perder cobertura de caracteres.
- Tokenizacion en sistemas de recuperacion o indexacion de texto turco: la preservacion de sufijos tras apostrofo y la agrupacion de numeros reducen la fragmentacion en busquedas y entidades nombradas.

## Benchmarks y rendimiento

Fertilidad (tokens por palabra; menor es mejor) sobre conjuntos publicos abiertos, segun la model card del autor:

| Tokenizador | Vocabulario | flores101 | wmt24pp_literary | wmt24pp_news | wmt24pp_social | wmt24pp_speech | ud_boun | ud_kenet | ud_tourism | Global | Tokens vs este |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| dbmdz/bert-base-turkish-128k-cased | 128.000 | 1,342 | 1,504 | 1,290 | 1,388 | 1,357 | 1,401 | 1,398 | 1,395 | 1,379 | 0,851 |
| batuhanturkyilmaz/turkish_superBPE-32k | 32.768 | 1,452 | 1,575 | 1,393 | 1,474 | 1,375 | 1,513 | 1,581 | 1,526 | 1,502 | 0,927 |
| ytu-ce-cosmos/turkish-gpt2-large | 50.257 | 1,500 | 1,684 | 1,455 | 1,609 | 1,494 | 1,564 | 1,601 | 1,597 | 1,558 | 0,962 |
| boun-tabi-LMG/TURNA | 32.100 | 1,534 | 1,704 | 1,478 | 1,558 | 1,522 | 1,588 | no disponible | no disponible | no disponible | no disponible |
| **turkish_BPE-32k-baseline (este)** | 32.768 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 1,000 |

Nota: la model card solo publica los valores por categoria de este tokenizador en el corpus interno (fertilidad 1,616; 4,98 bytes por token; round-trip 100,0 %), no en los conjuntos publicos de la tabla anterior. La columna "Tokens vs este" expresa el numero de tokens relativo a este tokenizador segun el autor. No se han publicado resultados de benchmarks de modelos de lenguaje, porque el artefacto no es un modelo generativo.

## Requisitos de hardware

- No requiere GPU: la tokenizacion es una operacion de CPU sobre tablas de fusiones.
- VRAM estimada: 0 GB; el fichero `tokenizer.json` ocupa del orden de unos pocos MB (no publicado con exactitud en la informacion disponible).
- GPU recomendadas: no aplica; cualquier CPU moderna sirve.
- Cabe en cualquier entorno, incluidos dispositivos embebidos y funciones serverless con poca memoria.
- Opciones de despliegue: libreria `tokenizers` (Rust/Python), `transformers` mediante `PreTrainedTokenizerFast`, y cualquier runtime que cargue `tokenizer.json`.
- Latencia y throughput: no publicados en la informacion disponible; al ser byte-level BPE puro, el coste es lineal en el numero de bytes de entrada.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tipo | Licencia | Fertilidad global (benchmark publico) | Disponibilidad |
|---|---:|---|---|---:|---|
| turkish_BPE-32k-baseline | 32.768 | byte-level BPE | Apache-2.0 | no disponible | Hugging Face |
| turkish_superBPE-32k | 32.768 | SuperBPE (fusiones multi-palabra) | Apache-2.0 | 1,502 | Hugging Face |
| dbmdz/bert-base-turkish-128k-cased | 128.000 | WordPiece | no disponible | 1,379 | Hugging Face |
| ytu-ce-cosmos/turkish-gpt2-large | 50.257 | BPE | no disponible | 1,558 | Hugging Face |
| boun-tabi-LMG/TURNA | 32.100 | BPE | no disponible | no disponible | Hugging Face |

El tokenizador de 128k de dbmdz obtiene la mejor fertilidad del benchmark publico, a costa de un vocabulario cuatro veces mayor. Frente a TURNA y `turkish-gpt2-large`, este BPE queda en un punto intermedio en el benchmark publico segun los datos del autor, y SuperBPE lo supera con el mismo tamano de vocabulario.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a instrucciones. No debe desplegarse como sustituto de un LLM.
- El autor recomienda explicitamente usar `turkish_superBPE-32k` para entrenar modelos; este artefacto se publica solo como linea base verificable.
- El corpus de evaluacion interno (50 MB, 9 categorias) no es publico, por lo que la cifra de fertilidad 1,616 no es reproducible de forma directa.
- El corpus de entrenamiento esta dominado por TurMix (76,1 %) y foros (23,0 %); el registro formal, legal o cientifico esta poco representado y puede fragmentarse mas.
- No incluye post-procesador: no anade BOS/EOS automaticamente y no trae plantilla de chat, lo que exige gestion manual de los tokens especiales.
- Con `tok.encode_special_tokens = True` (comportamiento por defecto), las cadenas de tokens especiales presentes en texto sin procesar se convierten en tokens especiales; hay que desactivarlo si el texto de entrada puede contener esas cadenas.
- No normaliza a minusculas: el texto en mayusculas y minusculas produce tokens distintos, lo que puede aumentar la fragmentacion en corpus ruidosos.
- Solo cubre turco; no se ha evaluado su comportamiento en otros idiomas ni en texto mixto turco-ingles.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no representados en el corpus.
- Riesgo de sesgo de dominio y de registro heredado de las fuentes (foros y resenas de producto), que puede trasladarse a los modelos entrenados con este tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanturkyilmaz/turkish_BPE-32k-baseline
- Tokenizador SuperBPE asociado: https://huggingface.co/batuhanturkyilmaz/turkish_superBPE-32k
- Dataset `AdaMLLab/TurMix`: https://huggingface.co/datasets/AdaMLLab/TurMix
- Dataset `turkish-nlp-suite/ForumSohbetleri`: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset `winvoker/turkish-sentiment-analysis-dataset`: https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset
- Dataset `fthbrmnby/turkish_product_reviews`: https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews
- Dataset `TFLai/Turkish-Dialog-Dataset`: https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
- Dataset `turkish-nlp-suite/MusteriYorumlari`: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- Dataset `3nesdeniz/turkish-daily-dialogues-5k`: https://huggingface.co/datasets/3nesdeniz/turkish-daily-dialogues-5k
- Referencias arXiv citadas en la model card: arXiv:2502.12404, arXiv:2512.18834, arXiv:2403.01308, arXiv:2506.20920, arXiv:2506.13487 (https://arxiv.org/abs/2502.12404 y equivalentes)
- Benchmark publico del proyecto: `public_benchmark/public_benchmark.py` en el repositorio del autor (ruta indicada en la model card; URL directa no disponible)
