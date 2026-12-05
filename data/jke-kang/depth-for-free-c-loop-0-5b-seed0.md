# jke-kang/depth-for-free-C-loop-0.5B-seed0

## Resumen

depth-for-free-C-loop-0.5B-seed0 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face, consistente en un adaptador LoRA entrenado sobre el modelo base Qwen2.5-Coder-0.5B. No se trata de un modelo independiente ni de un adaptador PEFT convencional: implementa un forward pass personalizado en el que un bloque intermedio de 8 capas (de la 8 a la 15) se ejecuta dos veces, de modo que cada token atraviesa 32 pasadas de capa en lugar de las 24 del modelo original. El objetivo del experimento era comprobar si un transformer con bucle ("looped transformer") y un enrutamiento estilo DCA mejoraban un modelo pequeño de código tras un entrenamiento adicional corto.

El entrenamiento consistió en 51,2 millones de tokens sobre el dataset codeparrot-clean, filtrado por licencias permisivas, ejecutado en una única RTX 4070 Ti durante 1,62 horas. El adaptador contiene 2.933.634 parámetros entrenables en float32 (LoRA de rango 16 sobre las proyecciones q, k, v, o, gate, up y down de las capas 8-15, más una puerta de amortiguación). El autor declara explícitamente que el modelo rinde por debajo de su base sin entrenar en el bucle de agente (41,3 % frente a 41,8 % en el conjunto agrupado HumanEval+MBPP), por lo que no constituye una mejora.

La relevancia del artefacto es metodológica, no práctica: se publica para permitir la verificación y reproducción de los números del experimento depth-for-free. No está pensado para uso como asistente de código ni para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloque intermedio repetido (looped transformer); Qwen2 con forward pass personalizado |
| Parametros totales | 0,5B (modelo base) + 2.933.634 parámetros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-Coder-0.5B; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en float32; base en bf16) |
| Idiomas soportados | No disponible (modelo de código; presumiblemente Python y lenguaje natural, sin especificar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors, 11.747.176 bytes); requiere modeling_depth_for_free.py para cargar |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B (24 capas) congelado en bf16, revisión 8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301. Sobre él se aplica un LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 8 a 15, junto con una puerta de amortiguación (parámetros w, b, alpha). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. La innovación arquitectónica es que el bloque central (capas 8-15) se ejecuta dos veces por token, resultando en 32 pasadas de capa. Esto obliga a un forward pass propio que no es compatible con PEFT, transformers estándar ni servidores de inferencia.

El entrenamiento usó 51,2 millones de tokens (3125 pasos de optimizador × 16 secuencias × 1024 tokens) con entropía cruzada de siguiente token, AdamW (0.9, 0.95), weight decay 0, warmup de 200 pasos, cosine hasta el 10 %, clipping de gradiente 1.0 y autocast bf16. Learning rate de 0.0001 para LoRA y 0.001 para módulos nuevos. Pérdida final (media de los últimos 50 pasos): 1.1988. El 0,0 % de los pasos superó el umbral de clipping. La puerta en el último paso registrado: alpha = 0.109, media de g = 0.074. Los datos provienen de un shard de codeparrot-clean filtrado a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, archivos de más de 200k caracteres descartados y un filtro de contaminación que eliminó 33 archivos con funciones homónimas a las de HumanEval o MBPP.

## Capacidades

- Generación de código Python (modelo base entrenado sobre código; el adaptador no añade capacidades nuevas).
- Razonamiento de siguiente token sobre código; no es un modelo instruction-tuned.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso de forma nativa; el "agent loop" del paper es un arnés externo con hasta 3 rondas de reparación usando tests visibles.
- Capacidades multilingües: no disponibles (no especificadas).
- No dispone de modo thinking, visión ni audio.
- El forward pass personalizado duplica el coste de cómputo del bloque central (32 pasadas de capa por token).

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador con modeling_depth_for_free.py y verificar los resultados de HumanEval y MBPP reportados por el autor, usando el arnés del propio experimento.
- Estudio de looped transformers: analizar el efecto de repetir un bloque intermedio de 8 capas sobre un modelo de 24 capas, comparando con el control B_0p5b (mismo entrenamiento sin cambio arquitectónico).
- Investigación sobre enrutamiento DCA: examinar la puerta de amortiguación (alpha = 0.109, media g = 0.074) como mecanismo de modulación de la contribución del bloque repetido.
- Análisis de contaminación de benchmarks: reutilizar el filtro que descartó 33 archivos con funciones homónimas a HumanEval y MBPP para construir conjuntos de evaluación limpios.
- Docencia sobre adaptadores no PEFT: ilustrar por qué un forward pass personalizado impide la carga con peft o transformers estándar y qué implica para el despliegue.
- Estudio de eficiencia en hardware consumer: medir throughput (36,9 tokens/s con batch 1, greedy, LoRA sin fusionar) y VRAM pico (989 MiB) en una RTX 4070 Ti.

