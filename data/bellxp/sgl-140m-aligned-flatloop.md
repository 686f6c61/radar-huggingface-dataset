# BellXP/sgl-140m-aligned-flatloop

## Resumen

`sgl-140m-aligned-flatloop` es un modelo de lenguaje de 143,1 millones de parámetros desarrollado por BellXP que implementa una arquitectura de transformer con pesos compartidos y bucles iterativos (looped transformer) bajo el esquema denominado Sphere Gated Loop (SGL). El modelo reutiliza el mismo bloque de 6 capas un número configurable de veces (por defecto 5) sobre la representación de entrada, lo que incrementa la profundidad efectiva sin aumentar el número de parámetros. Se entrenó sobre 11.200 millones de tokens del corpus `fineweb_edu_100BT-shuffled` con retropropagación completa entre rondas (`backward_window = 5`).

La relevancia de este modelo es fundamentalmente de investigación: explora si el cómputo recurrente en profundidad (repetir capas) puede mejorar la calidad de un modelo pequeño con un presupuesto de parámetros fijo. El checkpoint reporta una perplejidad de validación de 19,96 (CE 2,9937 nats) y una mejora de +1,02 puntos en la media de 10 tareas zero-shot respecto a su variante de una sola pasada (`sgl-140m-aligned-single-pass`).

Es un modelo de nicho, sin descargas ni interacciones en el momento de redactar esta ficha, orientado a quienes estudian arquitecturas recurrentes en profundidad, eficiencia de parámetros y dinámicas de entrenamiento con bucles. No está pensado como modelo de producción generalista: su tamaño y su tokenizador específico (Parcae BPE) limitan su uso fuera de entornos de experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos compartidos y bucle iterativo (Sphere Gated Loop), 6 capas, ReLU² MLP, QK-norm, RoPE |
| Parametros totales | 143.142.145 (incluye embeddings y LM head atados y 3 tablas de value-residual) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos almacenados en bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 6 capas, `d_model = 768`, 6 cabezas de atención con `head_dim = 128` (MHA) y normalización QK. La MLP usa activación ReLU² con `intermediate_size = 3072`. Incorpora residuos con compuerta de valor en capas alternas (capas 1, 3 y 5), con 128 canales de compuerta, y codificación posicional RoPE con `theta = 50.000`. Los extremos de la esfera son dos normalizaciones RMS sin pesos (`emb_norm` y `final_norm`, `rms_norm_eps = 1e-5`). Los embeddings de entrada y la LM head están atados.

La innovación central es el bucle: el mismo bloque se aplica `loop_times = 5` veces por defecto, con un bypass y una compuerta escalar α entrenada que pasó de 0,5 a 0,3439. El entrenamiento usa retropropagación completa entre rondas (`backward_window = 5`), supervisión de entropía cruzada por ronda (1/T) y `static_inputs_live = false`. Se entrenó durante 21.362 pasos con batch de 256 × 2048 (11.200 millones de tokens), AdamW con `lr = 6e-3` y decaimiento coseno (1.000 pasos de warmup), inicialización `scaled-zero` y precisión bf16. El tokenizador es Parcae BPE con vocabulario de 32.768.

## Capacidades

- Generación de texto autorregresiva con decodificación greedy o por muestreo.
- Razonamiento iterativo en profundidad: permite ajustar el número de bucles en inferencia (`num_loops`) entre 4 y 8 sin cambiar los pesos.
- Supervisión por ronda: el entrenamiento con CE por ronda habilita salidas intermedias en cada iteración del bucle.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; el bucle interno no equivale a planificación de agentes.
- Capacidades multilingües: no documentadas; el corpus de entrenamiento (`fineweb_edu`) es mayoritariamente en inglés.
- Capacidades especiales: modo de cómputo recurrente configurable, compuerta escalar de anclaje entrenada y comportamiento de profundidad estable (CE plana entre K = 5 y K = 8).

## Casos de uso

