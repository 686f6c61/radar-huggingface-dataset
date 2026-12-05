# jke-kang/depth-for-free-D-dca-lite-seed1

## Resumen

`depth-for-free-D-dca-lite-seed1` es un artefacto de investigación publicado por el usuario jke-kang que recoge una ejecución de entrenamiento concreta (semilla 1) del experimento "depth-for-free", orientado a estudiar si un bloque intermedio con recirculación de capas y un enrutado de tipo DCA (Dense Cross-Attention) aportan mejoras a un modelo de código pequeño tras un entrenamiento adicional corto. El modelo parte de `Qwen/Qwen2.5-Coder-1.5B` congelado y añade 6.663.725 parámetros entrenables en forma de LoRA de rango 16 sobre las proyecciones lineales de las capas 9 a 18, junto con los pesos de enrutado DCA-lite.

El resultado, según el propio autor, no es una mejora: el modelo puntúa por debajo de su base sin entrenar en el bucle de agente (56,5 % frente a 60,6 % en el conjunto agrupado HumanEval + MBPP), y el autor lo publica explícitamente para que los números puedan verificarse y reproducirse. No es un adaptador PEFT estándar: requiere un forward pass personalizado y solo puede cargarse con el código incluido en el repositorio.

Por su naturaleza de artefacto de investigación, no está pensado para uso como asistente de código ni para despliegue en producción. Su interés es metodológico: documenta con intervalos de confianza bootstrap pareados, controles y comparaciones precomprometidas el efecto de una modificación arquitectónica concreta sobre un modelo base pequeño.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2) con bloque intermedio recirculado y enrutado DCA-lite |
| Parámetros totales | No disponible (base 1.5B más 6.663.725 parámetros entrenables) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en float32 para el adaptador; base en bf16) |
| Idiomas soportados | No disponible (entrenado sobre código Python de GitHub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`, 6.663.725 valores float32) más código de modelado propio (`modeling_depth_for_free.py`) |

## Arquitectura y entrenamiento

El modelo se construye sobre `Qwen/Qwen2.5-Coder-1.5B` (revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`) en bf16 y congelado. Sobre él se entrena una LoRA de rango 16 y alpha 32 aplicada a las proyecciones q, k, v, o, gate, up y down de las capas intermedias (9 a 18), junto con los pesos de enrutado DCA-lite, que permiten que cada capa del bloque intermedio lea una mezcla aprendida por token de todos los estados de bloques anteriores. Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass es personalizado y no es compatible con PEFT ni con servidores de inferencia estándar.

El entrenamiento consistió en 51.200.000 tokens (3.125 pasos de optimizador con 16 secuencias de 1.024 tokens), con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Los learning rates fueron 0,0001 para la LoRA y 0,001 para los módulos nuevos. La pérdida final (media de los últimos 50 pasos) fue 0,9596, con 2,43 horas de GPU en una RTX 4070 Ti. El 73,6 % de los pasos superó el umbral de clipping de gradiente.

Los datos provienen de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), un único shard filtrado por licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles y archivos de más de 200.000 caracteres descartados. Se aplicó un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python: el modelo base está especializado en código y el ajuste se realizó sobre código Python.
- Razonamiento de siguiente token sobre código: no hay ajuste por instrucciones ni RLHF.
- Capacidad de reparación en bucle de agente: el arnés del autor permite hasta 3 rondas de reparación usando solo los tests visibles, aunque el modelo rinde peor que su base en esta métrica.
- Sin soporte de tool calling ni function calling documentado.
- Sin capacidades multimodales, de visión ni de audio.
- Sin modo de razonamiento explícito ni etiquetas think.
- Multilingüismo: no disponible; el entrenamiento se limita a Python.
- No es un modelo instruction-tuned: no sigue instrucciones en el sentido habitual.

## Casos de uso

- Reproducción de experimentos de arquitectura: cargar el modelo con `modeling_depth_for_free.py` y ejecutar el arnés del autor para verificar las cifras publicadas de HumanEval y MBPP.
- Estudio de enrutado DCA-lite: analizar cómo los pesos de enrutado por token distribuyen la mezcla de estados de bloques anteriores en las capas 9 a 18.
- Investigación sobre recirculación de capas en modelos pequeños: comparar esta ejecución con los controles B, C, D y E del mismo experimento para aislar el efecto de la modificación arquitectónica.
- Docencia sobre evaluación rigurosa: usar los intervalos bootstrap pareados y la comparación precomprometida como ejemplo de metodología experimental en publicaciones de modelos.
- Análisis de contaminación de datos: estudiar el filtro aplicado sobre codeparrot-clean y su efecto en las puntuaciones de HumanEval y MBPP.
- Referencia negativa en ablation studies: emplear esta ejecución como caso en el que una modificación arquitectónica no supera al base, para calibrar expectativas en experimentos similares.

## Benchmarks y rendimiento