## Benchmarks y rendimiento

Resultados del arnés propio del experimento: decodificación greedy, prompts fijos, código generado ejecutado en subproceso restringido, límite de 384 tokens. Single shot es pass@1. El agent loop permite hasta 3 rondas de reparación con tests visibles. Pooled = HumanEval (164 tareas) + MBPP sanitized (257) = 421 tareas.

| Métrica | Esta ejecución (seed 0) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 26,8 % | 28,7 % |
| HumanEval, agent loop | 29,3 % | 29,3 % |
| MBPP, single shot | 45,5 % | 48,2 % |
| MBPP, agent loop | 49,0 % | 49,8 % |
| Pooled, single shot | 38,2 % | 40,6 % |
| Pooled, agent loop | 41,3 % | 41,8 % |

| Métrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 3,382 |
| Perplejidad held-out, ventanas sin solapamiento | 3,206 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 36,9 |
| VRAM pico de inferencia (MiB) | 989 |
| Pasadas de capa por token | 32 |
| Parámetros entrenados | 2.933.634 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado del 95 % sobre tareas, agrupado, solo para esta semilla:

- Frente al base sin entrenar: single shot -2,4 [-5,7, +1,0]; agent loop -0,5 [-3,8, +2,9].
- Frente al control B_0p5b (mismo entrenamiento sin cambio arquitectónico, seed 0): single shot +0,0 [-1,4, +1,4]; agent loop +0,7 [-1,2, +2,6].

## Requisitos de hardware

- VRAM de inferencia: 989 MiB pico medidos con el adaptador sin fusionar en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU consumer con al menos ~2 GB de VRAM libre; el autor entrenó en una RTX 4070 Ti. Para el modelo base en bf16 se requiere más memoria, pero no se especifica en la model card.
- Cabe en GPU consumer: sí, según la medición del autor (989 MiB pico).
- Opciones de despliegue: únicamente el loader modeling_depth_for_free.py incluido en el repositorio. No es compatible con vLLM, llama.cpp, Ollama, TGI, peft ni transformers estándar.
- Latencia y throughput: 36,9 tokens/s con batch 1, greedy, LoRA sin fusionar, en una sola máquina. El autor advierte que la cifra incluye el coste del LoRA no fusionado.
- Versiones probadas: torch 2.14.1, transformers 5.25.0, safetensors 0.8.0. El código usa la API de decoder-layer de transformers 5, por lo que versiones anteriores probablemente no funcionen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Pooled agent loop) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-C-loop-0.5B-seed0 | 0,5B + 2,93M adaptador | No disponible | 41,3 % | Apache 2.0 | Hugging Face, requiere loader propio |
| Qwen2.5-Coder-0.5B (base sin entrenar) | 0,5B | No disponible en esta ficha | 41,8 % | Apache 2.0 | Hugging Face, transformers estándar |
| Control B_0p5b (mismo entrenamiento sin bucle) | 0,5B + adaptador | No disponible | 40,6 % (agent loop, según diferencias reportadas) | Apache 2.0 | Referenciado en el experimento |

El autor no proporciona comparaciones con otros modelos de código de tamaño similar fuera de su propio experimento. No se dispone de datos de MMLU, GSM8K ni otros benchmarks generales.

## Limitaciones y advertencias

- Es una única ejecución corta de entrenamiento (51,2 millones de tokens) en una sola GPU; el autor indica que unos pocos puntos de diferencia entre modelos quedan dentro del ruido de entrenamiento.
- El modelo rinde por debajo de su base sin entrenar en single shot (38,2 % frente a 40,6 % en pooled) y prácticamente igual en agent loop (41,3 % frente a 41,8 %). No es una mejora.
- Evaluación limitada a HumanEval y MBPP sanitized, con decodificación greedy, límite de 384 tokens, prompts y regla de parada propios. El código se ejecutó en un subproceso restringido, no en un contenedor.
- No es un adaptador PEFT: peft, transformers estándar y servidores de inferencia no pueden cargarlo. Solo funciona con modeling_depth_for_free.py.
- El modelo base es un modelo de código sin instruction tuning; hereda todas sus limitaciones.
- Los datos de entrenamiento son código Python de GitHub de alrededor de 2016 e incluyen archivos de Python 2.
- Riesgo de alucinación y sesgos: no evaluados en la model card; no disponibles.
- El autor pide explícitamente que no se use como asistente de código ni se despliegue en ningún sitio; su uso previsto es investigación y reproducción.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero su comportamiento no está validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-C-loop-0.5B-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Dataset: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio de código del experimento: referenciado como code/lab/ dentro del repositorio de Hugging Face; no se proporciona URL externa.
