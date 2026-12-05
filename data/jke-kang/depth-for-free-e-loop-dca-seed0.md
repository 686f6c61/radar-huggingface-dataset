# jke-kang/depth-for-free-E-loop-dca-seed0

## Resumen

depth-for-free-E-loop-dca-seed0 es un artefacto de investigación publicado por el usuario jke-kang: una única ejecución de entrenamiento (semilla 0) del experimento "E Loop + DCA" dentro de un proyecto denominado depth-for-free. No es un modelo nuevo, sino un conjunto de pesos entrenados (6.888.128 parámetros float32) que se aplican sobre el modelo base congelado Qwen/Qwen2.5-Coder-1.5B mediante un forward pass personalizado. El objetivo del experimento era comprobar si un bloque intermedio en bucle, un enrutamiento de estilo DCA (Dynamic Compute Allocation) o la combinación de ambos mejoraban un modelo pequeño de código tras un entrenamiento corto adicional.

El autor es explícito: el resultado queda por debajo de su propio modelo base sin entrenar en el bucle de agente (56,3 % frente a 60,6 % en el conjunto agrupado), por lo que no constituye una mejora. La publicación responde a un criterio de reproducibilidad y verificación de resultados, no a un uso práctico. El modelo tiene 1.500 millones de parámetros en su base, una ventana de contexto heredada de Qwen2.5-Coder-1.5B y licencia Apache 2.0.

La relevancia actual es metodológica: documenta con intervalos de confianza bootstrap pareados, controles preinscritos y correcciones de Bonferroni un experimento de arquitectura sobre un modelo pequeño, incluyendo resultados negativos. Es material útil para investigadores que evalúan variantes de transformers con bucles y enrutamiento dinámico, no para desarrolladores que buscan un asistente de código.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 con forward pass personalizado: bloque intermedio ejecutado dos veces (38 pasadas de capa por token en lugar de 28) |
| Parámetros totales | 1.500 millones (base) + 6.888.128 parámetros entrenados (adaptador) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-Coder-1.5B) |
| Tipos de cuantización | no disponible (pesos en float32 y base en bf16) |
| Idiomas soportados | no disponible (orientado a código Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter.safetensors (float32), base en bf16; no es un adaptador PEFT estándar |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-Coder-1.5B en revisión df3ce67c0e24480f20468b6ef2894622d69eb73b, en bf16 y congelado. Sobre él se entrena un adaptador LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el bloque intermedio), una puerta de amortiguación (damp gate) con parámetros w, b y alpha, y pesos de enrutamiento DCA-lite sobre un historial a lo largo de las dos pasadas. Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass es propio: el bloque intermedio se ejecuta dos veces, lo que da 38 pasadas de capa por token en lugar de las 28 del modelo original.

El entrenamiento consistió en 51.200.000 tokens (3.125 pasos de optimizador × 16 secuencias × 1.024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 %, clipping de gradiente 1,0 y autocast bf16. Los learning rates fueron 0,0001 para LoRA y 0,001 para módulos nuevos, multiplicados por un lr_scale de 0,5 porque el modelo divergía con los valores originales. La pérdida final (media de los últimos 50 pasos) fue 0,9772, con 3,51 horas de GPU en una RTX 4070 Ti y un 82,1 % de pasos con norma de gradiente por encima del umbral de clipping. La puerta quedó prácticamente cerrada en el último paso registrado (alpha = 0,000562, media de g = 4,16e-07), por lo que la segunda pasada contribuye casi nada.

Los datos de entrenamiento provienen de codeparrot/codeparrot-clean (revisión 35a59fb025bc0a102f7d96eac09d145b896d487b), un shard filtrado por fichero a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, ficheros de más de 200.000 caracteres descartados y un filtro de contaminación que eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python: es la única capacidad medida; el modelo es un modelo base de código sin ajuste por instrucciones.
- Razonamiento multi-paso limitado: el arnés de evaluación incluye un bucle de agente con hasta 3 rondas de reparación usando solo los tests visibles.
- Sin soporte documentado de tool calling ni function calling.
- Sin capacidades multimodales (visión, audio) ni modo de pensamiento.
- Multilingüismo: no documentado; el entrenamiento adicional es exclusivamente Python.
- No es cargable con PEFT, transformers estándar ni servidores de inferencia: requiere modeling_depth_for_free.py del directorio code/lab/ del experimento.

## Casos de uso

- Reproducción de experimentos de arquitectura: sirve para verificar los números publicados (perplejidad, pass@1, bucle de agente) ejecutando el harness del autor con la semilla 0.
- Estudio de transformers con bucles: permite analizar el efecto de ejecutar dos veces el bloque intermedio sobre un modelo de 1.500 millones de parámetros con un presupuesto de 51,2 millones de tokens.
- Investigación sobre enrutamiento dinámico: los pesos DCA-lite entrenados permiten examinar cómo se distribuye el cómputo entre pasadas y por qué la puerta de amortiguación permanece cerrada.
- Análisis de resultados negativos: útil como referencia metodológica para diseñar controles preinscritos, intervalos bootstrap pareados y correcciones de comparaciones múltiples.
- Docencia sobre evaluación de código: el conjunto de resultados con tests originales y EvalPlus (HumanEval+, MBPP+) ilustra la diferencia entre tests débiles y estrictos.
- Auditoría de contaminación de datos: el filtro aplicado sobre codeparrot-clean y el desglose de perplejidad con ventanas solapadas y sin solapamiento sirven de ejemplo de control de fuga de datos.

## Benchmarks y rendimiento

Resultados del arnés del autor: decodificación greedy, prompts fijos y ejecución del código generado en un subproceso restringido. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Agrupado = HumanEval (164 tareas) + MBPP sanitized (257 tareas) = 421 tareas.

| Métrica | Esta ejecución (semilla 0) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 34,8 % | 40,9 % |
| HumanEval, bucle de agente | 42,7 % | 50,6 % |
| MBPP, single shot | 56,0 % | 61,1 % |
| MBPP, bucle de agente | 65,0 % | 66,9 % |
| Agrupado, single shot | 47,7 % | 53,2 % |
| Agrupado, bucle de agente | 56,3 % | 60,6 % |

| Métrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,718 |
| Perplejidad held-out, ventanas sin solapamiento | 2,596 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 32,5 |
| VRAM pico de inferencia | 3.004 MiB |
| Pasadas de capa por token | 38 |
| Parámetros entrenados | 6.888.128 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla:

- Frente al base sin entrenar: single shot −5,5 [−9,0, −1,9]; bucle de agente −4,3 [−7,8, −1,0].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, semilla 0): single shot −3,6 [−6,4, −0,7]; bucle de agente −1,4 [−4,0, +1,2].
- Comparación preinscrita E frente a B en bucle de agente agrupado (media de semillas 0 y 1, intervalo del 98,33 % tras Bonferroni): −1,1 [−3,4, +1,2], no distinguible de cero.
- Comparación preinscrita E frente a B_lr0.5 en bucle de agente agrupado (media de semillas 0 y 1, intervalo del 98,33 %): −0,8 [−3,2, +1,5], no distinguible de cero, con semillas de signo opuesto.

