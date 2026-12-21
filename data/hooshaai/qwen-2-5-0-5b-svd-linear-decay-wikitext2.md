# Hooshaai/qwen-2.5-0.5b-svd-linear-decay-wikitext2

## Resumen

`qwen-2.5-0.5b-svd-linear-decay-wikitext2` es un checkpoint experimental derivado de Qwen2.5-0.5B en el que el autor (Hooshaai, vinculado a Hoosha AI y al proyecto NeuralOps) ha sustituido quirúrgicamente 18 de las 24 capas de atención del transformer original por un módulo de atención lineal denominado `svd_linear_decay` (`DecayDecayLinearAttention`). El objetivo es validar una arquitectura de atención subcuadrática de coste O(N) basada en factorización SVD de bajo rango combinada con un decaimiento temporal exponencial, evitando la materialización de matrices densas N x N.

El modelo se ha entrenado con destilación de conocimiento en dos etapas sobre WikiText-2 (`wikitext-2-raw-v1`), partiendo de un punto de partida post-cirugía con perplejidad de 406 957,26 y alcanzando 3008,38 tras 225 pasos de optimización (180,8 s en GPU). Se trata, por tanto, de un artefacto de investigación sobre eficiencia de atención, no de un modelo listo para producción: la perplejidad final sigue siendo muy alta en términos absolutos y el entrenamiento se ha limitado a un corpus pequeño en inglés.

Su relevancia radica en que documenta de forma reproducible una receta de "cirugía de atención" (patrón híbrido 3:1, con 6 capas de atención cuadrática preservadas como anclas) y publica las métricas intermedias de recuperación, lo que resulta útil para investigadores que exploran alternativas lineales a la atención softmax en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atención híbrida: 18/24 capas con `svd_linear_decay` (atención lineal con decaimiento exponencial y SVD de bajo rango) y 6/24 capas con atención cuadrática original en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | Aproximadamente 0,5 mil millones (heredados de Qwen2.5-0.5B; el repo de pesos de atención ocupa 76,62 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `seq_len=512`; la ventana nativa de Qwen2.5-0.5B no se declara en la información proporcionada) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors FP16; no se declaran cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo pesos de atención; requiere cargar la base Qwen/Qwen2.5-0.5B y aplicar la cirugía) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder con 24 capas, `hidden_size=896`, 14 cabezas de consulta y 2 cabezas KV (`head_dim=64`, GQA 7:1). Sobre esa base se aplica el patrón de cirugía `hybrid_3_1`: se reemplazan 18 capas con el módulo `DecayDecayLinearAttention` mediante el adaptador `QwenAttentionAdapter`, que gestiona la expansión de cabezas KV y el contrato de proyección de salida única (`o_proj`). El módulo implementa una recurrencia lineal `S_t = λ S_{t-1} + K_t^T V_t`, `O_t = Q_t S_t`, con exploración de prefijos de decaimiento acumulado por bloques (chunk-wise prefix-scan), lo que evita materializar la matriz de atención N x N. El módulo declara soporte para causal, bidireccional, cross-attention y GQA nativo; no aplica RoPE según la tabla de capacidades del módulo.

El entrenamiento consistió en destilación de conocimiento en dos etapas sobre WikiText-2: una etapa 1 de alineación con backbone congelado (69 pasos, 54,6 s, con `lm_head` omitido y pérdida MSE de estados ocultos más coseno con peso 0,25) y una etapa 2 de destilación multi-capa (156 pasos, 125,9 s, peso coseno 0,50). En total, 225 pasos con `seq_len=512`, `grad_accum=4` y `topk=64`, en 180,8 s con un pico de VRAM de 12 935 MB en FP16 con autocast y parámetros maestros en FP32. La perplejidad causal pasó de 406 957,26 (baseline post-cirugía zero-shot) a 3008,38 tras la destilación, una delta de -403 948,87.

## Capacidades

