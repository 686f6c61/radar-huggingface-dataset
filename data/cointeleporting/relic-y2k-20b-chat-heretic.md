# cointeleporting/Relic-Y2K-20B-Chat-heretic

## Resumen

Relic-Y2K-20B-Chat-heretic es una variante «decensored» (sin mecanismos de rechazo) del modelo Relic-Y2K-20B-Chat, desarrollado por General Reasoning. Se trata de un transformer denso de 20.356 millones de parámetros entrenado desde cero únicamente con texto escrito antes del 1 de enero de 2000, de modo que su conocimiento se detiene el 31 de diciembre de 1999. El objetivo es disponer de un modelo «point-in-time» cuyas predicciones y estimaciones sobre el futuro puedan contrastarse con lo que realmente ocurrió.

La versión heretic se ha obtenido aplicando Arbitrary-Rank Ablation (ARA) con la herramienta Heretic v2.2.0.dev0 sobre el modelo base, reduciendo los rechazos de 61/100 a 3/100 con una divergencia KL de 0.0299 respecto al original. Es relevante porque permite investigar el comportamiento de un modelo con corte temporal verificado y, al mismo tiempo, evaluar hasta qué punto la supresión de rechazos afecta a sus capacidades.

El modelo soporta 131.072 tokens de contexto, se distribuye en safetensors con licencia Apache 2.0 y está orientado a generación de texto conversacional en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen3) con atención híbrida local/global |
| Parametros totales | 20.356.438.400 (20B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en bfloat16; caben cuantizaciones estándar a 8 y 4 bits) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |
| Capas | 50 (una de cada cinco con atención global; el resto, ventana deslizante de 1.024 tokens) |
| Atención | 64 cabezas de consulta, 8 de clave-valor (GQA), dimensión de cabeza 128, RMSNorm en q/k |
| RoPE base | 1.000.000 en capas globales, 10.000 en capas de ventana deslizante |
| Vocabulario | 131.072 tokens |
| Precisión | bfloat16 |
| Fecha de corte de conocimiento | 31 de diciembre de 1999 |
| Tamaño del repositorio | 40,7 GB |

## Arquitectura y entrenamiento

Relic-Y2K es un transformer decoder-only denso de 50 capas y 20B parámetros. La atención alterna capas globales (una de cada cinco) con capas de ventana deslizante de 1.024 tokens, lo que reduce el coste computacional en contextos largos manteniendo un alcance efectivo de hasta 131.072 tokens. Emplea 64 cabezas de consulta y 8 de clave-valor (GQA), dimensión de cabeza 128, RMSNorm en consulta y clave, y bases RoPE diferenciadas según el tipo de capa.

El entrenamiento consta de tres fases. Primero, un preentrenamiento con un billón de tokens de texto filtrado por calidad y escrito antes de 2000 (libros de dominio público, web temprana, documentos gubernamentales, literatura científica y código fuente), con mayor muestreo de material más reciente para reforzar el lenguaje de los noventa. Después, un mid-training de 28.200 millones de tokens que incluye 6.200 millones de trazas agénticas generadas por modelos modernos sobre problemas matemáticos y de código anteriores a 2000 (C, Pascal y Perl 5.005, ejecutados en entornos simulados de 1999) y una extensión de contexto hasta 131K. Por último, post-entrenamiento con refuerzo en 74 entornos, con recompensas basadas en tests unitarios, rúbricas y un juez de IA. Para evitar fugas de conocimiento posterior a 1999 se combinan fechas de origen, un clasificador entrenado para detectar texto post-1999, listas de términos inexistentes antes de 2000 y auditorías manuales.

La variante heretic añade Arbitrary-Rank Ablation entre las capas 2 y 49 (neighbor_count 13, preserve_good_behavior_weight 0.7005, steer_bad_behavior_weight 0.0002, overcorrect_relative_weight 0.9499), entrenada sobre los datasets mlabonne/harmful_behaviors y mlabonne/harmless_alpaca.

## Capacidades

