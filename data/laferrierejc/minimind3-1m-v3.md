# LaferriereJC/minimind3-1m-v3

## Resumen

MiniMind-3 1M v3 es un modelo de lenguaje causal de escala experimental (1.084.749 parámetros) desarrollado por el usuario LaferriereJC y publicado en Hugging Face bajo licencia Apache 2.0. Se enmarca en la familia MiniMind-3 y explora técnicas de entrenamiento poco habituales en modelos pequeños: transformadores con bucles (looped transformer), crecimiento de red mediante Net2Net y una arquitectura con atención sin codificación posicional (Global NoPE). Su propósito no es la producción, sino la investigación sobre currículos de entrenamiento, destilación y eficiencia extrema de parámetros.

El modelo emplea una arquitectura `d_model=152`, 3 capas núcleo, vocabulario de 1.000 tokens, activación ReLU², compuerta de atención sigmoide, un `loop_gate` externo y predicción multi-token (MTP t+2). Se entrenó en tres etapas de escalado (64K, 256K y 1M de tokens) con un currículo que incluye datasets como TinyStories, Cosmopedia, OpenWebMath, FineWeb-Edu, MiniPile y datos de instrucción como SNLI, DocNLI y FLAN. Posteriormente recibió un ajuste supervisado (SFT) con profundidad estocástica `Uniform(2..6)`.