- Investigación en arquitecturas recurrentes en profundidad: el modelo permite estudiar cómo varía la perplejidad al aumentar `num_loops` (K = 4 a 8) manteniendo fijos los parámetros, útil para papers sobre eficiencia de cómputo.
- Experimentos de destilación y compresión: al compartir pesos entre rondas, sirve como referencia para comparar transformers densos del mismo tamaño con mayor profundidad efectiva.
- Análisis de dinámicas de entrenamiento: la compuerta α entrenada (0,5 → 0,3439) y la anti-selección de tokens difíciles en la ronda 2 (Spearman = -0,287) son objeto de estudio directo.
- Generación de texto controlada en entornos de laboratorio: con contexto de 2048 tokens y vocabulario de 32.768, adecuado para prototipos de generación en inglés sobre dominios educativos.
- Evaluación comparativa de tokenizadores: el uso de Parcae BPE frente a BPE estándar permite medir el impacto del tokenizador en tareas zero-shot.
- Reproducción de resultados: el checkpoint permite replicar las métricas reportadas (CE 2,9937, PPL 19,96) con `lm_eval` y `--prepend-bos`.
- Base para fine-tuning en tareas acotadas: con licencia MIT y 143M de parámetros, es viable ajustarlo en una sola GPU consumer para tareas de clasificación o generación específicas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Teacher-forced val CE (K = 5, 4.096 secuencias) | 2,9937 nats (PPL 19,96) |
| ARLoop BestFit-2049 primary val PPL (reconstruida) | 20,99 (CE 3,0438; −0,100 frente a `sgl-140m-aligned-single-pass` 23,19) |
| Media zero-shot en 10 tareas (`lm_eval`, `--prepend-bos`) | 39,95 (+1,02 frente a single-pass 38,93) |
| Compuerta de anclaje aprendida α | 0,3439 |
| Comportamiento en profundidad | CE 2,9931 en K = 4, 2,9937 en K = 5, 2,9971 en K = 8 |
| Referencia ARLoop publicada (R = 5) | 16,34 PreNormLoop / 15,84 ARLoop |

No se han publicado resultados desglosados por tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB de pesos más activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes, A100 o H100 aportan margen.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2-4 GB de VRAM, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el código personalizado SGL). No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI, dado que el modelo requiere código custom para el bucle.
- Latencia y throughput: no disponibles. El coste computacional escala con `num_loops` (5 pasadas por defecto sobre el bloque de 6 capas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `sgl-140m-aligned-flatloop` | 143,1M | 2048 | MIT | Bucle K = 5, PPL val 19,96, media zero-shot 39,95 |
| `sgl-140m-aligned-single-pass` | ~140M | 2048 | MIT | Variante sin bucle; PPL 23,19, media zero-shot 38,93 |
| ARLoop (referencia publicada, R = 5) | ~140M | no disponible | no disponible | PPL 15,84; referencia externa del mismo protocolo |

No se dispone de comparación con modelos densos estándar de 140M (por ejemplo, variantes de GPT-2 pequeño o Pythia-160M) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con cero descargas e interacciones; no hay validación independiente de las métricas reportadas.
- Tokenizador Parcae BPE de 32.768 entradas: no es compatible con tokenizadores estándar, lo que complica la integración con herramientas existentes.
- Contexto limitado a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Idiomas soportados no documentados; el corpus `fineweb_edu` es predominantemente anglófono, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinación propio de un modelo de 143M entrenado con 11.200 millones de tokens; la calidad factual será baja.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar antes de usar en producción.
- Sin soporte documentado de tool calling ni de razonamiento multi-paso orientado a agentes.
- Licencia MIT permite uso comercial, pero la ausencia de evaluación en dominios reales desaconseja su despliegue en producción sin validación previa.
- El comportamiento en profundidad es plano entre K = 5 y K = 8, lo que sugiere que aumentar bucles más allá de 5 no aporta ganancia medible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BellXP/sgl-140m-aligned-flatloop
- Repositorio del autor (BellXP): no disponible en la información proporcionada
- Paper o blog del esquema Sphere Gated Loop: no disponible en la información proporcionada
- Referencia ARLoop citada en la model card: no disponible como enlace en la información proporcionada