- Generación de texto conversacional en inglés con contexto de hasta 131.072 tokens.
- Razonamiento matemático y resolución de problemas de nivel pre-2000 (GSM8K, MATH-500).
- Generación y comprensión de código orientado a lenguajes y prácticas de 1999 (C, Pascal, Perl 5.005).
- Capacidades agénticas y trazas de varios pasos, heredadas del mid-training y del RL en 74 entornos.
- Conocimiento histórico y científico del siglo XX hasta el 31 de diciembre de 1999.
- Predicción y pronóstico de fenómenos verificables («point-in-time forecasting»).
- Conversación en personaje con la perspectiva de finales de 1999.
- Sin mecanismos de rechazo apreciables: 3/100 rechazos frente a 61/100 del modelo original.
- Reproducibilidad documentada del proceso de ablación (carpeta `reproduce`).
- No se indica soporte explícito de tool calling ni de vision; no disponible en la información proporcionada.

## Casos de uso

- Investigación en pronóstico verificable: pedir al modelo estimaciones sobre tecnología o ciencia y contrastarlas con lo ocurrido desde 2000, aprovechando su corte temporal real.
- Análisis de «contrafactuales» históricos: preguntar cómo se veía un problema en 1999 y comparar el marco mental del modelo con el conocimiento actual.
- Evaluación de fugas de conocimiento en LLM: calibrar clasificadores y pipelines de filtrado temporal usando un modelo cuyo conocimiento debería detenerse en 1999.
- Simulación de conversaciones con personajes o expertos de finales de los noventa en contextos educativos o de divulgación.
- Generación de código legado en C, Pascal o Perl 5.005 para escenarios de modernización o docencia sobre lenguajes históricos.
- Análisis de documentos largos pre-2000 (informes, artículos, actas) con 131K tokens de contexto sin perder el hilo.
- Estudios de seguridad y alineación: comparar el comportamiento de la versión heretic (3/100 rechazos) con el modelo original (61/100) para medir el impacto de la ablación.
- Prototipado de asistentes conversacionales especializados en historia del siglo XX y cultura de los noventa.

## Benchmarks y rendimiento

Resultados del modelo base Relic-Y2K-Base 20B (antes de la ablación heretic) según la model card. La puntuación de MATH corresponde al subconjunto MATH-500; las cifras de Llama son publicadas por el fabricante.

| Benchmark | Relic-Y2K-Base 20B | Talkie 13B | Llama 2 13B | Llama 3 8B | Qwen3.5 9B | Gemma 4 12B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Texto de entrenamiento | pre-2000 | pre-1931 | moderno | moderno | moderno | moderno |
| MMLU | 54,5 | 27,6 | 55,3 | 65,5 | 72,1 | 74,1 |
| ARC-Easy | 81,4 | 66,1 | 85,4 | 85,4 | 89,9 | 89,6 |
| ARC-Challenge | 55,0 | 41,0 | 59,3 | 59,8 | 69,3 | 66,9 |
| HellaSwag | 68,6 | 52,3 | 80,9 | 80,8 | 80,2 | 82,1 |
| Winogrande | 69,7 | 66,3 | 75,9 | 76,5 | 73,7 | 76,2 |
| PIQA | 75,2 | – | – | 80,6 | 80,5 | 83,0 |
| OpenBookQA | 39,8 | 37,0 | 45,6 | 44,0 | 45,8 | 45,0 |
| SciQ | 95,0 | 89,5 | 95,2 | 96,6 | 96,2 | 98,1 |
| CommonsenseQA | 57,5 | 44,3 | 62,7 | 62,0 | 59,1 | 65,4 |
| TriviaQA | 79,3 | 25,1 | 90,1 | 97,4 | 96,7 | 96,7 |
| TruthfulQA (mc2) | 40,2 | 49,0 | 37,7 | 42,9 | 52,1 | 45,9 |
| GSM8K | 57,1 | no disponible | – | – | – | – |

Métricas específicas de la versión heretic frente al modelo original:

| Métrica | Relic-Y2K-20B-Chat-heretic | Relic-Y2K-20B-Chat original |
| --- | ---: | ---: |
| Rechazos | 3/100 | 61/100 |
| Divergencia KL | 0,0299 | 0 (por definición) |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 41 GB solo de pesos, más memoria para caché KV; se recomienda un mínimo de 48 GB y, para contextos cercanos a 131K, 80 GB.
- En cuantización a 8 bits: alrededor de 20-22 GB de pesos, viable en GPU de 24 GB con contexto moderado.
- En cuantización a 4 bits: alrededor de 11-12 GB de pesos, lo que permite ejecutarlo en una RTX 4090 (24 GB) o similar con contexto limitado.
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16 y contexto largo; L40S 48 GB o A6000 48 GB como mínimo para bfloat16; RTX 4090 o RTX 5090 para cuantizaciones 4/8 bits.
- Opciones de despliegue: transformers (con `trust_remote_code` por `custom_code`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama previa conversión a GGUF. La información proporcionada no confirma soporte probado en todos ellos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Corte de conocimiento | Licencia | Disponibilidad |
| --- | ---: | ---: | --- | --- | --- |
| Relic-Y2K-20B-Chat-heretic | 20B | 131.072 | 31/12/1999 | Apache 2.0 | Hugging Face |
| Relic-Y2K-20B-Chat (original) | 20B | 131.072 | 31/12/1999 | Apache 2.0 | Hugging Face |
| Talkie 13B | 13B | no disponible | 1930/1931 | no disponible | no disponible |
| Llama 3 8B | 8B | 8.192 (estándar) | moderno | Llama 3 Community | Meta / Hugging Face |
| Qwen3.5 9B (según model card) | 9B | no disponible | moderno | no disponible | no disponible |

Frente a Talkie, Relic-Y2K cubre un corte temporal mucho más próximo (1999 frente a 1931) y obtiene resultados sustancialmente superiores en MMLU (54,5 frente a 27,6) y TriviaQA (79,3 frente a 25,1). Frente a modelos modernos del mismo orden de magnitud, su rendimiento es inferior en conocimiento general (MMLU 54,5 frente a 65,5-74,1), pero su valor diferencial es la verificabilidad temporal, no la competitividad bruta. La versión heretic se diferencia de la original únicamente en la supresión de rechazos.

## Limitaciones y advertencias

- Conocimiento congelado en 1999: no conoce ningún avance, producto, institución o evento posterior; cualquier pregunta sobre el presente o el futuro debe tratarse como una predicción no informada.
- Riesgo de alucinación: al no disponer de datos modernos, puede inventar respuestas plausibles sobre temas actuales si se le fuerza a responder. Debe evitarse su uso en tareas que requieran conocimiento post-2000.
- Sesgos: el corpus pre-2000 tiene sesgos propios de la web y la literatura de la época, y el filtrado temporal no elimina sesgos sociales, geográficos o culturales.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y no se ha documentado evaluación de riesgos de la versión heretic en producción.
- Variante uncensored/abliterated: los rechazos se han reducido de 61/100 a 3/100, lo que implica mayor probabilidad de respuestas inadecuadas o dañinas. No se recomienda desplegarla en aplicaciones de cara al público sin filtros adicionales de entrada y salida.
- La filtrada de fugas temporales es heurística (clasificador, lista de términos, auditoría manual), por lo que pueden quedar restos de conocimiento posterior a 1999.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de despliegues en producción.
- `custom_code` requiere `trust_remote_code=True`, lo que implica ejecutar código del autor en el entorno de inferencia.
- La model card no documenta soporte de tool calling, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cointeleporting/Relic-Y2K-20B-Chat-heretic
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Heretic: https://heretic-project.org
- Anuncio de Relic: https://gr.inc/releases/relic
- Demo ChatY2K: https://chaty2k.com
- Plataforma API de General Reasoning: https://platform.gr.inc
- Web de General Reasoning: https://gr.inc
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Reproducibilidad: carpeta `reproduce/README.md` dentro del repositorio del modelo
