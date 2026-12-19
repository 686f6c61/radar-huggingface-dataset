# agbalu/Masinissa-31M

## Resumen

Masinissa-31M es un modelo de lenguaje enmascarado (masked language model) bidireccional de tipo encoder, desarrollado por el usuario agbalu, especializado en cabilio (taqbaylit, codigo `kab_Latn`), una lengua bereber de bajos recursos. Se entrena desde cero sobre 3,04 millones de frases deduplicadas y normalizadas ortograficamente, con un total de 31,1 millones de parametros.

El modelo resuelve la falta de representaciones contextuales de calidad para el cabilio, un idioma practicamente ausente en los grandes modelos multilingues. Su relevancia actual radica en que, con solo 31M de parametros, supera en la suite KabEncBench a encoders multilingues de 110M a 278M parametros como XLM-RoBERTa, AfroXLMR o Serengeti, lo que lo convierte en una opcion ligera para despliegue en CPU, movil y dispositivos con recursos limitados. La longitud de contexto no esta especificada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder bidireccional tipo transformer (masked language model) |
| Parametros totales | 31.123.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cabilio (`kab`, `kab_Latn`) |
| Licencia | AƔBALU Community Model License 1.0 (uso no comercial; uso empresarial requiere acuerdo de pago) |
| Formato de pesos | safetensors (con `custom_code` en el Hub) |

## Arquitectura y entrenamiento

Masinissa-31M es un encoder bidireccional entrenado con objetivo de modelado de lenguaje enmascarado (fill-mask), disenado para producir representaciones contextuales densas a nivel de token y de frase. Se entrena desde cero sobre 3,04 millones de frases de cabilio deduplicadas y normalizadas ortograficamente. No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables de forma habitual en un encoder MLM).

La innovacion principal es la especializacion en un idioma de bajos recursos con un presupuesto de parametros muy reducido, manteniendo robustez frente a corrupciones ortograficas tipicas de corpus web (sustituciones de homoglifos como la epsilon griega U+03B5 por la latina ɛ U+025B, y gamma por ɣ). El modelo se evalua con el encoder congelado y una sonda lineal, lo que aisla la calidad de la representacion preentrenada. Existe un sucesor de mayor capacidad, Masinissa-73M (73,3M de parametros, 20 capas), mientras que Masinissa-31M se recomienda como encoder ligero para despliegues en edge, movil y CPU con requisitos de latencia estrictos.

## Capacidades

- Generacion de representaciones contextuales densas a nivel de token y de frase para clasificacion de secuencias, NER, recuperacion de informacion y clustering.
- Prediccion de tokens enmascarados (fill-mask) sobre spans con `[MASK]`.
- Inicializacion preentrenada para ajuste fino en tareas posteriores, como restauracion de puntuacion (Belaid-31M) y analisis de sentimiento (Masinissa-Sentiment).
- Etiquetado de partes de la oracion (POS tagging) con una sonda lineal congelada, con 90,51% de exactitud en tokens superficiales limpios.
- Robustez ortografica frente a corrupciones por homoglifos (87,42% de exactitud en tokens superficiales corrompidos).
- Capacidades multitarea evaluadas en KabEncBench: sintaxis (UPOS), morfologia (aspecto), NER (Micro-F1), sentimiento, clasificacion tematica (SIB-200), puntuacion y parafraseo (TaPaCo).
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponible (no son capacidades de un encoder MLM).
- Capacidades multilingues: limitadas al cabilio; no se declaran otros idiomas.

## Casos de uso

