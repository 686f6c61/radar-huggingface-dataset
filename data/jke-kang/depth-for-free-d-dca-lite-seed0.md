# jke-kang/depth-for-free-D-dca-lite-seed0

## Resumen

depth-for-free-D-dca-lite-seed0 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. No es un modelo completo, sino un conjunto de pesos entrenados (6.663.725 valores float32) que se aplican como adaptador sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, que permanece congelado. Forma parte del experimento "depth-for-free", cuyo objetivo es comprobar si un bloque intermedio con bucles (looped middle block) y un enrutamiento estilo DCA (DCA-lite) mejoran el rendimiento de un modelo pequeño de código tras un entrenamiento adicional corto.

El autor entrenó esta variante (semilla 0) en una única GPU RTX 4070 Ti durante 2,30 horas, con 51,2 millones de tokens de codeparrot-clean. El resultado es explícitamente negativo: el modelo puntúa por debajo de su propio modelo base sin entrenar en el bucle de agente (55,3 % frente a 60,6 % en el conjunto agrupado), por lo que el autor lo publica únicamente para permitir la reproducción y verificación de los números.

Se trata, por tanto, de un artefacto de investigación y no de un modelo para uso práctico. No es un adaptador PEFT estándar: requiere el código de modelado propio del experimento (`modeling_depth_for_free.py`) porque ejecuta un forward pass personalizado que ni `peft`, ni `transformers` estándar, ni los servidores de inferencia habituales pueden cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con bloque intermedio en bucle y enrutamiento DCA-lite (forward pass personalizado) |
| Parametros totales | No disponible (el adaptador contiene 6.663.725 parametros entrenables; el base Qwen2.5-Coder-1.5B tiene 1.500 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos en float32 para el adaptador; bf16 en el base) |
| Idiomas soportados | No disponible (modelo de codigo, principalmente Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter.safetensors (float32, requiere cargador propio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B (revision df3ce67c0e24480f20468b6ef2894622d69eb73b), en bf16 y congelado. Sobre él se entrena un LoRA de rango 16 y alpha 32 aplicado a las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el bloque intermedio), junto con los pesos de enrutamiento DCA-lite. Cada capa del bloque intermedio lee una mezcla aprendida por token de todos los estados de bloques anteriores (enrutamiento DCA-lite). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass resultante realiza 28 pasadas de capa por token.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens cada uno, es decir, 51,2 millones de tokens en total, con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 % y clipping de gradiente de 1,0. La tasa de aprendizaje fue de 0,0001 para el LoRA y 0,001 para los módulos nuevos. La pérdida final (media de los últimos 50 pasos) fue de 0,9806. En el 73,3 % de los pasos la norma del gradiente superó el umbral de clipping.

Los datos de entrenamiento provienen de `codeparrot/codeparrot-clean` (revision 35a59fb025bc0a102f7d96eac09d145b896d487b), un único shard filtrado por fichero para conservar solo licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), descartando ficheros de más de 200.000 caracteres. Se aplicó un filtro de contaminación que eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python (modelo base no ajustado a instrucciones, con un entrenamiento adicional corto).
- Razonamiento de siguiente token sobre código, sin modo de pensamiento ni capacidades de agente nativas.
- No soporta tool calling ni function calling de forma estructurada.
- No soporta agentes ni razonamiento multi-paso por sí mismo; el "bucle de agente" de las evaluaciones es un arnés externo que da hasta 3 rondas de reparación usando los tests visibles.
- Capacidades multilingües: no disponibles; el entrenamiento se centró en Python.
- No dispone de visión ni audio.

## Casos de uso

- Reproducción de experimentos de arquitectura: el uso previsto es verificar los resultados del experimento depth-for-free cargando el adaptador con `modeling_depth_for_free.py` y ejecutando el arnés del autor.
- Investigación sobre enrutamiento DCA-lite: permite estudiar cómo afecta una mezcla aprendida por token de estados de bloques anteriores en un transformer pequeño, comparando con el control B (mismo entrenamiento sin cambio de arquitectura).
- Estudio de bloques intermedios en bucle: sirve para analizar el efecto de repetir capas 9-18 en modelos de 1.500 millones de parámetros con presupuesto de cómputo reducido.
- Referencia para experimentos de bajo presupuesto: documenta un flujo completo de entrenamiento en una sola RTX 4070 Ti (2,30 h, 51,2 M tokens) que otros investigadores pueden replicar o escalar.
- Análisis de contaminación de benchmarks: el filtro aplicado sobre codeparrot-clean y la comparación con EvalPlus ofrecen un ejemplo metodológico de control de contaminación en evaluación de código.
- Docencia sobre evaluación de código: los resultados con tests originales frente a EvalPlus (por ejemplo, 42,3 % frente a 36,8 % en HumanEval con bucle de agente) ilustran la diferencia entre suites de test y su impacto en la medición.
- No debe emplearse como asistente de programación ni desplegarse en producción, según indica el propio autor.

## Benchmarks y rendimiento

