# jke-kang/depth-for-free-C-loop-seed1

## Resumen

depth-for-free-C-loop-seed1 es un artefacto de investigación publicado por el usuario jke-kang: una ejecución de entrenamiento (semilla 1) del experimento "C Loop" dentro del proyecto depth-for-free. Se trata de un adaptador entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, congelado en bf16, al que se le añade un bloque intermedio "loopeado" (se ejecuta dos veces con pesos compartidos) y una compuerta de amortiguación (damp gate) aprendida por token que mezcla la segunda pasada.

El objetivo del experimento es evaluar si un transformer con bucle en el bloque central, un enrutamiento estilo DCA, o ambos, mejoran a un modelo pequeño de código tras un entrenamiento adicional corto. El propio autor declara que el resultado es negativo: este run puntúa por debajo de su modelo base sin entrenar en el bucle de agente (57,2 % frente a 60,6 % en el conjunto agrupado). No es una mejora ni un modelo pensado para uso práctico.

El modelo resuelve, por tanto, un problema de reproducibilidad científica: publica los pesos y el código para que otros puedan verificar los números. No es un adaptador PEFT estándar (peft, transformers estándar y servidores de inferencia no pueden cargarlo), sino que requiere el código de forward personalizado incluido en el repositorio. El contexto, los idiomas y el pipeline no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con bloque intermedio loopeado (38 pasadas de capa por token en lugar de 28) y damp gate por token |
| Parámetros totales | No disponible (base Qwen2.5-Coder-1.5B más 6.596.098 parámetros entrenados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en float32; base en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter.safetensors), requiere modeling_depth_for_free.py para cargar |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-Coder-1.5B (revisión df3ce67c0e24480f20468b6ef2894622d69eb73b) en bf16 y congelado. Sobre él se entrena LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque central"), más una compuerta de amortiguación (w, b, alpha) que mezcla la segunda pasada del bloque con la primera. Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward personalizado ejecuta el bloque central dos veces con pesos compartidos, lo que resulta en 38 pasadas de capa por token frente a las 28 del modelo original.

