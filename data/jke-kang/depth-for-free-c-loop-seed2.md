# jke-kang/depth-for-free-C-loop-seed2

## Resumen

depth-for-free-C-loop-seed2 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en un adaptador LoRA (rank 16) entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, con una modificación arquitectónica concreta: un bloque intermedio (capas 9-18) que se ejecuta dos veces con pesos compartidos, más una compuerta de amortiguación ("damp gate") aprendida por token que mezcla la segunda pasada. El objetivo del experimento era comprobar si un transformer con bucle interno mejora a un modelo pequeño de código tras un entrenamiento corto adicional.

El modelo se entrenó durante 51,2 millones de tokens sobre un subconjunto filtrado por licencias permisivas de codeparrot/codeparrot-clean, partiendo de un Qwen2.5-Coder-1.5B congelado. El autor lo publica explícitamente como artefacto reproducible, no como mejora: los resultados muestran que rinde por debajo del modelo base sin entrenar en la mayoría de métricas (57,7% frente a 60,6% en el bucle de agente agrupado). La relevancia es metodológica: documenta un experimento negativo con intervalos de confianza y código de evaluación propio.

No es un adaptador PEFT estándar. Requiere el código de modelado propio del experimento (`modeling_depth_for_free.py`), porque el forward pass es personalizado y ejecuta 38 pasadas de capa por token en lugar de 28.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con bloque intermedio repetido dos veces y compuerta de amortiguación por token |
| Parámetros totales | 1.500 millones (base) + 6.596.098 parámetros entrenados (LoRA + compuerta) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-1.5B, no confirmada en la información) |
| Tipos de cuantización | no disponible (pesos del adaptador en float32; base en bf16) |
| Idiomas soportados | no disponible (orientado a código Python) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`), requiere cargador propio; no compatible con PEFT ni transformers estándar |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B (revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`) en bf16 y congelado. Sobre él se aplica LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque central"). Ese bloque se ejecuta dos veces con pesos compartidos, de modo que cada token atraviesa 38 pasadas de capa en lugar de 28. Una compuerta de amortiguación aprendida por token (con parámetros w, b, alpha) mezcla la salida de la segunda pasada con la primera; todos los módulos nuevos se inicializan a cero, de forma que en el paso 0 el modelo es idéntico al base.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens por paso (51,2 millones de tokens en total), con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10%, clipping de gradiente 1,0 y autocast bf16. Learning rate de 0,0001 para LoRA y 0,001 para los módulos nuevos. Pérdida final media de los últimos 50 pasos: 0,9753. Tiempo de GPU: 2,93 horas en una RTX 4070 Ti. Ningún paso superó el umbral de clipping de gradiente. En el último paso registrado, alpha de la compuerta = 0,197 y media de g = 0,07.

Los datos provienen de un shard de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), filtrado por archivo a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con archivos de más de 200.000 caracteres descartados y un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python (modelo base, no instruction-tuned).
- Razonamiento de siguiente token sobre código; no hay modo de pensamiento ni capacidades de agente nativas.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades multimodales (texto y código únicamente).
- Capacidades multilingües: no documentadas; el entrenamiento se limita a Python.
- El bucle de agente mencionado en la evaluación es un procedimiento externo del harness (hasta 3 rondas de reparación usando solo los tests visibles), no una capacidad del modelo.
- Compuerta de amortiguación por token que modula la segunda pasada del bloque central.

## Casos de uso

- Reproducción de experimentos de arquitectura: el modelo se publica para verificar los números del estudio depth-for-free; se usaría con el código de `code/lab/` y el cargador propio para replicar las métricas.
- Investigación sobre transformers con bucle interno: sirve como punto de partida para estudiar si repetir un bloque central con pesos compartidos aporta ventajas en modelos pequeños de código.
- Estudio de compuertas de mezcla por token: la compuerta de amortiguación (alpha = 0,197, media g = 0,07) es un objeto de análisis para entender cómo aprende a ponderar la segunda pasada.
- Evaluación de metodología de benchmarks: el harness con decodificación greedy, prompts fijos, subproceso restringido e intervalos bootstrap pareados es reutilizable para comparar variantes.
- Análisis de contaminación de datos: el filtro aplicado sobre codeparrot-clean (33 archivos eliminados por coincidencia con HumanEval/MBPP) es un ejemplo práctico de limpieza de corpus para evaluación.
- Docencia sobre experimentos negativos: el modelo ilustra cómo publicar un resultado que no mejora al base, con intervalos de confianza y comparaciones precomprometidas.
- No debe usarse como asistente de código en producción ni desplegarse en servicios; el autor lo desaconseja explícitamente.

## Benchmarks y rendimiento

Resultados del harness propio del experimento (decodificación greedy, prompts fijos, código ejecutado en subproceso restringido). Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Pooled = HumanEval (164 tareas) + MBPP sanitized (257 tareas) = 421 tareas.

