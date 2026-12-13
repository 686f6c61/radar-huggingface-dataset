# ahmadrrrtx/xrfm-native-25m

## Resumen

XRFM Native 25M es un modelo de lenguaje de tipo decoder-only desarrollado por M. Ahmad (RRRTX Labs, handle `ahmadrrrtx`) y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un transformer de 25,2 millones de parámetros entrenado desde inicialización aleatoria, sin cargar pesos preentrenados de terceros, sobre un corpus multilingüe propio (`ahmadrrrtx/xrfm-native-shards-v1`) que cubre inglés, urdu (tanto en escritura persoárabe como romanizada), árabe, hindi, español, francés y código.

El modelo se posiciona explícitamente como una herramienta de investigación para estudiar arquitecturas, tokenizadores y reproducibilidad de checkpoints, no como un asistente de producción. Su interés radica en la transparencia del linaje (todo el entrenamiento es reproducible desde el repositorio del autor), en el uso de un tokenizador byte-level BPE de 32.768 entradas con protección de escritura, y en la publicación de métricas de bits-per-byte por dominio que permiten evaluar la fertilidad del tokenizador en lenguas con distintos alfabetos.

Con 8 capas, dimensión oculta de 384 y una ventana de contexto de 2.048 tokens, el modelo es deliberadamente pequeño: procesó 58.982.400 tokens en 900 pasos sobre una o dos NVIDIA Tesla T4, con una pérdida final de entrenamiento de 5,3325. Es relevante ahora como referencia abierta para experimentos de scaling a pequeña escala y para estudiar cómo se comporta un transformer multilingüe de bajo presupuesto computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `XRFMModel`: transformer decoder-only con grouped-query attention, RoPE, RMSNorm y SwiGLU |
| Parametros totales | 25.200.000 (pesos atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`max_seq_len=2048`) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, ur (persoárabe y romanizado), ar, hi, es, fr, más código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería PyTorch) |

Parámetros de configuración adicionales: `d_model=384`, `n_layers=8`, `n_heads=6`, `n_kv_heads=2`, `d_ff=1024`, `rope_theta=100000`, vocabulario de 32.768 entradas. Tokenizador T4 (Script-Protected Byte-Level BPE, `tokenizer_32k_multilingual.json`). Tamaño del repositorio: 0,1 GB.

## Arquitectura y entrenamiento

XRFM Native 25M es un transformer decoder-only con atención de consultas agrupadas (GQA), codificación posicional rotatoria (RoPE con `rope_theta=100000`), normalización RMSNorm y activación SwiGLU. La configuración es compacta: 8 capas, 6 cabezas de atención y 2 cabezas de clave-valor, con dimensión de feed-forward de 1.024. Los pesos de embedding y de salida están atados, lo que explica el total de 25,2 millones de parámetros. El tokenizador es un byte-level BPE de 32.768 entradas con protección de escritura por script, diseñado para no fragmentar alfabetos no latinos (urdu, árabe, hindi) en secuencias excesivamente largas de bytes.

El entrenamiento partió de inicialización aleatoria y aplicó modelado de lenguaje causal sobre secuencias de 2.048 tokens con etiquetas de siguiente token, usando la configuración `config/native-25m.yaml`. El dataset contiene 20.080.975 tokens únicos preparados (19.613.696 de entrenamiento y 467.279 de validación); la cifra de 58.982.400 tokens procesados corresponde a pasadas repetidas sobre el corpus. Se ejecutó en una o dos NVIDIA Tesla T4 durante 1.572,03 segundos, con un pico de VRAM de 3.865,93 MB, sobre PyTorch 2.11.0+cu130. El autor documenta una prueba de reanudación exacta: la pérdida final ininterrumpida (10,359375) coincide con la de la ejecución reanudada y la diferencia máxima de pesos es 0,0. No se menciona RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto autoregresiva en seis idiomas (inglés, urdu en persoárabe y romanizado, árabe, hindi, español y francés) y en código.
- Modelado de lenguaje multilingüe a pequeña escala, útil para medir fertilidad de tokenizador y perplejidad por dominio.
- Generación de código a nivel de continuación de texto (no como asistente de programación).
- Manejo de escritura romanizada del urdu (`ur-Latn`), una variedad poco cubierta por modelos pequeños.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento, etiquetas think, visión ni audio.
- No está ajustado por instrucciones: no mantiene formato de chat ni sigue instrucciones de sistema de forma fiable.

## Casos de uso

