# bench-labs/cagliostro-v1

## Resumen

Cagliostro-v1 es un modelo de lenguaje decoder-only de 157 millones de parámetros entrenado desde cero por bench-labs sobre 36.000 millones de tokens de texto web. Se trata de un modelo base (no ajustado por instrucciones), por lo que completa texto pero no sigue instrucciones ni mantiene conversaciones. Su arquitectura replica exactamente la de Qwen3, con 30 capas, hidden size de 640, 10 cabezas de atención y 5 cabezas KV (GQA), FFN de 1.728 con activación SwiGLU y normalización RMSNorm con QK-norm.

El modelo es relevante como referencia de entrenamiento reproducible de un small language model: documenta de forma inusualmente detallada la mezcla de datos (FineWeb-Edu 57,6 %, DCLM-baseline 38,4 %, Cosmopedia-v2 4,0 %), el proceso de descontaminación con filtro de 13-gramas, la selección de checkpoint (el mejor resultado se alcanzó en el paso 91.500, no en el final) y los resultados en el Open SLM Leaderboard y en BananaMind Base Bench 1.1. Su contexto de entrenamiento es de solo 1.024 tokens, aunque el `config.json` declare 4.096.

Con licencia MIT y pesos en safetensors compatibles con `AutoModelForCausalLM` sin código personalizado, es un candidato práctico para experimentación en hardware de consumo y para estudiar dinámicas de entrenamiento a pequeña escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (mapeo exacto de Qwen3) |
| Parametros totales | 157.411.200 (136.439.680 sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrenamiento (config declara 4.096, no evaluado por encima de 1.024) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Especificaciones adicionales de arquitectura: 30 capas, hidden size 640, 10 cabezas de atención, 5 cabezas KV, dimensión de cabeza 64, FFN hidden 1.728, activación SwiGLU, RMSNorm con QK-norm, RoPE con theta 100.000, vocabulario de 32.768 tokens y embeddings atados (tied embeddings).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar con atención de grupo de consultas (GQA, 10 cabezas de consulta y 5 de clave-valor), FFN con SwiGLU de dimensión 1.728, RMSNorm con QK-norm y codificación posicional RoPE con theta 100.000. La correspondencia exacta con Qwen3 permite cargarlo con `AutoModelForCausalLM` sin código propio.

El entrenamiento consumió 36.000 millones de tokens en una sola pasada sin repetición, con AdamW (betas 0,9 y 0,95, weight decay 0,1), learning rate pico de 1,5e-3 con decaimiento coseno hasta el 10 %, 2.000 pasos de warmup, batch de 393.216 tokens por paso de optimizador, precisión bfloat16 y 8 GPU RTX 5090. La mezcla de datos se mantuvo constante sin currículum: FineWeb-Edu (57,6 %), DCLM-baseline (38,4 %) y Cosmopedia-v2 (4,0 %), elegida mediante ablación sobre dos proporciones candidatas entrenadas 2.500 millones de tokens cada una (12,83 frente a 12,37 en el índice). Los datos se descontaminaron frente a HellaSwag, ARC-Easy, ARC-Challenge y PIQA con un filtro de solapamiento de 13-gramas (1.407.822 n-gramas sobre 58.032 campos de evaluación); ArithMark-3 quedó fuera del filtro por un fallo silencioso del cargador de datos, por lo que su cifra no tiene garantía de descontaminación.

El checkpoint publicado corresponde al paso 91.500 (36.000 millones de tokens), que fue el pico de rendimiento en el índice; durante los últimos 4.000 millones de tokens de la cola coseno el modelo declinó. Se probaron cooldown sobre FineWeb-Edu y Cosmopedia a learning rate bajo y promediado de pesos en el punto final de 40.000 millones de tokens, sin superar el pico (18,94 y 18,80 frente a 19,13).

## Capacidades

- Generación de texto autorregresiva en inglés: es un modelo base, completa texto pero no sigue instrucciones ni mantiene conversaciones.
- Razonamiento y conocimiento del mundo limitados: en BananaMind Base Bench 1.1 obtiene 74 % en world_knowledge y 42 % en logical_reasoning.
- Capacidad aritmética y cuantitativa débil: 28 % en quantitative (BananaMind) y 33,60 % en ArithMark-3.
- Seguimiento de contexto limitado: 36 % en context_tracking, coherente con una ventana de entrenamiento de 1.024 tokens.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades de agente ni razonamiento multi-paso documentadas.
- Sin visión, audio ni modo de pensamiento.
- Multilingüe no disponible: solo inglés.

## Casos de uso

- Investigación en entrenamiento de small language models: reproducir o comparar recetas de entrenamiento (mezcla de datos, ablaciones, selección de checkpoint) usando un modelo de 157 M con hiperparámetros y curva de entrenamiento documentados.
- Generación de texto y autocompletado en inglés: completar fragmentos de texto con prompts cortos (por debajo de 1.024 tokens), por ejemplo en tareas de continuación de documentos o generación de titulares y descripciones breves.
- Base para ajuste fino (fine-tuning): al ser un modelo base con licencia MIT y pesos safetensors compatibles con transformers, sirve como punto de partida para SFT o LoRA en tareas específicas de inglés.
- Evaluación de pipelines de benchmarks: su compatibilidad con harnesses de evaluación y con el formato del Open SLM Leaderboard lo hace útil para validar scripts de evaluación propios.
- Prototipado en hardware de consumo: con 157 M de parámetros y 0,6 GB de repo, cabe en cualquier GPU consumer y permite iterar rápidamente en tareas de generación de texto.
- Educación y divulgación: estudiar cómo evoluciona el rendimiento con los tokens de entrenamiento (la tabla de checkpoints de 5,5 B a 40 B tokens es un ejemplo didáctico de dinámica de entrenamiento).
- Filtrado o puntuación de texto por log-probabilidad: al ser un modelo base, puede puntuar secuencias por probabilidad condicional, como hace el propio BananaMind Base Bench.

## Benchmarks y rendimiento

Open SLM Leaderboard Index (fórmula vigente en el lanzamiento, harness propio del autor):

| Benchmark | n | acc | acc_norm |
|---|---|---|---|
| HellaSwag | 10.042 | 31,09 (3.122) | 34,41 (3.455) |
| ARC-Easy | 2.376 | 53,37 (1.268) | 46,72 (1.110) |
| ARC-Challenge | 1.172 | 23,81 (279) | 27,82 (326) |
| Combined ARC | | 38,59 | 37,27 |
| PIQA | 1.838 | 65,72 (1.208) | 66,70 (1.226) |
| ArithMark-3.0 | 1.000 | 33,60 (336) | 33,70 (337) |
| Index (fórmula en el lanzamiento) | | 17,85 | 19,13 |

El autor advierte que su reimplementación del índice lee aproximadamente 1,4 puntos por encima del tablero publicado, calibrado contra GPT-2, por lo que 19,13 es una medición propia y no un resultado verificado del tablero. La actualización del tablero del 16 de diciembre de 2026, con el nuevo Intelligence Index (ArithMark-4 con peso 0,75), otorga a cagliostro-v1 una puntuación de 17,10 (ArithMark-4: 25,34).

BananaMind Base Bench 1.1 (script del autor del benchmark, 350 ítems fijos, sha256 2f563bb4):

| Categoría | Elo | Correct | Accuracy | Weighted |
|---|---|---|---|---|
| language_completion | 1570 | 50/50 | 100,00 % | 100,00 % |
| code_completion | 1120 | 24/50 | 48,00 % | 53,50 % |
| world_knowledge | 1107 | 37/50 | 74,00 % | 70,22 % |
| commonsense | 1092 | 36/50 | 72,00 % | 68,45 % |
| logical_reasoning | 1002 | 21/50 | 42,00 % | 36,99 % |
| context_tracking | 894 | 18/50 | 36,00 % | 35,99 % |
| quantitative | 872 | 14/50 | 28,00 % | 27,13 % |
| Overall | 1046 | 200/350 | 57,14 % | 53,91 % |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 0,3 GB de pesos (157 M × 2 bytes); en fp32, unos 0,63 GB. Con cuantización de 8 bits o 4 bits bajaría por debajo de 0,2 GB, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo se entrenó en 8× RTX 5090, pero para inferencia basta una RTX 3060, RTX 4060 o superior, e incluso una GPU integrada con suficiente memoria.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (compatibilidad nativa con Qwen3), text-generation-inference y endpoints compatibles según los tags del Hub; llama.cpp, Ollama y vLLM no están documentados por el autor, aunque la arquitectura Qwen3 es compatible con vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cagliostro-v1 | 157 M | 1.024 (entrenamiento) | Index 19,13 (medición propia); BananaMind 57,14 % acc | MIT | Hugging Face |
| GPT-2 | 124 M | 1.024 | ArithMark-3 35,70 (referencia citada por el autor) | MIT | Hugging Face |
| Qwen3 (arquitectura base) | no disponible | no disponible | no disponible | no disponible | no disponible |

El único punto de comparación con datos en la información proporcionada es GPT-2 (124 M), contra el que el autor calibra su reimplementación del índice y respecto al cual cagliostro-v1 queda por debajo en ArithMark-3 (33,60 frente a 35,70). No se dispone de datos de otros modelos de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene conversaciones y no tiene ajuste por instrucciones (sin SFT, RLHF ni DPO).
- Contexto efectivo de 1.024 tokens: aunque el `config.json` declare 4.096, no se ha evaluado nada por encima de 1.024 y todo el entrenamiento se hizo con secuencias de esa longitud.
- Solo inglés: no hay soporte multilingüe documentado.
- Riesgo de alucinación alto en tareas de conocimiento: es un modelo de 157 M entrenado sobre 36.000 millones de tokens, con 74 % en world_knowledge y 42 % en razonamiento lógico en BananaMind.
- Razonamiento aritmético y cuantitativo débil: 28 % en quantitative y 33,60 % en ArithMark-3.
- Seguimiento de contexto limitado: 36 % en context_tracking.
- La cifra de ArithMark-3 no tiene garantía de descontaminación por el fallo del filtro de 13-gramas documentado por el autor.
- La puntuación de 19,13 en el Open SLM Leaderboard es una medición propia del autor, no verificada por el tablero, y el tablero cambió de fórmula en diciembre de 2026 (nueva puntuación: 17,10).
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero al ser un modelo base sin ajuste, su utilidad en producción es limitada sin fine-tuning previo.
- El checkpoint publicado no es el final del entrenamiento (paso 91.500 frente a 40.000 millones de tokens), lo que puede afectar a la reproducibilidad de recetas que esperen el checkpoint final.

## Enlaces

- Hugging Face: https://huggingface.co/bench-labs/cagliostro-v1
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
