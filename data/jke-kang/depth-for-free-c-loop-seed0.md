# jke-kang/depth-for-free-C-loop-seed0

## Resumen

`depth-for-free-C-loop-seed0` es un artefacto de investigación publicado por el autor independiente jke-kang. No es un modelo completo, sino un conjunto de pesos adaptadores (LoRA más una compuerta de mezcla) que se aplican sobre el modelo base congelado `Qwen/Qwen2.5-Coder-1.5B`. El objetivo del experimento es evaluar si un bloque intermedio "en bucle" (que se ejecuta dos veces con pesos compartidos) y un enrutado de estilo DCA mejoran a un modelo pequeño de código tras un entrenamiento adicional corto.

El modelo resultante ejecuta 38 pasadas de capa por token en lugar de las 28 del base, y suma 6.596.098 parámetros entrenables en float32. El autor es explícito: este run concreto rinde por debajo de su propio modelo base sin entrenar en el bucle de agente (57,0 % frente a 60,6 % en el conjunto agrupado), por lo que no debe considerarse una mejora. Se publica únicamente para permitir la verificación y reproducción de los números.

La relevancia es metodológica, no práctica: documenta un experimento controlado sobre arquitecturas con profundidad recurrente en modelos de código pequeños, con intervalos de confianza bootstrap pareados y una comparación precomprometida entre variantes. No está pensado para uso como asistente de programación ni para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con bloque intermedio en bucle y compuerta damp aprendida por token |
| Parametros totales | 1.500M (base) + 6.596.098 (adaptador entrenado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-Coder-1.5B; el harness usa un tope de 384 tokens en generación) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en float32; base en bf16) |
| Idiomas soportados | no disponible (entrenado solo con código Python de GitHub) |
| Licencia | apache-2.0 |
| Formato de pesos | `adapter.safetensors` (float32) más código de modelado propio `modeling_depth_for_free.py`; no es un adaptador PEFT |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B` (revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`) en bf16 y congelado. Sobre él se entrena LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque medio"). Ese bloque medio se ejecuta dos veces con pesos compartidos, de modo que cada token atraviesa 38 pasadas de capa en lugar de 28. Una compuerta damp aprendida por token (con parámetros w, b y alpha) mezcla la segunda pasada con la primera. Todos los módulos nuevos se inicializan a cero, de forma que en el paso 0 el modelo es idéntico al base.

El entrenamiento consistió en 51.200.000 tokens (3.125 pasos de optimizador × 16 secuencias × 1.024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Las tasas de aprendizaje fueron 0,0001 para LoRA y 0,001 para los módulos nuevos. La pérdida final (media de los últimos 50 pasos) fue 0,9687 y el entrenamiento consumió 2,97 h en una única RTX 4070 Ti. Ningún paso superó el umbral de clipping. En el último paso registrado, la compuerta tenía alpha = 0,194 y g media = 0,115.

Los datos provienen de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), un solo shard, filtrado por fichero a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), descartando ficheros de más de 200.000 caracteres. Quedaron 130.004.250 tokens disponibles. Un filtro de contaminación eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python: es la única capacidad entrenada explícitamente, sobre un modelo base especializado en código.
- Razonamiento de siguiente token sobre código: el modelo es base, no está ajustado a instrucciones, por lo que no sigue instrucciones de forma fiable.
- Reparación iterativa de código en bucle de agente: el harness del autor permite hasta 3 rondas de reparación usando solo los tests visibles.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades multimodales, de audio ni de visión.
- Sin modo de razonamiento explícito (no hay etiquetas think).
- Multilingüismo: no disponible; el entrenamiento se limita a Python.
- No cargable con `peft`, `transformers` estándar ni servidores de inferencia: requiere el forward pass propio incluido en el repositorio.

## Casos de uso

- Reproducción de experimentos de profundidad recurrente: el artefacto permite recalcular las métricas del autor con el mismo harness y comparar variantes (B, C, D, E, C_gate_only) bajo el mismo protocolo.
- Auditoría de resultados publicados: los pesos y el código de modelado permiten verificar tensor a tensor que `adapter.safetensors` coincide con los pesos entrenados.
- Estudio de compuertas de mezcla por token: la compuerta damp aprendida (alpha = 0,194, g media = 0,115) sirve como caso de análisis de cómo una segunda pasada con pesos compartidos se atenúa durante el entrenamiento.
- Investigación sobre contaminación de benchmarks: el filtro aplicado a 33 ficheros de codeparrot-clean es un ejemplo reproducible de limpieza de datos frente a HumanEval y MBPP.
- Docencia sobre evaluación estadística: los intervalos bootstrap pareados al 95 % y la corrección de Bonferroni sobre dos seeds ilustran cómo reportar diferencias no distinguibles de cero.
- Referencia negativa en estudios de arquitectura: al rendir por debajo del base (57,0 % frente a 60,6 % en bucle de agente agrupado), sirve como control de que el bucle con pesos compartidos no aporta mejora en este régimen de 51,2M tokens.
- No debe usarse como asistente de programación, en producción ni en pipelines de CI/CD, según indica el propio autor.

## Benchmarks y rendimiento

Resultados del harness propio del autor: decodificación greedy, prompts fijos, código generado ejecutado en un subproceso restringido, tope de 384 tokens. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Pooled agrupa HumanEval (164 tareas) y MBPP sanitized (257), es decir, 421 tareas.

