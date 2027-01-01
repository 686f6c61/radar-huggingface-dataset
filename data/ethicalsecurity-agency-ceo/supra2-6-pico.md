# EthicalSecurity-Agency-ceo/Supra2.6-Pico

## Resumen

Supra2.6-Pico es un modelo de lenguaje de 2.972.496 parámetros ÚNICOS (3.562.320 tensores almacenados en disco porque el embedding de 589.824 parámetros está atado al LM head y se cuenta dos veces) publicado por EthicalSecurity-Agency-ceo bajo el identificador `EthicalSecurity-Agency-ceo/Supra2.6-Pico`. Se trata de un modelo base entrenado desde cero (from-scratch) en inglés, con un contexto de 1.024 tokens, vocabulario BPE de 4.096 y una arquitectura híbrida que alterna seis capas de recurrencia lineal (Gated Delta Net, GDN-2) con dos capas de atención global (GQA con compuerta sigmoide).

El modelo se entrenó sobre 9.998.172.160 tokens procedentes de una mezcla ponderada de corpus web, matemáticos y de historias cortas (ClimbMix, Cosmopedia v2, Ultra-FineWeb, TXT360-v2, open-web-math, OpenMathInstruct-2, NuminaMath-CoT, TinyStories, OpenStax, orca-math-word-problems y GSM8K). Su interés es principalmente experimental y de investigación: demuestra que es posible entrenar un híbrido GDN-2/GQA de menos de 3 millones de parámetros en una única GPU RTX Pro 6000 Blackwell con el optimizador Muon. No está pensado para uso en producción, y el propio autor lo advierte explícitamente: a esta escala no sirve como asistente general, chatbot ni para ninguna tarea productiva.