- Generación de texto causal autoregresiva en inglés, heredada de la base Qwen2.5-0.5B y adaptada mediante destilación sobre WikiText-2.
- Atención lineal de coste O(N) en 18 de las 24 capas, lo que en teoría reduce el coste de secuencias largas frente a la atención cuadrática.
- Soporte causal, bidireccional, cross-attention y GQA nativo a nivel de módulo de atención (según la tabla de capacidades del propio módulo).
- Capacidad conversacional declarada en los tags del repositorio, aunque no se aportan evaluaciones específicas de diálogo.
- No se declara soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés según el campo `language`.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como banco de pruebas reproducible para comparar `svd_linear_decay` frente a atención softmax en un transformer pequeño, con métricas de perplejidad antes y después de la destilación.
- Validación de recetas de cirugía de atención: los scripts de `apply_qwen_attention_surgery` con patrón `hybrid_3_1` permiten reproducir el reemplazo de capas y estudiar el impacto de preservar capas cuadráticas como anclas.
- Experimentos de destilación de conocimiento: las dos etapas documentadas (alineación con backbone congelado y destilación multi-capa) sirven de plantilla para recuperar modelos tras una cirugía agresiva.
- Prototipado de inferencia eficiente en secuencias largas: al evitar la matriz N x N en 18 capas, es un candidato para medir consumo de memoria y latencia en GPUs de gama media con secuencias de 512 tokens o más.
- Educación y divulgación técnica: el repositorio documenta con detalle el contrato del adaptador, la topología de cirugía y las métricas intermedias, útil para explicar cómo se sustituye un mecanismo de atención en un modelo real.
- Evaluación de límites de la destilación con corpus pequeño: permite estudiar hasta qué punto WikiText-2 basta para recuperar un modelo tras reemplazar la atención, y qué perplejidad residual queda.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor |
|---|---|---|---|
| qwen-2.5-0.5b-svd-linear-decay-wikitext2 | wikitext-2-raw-v1 (validation) | Perplejidad | 3008,38 |
| Baseline post-cirugia (Stage 0, zero-shot) | wikitext-2-raw-v1 | Perplejidad | 406 957,26 |

Los datos proceden del `model-index` de la model card y de la telemetría de destilación del autor; la métrica de perplejidad final figura como no verificada (`verified: false`). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento alcanzó un pico de 12 935 MB en FP16 con autocast y parámetros maestros en FP32; en inferencia pura en FP16 se espera bastante menos, aunque no se proporciona una cifra medida. Los pesos de atención ocupan 76,62 MB y el tokenizador 10,89 MB.
- GPU recomendadas: no se especifican; por tamaño del modelo (0,5B) cabría en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090 en FP16, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño de 0,5B, pero no se aportan cifras de VRAM de inferencia.
- Opciones de despliegue: la carga documentada es mediante la librería `neuralops` (`load_surgeried_model`) o cargando Qwen2.5-0.5B con `transformers` y aplicando la cirugía con `apply_qwen_attention_surgery`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no publicarse GGUF no hay ruta directa a llama.cpp.
- Latencia y throughput: no disponibles; solo se reporta el tiempo de entrenamiento (180,8 s para 225 pasos con `seq_len=512` y `grad_accum=4`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-svd-linear-decay-wikitext2 | ~0,5B | No disponible (entrenado a 512) | PPL WikiText-2: 3008,38 | MIT | Hugging Face, requiere base Qwen2.5-0.5B |
| Qwen/Qwen2.5-0.5B (base) | ~0,5B | 32 768 tokens (según documentación pública de Qwen2.5) | No disponible en la información proporcionada | Apache 2.0 (según documentación pública de Qwen2.5) | Hugging Face |
| Modelos de atención lineal comparables (p. ej. variantes Mamba o RWKV de tamaño similar) | Variable | Variable | No disponible en la información proporcionada | Variable | Variable |

La comparación directa con la base Qwen2.5-0.5B no es posible en términos de perplejidad porque el autor no publica la perplejidad del modelo original sobre WikiText-2; solo se conoce el baseline post-cirugía (406 957,26) y el resultado tras destilación (3008,38). No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Perplejidad muy alta en términos absolutos (3008,38 en WikiText-2), lo que indica una calidad de generación pobre y un riesgo elevado de alucinación y texto incoherente.
- El entrenamiento se limitó a WikiText-2 con 225 pasos y `seq_len=512`; el modelo no está ajustado para instrucciones, diálogo ni tareas de razonamiento.
- Solo se declara inglés como idioma soportado; el comportamiento en otros idiomas no está evaluado.
- Los pesos publicados son únicamente de atención (`attention_weights.safetensors`); es obligatorio cargar Qwen/Qwen2.5-0.5B y aplicar la cirugía con `apply_qwen_attention_surgery` antes de cargar el estado, por lo que no es un checkpoint autónomo.
- La métrica de perplejidad figura como no verificada (`verified: false`) en el `model-index`; conviene reproducirla antes de citarla.
- No se documenta soporte para cuantización, GGUF, vLLM, llama.cpp ni Ollama, lo que limita su despliegue en entornos de producción estándar.
- La licencia MIT del repositorio no exime de respetar la licencia de la base Qwen2.5-0.5B al redistribuir o usar el modelo combinado.
- El módulo de atención declara `supports_rope: N/A`, lo que puede afectar a la extrapolación de contexto más allá de la longitud de entrenamiento.
- El repositorio tiene 83 descargas y 0 likes, y la fecha de creación (2026-11-11) y actualización (2026-12-19) indican un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-svd-linear-decay-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
