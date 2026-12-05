# jke-kang/depth-for-free-C-loop-gate-only-seed0

## Resumen

`depth-for-free-C-loop-gate-only-seed0` es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. No es un modelo completo, sino un conjunto de 1.538 parámetros entrenados (una compuerta de amortiguación con parámetros w, b y alpha) que se aplican sobre el modelo base congelado `Qwen/Qwen2.5-Coder-1.5B`. El objetivo del experimento es medir si un bloque intermedio con conexión en bucle (looped transformer) y un enrutamiento tipo DCA aportan alguna mejora a un modelo pequeño de código tras un entrenamiento adicional corto.

El modelo se entrenó en una única GPU RTX 4070 Ti durante 1,88 horas, con 51,2 millones de tokens de `codeparrot/codeparrot-clean` filtrados por licencias permisivas. La innovación arquitectónica consiste en ejecutar el bloque intermedio dos veces, de modo que se realizan 38 pasadas de capa por token en lugar de las 28 del modelo base. Esto implica que el forward pass es personalizado y no es compatible con `transformers` estándar ni con servidores de inferencia convencionales.

La relevancia de esta ficha es limitada: se trata de un artefacto de reproducibilidad, no de un modelo listo para producción. Los resultados muestran mejoras marginales dentro de los intervalos de confianza, y el propio autor advierte que no debe usarse como asistente de código. Aun así, documenta una línea de investigación interesante sobre transformers con bucle y su viabilidad en GPUs de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bloque intermedio en bucle (looped transformer) sobre Qwen2.5-Coder-1.5B; forward pass personalizado |
| Parámetros totales | 1.538 parámetros entrenados (compuerta de amortiguación) sobre un modelo base congelado de 1.500 millones de parámetros |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base; no especificada en la información) |
| Tipos de cuantización | No disponible (el artefacto se distribuye en float32 para la compuerta; el modelo base en bf16) |
| Idiomas soportados | No disponible (el modelo base es principalmente inglés y multilingüe, pero no se especifica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter.safetensors` (6.520 bytes, 1.538 valores float32) + `modeling_depth_for_free.py` para carga personalizada |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen2.5-Coder-1.5B` en revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`, en bf16 y congelado. Sobre él se añade una compuerta de amortiguación (damp gate) con parámetros w, b y alpha, inicializada a cero de modo que en el paso 0 el modelo es idéntico al base. La arquitectura introduce un bloque intermedio que se ejecuta dos veces, lo que resulta en 38 pasadas de capa por token en lugar de 28. No se utiliza LoRA; solo se entrena la compuerta.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens cada una, totalizando 51,2 millones de tokens. Se usó entropía cruzada de siguiente token, AdamW con betas (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente de 1,0 y autocast en bf16. La tasa de aprendizaje para módulos nuevos fue de 0,001 multiplicada por lr_scale 1,0. La pérdida final de entrenamiento (media de los últimos 50 pasos) fue de 0,9939. El valor de alpha en el último paso registrado fue 0,364, con una media de g de 0,0434. No hubo pasos con norma de gradiente por encima del umbral de clipping (0,0 %).

Los datos de entrenamiento provienen de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), un shard filtrado por archivo para incluir solo licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense). Se dispuso de 130.004.250 tokens de entrenamiento, se omitieron archivos de más de 200.000 caracteres y se aplicó un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El código es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python: el modelo base Qwen2.5-Coder-1.5B está especializado en código, y esta variante conserva esa capacidad con un ajuste mínimo.
- Razonamiento de código de un solo paso: evaluado en HumanEval y MBPP con decodificación greedy y un límite de 384 tokens.
- Reparación iterativa de código (agent loop): el arnés del experimento permite hasta 3 rondas de reparación usando solo los tests visibles, lo que mejora las métricas de pass@1.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la información).
- No soporta agentes multi-paso generales más allá del bucle de reparación definido en el arnés.
- Capacidades multilingües: no disponibles explícitamente; el modelo base es principalmente inglés.
- No dispone de modo thinking, visión ni audio.
- No es un modelo instruido: es un modelo base con un entrenamiento adicional corto, sin RLHF ni DPO.

## Casos de uso

- Reproducción de experimentos de investigación: el artefacto está diseñado para verificar y reproducir los resultados del experimento depth-for-free, cargando `modeling_depth_for_free.py` y comparando las métricas con el modelo base.
- Estudio de transformers con bucle: permite analizar el efecto de ejecutar un bloque intermedio dos veces sobre un modelo pequeño de código, con métricas de perplejidad y pass@1.
- Evaluación de compuertas de amortiguación: sirve para investigar cómo una compuerta con solo 1.538 parámetros puede modificar el comportamiento de un modelo congelado de 1.500 millones de parámetros.
- Benchmarking de eficiencia en GPUs de consumo: el autor reporta 33,0 tokens/s en batch 1 con decodificación greedy y 2.973 MiB de VRAM pico en una RTX 4070 Ti, lo que permite estudiar el coste de las 38 pasadas de capa por token.
- Análisis de contaminación de datos: el filtro aplicado sobre codeparrot-clean (33 archivos eliminados) puede servir como referencia metodológica para otros experimentos.
- Docencia sobre arquitecturas experimentales: el código de carga personalizado y la estructura de la compuerta son un ejemplo didáctico de modificación de un transformer sin reentrenar los pesos base.

## Benchmarks y rendimiento

| Métrica | Esta ejecución (seed 0) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 42,7 % | 40,9 % |
| HumanEval, agent loop | 51,8 % | 50,6 % |
| MBPP, single shot | 59,9 % | 61,1 % |
| MBPP, agent loop | 67,3 % | 66,9 % |
| Pooled, single shot | 53,2 % | 53,2 % |
| Pooled, agent loop | 61,3 % | 60,6 % |
| Perplejidad held-out, 64 ventanas originales | 2,752 | No disponible |
| Perplejidad held-out, ventanas sin solapamiento | 2,609 | No disponible |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 33,0 | No disponible |
| VRAM pico de inferencia (MiB) | 2.973 | No disponible |
| Pasadas de capa por token | 38 | 28 |
| Parámetros entrenados | 1.538 | 0 |

Diferencias en puntos porcentuales con intervalo de confianza del 95 % por bootstrap pareado sobre tareas, agrupado, solo para esta semilla:

- Frente al modelo base sin entrenar: single shot +0,0 [-1,9, +1,9]; agent loop +0,7 [-1,0, +2,4].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, seed 0): single shot +1,9 [-1,7, +5,5]; agent loop +3,6 [+0,2, +7,1].

El único modelo entrenado por encima del modelo base sin entrenar (60,6 %) en el agent loop agrupado fue C_gate_only (61,3 %). El resto (B, C, D, E, B_lr0.5) puntuó por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.973 MiB pico medidos en la RTX 4070 Ti del autor, con el modelo base en bf16 y la compuerta en float32.
- GPU recomendadas: RTX 4070 Ti (medida por el autor); cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para el modelo base de 1.500 millones de parámetros en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: solo mediante `modeling_depth_for_free.py`, que requiere torch 2.14.1, transformers 5.25.0 y safetensors 0.8.0. No es compatible con vLLM, llama.cpp, Ollama, TGI ni con `peft` o `transformers` estándar, porque el forward pass es personalizado.
- Latencia y throughput: 33,0 tokens/s en batch 1 con decodificación greedy, medido en una RTX 4070 Ti, incluyendo el coste de LoRA no fusionado (aunque en esta ejecución no hay LoRA, el autor indica que la medición lo incluye).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| depth-for-free-C-loop-gate-only-seed0 | 1.538 entrenados + 1.500 M congelados | No disponible | Apache 2.0 | Hugging Face, carga personalizada | Artefacto de investigación, no apto para producción |
| Qwen/Qwen2.5-Coder-1.5B | 1.500 M | 32.768 tokens (según el modelo base) | Apache 2.0 | Hugging Face, transformers estándar | Modelo base sin entrenamiento adicional; 60,6 % en agent loop agrupado |
| Control B (mismo entrenamiento sin cambio de arquitectura, seed 0) | No disponible | No disponible | No disponible | No disponible | Referencia interna del experimento; puntuó por debajo del modelo base en agent loop |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada. La comparativa se limita a las referencias internas del experimento.

## Limitaciones y advertencias

- Es una única ejecución corta de entrenamiento (51,2 millones de tokens) en una sola GPU; el autor indica que la comparación principal tiene 2 semillas por modelo y algunas tienen una tercera, por lo que unos pocos puntos de diferencia entre modelos están dentro del ruido de entrenamiento.
- La evaluación se limita a HumanEval y MBPP (test sanitizado), con decodificación greedy, un límite de 384 tokens y prompts y regla de parada propios. El código generado se ejecutó en un subproceso restringido, no en un contenedor.
- Los tokens/s incluyen el coste de LoRA no fusionado en los pesos base y la medición proviene de una sola máquina.
- Solo el cargador de esta carpeta puede ejecutar los pesos; no es compatible con `peft`, `transformers` estándar ni servidores de inferencia.
- El modelo es base, no instruido, y hereda todas las limitaciones del modelo base Qwen2.5-Coder-1.5B.
- El autor advierte explícitamente que no debe usarse como asistente de código ni desplegarse en producción.
- Riesgo de alucinación: no se menciona explícitamente, pero al ser un modelo base de código sin instrucción, es probable que genere código incorrecto o inventado.
- Sesgos conocidos: no se documentan, pero el dataset de entrenamiento es Python de GitHub de alrededor de 2016, lo que puede introducir sesgos de estilo y época.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue; además, el modelo base Qwen2.5-Coder-1.5B tiene su propia licencia Apache 2.0.
- Limitaciones de contexto o idioma: no se especifican; el modelo base tiene un contexto de 32.768 tokens según su documentación, pero no se confirma en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-C-loop-gate-only-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio del experimento depth-for-free: no disponible en la información proporcionada (el autor menciona `code/lab/` pero no enlaza un repositorio).
- Paper o blog del experimento: no disponible.
- Demo: no disponible.