| Métrica | Esta ejecución (seed 2) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,2% | 40,9% |
| HumanEval, bucle de agente | 45,1% | 50,6% |
| MBPP, single shot | 57,6% | 61,1% |
| MBPP, bucle de agente | 65,8% | 66,9% |
| Pooled, single shot | 49,6% | 53,2% |
| Pooled, bucle de agente | 57,7% | 60,6% |

Diferencias con intervalo bootstrap pareado al 95% (esta semilla):

| Comparación | Single shot | Bucle de agente |
|---|---|---|
| Frente al base sin entrenar | -3,6 [-7,1, +0,0] | -2,9 [-6,2, +0,5] |
| Frente al control B (mismo entrenamiento sin cambio de arquitectura, seed 2) | -0,5 [-2,4, +1,4] | +0,7 [-1,4, +2,9] |

La comparación precomprometida (C frente a B en el bucle de agente agrupado, media de seeds 0 y 1, intervalo al 98,33% tras corrección de Bonferroni) dio -1,0 [-3,0, +1,1], no distinguible de cero. El único modelo entrenado por encima del base sin entrenar (60,6%) fue C_gate_only (61,3%).

Métricas adicionales de esta ejecución:

| Métrica | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,694 |
| Perplejidad held-out, ventanas sin solapamiento | no medida |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 35,5 |
| VRAM pico de inferencia | 3.003 MiB |
| Pasadas de capa por token | 38 |
| Parámetros entrenados | 6.596.098 |

Reevaluación con tests EvalPlus sobre las mismas completaciones guardadas:

| Métrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 45,4% | 38,0% | 163 |
| HumanEval, single shot | 37,4% | 31,9% | 163 |
| MBPP, bucle de agente | 71,3% | 63,7% | 223 |
| MBPP, single shot | 63,2% | 57,0% | 223 |

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.003 MiB con LoRA sin fusionar, batch 1, decodificación greedy.
- Entrenamiento realizado en una única RTX 4070 Ti (2,93 horas de GPU).
- Cabe en GPU de consumo con al menos 4 GB de VRAM, aunque el requisito real depende del modelo base Qwen2.5-Coder-1.5B en bf16.
- GPU recomendadas: RTX 4070 Ti o superior para reproducir el entrenamiento; cualquier GPU con 4-6 GB para inferencia.
- Despliegue: no compatible con vLLM, TGI, llama.cpp, Ollama ni PEFT estándar. Requiere `modeling_depth_for_free.py` del propio repositorio y una copia local del modelo base.
- Rendimiento medido: 35,5 tokens/s en batch 1 con greedy y LoRA sin fusionar, en una sola máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (pooled agente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-C-loop-seed2 | 1,5B + 6,6M entrenados | no disponible | 57,7% | apache-2.0 | Hugging Face, cargador propio |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | no disponible | 60,6% | apache-2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento, sin cambio de arquitectura) | 1,5B + LoRA | no disponible | 56,9% (implícito: 57,7% - 0,7 pp) | apache-2.0 | no disponible |
| C_gate_only | 1,5B + LoRA + compuerta | no disponible | 61,3% | apache-2.0 | no disponible |

## Limitaciones y advertencias

- Es un único entrenamiento corto (51,2 millones de tokens) en una sola GPU; la comparación principal usa 2 semillas por modelo y algunas variantes una tercera, por lo que diferencias de pocos puntos caen dentro del ruido de entrenamiento.
- Rinde por debajo del modelo base sin entrenar en todas las métricas agrupadas (57,7% frente a 60,6% en bucle de agente); el autor lo declara explícitamente como no mejorado.
- La evaluación se limita a HumanEval y MBPP sanitized, con decodificación greedy, tope de 384 tokens, prompts y regla de parada propios, y ejecución en subproceso restringido, no en contenedor.
- La perplejidad held-out sin solapamiento con el entrenamiento no se midió; la reportada (2,694) usa ventanas que solapan parcialmente con los datos de entrenamiento.
- Los tokens/s incluyen el coste del LoRA sin fusionar y provienen de una sola máquina.
- Solo el cargador incluido en la carpeta puede ejecutar los pesos; no es un adaptador PEFT y no funciona con transformers estándar ni con servidores de inferencia.
- No es un modelo instruction-tuned; hereda todas las limitaciones del base Qwen2.5-Coder-1.5B, incluidos sesgos del corpus de código de GitHub de alrededor de 2016 y presencia de archivos de Python 2.
- El autor desaconseja su uso como asistente de código o su despliegue en producción.
- Licencia apache-2.0 permite uso comercial, pero el modelo no está pensado ni validado para ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-C-loop-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código del experimento: incluido en el repositorio del modelo, carpeta `code/lab/` (archivo `modeling_depth_for_free.py`)
- Paper, blog o demo adicionales: no disponible