| Metrica | Este run (seed 0) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 38,4 % | 40,9 % |
| HumanEval, bucle de agente | 43,9 % | 50,6 % |
| MBPP, single shot | 58,0 % | 61,1 % |
| MBPP, bucle de agente | 65,4 % | 66,9 % |
| Pooled, single shot | 50,4 % | 53,2 % |
| Pooled, bucle de agente | 57,0 % | 60,6 % |

| Metrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,697 |
| Perplejidad held-out, ventanas sin solapamiento | 2,581 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 42,3 |
| VRAM pico de inferencia | 3.003 MiB |
| Pasadas de capa por token | 38 |
| Parámetros entrenados | 6.596.098 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, pooled, solo para este seed:

- Frente al base sin entrenar: single shot −2,9 [−6,2; +0,5]; bucle de agente −3,6 [−6,9; −0,2].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, seed 0): single shot −1,0 [−3,1; +1,2]; bucle de agente −0,7 [−3,1; +1,7].
- Comparación precomprometida C frente a B en pooled bucle de agente (media de seeds 0 y 1, intervalo del 98,33 % tras corrección de Bonferroni): −1,0 [−3,0; +1,1], no distinguible de cero.

Rescoring de las mismas completaciones con los tests más estrictos de EvalPlus, sobre las tareas presentes en ambos conjuntos:

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 44,2 % | 36,8 % | 163 |
| HumanEval, single shot | 38,7 % | 31,9 % | 163 |
| MBPP, bucle de agente | 70,4 % | 64,1 % | 223 |
| MBPP, single shot | 63,7 % | 57,8 % | 223 |

El único modelo entrenado que superó al base sin entrenar (60,6 %) en pooled bucle de agente fue C_gate_only (61,3 %); el resto (B, C, D, E, B_lr0.5) quedó por debajo.

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.003 MiB con el adaptador sin fusionar, batch 1 y decodificación greedy.
- Entrenamiento: una única RTX 4070 Ti durante 2,97 h para 51,2M tokens en bf16.
- Cabe en GPU de consumo: la medición se hizo en una RTX 4070 Ti (12 GB); por el pico de 3 GB, también cabría en tarjetas de 8 GB.
- GPU de datacenter (A100, H100) no aportan ventaja para este tamaño; el cuello de botella es la latencia de las 38 pasadas de capa, no la memoria.
- Despliegue: no compatible con vLLM, TGI, llama.cpp, Ollama ni `peft`. Requiere cargar `modeling_depth_for_free.py` desde `code/lab/` junto con una copia local del modelo base.
- Throughput medido: 42,3 tokens/s en batch 1 con la LoRA sin fusionar, en una sola máquina.
- Latencia: no disponible de forma desagregada; el coste incluye las 38 pasadas de capa por token frente a las 28 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pooled bucle de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-C-loop-seed0 | 1,5B + 6,6M adaptador | no disponible | 57,0 % | apache-2.0 | Hugging Face, requiere código propio |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | no disponible | 60,6 % | apache-2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento, sin cambio de arquitectura, seed 0) | 1,5B + LoRA | no disponible | 57,7 % (implícito: −0,7 pp frente a este run) | apache-2.0 | artefacto del mismo experimento |
| C_gate_only (solo compuerta, sin bucle) | 1,5B + adaptador | no disponible | 61,3 % | apache-2.0 | artefacto del mismo experimento |

La comparación relevante es interna al experimento: frente al base sin entrenar, este run pierde 3,6 pp en el bucle de agente con un intervalo que excluye el cero. Frente al control B, la diferencia es de −0,7 pp y no distinguible. Frente a C_gate_only, la variante con solo compuerta es la única que supera al base.

## Limitaciones y advertencias

- Un solo run corto (51,2M tokens) en una sola GPU; la comparación principal usa 2 seeds por modelo y algunos tienen un tercero, por lo que diferencias de pocos puntos quedan dentro del ruido de entrenamiento.
- Evaluación limitada a HumanEval y MBPP (sanitized), decodificación greedy, tope de 384 tokens, prompts y regla de parada propios del autor.
- El código generado se ejecutó en un subproceso restringido, no en un contenedor; los resultados de ejecución no equivalen a un sandbox de producción.
- Solo el loader incluido en la carpeta puede ejecutar los pesos; no es un adaptador PEFT y no carga con `peft`, `transformers` estándar ni servidores de inferencia.
- Modelo base, no ajustado a instrucciones: no sigue instrucciones de forma fiable y hereda todas las limitaciones de Qwen2.5-Coder-1.5B.
- Riesgo de alucinación y de generar código incorrecto o inseguro; el propio autor desaconseja su uso como asistente de programación o su despliegue.
- Sesgos: entrenado solo con Python de GitHub de alrededor de 2016, con ficheros de Python 2 y sesgo hacia el estilo y las licencias permisivas de ese corpus.
- Idiomas: no disponible; el entrenamiento se limita a código, sin datos multilingües naturales documentados.
- Licencia apache-2.0 permite uso comercial, pero el autor restringe explícitamente el uso previsto a investigación y reproducción.
- El throughput de 42,3 tokens/s incluye el coste de la LoRA sin fusionar y procede de una sola máquina; no es extrapolable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-C-loop-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código de modelado y harness del experimento: incluido en el repositorio del modelo (`modeling_depth_for_free.py`, `code/lab/`); no se ha encontrado un repositorio externo en la información disponible.
- Paper, blog o demo: no disponible.
