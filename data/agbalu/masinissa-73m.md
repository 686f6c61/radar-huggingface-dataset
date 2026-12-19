# agbalu/Masinissa-73M

## Resumen

Masinissa-73M es un modelo de lenguaje enmascarado (masked language model) de tipo encoder, con 73,3 millones de parámetros, desarrollado por agbalu para el kabyle (taqbaylit, código ISO `kab`), una lengua bereber de bajos recursos escrita en alfabeto latino. El modelo se entrena desde cero sobre 3.920 millones de tokens de texto kabyle deduplicado y con trazabilidad de procedencia, y se distribuye con pipeline `fill-mask` y pesos en safetensors.

Su relevancia radica en que los encoders multilingües generalistas (XLM-RoBERTa, mmBERT, Serengeti) cubren el kabyle de forma marginal, mientras que este modelo está especializado en una única lengua de bajos recursos. El autor lo presenta como estado del arte en `KabEncBench`, un benchmark multitarea de representaciones para kabyle, con un Elo Bradley–Terry de 1.953,7 (Tier 1) y una ventaja de +753,4 puntos sobre el mejor baseline externo en una evaluación con backbone congelado y sonda lineal.

El modelo está pensado como extractor de representaciones para tareas descendentes (POS tagging, NER, análisis de sentimiento, similitud, corrección ortográfica), no como generador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (masked language model), con código personalizado (`custom_code`) |
| Parametros totales | 73.318.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Kabyle (taqbaylit, `kab`, alfabeto latino) |
| Licencia | agbalu-community-model-1.0 (licencia propia; uso no comercial gratuito, uso comercial con acuerdo aparte) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Pipeline | fill-mask |

## Arquitectura y entrenamiento

Masinissa-73M es un encoder de 73,3 millones de parámetros entrenado desde cero como modelo de lenguaje enmascarado sobre 3.920 millones de tokens de texto kabyle deduplicado y con procedencia registrada. La model card no detalla el número de capas, dimensiones ocultas, cabezas de atención, función de activación ni el vocabulario, por lo que esos datos figuran como no disponibles. El repositorio incluye código personalizado (`custom_code`), lo que indica que la implementación requiere `trust_remote_code` al cargar el modelo.

El entrenamiento se orienta a representaciones de una lengua de bajos recursos, y la evaluación se realiza con el backbone completamente congelado: solo se ajusta una mezcla escalar ponderada por capas (`ScalarMix`) y una sonda lineal, con 5 semillas aleatorias por tasa de aprendizaje. La model card no menciona RLHF, DPO ni ajuste por instrucciones, lo cual es coherente con un encoder de enmascaramiento. Tampoco se especifica la composición del dataset ni el detalle del tokenizador, más allá de la advertencia de que el 29,5 % de las palabras de `UD_Kabyle-ADPT` quedan dentro de tokens multi-palabra.

## Capacidades

- Relleno de máscaras (fill-mask) en kabyle con alfabeto latino.
- Extracción de representaciones contextuales para tareas descendentes con backbone congelado.
- Etiquetado morfosintáctico (POS tagging, UPOS) mediante sonda lineal: 94,08 % de exactitud en tokens de superficie sobre `UD_Kabyle-ADPT`.
- Reconocimiento de entidades nombradas (NER): micro-F1 de 88,24 en `KabEncBench`.
- Análisis de sentimiento: 93,83 % en `KabEncBench`.
- Clasificación temática (SIB-200): 64,87 %.
- Tareas de paráfrasis (TaPaCo): 64,38 %.
- Detección de pares mínimos y corrección ortográfica: 60,90 %.
- Robustez frente a corrupción por homoglifos: 91,51 % de exactitud en POS con entrada corrompida, frente al 94,08 % en entrada limpia.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Etiquetado morfosintáctico de corpus kabyle: congelando el encoder y entrenando una sonda lineal se obtiene un 94,08 % de exactitud en tokens de superficie sobre el test de `UD_Kabyle-ADPT`, suficiente para anotar corpus nuevos y ampliar los datos disponibles para esta lengua.
- Reconocimiento de entidades nombradas en prensa y textos administrativos kabyles: el micro-F1 de 88,24 en `KabEncBench` lo hace adecuado como base para extraer nombres de personas, lugares y organizaciones en un pipeline de extracción de información.
- Clasificación de sentimiento en comentarios y redes sociales: con un 93,83 % en la tarea de sentimiento del benchmark, puede emplearse como clasificador binario o multiclase tras un ajuste ligero de la cabeza.
- Indexado semántico y búsqueda en corpus kabyles: las representaciones del encoder permiten generar embeddings para búsqueda por similitud y recuperación de documentos, tarea en la que los modelos multilingües generalistas rinden peor según la tabla comparativa.
- Corrección ortográfica y normalización de texto: la tarea de pares mínimos (60,90 %) y la evaluación con homoglifos corruptos (91,51 % de exactitud en POS) indican que el modelo tolera variantes ortográficas y puede apoyar la detección de errores en textos kabyles.
- Investigación lingüística y anotación asistida: como encoder especializado en una única lengua de bajos recursos, sirve para estudiar representaciones, validar hipótesis sobre morfología bereber y asistir la anotación manual de corpus.
- Relleno de huecos en ejercicios y materiales educativos: el pipeline `fill-mask` permite generar candidatos para completar palabras enmascaradas en textos de aprendizaje del kabyle.

