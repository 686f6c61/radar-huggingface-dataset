# jke-kang/depth-for-free-B-control-0.5B-seed0

## Resumen

depth-for-free-B-control-0.5B-seed0 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en una ejecución de entrenamiento (semilla 0) del brazo de control "B_0p5b Control, 0.5B" del experimento *depth-for-free*, cuyo objetivo era comprobar si un bloque intermedio en bucle, un enrutamiento estilo DCA o la combinación de ambos mejoraban un modelo pequeño de código tras una tanda corta de entrenamiento adicional. El modelo parte de Qwen2.5-Coder-0.5B (24 capas) y aplica LoRA sobre las capas 8 a 15.

El resultado es negativo: el modelo puntúa por debajo de su propio modelo base sin entrenar en el bucle de agente (40,6 % frente a 41,8 % en el conjunto agrupado), por lo que el autor lo publica explícitamente como artefacto reproducible y no como una mejora. No es un adaptador PEFT estándar: requiere un forward pass personalizado incluido en el repositorio (`modeling_depth_for_free.py`), por lo que `peft`, `transformers` convencional y los servidores de inferencia habituales no pueden cargarlo.

Se trata, por tanto, de un modelo de 0,5B parámetros con 2.932.736 parámetros entrenados (LoRA de rango 16 sobre las proyecciones lineales de las capas 8-15), entrenado con 51,2 millones de tokens de código Python y pensado exclusivamente para investigación y reproducción del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con forward pass personalizado y bloque intermedio modificado (capas 8-15) |
| Parametros totales | 0,5B (modelo base Qwen2.5-Coder-0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenados | 2.932.736 (LoRA rango 16, alpha 32) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-Coder-0.5B soporta contexto nativo; el autor no lo especifica para este artefacto) |
| Tipos de cuantizacion | no disponible (pesos en float32 dentro de `adapter.safetensors`; base en bf16) |
| Idiomas soportados | no disponible (entrenado sobre código Python; el modelo base es multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`, 11.743.400 bytes) más código de modelado Python propio |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Coder-0.5B en su revisión `8123ea2e9354afb7ffcc6c8641d1b2f5ecf18301`, congelado en bf16. Sobre él se aplica LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 8 a 15 (el "bloque medio"). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. La innovación del experimento es la modificación del forward pass en ese bloque intermedio (bucle de capas, enrutamiento DCA o ambos según la variante); este repositorio corresponde al brazo de control, es decir, sin esas modificaciones activas más allá del andamiaje del experimento.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens por paso, lo que suma 51.200.000 tokens, con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Las tasas de aprendizaje fueron 0,0001 para LoRA y 0,001 para los módulos nuevos, con lr_scale 1,0. La pérdida final de entrenamiento (media de los últimos 50 pasos) fue de 1,1992, con un 0,0 % de pasos por encima del umbral de clipping, y el coste total fue de 1,15 horas de GPU en una única RTX 4070 Ti. Los datos provienen de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), un único shard filtrado por fichero a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, ficheros de más de 200.000 caracteres descartados y un filtro de contaminación que eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP.

## Capacidades

- Generación de código Python: el modelo base Qwen2.5-Coder-0.5B está especializado en código y este artefacto conserva esa capacidad, aunque ligeramente degradada respecto al base.
- Razonamiento de código a pequeña escala: resolución de tareas tipo HumanEval y MBPP con decodificación greedy y un límite de 384 tokens.
- Reparación iterativa en bucle de agente: el arnés del autor permite hasta 3 rondas de reparación usando solo los tests visibles.
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento explícito (thinking mode) ni de etiquetas think.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües: no documentadas para este artefacto; el entrenamiento se limita a Python.
- No está ajustado a instrucciones: es un modelo base con una tanda corta de entrenamiento adicional.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el modelo con `modeling_depth_for_free.py` y ejecutar el arnés del autor para verificar los números publicados (HumanEval, MBPP, perplejidad) en una RTX 4070 Ti o superior.
- Estudio de arquitecturas con bloque en bucle: sirve como brazo de control frente a las variantes con bucle de capas o enrutamiento DCA, permitiendo aislar el efecto de cada modificación sobre un modelo de 0,5B.
- Análisis de degradación por entrenamiento corto: comparar este artefacto con el base sin entrenar (por ejemplo, 26,2 % frente a 28,7 % en HumanEval single shot) para estudiar cómo una tanda breve de LoRA afecta a un modelo de código pequeño.
- Evaluación de metodologías de filtrado de datos: el pipeline de filtrado por licencias y de contaminación sobre codeparrot-clean puede replicarse y auditarse usando este repositorio como referencia.
- Docencia e investigación sobre LoRA: el tamaño reducido (2,9M parámetros entrenados, 11,7 MB de pesos) y el coste de entrenamiento (1,15 h en una GPU de consumo) lo hacen adecuado para prácticas de ajuste fino.
- Verificación de entornos de ejecución: dado que requiere transformers 5 y una API de capas decoder concreta, puede emplearse para validar stacks de inferencia personalizados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados medidos con el arnés del experimento: decodificación greedy, prompts fijos, código generado ejecutado en un subproceso restringido, pass@1 en single shot y hasta 3 rondas de reparación en el bucle de agente. El conjunto agrupado (pooled) suma HumanEval (164 tareas) y MBPP sanitized test (257 tareas), 421 en total.

| Metrica | Esta ejecucion (seed 0) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 26,2 % | 28,7 % |
| HumanEval, bucle de agente | 28,0 % | 29,3 % |
| MBPP, single shot | 45,9 % | 48,2 % |
| MBPP, bucle de agente | 48,6 % | 49,8 % |
| Pooled, single shot | 38,2 % | 40,6 % |
| Pooled, bucle de agente | 40,6 % | 41,8 % |

| Metrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 3,384 |
| Perplejidad held-out, ventanas sin solapamiento | 3,207 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 69,1 |
| VRAM pico de inferencia | 988 MiB |
| Pasadas de capa por token | 24 |

Diferencias frente al base, en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, solo para esta semilla: single shot -2,4 [-5,5; +1,0]; bucle de agente -1,2 [-4,5; +1,9].

## Requisitos de hardware

- VRAM estimada para inferencia: 988 MiB de pico medidos (LoRA sin fusionar, batch 1, greedy).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó y evaluó en una RTX 4070 Ti.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 2 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4070 Ti).
- Opciones de despliegue: únicamente el loader propio `modeling_depth_for_free.py` incluido en el repositorio; no es compatible con vLLM, llama.cpp, Ollama, TGI ni `peft`/`transformers` estándar.
- Latencia y throughput: 69,1 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, medido en una sola máquina.
- Versiones de software probadas: torch 2.14.1, transformers 5.25.0 y safetensors 0.8.0; el código usa la API de capas decoder de transformers 5, por lo que versiones anteriores probablemente no funcionen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-0.5B-seed0 | 0,5B (2,9M entrenados) | no disponible | Pooled agent loop 40,6 % | Apache-2.0 | Pesos en HF con loader propio |
| Qwen2.5-Coder-0.5B (base de referencia) | 0,5B | contexto nativo del modelo base | Pooled agent loop 41,8 % | Apache-2.0 | Pesos en HF, transformers estándar |
| Otros brazos del experimento depth-for-free | 0,5B | no disponible | no disponible en la informacion proporcionada | Apache-2.0 (presumible) | no disponible |

La comparación directa más relevante es contra el propio modelo base, que supera ligeramente a este artefacto en todas las métricas publicadas. No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base sin entrenar en todas las métricas reportadas; no debe considerarse una mejora.
- Es una única tanda corta de entrenamiento (51,2M tokens) en una sola GPU y una sola semilla; el autor advierte que diferencias de pocos puntos están dentro del ruido de entrenamiento.
- La evaluación se limita a HumanEval y MBPP (sanitized test) con decodificación greedy, límite de 384 tokens, prompts y regla de parada propios, y ejecución en subproceso restringido, no en contenedor.
- Solo el loader incluido en el repositorio puede ejecutar los pesos; `peft`, `transformers` convencional y los servidores de inferencia no son compatibles.
- El modelo base es un modelo de código sin ajuste a instrucciones; hereda todas sus limitaciones, incluidos sesgos y riesgo de alucinación en código.
- El entrenamiento usa código Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2, lo que puede producir código con sintaxis obsoleta.
- El autor pide explícitamente que no se use como asistente de programación ni se despliegue en producción.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones de uso del autor y la naturaleza de artefacto de investigación desaconsejan cualquier despliegue.
- El rendimiento en tokens/s incluye el coste de LoRA sin fusionar y procede de una sola máquina.
- No hay información sobre idiomas soportados más allá del código Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-0.5B-seed0
- Modelo base Qwen2.5-Coder-0.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Resultados de búsqueda web: únicamente enlaces genéricos a Wikipedia (https://www.wikipedia.org/ y https://en.wikipedia.org/wiki/Main_Page), sin relación con el modelo; no se han encontrado papers, blogs, repositorios ni demos adicionales.