Su relevancia es metodológica: documenta un pipeline completo de Net2Net con KDE de cópula 3D, deduplicación MMR mediante embeddings y un scheduler de bloques (`SchoolDayScheduler`), todo sobre un modelo que cabe en cualquier GPU de consumo. Es un caso de estudio para quienes investigan entrenamiento eficiente, no una herramienta lista para aplicaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniMind-3: transformer causal con bucles (looped-transformer), Global NoPE, ReLU², compuerta de atención sigmoide, `loop_gate` externo, MTP t+2 |
| Parametros totales | 1.084.749 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado, `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura MiniMind-3 combina un transformador causal de 3 capas núcleo con `d_model=152` y un vocabulario de 1.000 tokens. Incorpora Global NoPE (sin codificación posicional explícita), activación ReLU², una compuerta de atención sigmoide y un `loop_gate` externo que controla la profundidad efectiva mediante bucles. Añade predicción multi-token (`MTP t+2`) y un embedding de paso de bucle (`loop_step_emb[2..5]`). El ajuste supervisado aplica profundidad estocástica `Uniform(2..6)` sobre el número de iteraciones del bucle.

El entrenamiento sigue una escalera de tres fases: 64K tokens con 50 TPP y `lr=5e-4`, 256K con 50 TPP y `lr=7e-4`, y 1M con 200 TPP y `lr=7e-4`, usando crecimiento Net2Net con KDE de cópula 3D, `SchoolDayScheduler(block_size=2)` y deduplicación MMR con `embeddinggemma-2:270m` (`dedup_cos=0.92`). Los datos incluyen TinyStories, Cosmopedia, OpenWebMath, libros de programación destilados topológicamente, FineWeb-Edu, MiniPile, Wikitext, SNLI, DocNLI, FLAN CoT y 50k citas reducidas. El SFT se realizó sobre `sft_four_lane_condensed_6sent.jsonl` (8.583 filas de hasta 6 frases) con `target_nll=3.7077` y EOS en 8/8 casos (100%).

## Capacidades

- Generación de texto causal en inglés, orientada a frases cortas (hasta 6 frases en el corpus de SFT).
- Razonamiento de cadena de pensamiento declarativo, heredado de los datos FLAN CoT.
- Generación de prosa narrativa simple, por influencia de TinyStories.
- Resolución de problemas matemáticos básicos, por el corpus OpenWebMath.
- Generación de fragmentos de código y texto técnico, por los libros de programación destilados.
- Inferencia con profundidad variable (2 a 6 iteraciones de bucle) gracias al `loop_gate`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: modo de bucle adaptativo y predicción multi-token; sin visión ni audio.

## Casos de uso

- Investigación sobre looped transformers: el modelo sirve como banco de pruebas para estudiar cómo afecta el número de iteraciones del bucle (`loop_step_emb[2..5]`) a la perplejidad, con un coste computacional trivial.
- Estudio de Net2Net y crecimiento de red: permite reproducir la escalera 64K→256K→1M y analizar la transferencia de pesos entre etapas con KDE de cópula 3D.
- Experimentos de currículo de datos: su pipeline documentado (SchoolDayScheduler, deduplicación MMR) es reutilizable para comparar estrategias de ordenación de datos en modelos minúsculos.
- Validación de técnicas de destilación topológica: el corpus de libros de programación destilado (`REQ-263`) puede inspeccionarse para evaluar la fidelidad de la destilación en un modelo de 1M de parámetros.
- Docencia y demostraciones: al caber en cualquier GPU de consumo, permite ilustrar en clase el funcionamiento interno de un transformer causal con bucles y atención NoPE.
- Pruebas de robustez y calibración de EOS: con una tasa de EOS del 100% en el conjunto de SFT, sirve para estudiar el comportamiento de parada en modelos con vocabulario mínimo (1.000 tokens).
- Generación de micro-relatos controlados: su entrenamiento con TinyStories permite generar cuentos muy cortos en inglés para experimentos de creatividad acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de entrenamiento: `target_nll=3.7077` y `EOS=8/8 (100%)` sobre el conjunto de SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (1,08M parámetros × 4 bytes ≈ 4,3 MB), más overhead del runtime; en la práctica, cualquier GPU con más de 1 GB es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU de consumo, incluidas integradas y placas como Raspberry Pi.
- Opciones de despliegue: al usar `custom_code` y una arquitectura no estándar, requiere cargar el código del repositorio con `trust_remote_code=True`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin portar la arquitectura.
- Latencia y throughput: no disponibles; por el tamaño, la latencia sería de milisegundos en CPU y microsegundos en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniMind-3 1M v3 | 1,08M | No disponible | Apache 2.0 | Hugging Face | Looped transformer, NoPE, MTP t+2 |
| TinyStories-1M (variantes) | ~1M | 512–1024 | Varía (MIT/Apache) | Hugging Face | Modelos narrativos simples, sin bucles |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face | Mucho mayor, estándar transformer |
| GPT-2 small | 124M | 1.024 | MIT | Hugging Face | Referencia clásica, sin innovaciones de bucle |

La comparación directa es difícil porque MiniMind-3 1M v3 es dos órdenes de magnitud menor que SmolLM-135M o GPT-2 small, y su arquitectura no estándar impide usar los mismos runtimes. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Escala extrema: con 1,08M de parámetros y vocabulario de 1.000 tokens, la calidad del texto es muy limitada; no es apto para producción.
- Solo inglés: no soporta castellano ni otros idiomas.
- Riesgo alto de alucinación y de incoherencia fuera de los dominios de entrenamiento (cuentos cortos, frases simples).
- Contexto: no se documenta la longitud máxima; el SFT se limita a filas de hasta 6 frases, lo que sugiere un contexto efectivo muy corto.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; audítese antes de usar.
- Sin soporte de tool calling, agentes ni multimodalidad.
- Licencia Apache 2.0 permite uso comercial, pero la práctica viabilidad comercial es nula por la calidad del modelo.
- Sesgos: no documentados; los datasets de origen (FineWeb-Edu, Cosmopedia, SNLI) pueden introducir sesgos de género, culturales y de dominio que no se han mitigado explícitamente.
- Fecha de creación futura (2026-12-05) y cero descargas: modelo de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/LaferriereJC/minimind3-1m-v3
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset OpenWebMath: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset MiniPile: https://huggingface.co/datasets/JeanKaddour/minipile
- Dataset Wikitext: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Dataset DocNLI: https://huggingface.co/datasets/saattrupdan/doc-nli
- Dataset FLAN: https://huggingface.co/datasets/google/flan