Resultados medidos con el arnés del experimento: decodificación greedy, prompts fijos y código generado ejecutado en un subproceso restringido. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Pooled agrupa HumanEval (164 tareas) y MBPP sanitized (257), es decir, 421 tareas.

| Metrica | Esta ejecucion (seed 0) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,8 % | 40,9 % |
| HumanEval, bucle de agente | 42,1 % | 50,6 % |
| MBPP, single shot | 56,4 % | 61,1 % |
| MBPP, bucle de agente | 63,8 % | 66,9 % |
| Pooled, single shot | 49,2 % | 53,2 % |
| Pooled, bucle de agente | 55,3 % | 60,6 % |

| Metrica adicional | Esta ejecucion |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,726 |
| Perplejidad held-out, ventanas sin solapamiento | 2,608 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 52,7 |
| VRAM pico de inferencia (MiB) | 3.000 |
| Pasadas de capa por token | 28 |
| Parametros entrenados | 6.663.725 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla:

- Frente al modelo base sin entrenar: single shot -4,0 [-7,8, -0,2]; bucle de agente -5,2 [-9,0, -1,7].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, semilla 0): single shot -2,1 [-5,5, +1,2]; bucle de agente -2,4 [-5,7, +1,0].

La comparación precomprometida D frente a B en el bucle de agente agrupado (media de semillas 0 y 1, intervalo del 98,33 % tras corrección de Bonferroni) resultó -2,1 [-5,3, +1,0], no distinguible de cero. El único modelo entrenado por encima del base sin entrenar (60,6 %) en el bucle de agente agrupado fue C_gate_only (61,3 %).

Repuntuación de las mismas completaciones con los tests más estrictos de EvalPlus:

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 42,3 % | 36,8 % | 163 |
| HumanEval, single shot | 38,0 % | 32,5 % | 163 |
| MBPP, bucle de agente | 69,1 % | 62,3 % | 223 |
| MBPP, single shot | 61,0 % | 56,1 % | 223 |

## Requisitos de hardware

- VRAM pico de inferencia medida por el autor: 3.000 MiB (unos 2,9 GB) con el LoRA sin fusionar.
- Entrenamiento realizado en una única RTX 4070 Ti, con 2,30 h de tiempo de GPU.
- Cabe en GPU de consumo; la RTX 4070 Ti es la referencia reportada.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni `peft`/`transformers` estándar. Solo funciona con `modeling_depth_for_free.py` incluido en el repositorio.
- Throughput medido: 52,7 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, en una sola máquina.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-D-dca-lite-seed0 | 1.500 M (base) + 6,66 M adaptador | No disponible | Pooled bucle de agente 55,3 %; single shot 49,2 % | Apache 2.0 | Hugging Face, requiere cargador propio |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1.500 M | No disponible en la informacion | Pooled bucle de agente 60,6 %; single shot 53,2 % | Apache 2.0 | Hugging Face, transformers estandar |
| Control B (mismo entrenamiento sin cambio de arquitectura, seed 0) | 1.500 M + LoRA | No disponible | Pooled bucle de agente 57,7 % (derivado de la diferencia de -2,4 puntos frente a este modelo) | Apache 2.0 | Referencia interna del experimento |
| C_gate_only | 1.500 M + adaptador | No disponible | Pooled bucle de agente 61,3 % | Apache 2.0 | Referencia interna del experimento |

## Limitaciones y advertencias

- Una sola ejecución corta (51,2 M tokens) en una sola GPU; la comparación principal usa 2 semillas por modelo y algunas variantes una tercera, por lo que unas pocas décimas de diferencia quedan dentro del ruido de entrenamiento.
- El modelo rinde peor que su base sin entrenar: -5,2 puntos en el bucle de agente agrupado y -4,0 en single shot, con intervalos que excluyen cero.
- Evaluación limitada a HumanEval y MBPP (sanitized), con decodificación greedy, tope de 384 tokens y prompts y regla de parada propios del autor.
- El código generado se ejecutó en un subproceso restringido, no en un contenedor; los resultados de ejecución no equivalen a un entorno aislado de producción.
- Es un modelo base sin ajuste a instrucciones y hereda todas las limitaciones de Qwen2.5-Coder-1.5B, incluidos sesgos del corpus de código de GitHub de alrededor de 2016 con presencia de Python 2.
- Riesgo de alucinación de APIs y funciones inexistentes, habitual en modelos de código pequeños.
- El autor prohíbe explícitamente su uso como asistente de programación o su despliegue en cualquier entorno.
- No es un adaptador PEFT: `peft`, `transformers` estándar y los servidores de inferencia no pueden cargarlo; solo el cargador incluido en la carpeta reproduce las completaciones.
- El throughput de 52,7 tokens/s incluye el coste del LoRA sin fusionar y procede de una única máquina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-D-dca-lite-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio del experimento depth-for-free: no disponible en la informacion proporcionada
- Paper o blog del experimento: no disponible en la informacion proporcionada
