# ibizaca/cro-magnon-162m-base

## Resumen

cro-magnon-162m-base es un modelo de lenguaje base de 162,4 millones de parametros, desarrollado por Ivan Bizaca (usuario de Hugging Face ibizaca), especializado exclusivamente en croata. Se trata de un transformer decoder-only con arquitectura Qwen3, entrenado desde cero sobre 24,7 mil millones de tokens de texto monolingue croata procedente de diez corpus con licencias abiertas, tras eliminar duplicados exactos y casi exactos. Utiliza el tokenizador cro-bpe-64k, con un vocabulario de 64.000 tokens disenado para croata.

El modelo resuelve un problema concreto: la escasez de modelos pequenos y entrenados especificamente en croata para tareas de continuacion de texto, modelado de lenguaje y evaluacion linguistica de bajo coste. Frente a modelos multilingues de tamano similar, concentra su capacidad en un unico idioma y en fuentes croatas de calidad (Wikipedia, actas parlamentarias, legislacion de la UE, crawls web), lo que se traduce en una mejor perplexidad en croata segun las metricas publicadas por el autor. Su relevancia actual radica en que demuestra que es posible entrenar un modelo de este tamano en una unica GPU de consumo (AMD Radeon RX 7900 XTX) en unos 6,5 dias.

Es importante senalar que se trata de un modelo base, no ajustado por instrucciones: continua texto en croata de forma fluida pero con frecuencia incurre en errores facticos. Su contexto es de 4.096 tokens y se distribuye en formato safetensors con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Qwen3) |
| Parametros totales | 162.428.928 (embeddings atados a la capa de salida) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (2.048 durante la mayor parte del entrenamiento; 4.096 en la fase de decaimiento del learning rate) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | Croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) |

Capas: 18. Tamano oculto: 768. Atencion: 12 cabezas de consulta, 4 cabezas de clave/valor, tamano de cabeza 64, con QK-norm. MLP: SwiGLU con dimension 2.048. Vocabulario: 64.000 tokens (tokenizador cro-bpe-64k). Tamano del repositorio en el Hub: 0,7 GB.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 para transformers decoder-only, con atencion de cabezas de consulta y clave/valor asimetricas (12 query heads, 4 key/value heads, head size 64) y normalizacion QK. El MLP emplea activacion SwiGLU con dimension intermedia 2.048. Los embeddings estan atados a la capa de salida, lo que reduce el recuento de parametros a 162,4 M. El tokenizador cro-bpe-64k fue entrenado especificamente para croata y anade el token `<|endoftext|>` tanto al inicio como al final de cada documento durante el entrenamiento, circunstancia que debe tenerse en cuenta en la inferencia.

El entrenamiento consistio en una sola pasada (epoch 1) sobre 24,7 mil millones de tokens (117,1 GB de texto) de diez corpus croatas con licencias abiertas: HPLT 3.0 hrv_Latn (29,7 %), FineWeb-2 hrv_Latn (28,0 %), CLASSLA-web.hr 2.0 (17,0 %), MaCoCu-hr 2.0 (9,0 %), hrWaC 2.1 (6,6 %), CC-100 Croatian (6,3 %), Wikipedia croata (1,5 %, con 4 epochs), ParlaMint-HR 5.0 (1,4 %, 3 epochs), MultiEURLEX hr (0,4 %, 3 epochs) y ParlaSpeech-HR 2.0 (0,2 %, 2 epochs). Todo el contenido es croata por seleccion, sin traduccion automatica ni datos sinteticos. El texto paso por limpieza, filtrado ligero (sin clasificador de calidad) y deduplicacion exacta y casi exacta entre todos los corpus. La practica total de entrenamiento fue de unos 6,5 dias en una unica GPU de consumo AMD Radeon RX 7900 XTX. No se menciona en la model card el uso de RLHF, DPO u otro tipo de ajuste por preferencias.

## Capacidades

- Generacion y continuacion de texto en croata (modelo base, sin ajuste por instrucciones).
- Modelado de lenguaje y calculo de perplexidad o bits por byte para evaluacion de sistemas en croata.
- Reconocimiento de la estructura linguistica croata: morfologia, concordancia y gramaticalidad (destaca en BLiMP-HR con 83,8 frente a la linea de base trivial de 50,2).
- Razonamiento de sentido comun en croata a nivel de eleccion multiple (HellaSwag-HR, COPA-HR).
- Comprension lectora limitada: puntuaciones cercanas a la linea de base trivial en Belebele y ARC-Easy-HR.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de pensamiento (thinking), vision ni audio.
- Capacidad multilingue no disponible: esta entrenado exclusivamente en croata.
- Las etiquetas think no aparecen en la model card y no son aplicables a este modelo base.

