# Firworks/gemma-4-E2B-pro-45L

## Resumen

`Firworks/gemma-4-E2B-pro-45L` es un ajuste fino del modelo multimodal `google/gemma-4-E2B-it` publicado por el usuario Firworks. Se trata de un "Pro Tune" que expande la pila de texto de 35 a 45 capas mediante una tecnica de expansion de bloques que inserta diez capas de lectura de MLP doble-ancho sin anadir coste de cache KV: las nuevas capas reutilizan las KVs compartidas de las capas 13 y 14, de modo que la cache a 2K de contexto se mantiene en 17,99 MB, identica a la del modelo base.

El modelo se entrena sobre datos curados de STEM, matematicas e instrucciones (Gemmafy), e incorpora innovaciones como la inicializacion cero post-RMSNorm, la regularizacion de bucles multi-profundidad simultanea y una fusion de pesos 50/50 entre dos ejecuciones especializadas (ciencias STEM y matematicas/razonamiento nativo). Todo el entrenamiento se realizo en una unica RTX 4090, lo que lo convierte en un ejemplo de ajuste eficiente en hardware de consumo.

Es relevante porque consigue paridad con el modelo oficial superior (`gemma-4-E4B-it`) en GSM8K (75,00% sin thinking, 80,00% con thinking activado) manteniendo una cache KV 2,89 veces menor, y porque conserva intactas las torres de vision y audio del modelo base, ofreciendo un checkpoint 100% compatible con `transformers` sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con expansion de bloques Zero-KV; 45 capas de texto |
| Parametros totales | 6.428.991.008 |
| Parametros activos | no disponible (no es MoE; se reportan +649,7M parametros de texto activos anadidos por la expansion) |
| Longitud de contexto | no disponible (evaluado a 2K de contexto; cache KV de 17,99 MB a 2K) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer multimodal con torres de vision y audio. La modificacion principal es una expansion de bloques que pasa de 35 a 45 capas de texto: las capas 0-14 (con `mlp_inter=6144`) calculan y almacenan la cache KV, mientras que las capas 15-34 usan MLPs doble-ancho (`mlp_inter=12288`) sin proyecciones `k_proj`/`v_proj` y reutilizan las KVs compartidas. El ajuste anade diez capas de lectura de MLP doble-ancho dentro de la cola de comparticion KV (`num_kv_shared_layers` de 20 a 30), manteniendo la cache KV bit a bit identica a la del modelo base de 35 capas.

El entrenamiento combina datos curados de STEM, matematicas e instrucciones con tres tecnicas destacadas: inicializacion cero post-RMSNorm de Gemma 4, regularizacion de bucles multi-profundidad simultanea y una fusion de pesos 50/50 entre dos ejecuciones especializadas (ciencias STEM y matematicas/razonamiento nativo). Las 35 capas originales, las torres de vision y audio y los embeddings se congelaron durante el ajuste. Los pesos exportados se verificaron bit a bit (diferencia 0,0 respecto al runtime de entrenamiento) y cargan de forma nativa en `transformers` mediante `Gemma4ForConditionalGeneration`.

## Capacidades

- Generacion de texto conversacional y razonamiento de tipo STEM y matematicas.
- Modo de razonamiento nativo con etiquetas think (`enable_thinking=True`), con 0/80 bucles de repeticion y 0/80 fugas de pensamiento en GSM8K.
- Procesamiento de imagen y texto (`image-text-to-text`), con torres de vision y audio intactas y congeladas.
- Soporte de plantilla de chat, tool calling y salida JSON estructurada (validado en el Golden Set 11/11).
- Capacidad de rechazo de seguridad (safety refusal) y traduccion, segun el Golden Set.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Razonamiento matematico en produccion: el modelo alcanza 75,00% en GSM8K sin thinking y 80,00% con thinking activado, con un 22,5% de coincidencia estricta, lo que lo hace adecuado para resolver problemas aritmeticos de varios pasos en pipelines automatizados.
- Tutoria STEM automatizada: con 30,21% en GPQA Diamond CoT y 34,38% en RQA-Gen retenido, puede emplearse para generar explicaciones cientificas y preguntas de nivel universitario en ingles.
- Asistentes conversacionales con contexto largo: la cache KV de solo 17,99 MB a 2K permite servir muchas conversaciones concurrentes en una sola GPU, reduciendo el coste de memoria frente a alternativas como `gemma-4-E4B-it` (51,96 MB).
- Pipelines con tool calling y salida estructurada: la validacion 11/11 del Golden Set (chat template, tool calling, JSON estructurado) lo habilita para integraciones con APIs y agentes que requieren respuestas parseables.
- Despliegue en hardware de consumo: al entrenarse en una RTX 4090 y mantener la arquitectura Gemma 4 estandar, puede ejecutarse en GPUs de gama alta para prototipado e investigacion.
- Analisis de documentos con imagen y texto: la conservacion de las torres de vision permite tareas de image-text-to-text como descripcion de figuras cientificas o extraccion de datos de graficos.
- Evaluacion de razonamiento con modo thinking: util para investigacion en tecnicas de razonamiento explicito, dado que el modelo reporta cero fugas de etiquetas think en las pruebas realizadas.

## Benchmarks y rendimiento

Resultados del arnes local sobre RTX 4090 con decodificacion greedy (`temperature=0.0`) y `gBench` v0.6.0:

| Modelo | KV @ 2K | MMLU-Pro STEM (504) | ARC-C (500) | RQA-Gen (64) | GSM8K (80) | GPQA Direct (198) | GPQA CoT (96) | Golden Set |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `google/gemma-4-E2B-it` (35L) | 17,99 MB | 22,22% | 78,80% | 18,75% | 68,75% (5,0%) | 28,28% | 20,83% | 11/11 |
| `Firworks/gemma-4-E2B-pro-40L` | 17,99 MB | 21,83% | 79,00% | 35,94% | 73,75% (10,0%) | 33,33% | 29,17% | 10/11 |
| Parent A: 45L STEM Science | 17,99 MB | 21,23% | 79,20% | 37,50% | 68,75% (21,25%) | 31,31% | 33,33% | 11/11 |
| Parent B: 45L Math + Thinking | 17,99 MB | 22,62% | 79,00% | 34,38% | 71,25% (2,5%) / Think: 77,50% | 28,28% | 29,17% | 11/11 |
| **`gemma-4-E2B-pro-45L`** (NoThink) | 17,99 MB | 22,02% (nll 2,798) | 79,00% | 34,38% | 75,00% (12,5%) | 30,30% | 30,21% | 11/11 |
| **`gemma-4-E2B-pro-45L`** (Thinking ON) | 17,99 MB | — | — | RQA-Think: 15,62% | 80,00% (22,5%, 0 bucles) | — | — | — |
| `google/gemma-4-E4B-it` (42L) | 51,96 MB | 42,46% | 90,40% | 23,44% | 75,00% (3,75%) | 31,82% | 31,25% | — |
| `Nanbeige/Nanbeige4.3-3B` (22L×2) | 352,00 MB | 40,48% | 84,60% | 34,38% | 85,00% (51,25%) | 29,80% | 52,08% | 9/9 |

Los valores entre parentesis en GSM8K son coincidencia estricta; el valor principal es extraccion flexible. El modo thinking uso `--thinking --max-output-tokens 1024` y el modo sin thinking el limite oficial de 256 tokens de `lm-eval`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 6.428.991.008 parametros, en fp16 requeriria aproximadamente 12,9 GB de pesos, y en cuantizaciones de 8 o 4 bits se reduciria de forma proporcional (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: el autor entreno en una unica RTX 4090; para inferencia en fp16 se recomienda al menos una GPU de 16-24 GB (RTX 4090, A100, H100). No hay datos oficiales de despliegue en A100/H100.
- Cabe en GPU de consumo: si, segun el autor el ajuste se realizo en una RTX 4090; la inferencia en fp16 cabe ajustadamente en 24 GB.
- Opciones de despliegue: carga nativa en `transformers` sin parches (`Gemma4ForConditionalGeneration`); el autor uso un servidor PyTorch HF en su arnes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en el arnes del autor, GSM8K tardo 5,1 minutos y GPQA CoT 6,3 minutos, frente a 39,3 y 61,3 minutos respectivamente para `Nanbeige4.3-3B` (7,7-9,7 veces mas lento). No se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Contexto KV @ 2K | GSM8K | GPQA CoT | Licencia | Multimodal |
|---|---|---|---|---|---|---|---|
| `gemma-4-E2B-pro-45L` | 6,43B | 45 | 17,99 MB | 75,00% / 80,00% (Think) | 30,21% | gemma | Si (vision + audio) |
| `google/gemma-4-E2B-it` | no disponible | 35 | 17,99 MB | 68,75% | 20,83% | gemma | Si |
| `google/gemma-4-E4B-it` | no disponible | 42 | 51,96 MB | 75,00% | 31,25% | gemma | Si |
| `Nanbeige/Nanbeige4.3-3B` | 4,17B (3,15B no-embedding) | 22×2 | 352,00 MB | 85,00% | 52,08% | no disponible | No (solo texto) |

Frente a `gemma-4-E4B-it`, el modelo iguala GSM8K con una cache KV 2,89 veces menor, aunque queda por debajo en MMLU-Pro STEM (22,02% frente a 42,46%) y ARC-C (79,00% frente a 90,40%). Frente a `Nanbeige4.3-3B`, mantiene paridad en RQA-Gen y supera ligeramente en GPQA Direct, pero queda por debajo en GSM8K y GPQA CoT, a cambio de una cache KV 19,6 veces menor y una velocidad mucho mayor.

## Limitaciones y advertencias

- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Sesgos: no se documentan sesgos especificos, pero al derivar de Gemma 4 hereda los del modelo base, no evaluados en la model card.
- Alucinacion: no se reportan metricas de factualidad; el rendimiento en MMLU-Pro STEM (22,02%) es bajo en terminos absolutos, lo que sugiere conocimiento factual limitado fuera de los dominios entrenados.
- Contexto: la longitud maxima de contexto no se especifica; las evaluaciones se realizaron a 2K y el modo thinking uso hasta 1024 tokens de salida.
- Licencia: licencia Gemma, con las restricciones de uso comercial que impone dicho acuerdo; debe revisarse antes de un despliegue en produccion.
- Madurez: modelo con 39 descargas y 0 likes, publicado en diciembre de 2026; los benchmarks proceden del propio autor en un arnes local, no de una evaluacion independiente.
- Tecnicas no estandar: la expansion de bloques y la fusion de pesos son innovaciones del autor; la compatibilidad con herramientas de inferencia optimizadas (vLLM, llama.cpp) no esta verificada.
- El modo thinking puede degradar el rendimiento en algunas tareas (RQA-Think 15,62% frente a 34,38% sin thinking).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Firworks/gemma-4-E2B-pro-45L
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Variante de 40 capas: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- Modelo de referencia looped: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