- Etiquetado morfosintactico de cabilio: usar el encoder congelado con una sonda lineal para POS tagging y analisis morfologico en corpus de `UD_Kabyle-ADPT`, aprovechando el 90,51% de exactitud en tokens superficiales sin necesidad de reentrenar el backbone.
- Reconocimiento de entidades nombradas (NER): ajustar una capa de clasificacion token a token sobre las representaciones de Masinissa-31M, que obtiene 87,74 de Micro-F1 en la tarea NER de KabEncBench.
- Clasificacion tematica y de sentimiento de textos en cabilio: emplear el pooling de representaciones para clasificar noticias, comentarios o resenas, con 92,06% en sentimiento y 59,28% en SIB-200.
- Restauracion de puntuacion en transcripciones: inicializar un modelo derivado (como Belaid-31M) para insertar signos de puntuacion en texto cabilio sin puntuar, con 52,21% en la tarea de puntuacion.
- Recuperacion de informacion y busqueda semantica en cabilio: generar embeddings de frase para indexar y recuperar documentos en un idioma sin modelos dedicados de calidad, con un coste de inferencia muy bajo en CPU.
- Procesamiento en dispositivos moviles y edge: desplegar el encoder de 31M en aplicaciones de teclado predictivo, correccion ortografica o autocompletado offline, donde el tamano reducido y la robustez a homoglifos son criticos.
- Ajuste fino para tareas downstream de bajos recursos: partir de los pesos preentrenados para clasificacion de documentos, analisis de resenas o deteccion de spam en cabilio con conjuntos de datos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en `UD_Kabyle-ADPT` (test: 845 frases, 10.181 palabras, 8.563 tokens superficiales):

| Modelo / baseline | Palabras limpias | Tokens superficiales limpios | Palabras corrompidas | Tokens superficiales corrompidos |
|---|---|---|---|---|
| Masinissa-31M + sonda lineal | 90,39% | 90,51% | 87,10% | 87,42% |
| Baseline de etiqueta mas frecuente | 84,14% | 83,42% | 80,23% | 79,52% |
| `boffire/kabyle-pos-v2` | 56,50% | 63,69% | 55,10% | 62,35% |
| Proyeccion lexica | 26,65% | 27,67% | 23,15% | 24,15% |

Evaluacion multitarea en KabEncBench (Track A, sonda congelada normalizada por escala; Elo Bradley-Terry con 2.000 bootstraps pareados, anclado en `FacebookAI/xlm-roberta-base` = 1.000):

| Posicion | Modelo | Parametros | Elo (IC 95%) | Tier |
|:---:|:---|:---:|:---:|:---:|
| 1 | `agbalu/Masinissa-73M` | 73M | 1.953,7 [1.534,7; 3.379,1] | Tier 1 |
| 2 | `agbalu/Masinissa-31M` | 31M | 1.708,4 [1.371,1; 2.886,2] | Tier 2 |
| 3 | `UBC-NLP/serengeti-E250` | 278M | 1.200,3 [953,6; 1.480,1] | Tier 3 |
| 4 | `Davlan/afro-xlmr-base-76L_script` | 278M | 1.151,6 [919,5; 1.451,0] | Tier 3 |
| 5 | `UBC-NLP/serengeti-E110` | 110M | 1.148,2 [918,5; 1.421,2] | Tier 3 |
| 6 | `jhu-clsp/mmBERT-base` | 278M | 1.141,7 [906,4; 1.435,3] | Tier 3 |
| 7 | `jhu-clsp/mmBERT-small` | 135M | 1.039,1 [804,2; 1.282,5] | Tier 3 |
| 8 | `google-bert/bert-base-multilingual-cased` | 178M | 1.012,6 [780,9; 1.266,8] | Tier 4 |
| 9 | `FacebookAI/xlm-roberta-base` (ancla) | 278M | 1.000,0 [1.000,0; 1.000,0] | Tier 4 |

Desglose por tarea (%):