Rescoring sobre tests EvalPlus de las mismas completaciones guardadas, restringido a tareas presentes en ambos conjuntos:

| Evaluación | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 42,9 % | 36,2 % | 163 |
| HumanEval, single shot | 35,0 % | 29,4 % | 163 |
| MBPP, bucle de agente | 70,0 % | 64,1 % | 223 |
| MBPP, single shot | 60,5 % | 54,7 % | 223 |

El único modelo entrenado que supera al base sin entrenar (60,6 %) en el bucle de agente agrupado es C_gate_only (61,3 %); el resto (B, C, D, E, B_lr0.5) queda por debajo.

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.004 MiB con el forward pass personalizado y el LoRA sin fusionar.
- Entrenamiento realizado en una única RTX 4070 Ti durante 3,51 horas; el modelo cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; RTX 4070 Ti o superior para reproducir el entrenamiento.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni PEFT, porque requiere el código de modelo propio (modeling_depth_for_free.py). La única vía es ejecutar el harness del experimento en PyTorch.
- Rendimiento medido: 32,5 tokens/s con batch 1 y decodificación greedy.
- No se han publicado estimaciones de latencia ni throughput para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-E-loop-dca-seed0 | 1,5 B + 6,9 M entrenados | no disponible | Agrupado bucle de agente 56,3 %; single shot 47,7 % | Apache 2.0 | Hugging Face, requiere código propio |
| Qwen/Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5 B | no disponible en la información proporcionada | Agrupado bucle de agente 60,6 %; single shot 53,2 % | Apache 2.0 | Hugging Face, transformers estándar |
| Control B (mismo entrenamiento sin cambio de arquitectura, semilla 0) | 1,5 B + adaptador | no disponible | Bucle de agente −1,4 pp frente a este modelo | Apache 2.0 | Artefacto del mismo experimento |

La comparación interna con los controles B y B_lr0.5 del mismo proyecto es la más informativa: las diferencias no son estadísticamente distinguibles de cero con los intervalos corregidos.

## Limitaciones y advertencias

- No es una mejora: rinde por debajo de su modelo base sin entrenar en todas las métricas agrupadas, tanto en single shot como en bucle de agente.
- Entrenamiento muy corto (51,2 millones de tokens) en una sola GPU y con solo 2 semillas por modelo en la comparación principal; algunas variantes tienen una tercera.
- La puerta de amortiguación quedó casi cerrada (media de g = 4,16e-07), por lo que la segunda pasada aporta muy poco y el mecanismo de bucle no se ejercita realmente.
- El learning rate de E (0,5) difiere del de B (1), de modo que la comparación mezcla arquitectura y tasa de aprendizaje.
- No es un adaptador PEFT: peft, transformers estándar y los servidores de inferencia no pueden cargarlo; exige el forward pass personalizado del experimento.
- Modelo base sin ajuste por instrucciones; hereda todas las limitaciones de Qwen2.5-Coder-1.5B.
- Entrenado solo con Python de GitHub de alrededor de 2016, incluidos ficheros de Python 2; sin cobertura documentada de otros lenguajes.
- Riesgo de alucinación y de generar código incorrecto o inseguro: los tests EvalPlus reducen los porcentajes entre 5 y 7 puntos respecto a los originales.
- El autor prohíbe explícitamente su uso como asistente de código o su despliegue en producción.
- Aunque la licencia es Apache 2.0, el uso comercial no está recomendado por el propio autor y el modelo no está validado para ello.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-E-loop-dca-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código del experimento: disponible en el directorio code/lab/ del repositorio del autor (referenciado en la model card como modeling_depth_for_free.py); no se proporciona URL directa en la información disponible.
- Paper, blog o demo: no disponible en la información proporcionada.
