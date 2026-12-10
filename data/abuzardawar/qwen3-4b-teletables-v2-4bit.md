# abuzardawar/Qwen3-4B-TeleTables-v2-4bit

## Resumen

Qwen3-4B-TeleTables-v2-4bit es un ajuste fino mediante QLoRA del modelo Qwen3-4B-Instruct-2507 en su variante ya cuantizada a 4 bits para MLX, desarrollado por el usuario abuzardawar. El objetivo es mejorar el rendimiento en interpretación y razonamiento sobre tablas de especificaciones 3GPP, una tarea que en el banco GSMA Open Telco AI Leaderboard (benchmark TeleTables) resulta ser la más débil para todos los modelos evaluados. El modelo se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 2,3 GB.

La propuesta es deliberadamente ligera: el entrenamiento se realizó en un Apple M2 con 16 GB de memoria unificada, con un adaptador LoRA de rango 8 sobre 8 capas y solo 3,67 millones de parámetros entrenables (0,091% del total). El corpus de entrenamiento son 1.180 tablas estructuradas extraídas de especificaciones públicas 3GPP Release 18-19, convertidas en 2.105 ejemplos (1.937 de entrenamiento y 168 de validación) con verificación explícita de ausencia de fugas respecto a los conjuntos de test de GSMA.

El modelo es relevante para quienes trabajan en el dominio de telecomunicaciones y quieren un adaptador pequeño, reproducible y desplegable en hardware de consumo, sin renunciar a las capacidades generales del Qwen3-4B original. No obstante, sus resultados en el propio benchmark objetivo (24,0% en TeleTables) son modestos y deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino QLoRA sobre base MLX 4-bit |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-4B-Instruct-2507 base) |
| Tipos de cuantizacion | 4-bit (formato MLX); no se documentan otras variantes |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/Qwen3-4B-Instruct-2507-4bit`, una versión ya cuantizada a 4 bits del Qwen3-4B-Instruct-2507, y sobre ella se aplica un adaptador LoRA fusionado. La configuración de entrenamiento es: `num_layers=8`, `rank=8`, `scale=10.0`, `dropout=0.05`, lo que da 3,67 millones de parámetros entrenables (0,091% del total). La optimización usa AdamW con scheduler coseno (LR de 2e-5 a 1e-6), 20 pasos de warmup, batch efectivo de 8 (batch 2 x acumulación 4), `mask_prompt=true` y 150 iteraciones. La pérdida de validación bajó de 3,039 en la iteración 1 a 0,740 en la 150, y el adaptador se fusionó con `mlx_lm.fuse`.

Los datos provienen de 1.180 tablas estructuradas parseadas directamente de documentos `.docx` oficiales de 3GPP: TS 38.101-1, TS 38.104, TS 38.212, TS 38.211, TS 38.213, TS 38.321, TS 23.501 y TR 38.901. El conjunto resultante tiene 2.105 ejemplos (1.937 train / 168 validación) con una mezcla de 38,1% preguntas de opción múltiple de 5 respuestas con distractores de la misma columna y 61,9% preguntas abiertas factuales sobre tablas 3GPP más repetición de formato telecom. El autor declara 0 colisiones contra las 1.673 huellas de preguntas de los 7 splits de test de `GSMA/ot-lite`, de modo que no se usaron preguntas, opciones ni respuestas de `GSMA/ot-lite` ni `GSMA/ot-full`. No se documenta uso de RLHF ni DPO; el ajuste es supervisado.

## Capacidades

- Generación de texto y razonamiento general heredados del Qwen3-4B-Instruct-2507 base.
- Interpretación y razonamiento sobre tablas de especificaciones 3GPP (Release 18-19), incluyendo preguntas factuales y de formato.
- Resolución de preguntas de opción múltiple de 5 respuestas en dominio telecom.
- Preservación de formato de tablas y respuestas telecom (repetición de formato incluida en el entrenamiento).
- Capacidades multilingües: no documentadas explícitamente en la información disponible.
- Tool calling / function calling: no documentado en la información proporcionada (el base Qwen3 lo soporta, pero no se verifica en este ajuste).
- Modo thinking: no documentado en la información proporcionada.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Consulta de especificaciones 3GPP en modo closed-book: un ingeniero pregunta por valores concretos de tablas (por ejemplo, número de slots por trama para una numerología dada) y el modelo responde sin acceso a red, útil en entornos aislados.
- Asistente de documentación técnica interna: integrado en una herramienta de consulta sobre TS 38.211, 38.212, 38.213 o 23.501 para resolver dudas de formato y valores de tabla de forma rápida.
- Preparación de exámenes o formación en telecom: generación de preguntas de opción múltiple con distractores plausibles a partir de tablas 3GPP, aprovechando la mezcla de entrenamiento MCQ.
- Prototipado en Apple Silicon: despliegue local en un Mac con 16 GB de memoria unificada para experimentar con adaptaciones de dominio sin GPU dedicada.
- Validación de pipelines de extracción de tablas: usar el modelo como referencia para comprobar que un parser de `.docx` 3GPP produce preguntas y respuestas coherentes.
- Base para nuevos ajustes de dominio: al ser un LoRA de rango 8 y bajo coste, sirve como punto de partida reproducible para otras verticales telecom (ORAN, srsRAN, logs) con QLoRA en hardware de consumo.
- Evaluación comparativa de benchmarks telecom: útil como baseline ligero en experimentos con `GSMA/ot-lite` para medir el efecto de adaptaciones pequeñas.

## Benchmarks y rendimiento

Evaluación sobre `GSMA/ot-lite` con `gsma-labs/evals` (Inspect AI) a `temperature=0.0`:

| Benchmark | Resultado | Muestras |
|---|---|---|
| TeleTables | 24,0% ± 4,3% | 100 |
| ORANBench | 73,3% ± 3,6% | 150 |
| srsRANBench | 78,7% ± 3,4% | 150 |
| TeleQnA | 70,1% ± 1,4% | 1.000 |
| 3GPP TSG | 27,0% ± 4,5% | 100 |
| TeleLogs & TeleMath | pendiente de actualización | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 2,3 GB en 4-bit; en la práctica requiere del orden de 3-4 GB de memoria para pesos más overhead de inferencia (estimación, no dato oficial).
- El autor entrenó y validó en un Apple M2 con 16 GB de memoria unificada, por lo que el modelo cabe holgadamente en ese hardware.
- GPU recomendadas: no documentadas; al ser formato MLX, el despliegue natural es Apple Silicon (M1/M2/M3/M4). Para CUDA habría que reconvertir el modelo, no soportado directamente en la información disponible.
- Cabe en GPU de consumo solo si se reconvierte a un formato compatible (GGUF, safetensors estándar); no se documenta dicha conversión.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate` documentado). vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-TeleTables-v2-4bit | 4,02 B | no disponible | Apache 2.0 | MLX safetensors 4-bit | Ajuste telecom 3GPP, 24,0% TeleTables |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Apache 2.0 | safetensors / MLX | Modelo generalista sin ajuste telecom; referencia de partida |
| Qwen3-4B-Instruct-2507-4bit (MLX) | 4,02 B | no disponible | Apache 2.0 | MLX 4-bit | Base exacta del ajuste, sin adaptación de dominio |