| Modelo | UPOS (sintaxis) | Aspecto (morfologia) | Micro-F1 (NER) | Sentimiento | SIB-200 (tema) | Puntuacion | TaPaCo (parafraseo) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Masinissa-73M | 80,59 | 57,91 | 88,24 | 93,83 | 64,87 | 55,42 | 64,38 |
| Masinissa-31M | 78,88 | 54,19 | 87,74 | 92,06 | 59,28 | 52,21 | 58,78 |
| serengeti-E250 | 76,98 | 49,13 | 83,98 | 85,33 | 43,72 | 45,54 | 42,55 |
| serengeti-E110 | 76,24 | 48,83 | 84,91 | 85,65 | 39,64 | 43,11 | 43,86 |
| afro-xlmr-base | 75,32 | 47,93 | 83,04 | 85,75 | 38,41 | 38,56 | 48,54 |
| mmBERT-base | 75,52 | 48,44 | 84,01 | 85,64 | 37,96 | 39,98 | 48,63 |
| xlm-roberta-base | 75,44 | 44,52 | 79,71 | 84,75 | 38,21 | 39,12 | 42,13 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, unos 124 MB solo para pesos (31,1M x 4 bytes); en FP16/BF16, unos 62 MB; en INT8, unos 31 MB. Con overhead de activaciones y batch pequeno, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter como A100 o H100, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM; tambien en CPU y en dispositivos moviles.
- Opciones de despliegue: al ser un encoder con `custom_code`, la via natural es Hugging Face Transformers; para CPU y edge puede exportarse a ONNX Runtime o cuantizarse a INT8. No se declara soporte de GGUF, vLLM u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El autor lo recomienda para despliegues en edge, movil y CPU con latencia critica, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo KabEncBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Masinissa-31M | 31M | no disponible | 1.708,4 | AƔBALU Community 1.0 (no comercial) | Hugging Face |
| Masinissa-73M | 73M | no disponible | 1.953,7 | no disponible | Hugging Face |
| UBC-NLP/serengeti-E250 | 278M | no disponible | 1.200,3 | no disponible | Hugging Face |
| Davlan/afro-xlmr-base-76L_script | 278M | no disponible | 1.151,6 | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 278M | no disponible | 1.141,7 | no disponible | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | no disponible | 1.000,0 (ancla) | MIT (segun el repositorio original) | Hugging Face |

Masinissa-31M supera a todos los encoders multilingues comparados en KabEncBench pese a tener entre 4 y 9 veces menos parametros, y solo es superado por su sucesor Masinissa-73M.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre corpus web de cabilio, puede heredar sesgos de esas fuentes.
- Riesgo de alucinacion: no aplica de forma directa al ser un encoder MLM, pero la prediccion de tokens enmascarados puede producir completaciones plausibles pero incorrectas.
- Limitaciones de contexto o idioma: solo soporta cabilio (`kab_Latn`); no es multilingue. La longitud de contexto no esta documentada. El 29,5% de las palabras de `UD_Kabyle-ADPT` son tokens multi-palabra, lo que afecta a la alineacion de la tokenizacion.
- Restricciones de licencia: la AƔBALU Community Model License 1.0 permite uso personal no comercial, educativo, investigacion y comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial de pago. Tambien aplican los terminos de las fuentes originales.
- Caveats para produccion: los resultados de benchmarks son declarados por el autor y figuran como no verificados; el modelo usa `custom_code`, lo que exige `trust_remote_code=True` en Transformers y revisar el codigo antes de desplegarlo. No es adecuado para generacion autoregresiva de texto, dialogo abierto ni traduccion automatica.
- El modelo tiene un sucesor de mayor capacidad (Masinissa-73M) con mejor rendimiento en todas las tareas evaluadas; Masinissa-31M queda orientado a entornos con restricciones de recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Masinissa-31M
- Licencia del modelo: https://huggingface.co/agbalu/Masinissa-31M/blob/main/LICENSE-MODEL
- Sucesor Masinissa-73M: https://huggingface.co/agbalu/Masinissa-73M
- Modelo derivado Belaid-31M: https://huggingface.co/agbalu/Belaid-31M
- Modelo derivado Masinissa-Sentiment: https://huggingface.co/agbalu/Masinissa-Sentiment
- Contacto para acuerdo comercial: abderahmane.ainouche.ai@gmail.com
