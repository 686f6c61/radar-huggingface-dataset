# mlx-community/kev-27b-8bit

## Resumen

Kev-27B es un modelo de decisión tipada (typed decision model) construido sobre una base Qwen3.8 y especializado en clasificación de texto con salidas estructuradas y probabilidades calibradas. Lo desarrolla jaredpalmer y esta versión concreta la publica mlx-community como conversión a formato MLX con cuantización de 8 bits, pensada para ejecución en Apple Silicon mediante la librería mlx-vlm. El modelo no genera texto libre: recibe una entrada textual y una especificación de decisión (elección entre opciones, booleano, etc.) y devuelve el valor elegido junto con su probabilidad calibrada.

La relevancia de este checkpoint es doble. Por un lado, ofrece una ruta de despliegue nativa en MLX sin dependencia de PyTorch, ya que la cabeza de predicción (pointer head) y su temperatura de calibración se almacenan junto con los pesos. Por otro, aborda un problema práctico habitual en producción: obtener decisiones discretas con confianza fiable, evaluadas mediante accuracy, Brier score y expected calibration error, en lugar de depender de la generación libre de un LLM.

El modelo tiene 25.627.222.017 parámetros (~25,6 mil millones) y un repositorio de 27,3 GB en cuantización de 8 bits. Según la model card, consume aproximadamente 31 GB de pico con un estado de 8k tokens y procesa únicamente texto. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.8) con cabeza de decisión tipada y temperatura de calibración; conversión MLX |
| Parametros totales | 25.627.222.017 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 8k tokens (estado de referencia usado para medir el pico de memoria); máximo no especificado |
| Tipos de cuantizacion | 8 bits (esta versión); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de jaredpalmer/kev-27b, una base Qwen3.8 de aproximadamente 25,6 mil millones de parámetros, y se convierte a MLX con cuantización de 8 bits mediante `mlx_vlm.convert`. La innovación principal no está en el backbone sino en la interfaz de salida: una cabeza de predicción que selecciona entre opciones declaradas en un esquema (por ejemplo, un campo `choice` con criterios etiquetados o un campo `bool`) y devuelve el valor junto con una probabilidad calibrada. La temperatura de calibración se guarda con los pesos, de modo que el checkpoint es autocontenido y no requiere PyTorch para inferencia.

El entrenamiento declarado combina SFT de pesos completos (full-weight SFT) y promediado de pesos (weight averaging), según las etiquetas de la model card. El conjunto de datos es amplio y heterogéneo: incluye tareas de razonamiento (aqua_rat, ai2_arc, StrategyQA, gsm8k, math_qa), comprensión lectora y QA (cosmos_qa, hotpot_qa, natural-questions, qasc, social_i_qa, openbookqa), inferencia de lenguaje natural (snli, multi_nli, winogrande), clasificación temática y de sentimiento (ag_news, dbpedia_14, imdb, sst5, yelp_review_full, amazon_reviews_multi_en, poem_sentiment, banking77, trec), dominios especializados (lex_glue, medmcqa, esci, commitpackft), diálogo (multi_woz_v22), seguridad de contenido (Aegis-AI-Content-Safety-Dataset-2.0) y quejas financieras de consumo (consumer-finance-complaints-large), además de datos de preferencia (HelpSteer2, HelpSteer3). No se detalla el número de tokens de entrenamiento ni la composición exacta por proporción.

## Capacidades