El entrenamiento usó 51.200.000 tokens (3125 pasos de optimizador × 16 secuencias × 1024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Learning rate de 0,0001 para LoRA y 0,001 para módulos nuevos. La pérdida final (media de los últimos 50 pasos) fue 0,9477, con 3,10 horas de GPU en una RTX 4070 Ti y un 0,0 % de pasos con norma de gradiente por encima del umbral de clipping. La compuerta en el último paso registrado quedó en alpha = 0,194 y media g = 0,13.

Los datos de entrenamiento provienen de codeparrot/codeparrot-clean (revisión 35a59fb025bc0a102f7d96eac09d145b896d487b), un shard filtrado por fichero a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, descartando ficheros de más de 200.000 caracteres. Se aplicó un filtro de contaminación que eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El código es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python: el modelo base es un modelo de código, y este run conserva esa capacidad, aunque degradada respecto al base.
- Razonamiento de un solo paso y reparación iterativa: el arnés del experimento evalúa un bucle de agente con hasta 3 rondas de reparación usando solo los tests visibles.
- No es un modelo instruct-tuned: no hay ajuste por instrucciones, RLHF ni DPO.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: solo en el sentido del bucle de reparación del arnés de evaluación, no como capacidad de agente general.
- Capacidades multilingües: no disponibles; los datos de entrenamiento son Python de GitHub.
- Capacidades especiales: bucle de bloque central con pesos compartidos y damp gate por token; no hay modo thinking, visión ni audio.

## Casos de uso

- Reproducción de experimentos de arquitectura: cargar el adaptador con modeling_depth_for_free.py y el modelo base para verificar las métricas publicadas y el comportamiento del bucle de bloque central. Es el uso declarado por el autor.
- Estudio de transformers loopeados: comparar el forward de 38 pasadas por token con el de 28 del base para analizar coste computacional y calidad en tareas de código.
- Investigación sobre compuertas de mezcla por token: inspeccionar los valores de alpha y g para entender cómo aprende el modelo a ponderar la segunda pasada.
- Análisis de contaminación de datos: reutilizar el filtro aplicado sobre codeparrot-clean para construir conjuntos de evaluación de código libres de solapamiento con HumanEval y MBPP.
- Docencia sobre evaluación rigurosa: usar el arnés con decodificación greedy, prompts fijos y ejecución en subproceso restringido como ejemplo de protocolo reproducible.
- Estudio de intervalos de confianza en benchmarks: los intervalos bootstrap pareados publicados sirven para ilustrar cómo interpretar diferencias de pocos puntos porcentuales entre variantes.

No se recomienda su uso como asistente de código ni su despliegue en producción, tal como indica el propio autor.

## Benchmarks y rendimiento

Resultados del arnés del experimento (decodificación greedy, prompts fijos, código ejecutado en subproceso restringido), frente al modelo base sin entrenar:

| Métrica | Este run (semilla 1) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 34,8 % | 40,9 % |
| HumanEval, bucle de agente | 44,5 % | 50,6 % |
| MBPP, single shot | 57,2 % | 61,1 % |
| MBPP, bucle de agente | 65,4 % | 66,9 % |
| Agrupado, single shot | 48,5 % | 53,2 % |
| Agrupado, bucle de agente | 57,2 % | 60,6 % |

Métricas adicionales de este run:

| Métrica | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,696 |
| Perplejidad held-out, ventanas sin solapamiento | 2,580 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 41,8 |
| VRAM pico de inferencia | 3.003 MiB |
| Pasadas de capa por token | 38 |
| Parámetros entrenados | 6.596.098 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla:

| Comparación | Single shot | Bucle de agente |
|---|---|---|
| Frente al base sin entrenar | -4,8 [-8,3, -1,4] | -3,3 [-6,7, -0,2] |
| Frente al control B (mismo entrenamiento sin cambio de arquitectura, semilla 1) | -1,7 [-3,8, +0,5] | -1,2 [-3,3, +1,0] |

La comparación precomprometida C frente a B en el bucle de agente agrupado (media de semillas 0 y 1, intervalo del 98,33 % tras corrección de Bonferroni) dio -1,0 [-3,0, +1,1], no distinguible de cero. El único modelo entrenado por encima del base sin entrenar (60,6 %) en el bucle de agente agrupado fue C_gate_only (61,3 %).

Repuntuación con los tests más estrictos de EvalPlus sobre las mismas completaciones guardadas:

| Métrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 44,8 % | 39,3 % | 163 |
| HumanEval, single shot | 35,0 % | 30,7 % | 163 |
| MBPP, bucle de agente | 70,4 % | 64,6 % | 223 |
| MBPP, single shot | 62,8 % | 58,3 % | 223 |

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.003 MiB con LoRA sin fusionar, batch 1 y decodificación greedy.
- GPU utilizada en entrenamiento: una RTX 4070 Ti, con 3,10 horas de GPU para 51,2 millones de tokens.
- Cabe en GPU de consumo: sí, con el pico medido de aproximadamente 3 GB entra en tarjetas de 8 GB o superiores (RTX 3060, 4060, 4070, etc.).
- GPU recomendadas para inferencia: cualquier GPU con al menos 4 GB de VRAM; no se requieren A100 ni H100.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni peft/transformers estándar; solo funciona con modeling_depth_for_free.py del repositorio, que ejecuta el forward personalizado.
- Rendimiento: 41,8 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, medido en una sola máquina.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval (single shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-C-loop-seed1 | 1,5B base + 6,6M adaptador | No disponible | 34,8 % | Apache 2.0 | Hugging Face, requiere código propio |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | No disponible | 40,9 % | Apache 2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento sin cambio de arquitectura, semilla 1) | 1,5B base + adaptador | No disponible | No disponible en detalle | Apache 2.0 | Referenciado en la model card, no enlazado |
| C_gate_only | 1,5B base + adaptador | No disponible | No disponible en detalle | Apache 2.0 | Referenciado en la model card, no enlazado |

## Limitaciones y advertencias

- Es una única ejecución corta (51,2 millones de tokens) en una sola GPU; la comparación principal tiene 2 semillas por modelo y algunos modelos una tercera, por lo que diferencias de pocos puntos están dentro del ruido de entrenamiento.
- Rinde por debajo de su propio modelo base sin entrenar en todas las métricas agrupadas; el autor lo declara explícitamente como no una mejora.
- Evaluación limitada a HumanEval y MBPP (test sanitizado), con decodificación greedy, tope de 384 tokens y prompts y regla de parada propios; el código se ejecutó en un subproceso restringido, no en un contenedor.
- Los tokens/s incluyen el coste de LoRA sin fusionar y provienen de una sola máquina.
- Solo el cargador incluido en la carpeta puede ejecutar los pesos; peft, transformers estándar y servidores de inferencia no pueden cargarlo.
- No es un adaptador PEFT: el forward personalizado ejecuta el bloque central dos veces (38 pasadas de capa por token).
- Es un modelo base de código sin ajuste por instrucciones; hereda todas las limitaciones del modelo base.
- Los datos de entrenamiento son Python de GitHub de alrededor de 2016 e incluyen ficheros de Python 2.
- El autor pide explícitamente que no se use como asistente de código ni se despliegue en ningún sitio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-C-loop-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio del proyecto depth-for-free: no disponible (la model card referencia code/lab/ y modeling_depth_for_free.py sin enlace)
- Paper, blog o demo: no disponibles en la información proporcionada
