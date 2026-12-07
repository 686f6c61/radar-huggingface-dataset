# lCREEl/idiolect-asr-0.6b-global-v0.5-8bit

## Resumen

Idiolect-ASR 0.6B Global v0.5 (8-bit MLX) es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por el usuario lCREEl, obtenido mediante un ajuste fino con LoRA sobre el modelo base `mlx-community/Qwen3-ASR-0.6B-bf16` de la familia Qwen3-ASR. El modelo está empaquetado para la librería mlx-audio, lo que lo orienta a inferencia en hardware Apple Silicon, y se distribuye cuantizado a 8 bits en formato safetensors con un tamaño de repositorio de 1,0 GB.

El problema que aborda es la transcripción de voz real con disfluencias: el modelo es capaz de eliminar muletillas, autocorrecciones y falsos arranques durante la propia decodificación ASR (modo `clean`), además de aplicar un sesgo de vocabulario bidireccional (`vocab=`) que respeta la preferencia de escritura del usuario (por ejemplo, latino frente a hangul o katakana) para términos técnicos. Cubre cuatro idiomas: coreano, inglés, japonés y chino.

Su relevancia radica en que integra limpieza de habla espontánea y sesgo de vocabulario en una sola pasada, algo que habitualmente requiere un pipeline de ASR más un post-procesado con un LLM aparte. Con 782.426.112 parámetros reales según los safetensors, se posiciona como un modelo compacto orientado a despliegue local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Speech-LLM basada en Qwen3-ASR (transformer, fine-tune con LoRA r=24 fusionado) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit (959,6 MB); el modelo base está en bf16 |
| Idiomas soportados | coreano (ko), inglés (en), japonés (ja), chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx-audio |
| Modelo base | mlx-community/Qwen3-ASR-0.6B-bf16 |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un Speech-LLM que combina un codificador de audio con un decoder de lenguaje para realizar transcripción en una sola pasada. Sobre esa base se aplicó un ajuste fino con LoRA de rango 24, posteriormente fusionado en los pesos y cuantizado a 8 bits para MLX. El conjunto de entrenamiento consta de 14.197 muestras balanceadas: 10.700 de habla humana real y 3.497 orientadas a disfluencias, autocorrecciones, normalización de texto inversa (ITN) y sesgo de vocabulario, repartidas entre coreano, inglés, japonés y chino.

El entrenamiento incorpora un 50 % de aumento de datos con variaciones de velocidad, ruido y amortiguación (muffle), junto con anclas de habla real procedentes de KsponSpeech, Zeroth, DisfluencySpeech, FLEURS, Common Voice 17.0 y AISHELL-1. La innovación principal es doble: por un lado, la limpieza de muletillas y autocorrecciones se realiza durante la propia decodificación ASR (modo `clean`), sin etapa posterior; por otro, el sesgo de vocabulario `vocab=` es bidireccional y respeta la escritura preferida por el usuario para términos técnicos, con una tasa de acierto reportada del 90-100 % en vocabulario no visto y sin alucinaciones por distractores.

## Capacidades

- Transcripción ASR multilingüe en una sola pasada para coreano, inglés, japonés y chino.
- Limpieza integrada de disfluencias (`mode=clean`): elimina muletillas, repeticiones y autocorrecciones durante la decodificación.
- Sesgo de vocabulario bidireccional (`vocab=`): adapta la transcripción de términos técnicos a la grafía preferida por el usuario (latina, hangul, katakana, etc.).
- Robustez ante habla real con ruido, cambios de velocidad y audio amortiguado, gracias al aumento de datos del entrenamiento.
- Normalización de texto inversa (ITN) entrenada explícitamente en el conjunto de datos.
- Inferencia optimizada para Apple Silicon mediante MLX y la librería mlx-audio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo especializado en ASR).
- Capacidades de visión o audio generativo: no disponible.

## Casos de uso

- Transcripción de reuniones y entrevistas con habla espontánea: el modo `clean` elimina muletillas y falsos arranques en la propia decodificación, lo que reduce el post-procesado necesario antes de publicar actas o subtítulos.
- Subtitulado multilingüe para contenido en coreano, inglés, japonés y chino: un único modelo cubre las cuatro lenguas del catálogo, simplificando el pipeline frente a soluciones por idioma.
- Dictado técnico con vocabulario controlado: el parámetro `vocab=` permite fijar la grafía de términos como nombres de herramientas o productos, evitando transcripciones inconsistentes entre idiomas.
- Atención al cliente y análisis de llamadas: la limpieza de disfluencias mejora la calidad del texto que alimenta etapas posteriores de análisis de sentimiento o extracción de entidades.
- Investigación lingüística sobre habla espontánea: el modelo está entrenado con corpus de disfluencias (DisfluencySpeech, KsponSpeech, Zeroth), lo que lo hace adecuado para estudiar fenómenos de reparación y reformulación en conversación real.
- Prototipado local en Mac: al estar cuantizado a 8 bits para MLX con 959,6 MB, permite experimentar con ASR multilingüe en un portátil Apple Silicon sin infraestructura GPU dedicada.
- Preprocesado de corpus de audio para entrenamiento de otros modelos: la transcripción limpia y con vocabulario sesgado facilita generar etiquetas de alta calidad en coreano, inglés, japonés y chino.