- Investigación de arquitecturas decoder-only a pequeña escala: sirve como punto de partida reproducible para estudiar el efecto de GQA, RoPE y SwiGLU en modelos de menos de 30M de parámetros, ya que el repositorio incluye configuración y scripts de entrenamiento.
- Estudios de fertilidad de tokenizadores multilingües: las métricas de bits-per-byte por dominio (en, code, ur, ur-Latn, ar, hi, es, fr) permiten comparar el tokenizador T4 frente a alternativas en lenguas con alfabetos distintos.
- Experimentos de reproducibilidad y checkpointing: la prueba de reanudación exacta documentada (diferencia máxima de pesos 0,0) lo convierte en un caso de referencia para validar pipelines de entrenamiento distribuido.
- Generación de texto exploratoria en urdu romanizado: puede usarse para prototipar tareas de normalización o análisis de esta variedad, siempre con revisión humana.
- Evaluación comparativa de modelos pequeños en español y francés: sus valores de BPB (2,1618 y 2,1611 en validación) permiten situar la dificultad relativa de estos dominios frente al inglés (1,8152).
- Docencia y formación: adecuado para demostrar el ciclo completo de entrenamiento de un transformer desde cero en hardware de consumo o GPUs de gama baja (T4), con telemetría publicada.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). La evaluación disponible es de bits-per-byte (BPB) sobre validación por dominio; menor es mejor. El autor advierte que el BPB mide ajuste de compresión y no demuestra capacidad de programación, seguimiento de instrucciones ni precisión factual.

| Dominio | Paso 0 (init aleatoria) | Paso 900 | Δ BPB |
|---|---:|---:|---:|
| en | 3,4651 | 1,8152 | -1,6499 |
| code | 4,0011 | 0,9966 | -3,0045 |
| ur | 2,6101 | 1,3674 | -1,2427 |
| ur-Latn | 3,6980 | 1,8102 | -1,8878 |
| ar | 2,7293 | 1,5708 | -1,1585 |
| hi | 1,8358 | 0,9211 | -0,9147 |
| es | 4,0700 | 2,1618 | -1,9082 |
| fr | 4,0781 | 2,1611 | -1,9170 |

Pérdida final de entrenamiento: 5,3325. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (25,2M parámetros × 4 bytes ≈ 100 MB de pesos, más activaciones y caché KV). El entrenamiento documentado usó 3.865,93 MB de pico en una o dos T4.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrenó en NVIDIA Tesla T4. Cabe holgadamente en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF la ruta más directa es `transformers`/PyTorch con los safetensors del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño, la latencia por token en GPU de consumo sería del orden de milisegundos, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| XRFM Native 25M | 25,2M | 2.048 | en, ur, ar, hi, es, fr, code | Apache-2.0 | Entrenado desde cero, sin instrucciones |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | principalmente en, code | Apache-2.0 | Mayor escala, ajustado por instrucciones en variantes |
| Qwen2.5-0.5B | 494M | 32.768 | multilingüe amplio | Apache-2.0 | Muy superior en capacidad y contexto |
| TinyLlama-1.1B | 1,1B | 2.048 | en, code | Apache-2.0 | Entrenado con 3T tokens, no comparable en escala |

La comparación debe interpretarse con cautela: XRFM Native 25M es un orden de magnitud menor que las alternativas citadas y no está ajustado por instrucciones. Los datos de rendimiento de los modelos comparables no se han verificado en esta ficha; se indican solo como referencia de categoría.

## Limitaciones y advertencias

- Modelo pequeño (25,2M) entrenado con un corpus limitado: puede producir texto fluido pero incorrecto y alucinar con facilidad.
- Sin ajuste por instrucciones ni alineamiento de seguridad: no es apto como asistente de chat, agente de código ni soporte a decisiones.
- No realiza revisión de código ni remediación de vulnerabilidades de forma fiable, pese a incluir código en el entrenamiento.
- Riesgo de reproducir estereotipos y sesgos presentes en el corpus web/código de origen.
- Contexto limitado a 2.048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Cobertura desigual por idioma: el BPB de español y francés (≈2,16) es notablemente peor que el de inglés (1,82) e hindi (0,92), lo que sugiere menor calidad relativa en esas lenguas.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero el autor declara explícitamente fuera de alcance el despliegue público sin moderación y los dominios de alto riesgo (médico, legal, financiero).
- Sin datos publicados de benchmarks estándar ni de latencia/throughput en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/ahmadrrrtx/xrfm-native-25m)
- [Repositorio del proyecto](https://github.com/ahmadrrrtx/xrf-foundation-model)
- [Sitio web oficial](https://ahmadrrrtx.github.io/xr-foundation-model/)
- [Registro del torneo de tokenizadores](https://github.com/ahmadrrrtx/xrf-foundation-model/blob/main/docs/experiments/tokenizer_tournament_v1.json)
- [Auditoría de modelo y dataset](https://github.com/ahmadrrrtx/xrf-foundation-model/blob/main/docs/release/MODEL_AND_DATASET_AUDIT.md)
- Dataset de entrenamiento: `ahmadrrrtx/xrfm-native-shards-v1` (revisión `1652affcb1e95455a6af27b72ab424116bb9884f`)