La relevancia actual radica en su valor como referencia abierta para estudiar arquitecturas lineales de atención a escala diminuta, el uso de Muon en modelos pequeños y el diseño de mixturas de datos equilibradas entre texto general y razonamiento matemático.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer: 8 capas con patrón `[GDN-2, GDN-2, GDN-2, gated GQA] × 2`, atención residual aprendida entre capas, pre-RMSNorm |
| Parametros totales | 2.972.496 únicos (3.562.320 tensores almacenados; 2.382.672 no-embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32, entrenados con autocast bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (11,9 MB, PyTorch) y `model.safetensors` (155 tensores, LM head atado almacenado una sola vez) |

## Arquitectura y entrenamiento

El modelo consta de 8 bloques organizados en dos grupos idénticos de cuatro: tres bloques Gated Delta Net (GDN-2) seguidos de un bloque de atención GQA con compuerta. Seis de las ocho capas son recurrencia lineal en tiempo lineal y dos llevan atención global. GDN-2 usa la recurrencia de borrado/escritura por canal `S_t = (I − k_t (b_t ⊙ k_t)ᵀ) Diag(exp(g_t)) S_{t−1} + k_t (w_t ⊙ v_t)ᵀ`, implementada con el kernel chunked `fla`. La capa GQA tiene 3 cabezas de consulta y 1 de clave/valor (head_dim 48), RoPE sobre 24 dimensiones, RMSNorm en q/k y una compuerta de salida sigmoide. El mecanismo de *attention residuals* permite a cada capa leer un softmax aprendido sobre las salidas de todas las capas anteriores, con una consulta por capa. `d_model` es 144 y el FFN (SwiGLU) tiene 352 unidades ocultas.

El entrenamiento consistió en 38.140 pasos de 262.144 tokens cada uno (batch 256 × 1.024), totalizando 9.998.172.160 tokens, con cada fuente muestreada una sola vez como máximo. Se usó Muon para matrices 2D (lr 0,02, momentum 0,95, 5 pasos Newton–Schulz) más AdamW para embeddings y normas (lr 6e-3, β 0,9/0,95), warmup lineal de 10.000 pasos, gradiente clipping 1.0 y precisión bf16 con pesos maestros fp32. La mixtura de entrenamiento estuvo dominada por ClimbMix (36,3 %), Cosmopedia v2 (19,5 %), Ultra-FineWeb L2 HQ (19,5 %) y TXT360-v2 (13,6 %), con un 5,1 % de open-web-math y proporciones menores de datasets matemáticos e instructivos. No se menciona RLHF, DPO ni ajuste de instrucciones: es un modelo base.

## Capacidades

- Generación de texto y continuación de secuencia en inglés (modelo base, no instruido).
- Modelado de lenguaje autoregresivo con logits por token.
- Recurrencia lineal de estado fijo en 6 de las 8 capas, lo que permite procesamiento secuencial de hasta 1.024 tokens con coste lineal en posición.
- Atención global en dos capas para mezclar información entre posiciones.
- Capacidad matemática básica inducida por la mezcla de datos (Arithmark-3 = 38,10), muy limitada a esta escala.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, visión, audio ni capacidades multilingües (solo inglés).
- No se ha publicado una evaluación formal de seguimiento de instrucciones.

## Casos de uso

- Investigación de arquitecturas híbridas lineales: reproduce y compara GDN-2 frente a atención estándar a escala diminuta; útil como banco de pruebas para ablaciones en `fla-core` y estudio de atención residual.
- Verificación de recetas de entrenamiento: entorno controlado (⟨1× GPU⟩, ~10.000 millones de tokens) para validar optimizadores tipo Muon frente a AdamW sin coste de cómputo prohibitivo.
- Estudio de mezclas de datos: comparar el efecto de las proporciones web/math/TinyStories en benchmarks de baja complejidad (HellaSwag, PIQA, Arithmark-3).
- Generación de cuentos y texto corto en inglés: la inclusión de TinyStories (0,48 %) sugiere cierta capacidad para narrativa muy simple, aunque con coherencia limitada.
- Base para fine-tuning de tareas acotadas en inglés (clasificación de textos breves, continuación de frases cortas) por su licencia Apache 2.0 y tamaño (menos de 12 MB de pesos en fp32).
- Enseñanza y demostración: por su tamaño reducido y la disponibilidad de implementación pura en PyTorch (`model_h_local.py` + `gdn2_ref.py`), es adecuado como material didáctico para explicar GQA, GDN y RMSNorm.
- Despliegue en CPU y dispositivos embebidos para pruebas no productivas: inferencia desde `model.pt` sin necesidad de GPU.

## Benchmarks y rendimiento

Evaluación con likelihood normalizada por longitud (`acc_norm`) sobre conjuntos completos, hará falta revisar los números por la advertencia del autor sobre *benchmaxing* en la versión anterior (2.5 Pico).

| Benchmark | acc_norm | acc | Elementos |
|---|---|---|---|
| HellaSwag | 26,40 | 26,49 | 10.042 |
| ARC-Easy | 33,54 | 33,50 | 2.376 |
| ARC-Challenge | 23,21 | 17,92 | 1.172 |
| PIQA | 56,09 | 56,91 | 1.838 |
| Arithmark-3 | 38,10 | 38,10 | 1.000 |
| Índice agregado | 8,192 | — | — |

Índice = ( N(HellaSwag, 25) + N(ARC mean, 25) + N(PIQA, 50) + 0,65 · N(Arithmark-3, 25) ) / 3,65, con N(v, c) = 100 · (v − c) / (100 − c). No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: trivial; los pesos en fp32 ocupan ~11,9 MB (el repositorio indica 0.0 GB), y en bf16/fp16 ~6 MB. GDN-2 y GQA a 1.024 tokens mantienen estados muy pequeños; cualquier CPU moderna es suficiente.
- GPU recomendadas: entrenado con 1× RTX Pro 6000 Blackwell; para inferencia no se recomienda ninguna en particular, aunque funciona en cualquier GPU consumer (RTX 3050 y superiores) y también en CPU pura.
- Cabe en GPU consumer: sí, sin restricciones; también en Raspberry Pi o similar.
- Opciones de despliegue: el autor no publica integración con vLLM, llama.cpp, Ollama ni TGI, solo scripts Python con PyTorch (`model_h.py` para Triton/`fla`; `model_h_local.py` + `gdn2_ref.py` para CPU).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Supra2.6-Pico | 2,97 M | 1.024 | Apache 2.0 | Hugging Face (`EthicalSecurity-Agency-ceo/Supra2.6-Pico`) | Híbrido GDN-2/GQA, inglés, from-scratch |
| TinyStories (modelos) | ~1-35 M | ~512-2.048 | MIT / variable según checkpoint | Hugging Face | Entrenados solo con TinyStories, salida narrativa simple |
| SmolLM2-135M | 135 M | 8.192 | Apache 2.0 | Hugging Face (`HuggingFaceTB/SmolLM2-135M`) | Transformer estándar, inglés, mucho más grande |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | Hugging Face (`Qwen/Qwen2.5-0.5B`) | Multilingüe, instrucciones/base |

Los modelos comparables son de categorías adyacentes: a menos de 3 millones de parámetros, pocos modelos públicos con arquitectura híbrida y licencia permisiva están disponibles. No se ha publicado una comparativa directa en la información proporcionada; consúltense los descritos en `open-slm-leaderboard` para referencias de tallas similares.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no es utilizable como asistente general, chatbot ni para ninguna tarea productiva.
- Es un modelo base, sin ajuste de instrucciones ni RLHF; no sigue instrucciones de forma fiable.
- Ventana de contexto muy corta (1.024 tokens): no apta para tareas que requieran memoria extensa.
- Vocabulario BPE de 4.096 tokens: cobertura limitada, penaliza idiomas distintos del inglés y terminología especializada.
- Solo inglés (`en`); no hay capacidades multilingües.
- Riesgo alto de alucinación y baja coherencia en producción; los benchmarks reflejan un rendimiento muy por debajo de modelos de cientos de millones de parámetros.
- El autor menciona haber corregido problemas de *benchmaxing* en una versión anterior (2.5 Pico); conviene validar los números de forma independiente.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas la hacen irrelevante en producción.
- El LM head está atado al embedding: al cargar `model.safetensors` debe hacerse `strict=False`, o usar `model.pt` que contiene ambas entradas atadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EthicalSecurity-Agency-ceo/Supra2.6-Pico
- Dataset ClimbMix: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- Dataset Cosmopedia v2 (SmolLM corpus): https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset Ultra-FineWeb: https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- Dataset TXT360-v2: https://huggingface.co/datasets/IFM/TxT360-v2
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset OpenMathInstruct-2: https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/project-numina/NuminaMath-CoT
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset OpenStax: https://huggingface.co/datasets/crumb/openstax-text
- Dataset orca-math-word-problems: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Recursos no disponibles: paper técnico, blog del autor, repositorio de código y demostraciones no se enlazan en la información proporcionada.