## Benchmarks y rendimiento

Resultados declarados por el autor en `KabEncBench` (Track A, backbone congelado y sonda lineal). El Elo se calcula con 2.000 bootstraps agrupados por pares, anclado en `FacebookAI/xlm-roberta-base` = 1.000.

| Rango | Modelo | Parametros | Elo (IC 95 %) | Tier |
|:---:|:---|:---:|:---:|:---:|
| 1 | agbalu/Masinissa-73M | 73M | 1.953,7 [1.534,7; 3.379,1] | Tier 1 |
| 2 | agbalu/Masinissa-31M | 31M | 1.708,4 [1.371,1; 2.886,2] | Tier 2 |
| 3 | UBC-NLP/serengeti-E250 | 278M | 1.200,3 [953,6; 1.480,1] | Tier 3 |
| 4 | Davlan/afro-xlmr-base-76L_script | 278M | 1.151,6 [919,5; 1.451,0] | Tier 3 |
| 5 | UBC-NLP/serengeti-E110 | 110M | 1.148,2 [918,5; 1.421,2] | Tier 3 |
| 6 | jhu-clsp/mmBERT-base | 278M | 1.141,7 [906,4; 1.435,3] | Tier 3 |
| 7 | jhu-clsp/mmBERT-small | 135M | 1.039,1 [804,2; 1.282,5] | Tier 3 |
| 8 | google-bert/bert-base-multilingual-cased | 178M | 1.012,6 [780,9; 1.266,8] | Tier 4 |
| 9 | FacebookAI/xlm-roberta-base (ancla) | 278M | 1.000,0 [1.000,0; 1.000,0] | Tier 4 |

Rendimiento por tarea (en %):

| Modelo | UPOS (sintaxis) | Aspecto (morfologia) | Micro-F1 (NER) | Sentimiento | SIB-200 (tema) | Puntuacion | TaPaCo (parafrasis) | Pares minimos (ortografia) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| agbalu/Masinissa-73M | 80,59 | 57,91 | 88,24 | 93,83 | 64,87 | 55,42 | 64,38 | 60,90 |
| agbalu/Masinissa-31M | 78,88 | 54,19 | 87,74 | 92,06 | 59,28 | 52,21 | 58,78 | 18,70 |
| serengeti-E250 | 76,98 | 49,13 | 83,98 | 85,33 | 43,72 | 45,54 | 42,55 | 6,30 |
| serengeti-E110 | 76,24 | 48,83 | 84,91 | 85,65 | 39,64 | 43,11 | 43,86 | 4,70 |
| mmBERT-base | 75,52 | 48,44 | 84,01 | 85,64 | 37,96 | 39,98 | 48,63 | 53,30 |
| mmBERT-small | 75,72 | 45,84 | 81,79 | 83,17 | 34,94 | 39,91 | 48,98 | 61,00 |
| xlm-roberta-base | 75,44 | 44,52 | 79,71 | 84,75 | 38,21 | 39,12 | 42,13 | 57,40 |
| afro-xlmr-base | 75,32 | 47,93 | 83,04 | 85,75 | 38,41 | 38,56 | 48,54 | 62,50 |
| bert-base-multilingual | 73,21 | 46,79 | 80,62 | 84,35 | 40,84 | 39,01 | 51,77 | 27,00 |

Detalle de POS tagging en `UD_Kabyle-ADPT` (845 frases, 10.181 palabras, 8.563 tokens separados por espacios):

