# Abdallah-farag27/egyptian-arabizi-conformer-v27

## Resumen

El modelo `egyptian-arabizi-conformer-v27` es un sistema de transliteración de árabe egipcio escrito en arabizi (también conocido como franco-arabic, la forma de escribir árabe con caracteres latinos y numerales fonéticos) a árabe egipcio en escritura árabe estándar. Lo desarrolla Abdallah Farag junto con el equipo Super Awesome Team 13 de la Facultad de Ingeniería de la Universidad de El Cairo, como proyecto de la asignatura de procesamiento de lenguaje natural del otoño de 2026.

El sistema se compone de dos checkpoints independientes: un modelo seq2seq basado en arquitectura Conformer (74,57 M de parámetros) para la transliteración propiamente dicha, y un modelo de lenguaje causal (25,0 M de parámetros) que se utiliza para el reordenamiento (reranking) de las hipótesis generadas por el beam search. Ambos se entrenaron desde cero exclusivamente con el corpus de la competición (542 947 pares de ejemplos), sin datos externos ni pesos preentrenados.

Es relevante porque el arabizi es un fenómeno muy extendido en redes sociales y mensajería en Egipto, y la transliteración automática a escritura árabe permite aplicar sobre ese texto técnicas de NLP (análisis, búsqueda, clasificación) que requieren el alfabeto árabe. El modelo reporta un 2,1765 % de CER y un 6,8126 % de WER en una auditoría de 480 documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2seq: encoder Conformer de 8 capas + decoder Pre-LN con SDPA de 4 capas (checkpoint principal); LM causal Pre-LN Transformer de 8 capas (checkpoint auxiliar) |
| Parametros totales | 74,57 M (modelo de transliteración) + 25,0 M (LM causal) |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible para el encoder seq2seq; el LM causal tiene `max_len=1024` y el reranking usa hasta 360 tokens de contexto de párrafo previo |
| Tipos de cuantizacion | No disponible (solo se publican pesos PyTorch `.pt` en fp32/bf16 nativo) |
| Idiomas soportados | Árabe egipcio (`arz`) y árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, checkpoints autocontenidos con tokenizer SentencePiece embebido y hiperparámetros) |

## Arquitectura y entrenamiento

El modelo principal es un encoder-decoder seq2seq con un encoder Conformer de 8 capas y un decoder Pre-LN de 4 capas con atención SDPA (scaled dot-product attention). Incorpora dos mecanismos de condicionamiento: `CaseDoc214`, que añade embeddings residuales de capitalización con inicialización a cero y un condicionamiento global de estilo documental de 214 dimensiones, pensado para manejar de forma conjunta prosa coloquial egipcia, citas en árabe estándar moderno (MSA) y acrónimos en latín como AI, NLP o API. El tokenizer es SentencePiece con vocabulario BPE de 6 000 tokens.

El entrenamiento se realizó íntegramente desde cero sobre 542 947 pares de ejemplos del corpus de la competición, sin datos externos ni pesos preentrenados. El modelo de lenguaje causal auxiliar (8 capas, `max_len=1024`) se entrenó en una fase 2 para modelar árabe egipcio multi-frase y se usa para reordenar las top-k hipótesis del beam search utilizando hasta 360 tokens del párrafo árabe precedente. No se menciona uso de RLHF ni DPO. Como innovación destacable, el sistema preserva los numerales fonéticos del arabizi (2, 3, 5, 7, 8, 9) mientras convierte cantidades numéricas independientes a dígitos arábigo-orientales (٠-٩) y signos de porcentaje árabes (٪).

## Capacidades

- Transliteración de arabizi egipcio (franco-arabic) a escritura árabe egipcia.
- Preservación de numerales fonéticos del arabizi y conversión de cifras independientes a dígitos arábigo-orientales.
- Condicionamiento de estilo documental (`CaseDoc214`) para mezclar prosa coloquial, citas en MSA y acrónimos latinos.
- Reordenamiento de hipótesis mediante un LM causal con contexto de párrafo previo (hasta 360 tokens).
- Generación con beam search configurable (`beam_width`).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Normalización de corpus de redes sociales: convertir publicaciones y comentarios en arabizi egipcio a escritura árabe para poder aplicar analizadores morfológicos, indexadores o clasificadores entrenados sobre árabe estándar.
- Atención al cliente en mensajería: los usuarios egipcios escriben frecuentemente en franco-arabic; el modelo permite normalizar esos mensajes antes de pasarlos a un sistema de comprensión o enrutado.
- Búsqueda y recuperación de información: indexar documentos escritos en arabizi tras transliterarlos a árabe, de modo que las consultas en escritura árabe encuentren contenido originalmente en caracteres latinos.
- Moderación de contenido: normalizar texto en arabizi para detectar términos prohibidos o clasificar toxicidad con modelos entrenados en árabe.
- Construcción de datasets paralelos: generar pares arabizi-árabe a escala para entrenar otros modelos de traducción, etiquetado o análisis de sentimiento en dialecto egipcio.
- Accesibilidad y lectura: ayudar a usuarios que escriben en arabizi a obtener la versión en escritura árabe para lectura o para síntesis de voz en árabe.
- Investigación lingüística: estudiar la variación ortográfica del arabizi egipcio y su correspondencia con la escritura árabe mediante el análisis de las hipótesis y el reranking del LM.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 2,1765 % | Auditoría de 480 documentos |
| WER | 6,8126 % | Auditoría de 480 documentos |
| Perplejidad (LM causal fase 2) | 49,39 | No especificado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que la tarea es de transliteración y no de generación general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint principal pesa 298,7 MB y el LM auxiliar 100,6 MB; en fp32 la inferencia completa cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: los checkpoints son `.pt` autocontenidos con el código de inferencia (`inference.py`, clase `ArabiziTransliterator`) y se descargan vía `huggingface_hub`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de transliteración arabizi-árabe en la documentación proporcionada. Los modelos multilingües generalistas (por ejemplo, modelos de traducción neuronal o LLM multilingües) podrían abordar la tarea, pero no se aportan datos de rendimiento para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| egyptian-arabizi-conformer-v27 | 74,57 M + 25,0 M | No disponible (LM: 1024) | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con el corpus de la competición (542 947 pares); puede degradarse fuera de la distribución de ese corpus.
- Especializado en árabe egipcio (`arz`); no cubre otros dialectos árabes ni arabizi de otras regiones.
- Riesgo de alucinación en transliteraciones ambiguas: el arabizi tiene variantes ortográficas y el modelo puede elegir una forma árabe incorrecta en contextos poco frecuentes.
- La licencia MIT permite uso comercial, pero conviene verificar que el corpus de entrenamiento no imponga restricciones adicionales.
- Los pesos solo se distribuyen en formato `.pt`; no hay versiones GGUF ni cuantizadas, lo que limita el despliegue en entornos que no sean PyTorch.
- No se documentan evaluaciones de sesgo ni de robustez ante entradas mal formadas o mezclas de idiomas distintas del árabe egipcio.
- El pipeline declarado en Hugging Face es `text-generation`, aunque la tarea real es `text2text-generation`; puede requerir configuración manual al cargar.

## Enlaces

- Hugging Face: https://huggingface.co/Abdallah-farag27/egyptian-arabizi-conformer-v27
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