## Casos de uso

- Fine-tuning para tareas downstream en croata: al ser un modelo base preentrenado sobre 24,7 B tokens de croata, sirve como punto de partida para ajustar clasificadores (sentimiento, topicos, deteccion de toxicidad) o modelos de generacion especifica con un coste de computo bajo.
- Evaluacion automatica de textos croatas: permite calcular perplexidad o bits por byte como metrica de calidad o de dominio en corpus croatas, aprovechando que el modelo fue entrenado en esa lengua y su ventana de 4.096 tokens.
- Generacion de texto de bajo coste para prototipos: su pequeno tamano (0,7 GB en float32) y su licencia Apache 2.0 permiten desplegarlo en entornos con recursos limitados o en CPU para continuacion de texto en croata.
- Investigacion linguistica computacional en croata: sus resultados en BLiMP-HR (83,8 %, muy por encima de los modelos multilingues comparados) sugieren capacidad para discriminar pares gramaticales, lo que sirve de base para estudios de adquisicion del lenguaje en modelos pequenos.
- Generacion de completado de texto en herramientas editoriales en croata: ampliacion de frases, sugerencias de continuacion de parrafos o borradores de texto administrativo en un entorno controlado, siempre con revision humana.
- Entrenamiento y evaluacion reproducible en hardware de consumo: el hecho de que el autor haya completado el preentrenamiento en una AMD Radeon RX 7900 XTX en 6,5 dias lo convierte en una referencia para metodologias de entrenamiento de bajo presupuesto en lenguas de recursos medios.
- Base para modelos de dominio: ajuste ligero sobre corpus legislativos croatas (provenientes de EURLEX) o actas parlamentarias (ParlaMint-HR) para generacion de resumenes y busqueda semantica especializada.

## Benchmarks y rendimiento

Bits por byte (menor es mejor) sobre el conjunto de retencion de 18.131 documentos croatas (40 MB) y sobre WikiText-2-HR (traduccion automatica del test de WikiText-2 al croata):

| Modelo | Parametros | Holdout | WikiText-2-HR |
|---|---|---|---|
| **cro-magnon-162m-base** | 162 M | **0.941** | 1.020 |
| Qwen3-0.6B-Base | 596 M | 1.598 | 1.523 |
| Gemma-3-270m | 268 M | 1.585 | 1.622 |
| EuroLLM-1.7B | 1.66 B | 1.128 | **0.982** |
| concept-memory-140m (solo ingles) | 141,5 M | 2.890 | 2.826 |

Evaluacion de eleccion multiple (precision en %, por verosimilitud de cada opcion):

| Modelo | HellaSwag-HR | COPA-HR | Belebele | ARC-Easy-HR | BLiMP-HR |
|---|---|---|---|---|---|
| **cro-magnon-162m-base** | 32.5 | **61.6** | 30.7 | 37.1 | **83.8** |
| Qwen3-0.6B-Base | 31.9 | 52.0 | 34.9 | 32.0 | 66.6 |
| Gemma-3-270m | 29.3 | 48.4 | 30.6 | 30.2 | 67.2 |
| EuroLLM-1.7B | **40.0** | 58.0 | **36.8** | **40.4** | 74.8 |
| concept-memory-140m (solo ingles) | 29.4 | 51.6 | 33.3 | 28.5 | 51.8 |
| Azar (azar) | 25.0 | 50.0 | 25.0 | 25.0 | 50.0 |
| Trivial floor | 25.7 | 52.0 | 27.9 | 26.7 | 50.2 |

Errores estandar aproximados: 0,5 puntos en HellaSwag-HR y BLiMP-HR, 1,0 en ARC-Easy-HR, 1,5 en Belebele y 2,2 en COPA-HR. Los items de benchmark que comparten una secuencia de 13 tokens con los datos de entrenamiento se puntuaron por separado y excluirlos no cambia ninguna puntuacion en mas de 0,3 puntos.

## Requisitos de hardware