No se dispone de datos comparativos de otros modelos ajustados a TeleTables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto en el benchmark objetivo: 24,0% en TeleTables y 27,0% en 3GPP TSG, con intervalos de confianza amplios (±4,3% y ±4,5%) sobre solo 100 muestras cada uno; los resultados deben tratarse como preliminares.
- Riesgo de alucinación en valores de tabla y referencias a secciones de especificaciones 3GPP; no debe usarse como fuente normativa sin verificación contra el documento oficial.
- Sesgos de dominio: entrenado solo con 1.180 tablas de 8 documentos 3GPP Release 18-19; cobertura limitada a esas especificaciones y posible degradación fuera de ellas.
- Idiomas no documentados; el entrenamiento se realizó presumiblemente en inglés técnico, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada para este ajuste; se hereda del base pero no se confirma.
- Formato MLX exclusivo: no es directamente desplegable en CUDA, vLLM ni llama.cpp sin conversión, lo que limita su uso en producción fuera de Apple Silicon.
- Adaptador LoRA de rango 8 y solo 150 iteraciones: la capacidad de especialización es limitada y puede no capturar tablas complejas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base Qwen3-4B-Instruct-2507.
- Sin descargas ni likes en el momento de la ficha; modelo muy reciente y sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/abuzardawar/Qwen3-4B-TeleTables-v2-4bit
- Modelo base: https://huggingface.co/mlx-community/Qwen3-4B-Instruct-2507-4bit
- GSMA Open Telco AI Leaderboard: https://huggingface.co/datasets/GSMA/leaderboard
- Conjunto de evaluación GSMA/ot-lite: https://huggingface.co/datasets/GSMA/ot-lite
- Framework de evaluación gsma-labs/evals: https://github.com/gsma-labs/evals
- Especificaciones 3GPP: https://www.3gpp.org
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