## Benchmarks y rendimiento

Resultados de la evaluación held-out publicados por el autor, comparando el Qwen3-ASR 0.6B original con la versión v0.5-global (las métricas de error son menores cuando el valor es más bajo; los porcentajes de vocabulario indican tasa de acierto):

| Split de evaluacion | Stock 0.6B | v0.5-global |
|---|---|---|
| KO `zeroth_ko_anchor` (real) | 0,0295 | 0,0283 |
| KO `ksponspeech_ko` (real) | 0,2740 | 0,1818 |
| KO `koen_unseen_vocab_en` | 3/10 (30 %) | 9/10 (90 %) |
| KO `koen_unseen_vocab_ko` | 6/10 (60 %) | 9/10 (90 %) |
| KO `koen_unseen_multi` | 2/5 (40 %) | 5/5 (100 %) |
| EN `disfluency_en` (real) | 0,1457 (55 % filler) | 0,0414 (0 % filler) |
| EN `en_fleurs_real_eval` (real) | 0,0541 | 0,0493 |
| JA `ja_fleurs_real_eval` (real) | 0,1091 | 0,0723 |
| JA `ja_vocab_en` / `ja_vocab_kata` | 75 % / 75 % | 100 % / 100 % |
| ZH `zh_fleurs_real_eval` (real) | 0,0676 | 0,0389 |
| ZH `zh_aishell_real_eval` (real) | 0,0084 | 0,0084 |
| ZH `zh_vocab_en` | 100 % | 100 % |

## Requisitos de hardware

- VRAM/unificación de memoria estimada: alrededor de 1 GB para los pesos en 8 bits, más el espacio de trabajo del codificador de audio y el decoder; en la práctica, unos pocos GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; el modelo está empaquetado para mlx-audio.
- GPU NVIDIA (A100, H100, RTX 4090): no es el entorno soportado por este artefacto; requeriría conversión a otro runtime.
- Cabe en GPU de consumo: sí, en el ecosistema Apple Silicon; para GPUs discretas no se distribuye un formato compatible en este repositorio.
- Opciones de despliegue: mlx-audio (librería principal); vLLM, llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idiolect-ASR 0.6B Global v0.5 (8-bit MLX) | 782.426.112 | ko, en, ja, zh | ASR con limpieza de disfluencias y sesgo de vocabulario | no disponible | Hugging Face, formato MLX |
| Qwen3-ASR-0.6B (base, bf16) | ~0,6 B | multilingüe (no detallado) | ASR generalista | no disponible | Hugging Face (mlx-community) |
| Whisper large-v3 | ~1,55 B | multilingüe amplio | ASR generalista | MIT (según versión) | Hugging Face, múltiples runtimes |
| Whisper small | ~244 M | multilingüe amplio | ASR generalista | MIT (según versión) | Hugging Face, múltiples runtimes |

La comparación con Whisper se ofrece como referencia de categoría; no se dispone de resultados de benchmarks cruzados entre ambos en la información proporcionada, por lo que no se pueden establecer conclusiones de rendimiento relativas.

## Limitaciones y advertencias

- Cobertura lingüística limitada a coreano, inglés, japonés y chino; no se ha entrenado para otros idiomas.
- La licencia no está declarada en la información disponible, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de integrarlo en producción.
- El modelo es un ajuste fino comunitario con 0 descargas y 0 likes en el momento de la ficha, sin revisión por pares ni validación externa de los benchmarks reportados.
- Los benchmarks proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.
- El artefacto está empaquetado para MLX y Apple Silicon; no se distribuyen pesos GGUF ni safetensors estándar para GPUs NVIDIA, lo que limita el despliegue en servidores convencionales.
- Riesgo de alucinación en audio de baja calidad o con fuerte ruido de fondo, pese al aumento de datos con ruido y amortiguación.
- El sesgo de vocabulario `vocab=` puede introducir términos no presentes en el audio si se configura de forma agresiva; el autor reporta ausencia de alucinaciones por distractores, pero no se detalla la metodología de esa medición.
- No se especifica la longitud máxima de audio ni la ventana de contexto, lo que dificulta planificar el troceado de grabaciones largas.
- Al ser un modelo de 0,6 B, su capacidad para dominios muy especializados (jerga médica, legal) es previsiblemente inferior a la de modelos ASR de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lCREEl/idiolect-asr-0.6b-global-v0.5-8bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-ASR-0.6B-bf16
- Librería mlx-audio: no disponible en la información proporcionada
- Paper, blog o demo del autor: no disponible en la información proporcionada