- Clasificación de texto con salidas tipadas: elección entre opciones definidas por el usuario, booleanos y estructuras de decisión anidadas.
- Calibración de probabilidades: el modelo reporta métricas de Brier score y expected calibration error, y la temperatura de calibración viaja con los pesos.
- Razonamiento de opción múltiple y tareas de sentido común, derivado de su entrenamiento sobre ARC, OpenBookQA, QASC, StrategyQA y Winogrande.
- Comprensión lectora y QA multi-salto, por su exposición a HotpotQA y Natural Questions.
- Clasificación de dominios especializados: textos legales (LexGLUE), médicos (MedMCQA), búsqueda de productos (ESCI) y tickets de banca (Banking77).
- Análisis de sentimiento y clasificación temática de reseñas y noticias.
- Evaluación de seguridad de contenido y moderación, a partir del dataset Aegis.
- Procesamiento de texto únicamente; no soporta visión ni audio.
- Soporte de tool calling, agentes o modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y un esquema con equipos posibles (facturación, envíos, técnico) y devuelve la asignación con su probabilidad, lo que permite priorizar por confianza y derivar los casos dudosos a revisión humana.
- Moderación de contenido: clasificación binaria o multietiqueta de mensajes como seguros o inseguros, apoyada en el entrenamiento sobre Aegis y con probabilidad calibrada para fijar umbrales operativos.
- Triaje de quejas financieras: categorización de reclamaciones de consumo en subtemas regulatorios usando el entrenamiento sobre consumer-finance-complaints-large, con salida estructurada lista para un sistema de gestión de casos.
- Clasificación de consultas de búsqueda de producto: asignación de intención de compra (comparar, comprar, devolver) sobre consultas de comercio electrónico, aprovechando el dataset ESCI.
- Análisis de sentimiento a escala sobre reseñas: etiquetado de opiniones de películas, restaurantes o productos en categorías discretas con confianza medible, útil para paneles de seguimiento de marca.
- Filtrado previo en pipelines RAG: decidir si una pregunta requiere recuperación externa (booleano) o a qué índice dirigirla, con la ventaja de que la decisión es determinista en formato y calibrada en probabilidad.
- Etiquetado asistido para anotación humana: preetiquetar grandes volúmenes de texto en dominios como legal o médico y usar el Brier score para seleccionar qué muestras requieren revisión.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Evaluacion | Metrica | Valor |
|---|---|---|
| transfer-v4 test (656 preguntas de seis fuentes publicas nunca entrenadas y estructuras de politica retenidas) | accuracy | 0,8887 |
| transfer-v4 test | brier_score | 0,154 |
| transfer-v4 test | accuracy | 0,832 |
| transfer-v4 test | accuracy | 0,795 |
| transfer-v4 test | accuracy | 0,889 |

La model card no especifica a qué subconjunto corresponde cada uno de los cuatro valores de accuracy reportados. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Pico de memoria de aproximadamente 31 GB con un estado de 8k tokens, según la model card.
- Tamaño del repositorio: 27,3 GB en cuantización de 8 bits.
- Diseñado para Apple Silicon mediante MLX; requiere instalar mlx-vlm desde la rama `feat/kev` del fork de JarJarFran hasta que se publique la PR Neywa-Labs/mlx-vlm#2595.
- No cabe en GPUs de consumo con 8, 12 o 16 GB de VRAM. Encaja en configuraciones unificadas de 32 GB o más en Apple Silicon y en GPUs con 32 GB o más (por ejemplo, A100 40 GB, H100, o RTX 5090 de 32 GB), siempre que se use una pila compatible con MLX o se convierta a otro formato.
- Opciones de despliegue: mlx-vlm (vía MLX). vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kev-27b-8bit (MLX) | 25,6B | 8k (referencia) | Clasificación tipada calibrada sobre Qwen3.8 | Apache 2.0 | Hugging Face, MLX |
| jaredpalmer/kev-27b | no disponible | no disponible | Modelo base sin cuantizar | Apache 2.0 | Hugging Face |
| LLM generativo de ~27B (p. ej. familia Qwen) | ~27B | variable | Generación libre, requiere parseo de salida | variable | Hugging Face y otros |

La comparación directa con clasificadores dedicados (BERT, DeBERTa) no está disponible en la información proporcionada. La diferencia funcional clave frente a un LLM generativo es que Kev devuelve una decisión estructurada y calibrada sin necesidad de parsear texto libre, a costa de no generar contenido abierto.

## Limitaciones y advertencias

- Solo procesa texto; no admite visión, audio ni otras modalidades.
- Idioma declarado únicamente inglés; el rendimiento en castellano u otras lenguas no está documentado.
- No es un modelo generativo: no sirve para redactar, resumir ni conversar de forma abierta.
- Las métricas del model-index están marcadas como no verificadas; conviene reproducirlas en el dominio propio antes de confiar en ellas.
- El contexto de referencia es de 8k tokens y el consumo de memoria crece con el estado; entradas muy largas pueden exceder el presupuesto de 31 GB.
- Riesgo de alucinación y sesgo: no documentado en la información disponible, aunque el entrenamiento sobre datasets diversos (Aegis, HelpSteer, quejas financieras) puede introducir sesgos de dominio.
- La integración MLX depende de una rama no publicada de mlx-vlm; en producción esto implica fijar una versión concreta y asumir riesgo de cambios.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo con fines comerciales.
- El número de descargas (41) y de likes (0) es muy bajo, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/kev-27b-8bit
- Modelo base: https://huggingface.co/jaredpalmer/kev-27b
- Pull request de soporte en mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/2595
- Rama de instalación: https://github.com/JarJarFran/mlx-vlm/tree/feat/kev