| Sistema | Palabras gold | Superficie | Palabras gold, corrompido | Superficie, corrompido |
|---|---|---|---|---|
| Masinissa-73M + sonda lineal | 93,82 % | 94,08 % | 91,28 % | 91,51 % |
| Masinissa-31M + sonda lineal | 90,38 % | 90,51 % | 87,10 % | 87,42 % |
| Baseline de etiqueta mas frecuente | 84,14 % | 83,42 % | 80,23 % | 79,52 % |
| boffire/kabyle-pos-v2 | 56,50 % | 63,69 % | 55,10 % | 62,35 % |
| Proyeccion por lexico | 26,65 % | 27,67 % | 23,15 % | 24,15 % |

Sin puntuacion (tokens de superficie):

| Sistema | Superficie (limpio) | Superficie (sin puntuacion) | Macro-F1 (todo) | Macro-F1 (sin puntuacion) |
|---|---|---|---|---|
| Masinissa-73M | 94,08 % | 92,20 % | 0,7743 | 0,7582 |
| Masinissa-31M | 90,51 % | 87,50 % | 0,7301 | 0,7110 |
| Etiqueta mas frecuente | 83,42 % | 78,16 % | 0,7051 | 0,6841 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,3 GB para los pesos (73,3 millones de parámetros), más overhead de activaciones y del código personalizado.
- En cuantización de 8 bits o 16 bits: por debajo de 0,2 GB de pesos; el cuello de botella será la memoria de activaciones y el tamaño del lote, no los pesos.
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM (GTX 1650, RTX 3060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer sin problema; no requiere A100 ni H100.
- Opciones de despliegue: PyTorch con `transformers` y `trust_remote_code=True` (por el `custom_code` del repositorio); para servidores de inferencia, el pipeline `fill-mask` de `transformers`. No se han publicado instrucciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo KabEncBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agbalu/Masinissa-73M | 73M | No disponible | 1.953,7 | agbalu-community-model-1.0 (no comercial gratuita) | Hugging Face |
| agbalu/Masinissa-31M | 31M | No disponible | 1.708,4 | No disponible | Hugging Face |
| UBC-NLP/serengeti-E250 | 278M | No disponible | 1.200,3 | No disponible | Hugging Face |
| jhu-clsp/mmBERT-base | 278M | No disponible | 1.141,7 | No disponible | Hugging Face |
| FacebookAI/xlm-roberta-base | 278M | 512 tokens (valor estándar del modelo) | 1.000,0 (ancla) | MIT | Hugging Face |

La comparativa muestra que Masinissa-73M supera a encoders multilingües de hasta casi cuatro veces su tamaño en las tareas del benchmark kabyle, con una ventaja de Elo de +753,4 sobre el mejor baseline externo. La contrapartida es que su licencia no permite uso comercial gratuito, a diferencia de XLM-RoBERTa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un encoder de enmascaramiento y no un generador, el riesgo de alucinación en texto libre no aplica del mismo modo, pero las predicciones de `fill-mask` pueden ser incorrectas en contextos poco representados.
- Limitación de idioma: el modelo cubre únicamente kabyle en alfabeto latino; no se declara soporte multilingüe.
- Limitación de contexto: la longitud máxima de contexto no está disponible en la información proporcionada.
- Restricción de licencia: la licencia agbalu-community-model-1.0 permite uso personal no comercial, educativo, de investigación y comunitario, pero el uso por empresas, servicios de pago, trabajo para clientes y salidas monetizadas requiere un acuerdo comercial aparte; además se aplican los términos de las dependencias originales.
- El repositorio usa `custom_code`, por lo que la carga requiere `trust_remote_code=True` y revisión del código antes de ejecutarlo en producción.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente publicada.
- El 29,5 % de las palabras de `UD_Kabyle-ADPT` quedan dentro de tokens multi-palabra, de modo que las métricas de exactitud dependen de si se evalúa la segmentación gold o los tokens de superficie.
- Los intervalos de confianza del Elo son amplios (1.534,7 a 3.379,1 para el primer puesto), por lo que la ventaja sobre el segundo clasificado debe interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Masinissa-73M
- Licencia del modelo: https://huggingface.co/agbalu/Masinissa-73M/blob/main/LICENSE-MODEL
- Modelo hermano Masinissa-31M: https://huggingface.co/agbalu/Masinissa-31M
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