- Inferencia en float32: los 162 M de parametros ocupan aproximadamente 0,65 GB de pesos; la VRAM total dependera del tamaño del lote y de la longitud de contexto. Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090, AMD RX 6000/7000) y en CPU.
- Cuantizacion: el modelo se publica en float32; los tipos de cuantizacion soportados no estan documentados en la model card. Al ser una arquitectura Qwen3, es previsible compatibilidad con herramientas de cuantizacion de la familia transformers y llama.cpp, aunque no se confirma en la informacion disponible.
- Entrenamiento: el autor completo el preentrenamiento en una unica AMD Radeon RX 7900 XTX (24 GB de VRAM) en aproximadamente 6,5 dias.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-generation-inference (el modelo lleva la etiqueta `text-generation-inference`), y endpoints compatibles con la API de Hugging Face (`endpoints_compatible`). vLLM, llama.cpp y Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Holdout (bpb) | Licencia | Disponibilidad | Idiomas |
|---|---|---|---|---|---|---|
| **cro-magnon-162m-base** | 162 M | 4.096 | 0,941 | Apache 2.0 | Hugging Face | Croata |
| Qwen3-0.6B-Base | 596 M | no disponible en la informacion | 1,598 | Apache 2.0 | Hugging Face | Multilingue |
| Gemma-3-270m | 268 M | no disponible en la informacion | 1,585 | no disponible en la informacion | Hugging Face | Multilingue |
| EuroLLM-1.7B | 1,66 B | no disponible en la informacion | 1,128 | no disponible en la informacion | Hugging Face | Multilingue |
| concept-memory-140m | 141,5 M | no disponible en la informacion | 2,890 | no disponible en la informacion | Hugging Face | Ingles |

La comparacion directa muestra que cro-magnon-162m-base obtiene la mejor puntuacion en bits por byte en el holdout croata pese a tener menos de un tercio de parametros que EuroLLM-1.7B y alrededor de la cuarta parte que Qwen3-0.6B-Base. En tareas de eleccion multiple, EuroLLM-1.7B supera a cro-magnon en HellaSwag-HR, Belebele y ARC-Easy-HR, mientras que cro-magnon lidera COPA-HR y BLiMP-HR.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a prompts de instruccion como un asistente; solo continua texto.
- La model card advierte explicitamente de que, como cualquier modelo de lenguaje pequeno, genera texto fluido pero con frecuencia factualmente incorrecto. Riesgo de alucinacion alto en tareas de conocimiento.
- Entrenado unicamente en croata: no debe usarse para otros idiomas; no se ha validado su comportamiento fuera del croata.
- Contexto limitado a 4.096 tokens (y 2.048 durante la mayor parte del entrenamiento), lo que restringe tareas que requieran ventanas mayores.
- Rendimiento pobre en comprension lectora (Belebele 30,7; ARC-Easy-HR 37,1, apenas por encima de la linea de base trivial), por lo que no es adecuado para QA complejo.
- Sesgos: la model card no documenta analisis de sesgos; el modelo puede reflejar sesgos presentes en los corpus web y parlamentarios croatas.
- Licencia Apache 2.0: permite uso comercial y modificaciones con las obligaciones habituales de atribucion y notificacion de cambios.
- La tokenizacion requiere anadir `<|endoftext|>` al inicio de cada entrada, ya que todos los documentos de entrenamiento lo incluian; omitirlo puede degradar la calidad de la generacion.
- Los resultados de benchmarks se realizaron con evaluacion por verosimilitud de opciones, no mediante generacion abierta; pueden no reflejar el rendimiento en escenarios generativos reales.
- Los datos de cuantizacion soportada, despliegue con vLLM/llama.cpp y latencia no estan documentados y deben validarse antes de poner el modelo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibizaca/cro-magnon-162m-base
- Tokenizador cro-bpe-64k: https://huggingface.co/ibizaca/cro-bpe-64k
- Repositorio GitHub (citado en la model card; su estado publico no se confirma): https://github.com/ibizaca/cro-magnon
- Dataset WikiText-2-HR: https://huggingface.co/datasets/ibizaca/wikitext-2-hr
- Dataset ARC-Easy-HR: https://huggingface.co/datasets/ibizaca/arc-easy-hr
- Dataset BLiMP-HR: https://huggingface.co/datasets/ibizaca/blimp-hr
- Dataset HellaSwag multilingue (hr): https://huggingface.co/datasets/alexandrainst/m_hellaswag
- Dataset COPA-HR: https://huggingface.co/datasets/classla/copa_hr
- Dataset Belebele (hrv_Latn): https://huggingface.co/datasets/facebook/belebele
- Corpus FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Corpus ParlaSpeech-HR: https://huggingface.co/datasets/classla/ParlaSpeech-HR
- Corpus MultiEURLEX: https://huggingface.co/datasets/coastalcph/multi_eurlex