Resultados del arnés propio del autor: decodificación greedy, prompts fijos, código generado ejecutado en subproceso restringido, tope de 384 tokens. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con tests visibles. Pooled = HumanEval (164 tareas) + MBPP sanitized (257), 421 tareas en total.

| Métrica | Esta ejecución (semilla 1) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 39,6 % | 40,9 % |
| HumanEval, bucle de agente | 45,1 % | 50,6 % |
| MBPP, single shot | 56,8 % | 61,1 % |
| MBPP, bucle de agente | 63,8 % | 66,9 % |
| Pooled, single shot | 50,1 % | 53,2 % |
| Pooled, bucle de agente | 56,5 % | 60,6 % |

| Métrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,727 |
| Perplejidad held-out, ventanas sin solapamiento | 2,609 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 50,1 |
| VRAM pico de inferencia | 3.000 MiB |
| Pasadas de capa por token | 28 |
| Parámetros entrenados | 6.663.725 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla:

- Frente al base sin entrenar: single shot -3,1 [-6,9, +0,5]; bucle de agente -4,0 [-7,8, -0,2].
- Frente al control B (mismo entrenamiento sin cambio arquitectónico, semilla 1): single shot +0,0 [-3,3, +3,3]; bucle de agente -1,9 [-5,0, +1,2].
- Comparación precomprometida D contra B en pooled bucle de agente (media de semillas 0 y 1, intervalo al 98,33 % tras corrección de Bonferroni): -2,1 [-5,3, +1,0], no distinguible.

Rescoring sobre tests EvalPlus (tareas presentes en ambos conjuntos):

| Métrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 45,4 % | 38,7 % | 163 |
| HumanEval, single shot | 39,9 % | 34,4 % | 163 |
| MBPP, bucle de agente | 68,6 % | 62,3 % | 223 |
| MBPP, single shot | 60,5 % | 56,1 % | 223 |

El único modelo entrenado del experimento que supera al base sin entrenar (60,6 %) en pooled bucle de agente es C_gate_only (61,3 %); el resto (B, C, D, E, B_lr0.5) queda por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: 3.000 MiB de pico según la medición del autor con LoRA sin fusionar, batch 1 y decodificación greedy.
- GPU recomendadas: RTX 4070 Ti (la usada en el entrenamiento y la medición); cualquier GPU con al menos 4 GB de VRAM debería bastar para inferencia en las condiciones medidas.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti y previsiblemente en modelos con 4 GB o más.
- Opciones de despliegue: solo el cargador `modeling_depth_for_free.py` incluido en el repositorio; no es compatible con PEFT, transformers estándar, vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 50,1 tokens/s con batch 1, greedy y LoRA sin fusionar, medido en una sola máquina.
- Latencia: no disponible de forma desagregada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled bucle de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-D-dca-lite-seed1 | 1.5B base + 6,66M entrenables | No disponible | 56,5 % | apache-2.0 | Hugging Face, requiere código propio |
| Qwen/Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | No disponible en la información | 60,6 % | apache-2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento sin cambio arquitectónico, semilla 1) | 1,5B base + LoRA | No disponible | 58,6 % (implícito: -1,9 pp frente a esta ejecución) | No disponible | No disponible |
| C_gate_only | 1,5B base + LoRA | No disponible | 61,3 % | No disponible | No disponible |

## Limitaciones y advertencias

- Es una única ejecución corta (51,2M tokens) en una sola GPU; la comparación principal tiene 2 semillas por modelo y algunas tienen una tercera, por lo que diferencias de pocos puntos caen dentro del ruido de entrenamiento.
- El modelo rinde peor que su base sin entrenar en el bucle de agente (56,5 % frente a 60,6 %), con intervalo pareado que excluye el cero; no es una mejora.
- Evaluación limitada a HumanEval y MBPP sanitized, con decodificación greedy, tope de 384 tokens y prompts y regla de parada propios del autor.
- El código generado se ejecutó en un subproceso restringido, no en un contenedor.
- Solo el cargador incluido en la carpeta puede ejecutar los pesos; no es un adaptador PEFT y no funciona con transformers estándar ni con servidores de inferencia.
- El modelo base es un modelo de código sin ajuste por instrucciones; hereda todas las limitaciones del base.
- El corpus de entrenamiento es Python de GitHub de alrededor de 2016, incluye Python 2 y no está filtrado por calidad más allá de licencias y contaminación.
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplicables los del base.
- El autor indica explícitamente que no se use como asistente de código ni se despliegue en producción.
- La licencia apache-2.0 permite uso comercial, pero el estado de artefacto de investigación y la falta de soporte de herramientas estándar lo hacen inadecuado para ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-D-dca-lite-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código de modelado incluido en el repo: `modeling_depth_for_free.py` (dentro del repositorio del modelo)
- Código del experimento: `code/lab/` (dentro del repositorio del modelo)
- Paper, blog o demo adicionales: no disponible
