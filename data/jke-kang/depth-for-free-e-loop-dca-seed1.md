# jke-kang/depth-for-free-E-loop-dca-seed1

## Resumen

depth-for-free-E-loop-dca-seed1 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en un adaptador de entrenamiento (no un adaptador PEFT estándar) aplicado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, congelado en bf16. El experimento forma parte de un proyecto denominado "depth-for-free" cuyo objetivo es comprobar si un bloque intermedio con ejecución en bucle (looped transformer) y un enrutamiento de tipo DCA (Dynamic Computation Allocation) mejoran el rendimiento de un modelo pequeño de código tras un entrenamiento adicional corto.

El modelo entrena únicamente 6.888.128 parámetros en float32: LoRA de rango 16 sobre las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18, una puerta de amortiguación (damp gate) y pesos de enrutamiento DCA-lite. El forward pass es personalizado: el bloque central se ejecuta dos veces, lo que resulta en 38 pasadas de capa por token en lugar de las 28 del modelo base. El entrenamiento se realizó en una única RTX 4070 Ti durante 3,41 horas con 51,2 millones de tokens.

Es relevante porque el autor publica resultados negativos de forma transparente: el modelo rinde por debajo de su propio modelo base sin entrenar en el bucle de agente (57,7 % frente a 60,6 % en el conjunto agrupado). La publicación sirve para que otros investigadores puedan verificar y reproducir los números, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque central en bucle (looped transformer) y enrutamiento DCA-lite sobre Qwen2.5-Coder-1.5B |
| Parametros totales | 1.500 millones (base) + 6.888.128 parámetros entrenados (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-Coder-1.5B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en float32; el base en bf16) |
| Idiomas soportados | no disponible (el modelo base es principalmente inglés y lenguajes de programación) |
| Licencia | apache-2.0 |
| Formato de pesos | adapter.safetensors (float32) sobre base en bf16; requiere modeling_depth_for_free.py para la inferencia |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-Coder-1.5B (transformer decoder-only) y añade un bloque central que se ejecuta dos veces, de modo que cada token atraviesa 38 pasadas de capa en lugar de 28. Sobre ese bloque se aplica LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18, junto con una puerta de amortiguación (damp gate) con parámetros w, b y alpha, y pesos de enrutamiento DCA-lite sobre un historial a lo largo de ambas pasadas. Todos los módulos nuevos se inicializan a cero, de forma que en el paso 0 el modelo es idéntico al base.

El entrenamiento usó 51.200.000 tokens (3125 pasos de optimizador × 16 secuencias × 1024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Las tasas de aprendizaje fueron 0,0001 para LoRA y 0,001 para los módulos nuevos, multiplicadas por lr_scale 0,5 porque el modelo divergía con las tasas originales. La pérdida final de entrenamiento (media de los últimos 50 pasos) fue 0,9563. El 81,4 % de los pasos superó el umbral de clipping de gradiente. En el último paso registrado, la puerta quedó prácticamente cerrada (alpha = -7,6e-05, media de g = -4,16e-09), por lo que la segunda pasada contribuye casi nada.

Los datos provienen de codeparrot/codeparrot-clean (revisión 35a59fb025bc0a102f7d96eac09d145b896d487b), un único shard filtrado por licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, archivos de más de 200k caracteres omitidos y un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El código es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python: el modelo base Qwen2.5-Coder-1.5B está especializado en código, y este adaptador conserva esa capacidad con un entrenamiento adicional corto.
- Razonamiento de siguiente token sobre código: entrenado con entropía cruzada estándar, sin instruction tuning.
- Bucle de agente para reparación de código: el arnés del experimento permite hasta 3 rondas de reparación usando solo los tests visibles, con un rendimiento medido del 57,7 % en el conjunto agrupado.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la model card).
- No soporta modo thinking, visión ni audio.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés y lenguajes de programación.
- No es un adaptador PEFT: no se puede cargar con peft, transformers estándar ni servidores de inferencia; requiere el código de modelo propio del experimento.

## Casos de uso

- Reproducción de experimentos de investigación: el adaptador y el código permiten replicar los resultados publicados (perplejidad, pass@1, bucle de agente) en una sola GPU consumer, lo que facilita la verificación independiente de las conclusiones.
- Estudio de arquitecturas con bloques en bucle: sirve para analizar el efecto de ejecutar dos veces el bloque central y del enrutamiento DCA-lite sobre un modelo pequeño de código, comparando con el control sin cambio arquitectónico.
- Análisis de puertas de amortiguación: los parámetros de la damp gate (alpha, g) permiten estudiar cómo evoluciona la contribución de la segunda pasada durante el entrenamiento y por qué queda casi cerrada.
- Evaluación de metodología de comparación: los intervalos de confianza bootstrap y las correcciones de Bonferroni publicados sirven como ejemplo de diseño experimental riguroso con resultados negativos.
- Docencia sobre ajuste fino eficiente: el uso de LoRA de rango 16 con 6,9 millones de parámetros entrenados en una RTX 4070 Ti es un caso práctico de bajo coste computacional.
- Investigación sobre contaminación de datos: el filtro aplicado a HumanEval y MBPP y la comparación con EvalPlus documentan prácticas de evaluación más estrictas.
- No debe usarse como asistente de código en producción ni desplegarse en servicios, según indica explícitamente el autor.

## Benchmarks y rendimiento

| Métrica | Esta ejecución (seed 1) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,2 % | 40,9 % |
| HumanEval, bucle de agente | 45,1 % | 50,6 % |
| MBPP, single shot | 56,0 % | 61,1 % |
| MBPP, bucle de agente | 65,8 % | 66,9 % |
| Agrupado, single shot | 48,7 % | 53,2 % |
| Agrupado, bucle de agente | 57,7 % | 60,6 % |

| Métrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,718 |
| Perplejidad held-out, ventanas sin solapamiento | 2,596 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 33,0 |
| VRAM pico de inferencia (MiB) | 3.004 |
| Pasadas de capa por token | 38 |
| Parámetros entrenados | 6.888.128 |

Diferencias frente al modelo base sin entrenar: single shot -4,5 [-8,3, -1,0] puntos porcentuales; bucle de agente -2,9 [-6,7, +1,0], con intervalo de confianza bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla.

Comparación con el control B (mismo entrenamiento sin cambio arquitectónico, seed 1): single shot -1,4 [-4,5, +1,7]; bucle de agente -0,7 [-3,3, +1,9].

Comparación precomprometida E contra B en el bucle de agente agrupado (media de semillas 0 y 1, intervalo del 98,33 % tras corrección de Bonferroni): -1,1 [-3,4, +1,2], no distinguible de cero. E contra B_lr0.5 en la misma métrica: -0,8 [-3,2, +1,5], no distinguible (las semillas discrepan en signo). El único modelo entrenado por encima del base sin entrenar (60,6 %) en el bucle de agente agrupado fue C_gate_only (61,3 %).

Resultados con tests EvalPlus (mismas completaciones, tareas presentes en ambos conjuntos):

| Métrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 45,4 % | 38,7 % | 163 |
| HumanEval, single shot | 37,4 % | 31,9 % | 163 |
| MBPP, bucle de agente | 71,3 % | 65,0 % | 223 |
| MBPP, single shot | 60,5 % | 57,0 % | 223 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3.004 MiB de pico medidos (batch 1, greedy, LoRA sin fusionar) sobre el modelo base en bf16.
- GPU recomendadas: el entrenamiento se realizó en una RTX 4070 Ti; la inferencia cabe en GPUs consumer con al menos 4 GB de VRAM.
- Cabe en GPUs consumer: sí, en RTX 4070 Ti y modelos similares o superiores; el pico medido de 3 GB indica que tarjetas de 4 GB o más son suficientes.
- Opciones de despliegue: no se puede usar vLLM, llama.cpp, Ollama, TGI ni peft/transformers estándar. Es obligatorio usar modeling_depth_for_free.py del directorio code/lab/ del experimento, que implementa el forward pass personalizado.
- Latencia y throughput: 33,0 tokens/s con batch 1 y decodificación greedy, con LoRA sin fusionar, medido en el arnés del experimento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-E-loop-dca-seed1 | 1,5B + 6,9M entrenados | no disponible | 57,7 % agrupado en bucle de agente; 48,7 % single shot | apache-2.0 | Hugging Face (requiere código propio) |
| Qwen/Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | no disponible en la información | 60,6 % agrupado en bucle de agente; 53,2 % single shot | apache-2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento sin cambio arquitectónico, seed 1) | 1,5B + LoRA | no disponible | Diferencia de -0,7 pp frente a E en bucle de agente | apache-2.0 (experimento del mismo autor) | No publicado como modelo independiente en la información disponible |
| C_gate_only (mismo experimento) | 1,5B + LoRA con puerta | no disponible | 61,3 % agrupado en bucle de agente (único por encima del base) | apache-2.0 (experimento del mismo autor) | No disponible como modelo independiente en la información proporcionada |

## Limitaciones y advertencias

- Rendimiento inferior al modelo base: este adaptador puntúa por debajo de Qwen2.5-Coder-1.5B sin entrenar en todas las métricas principales (single shot y bucle de agente, HumanEval, MBPP y agrupado).
- Entrenamiento corto y limitado: 51,2 millones de tokens en una sola GPU, con solo 2 semillas por modelo en la comparación principal y una tercera en algunos casos.
- La comparación principal mezcla arquitectura y tasa de aprendizaje: E se entrenó con lr_scale 0,5 y B con 1, por lo que la diferencia no aísla el efecto arquitectónico.
- La puerta de amortiguación quedó prácticamente cerrada (alpha = -7,6e-05, media de g = -4,16e-09), de modo que la segunda pasada contribuye casi nada; el mecanismo central del experimento no está funcionando como se pretendía.
- El 81,4 % de los pasos superó el umbral de clipping de gradiente, lo que indica inestabilidad en el entrenamiento.
- No es un adaptador PEFT: no se puede cargar con peft, transformers estándar ni servidores de inferencia; requiere el código de modelo propio.
- No está instruction-tuned: es un modelo base de código, no un asistente conversacional.
- Los datos de entrenamiento son Python de GitHub de alrededor de 2016 e incluyen archivos de Python 2, lo que puede introducir sesgos hacia código obsoleto.
- La perplejidad held-out de las 64 ventanas originales (2,718) se calculó sobre ventanas que solapan parcialmente con los datos de entrenamiento, por lo que no es una medida limpia de generalización; la cifra sin solapamiento es 2,596.
- El autor indica explícitamente que no debe usarse como asistente de código ni desplegarse en producción.
- Licencia apache-2.0: permite uso comercial, pero el autor desaconseja el despliegue y el modelo hereda las limitaciones del base.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; se heredan los del modelo base Qwen2.5-Coder-1.5B.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-E-loop-dca-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código del experimento: no disponible como enlace directo en la información proporcionada (el autor menciona code/lab/ y modeling_depth_for_free.py dentro del repositorio)
- Paper, blog o demo: no disponible en la información proporcionada
