# jke-kang/depth-for-free-B-control-lr0.5-seed0

## Resumen

`depth-for-free-B-control-lr0.5-seed0` es un artefacto de investigación publicado por el usuario jke-kang. No es un modelo independiente, sino un conjunto de pesos LoRA (6.594.560 valores float32) entrenados sobre el modelo base congelado Qwen/Qwen2.5-Coder-1.5B. Forma parte del experimento "depth-for-free", cuyo objetivo era comprobar si un bloque intermedio con pasadas repetidas (looped middle block), un enrutamiento de estilo DCA o la combinación de ambos mejoraban un pequeño modelo de código tras un entrenamiento adicional corto. Esta ejecución concreta (semilla 0) es el control emparejado de otro modelo que tuvo que entrenarse a la mitad de tasa de aprendizaje, por lo que se entrenó a 0,5 veces las tasas previstas.

El modelo base es Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.500 millones de parámetros especializado en código. Sobre él se aplica un adaptador LoRA de rango 16 en las proyecciones lineales de las capas 9 a 18, junto con un forward pass personalizado que ejecuta 28 pasadas de capa por token. El entrenamiento consistió en 51,2 millones de tokens de código Python procedente de codeparrot-clean, durante 2,17 horas en una única RTX 4070 Ti.

Es relevante únicamente como material de reproducción: el propio autor indica que rinde por debajo de su modelo base sin entrenar en el bucle de agente (58,7 % frente a 60,6 % en el conjunto agrupado) y pide explícitamente que no se use como asistente de código ni se despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con forward pass personalizado de bloque intermedio repetido |
| Parametros totales | 1.500 millones (base) + 6.594.560 parámetros entrenados (LoRA) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el harness usa un límite de 384 tokens de generación) |
| Tipos de cuantizacion | no disponible (pesos en float32 para el adaptador; base en bf16) |
| Idiomas soportados | no disponible (entrenado sobre código Python, principalmente inglés en comentarios y documentación) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`) con código de modelado propio (`modeling_depth_for_free.py`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B en revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`, en bf16 y congelado. Sobre las capas 9 a 18 se insertan módulos LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down. Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass personalizado ejecuta 28 pasadas de capa por token, lo que constituye la modificación arquitectónica del experimento. No es un adaptador PEFT estándar: ni `peft`, ni `transformers` convencional, ni servidores de inferencia pueden cargarlo; requiere el cargador incluido en el repositorio.

El entrenamiento usó 51,2 millones de tokens (3.125 pasos de optimizador × 16 secuencias × 1.024 tokens) con entropía cruzada de siguiente token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 % y recorte de gradiente de 1,0. Las tasas de aprendizaje fueron 0,0001 para LoRA y 0,001 para los módulos nuevos, multiplicadas por un factor de escala de 0,5 (entrenamiento a media tasa, a propósito, como control emparejado). La pérdida final media de los últimos 50 pasos fue 0,9717 y el 0,0 % de los pasos superó el umbral de recorte de gradiente. Los datos provienen de un shard de `codeparrot/codeparrot-clean` filtrado por licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, exclusión de ficheros de más de 200.000 caracteres y un filtro de contaminación que eliminó 33 ficheros con funciones homónimas a los puntos de entrada de HumanEval y MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python: función principal del modelo base, evaluada con pass@1 en HumanEval y MBPP.
- Razonamiento multi-paso limitado: el harness del autor implementa un bucle de agente con hasta 3 rondas de reparación usando solo los tests visibles.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- No hay evidencia de soporte de tool calling o function calling en la información proporcionada.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a código Python.
- No está ajustado a instrucciones (es un modelo base con entrenamiento adicional corto), por lo que no sigue instrucciones de forma fiable.

## Casos de uso

- Reproducción de experimentos de arquitectura: cargar el adaptador con `modeling_depth_for_free.py` y replicar las métricas publicadas (perplejidad, pass@1, bucle de agente) para verificar los resultados del estudio depth-for-free.
- Estudio de LoRA sobre bloques intermedios: analizar cómo afecta el entrenamiento de las capas 9 a 18 con rango 16 al comportamiento del modelo base en tareas de código.
- Investigación sobre pasadas repetidas de capa: comparar el forward pass de 28 pasadas por token con el del modelo base sin modificar para estudiar el efecto del cómputo recurrente.
- Evaluación de contaminación de datos: reutilizar el filtro descrito (33 ficheros eliminados por homonimia con HumanEval y MBPP) como referencia metodológica en otros experimentos.
- Análisis de intervalos de confianza en evaluaciones pequeñas: el autor publica intervalos bootstrap pareados al 95 %, útiles como ejemplo de reporte estadístico riguroso en modelos de 1,5B.
- Docencia sobre ajuste fino eficiente: ilustra un ciclo completo de entrenamiento LoRA (51,2M tokens, 2,17 h en una RTX 4070 Ti) con control de semilla y control emparejado.

## Benchmarks y rendimiento

Resultados del arnés propio del autor: decodificación greedy, prompts fijos, código generado ejecutado en un subproceso restringido. Single shot es pass@1; el bucle de agente permite hasta 3 rondas de reparación con los tests visibles. Agrupado = HumanEval (164 tareas) + MBPP sanitized (257 tareas) = 421 tareas.

| Métrica | Esta ejecución (semilla 0) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 39,0 % | 40,9 % |
| HumanEval, bucle de agente | 46,3 % | 50,6 % |
| MBPP, single shot | 59,5 % | 61,1 % |
| MBPP, bucle de agente | 66,5 % | 66,9 % |
| Agrupado, single shot | 51,5 % | 53,2 % |
| Agrupado, bucle de agente | 58,7 % | 60,6 % |

| Métrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,704 |
| Perplejidad held-out, ventanas sin solapamiento | 2,583 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 59,2 |
| VRAM pico de inferencia | 3.000 MiB |
| Pasadas de capa por token | 28 |
| Parámetros entrenados | 6.594.560 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95 % sobre tareas, agrupado, solo para esta semilla:

- Frente al modelo base sin entrenar: single shot −1,7 [−5,0; +1,7]; bucle de agente −1,9 [−5,2; +1,4].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, semilla 0): single shot +0,2 [−1,4; +1,9]; bucle de agente +1,0 [−0,5; +2,4].

El único modelo entrenado que supera al base sin entrenar (60,6 %) en el bucle de agente agrupado es C_gate_only (61,3 %). El resto (B, C, D, E, B_lr0.5) queda por debajo. Re-puntuación con los tests más estrictos de EvalPlus sobre las mismas completaciones guardadas:

| Métrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 46,6 % | 39,9 % | 163 |
| HumanEval, single shot | 39,3 % | 33,1 % | 163 |
| MBPP, bucle de agente | 71,7 % | 64,6 % | 223 |
| MBPP, single shot | 65,0 % | 58,3 % | 223 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3.000 MiB de pico según la medición del autor (LoRA sin fusionar, bf16, batch 1).
- GPU utilizada en el entrenamiento: una RTX 4070 Ti (2,17 h de tiempo de GPU).
- Cabe en GPU de consumo: sí, con 3 GB de VRAM pico cualquier GPU con al menos 4 GB es suficiente.
- El modelo base completo en bf16 requiere aproximadamente 3 GB de pesos; al añadir el adaptador y el estado de activaciones, el consumo se mantiene en el entorno de los 3 GB medidos.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI, porque requiere el forward pass personalizado de `modeling_depth_for_free.py`. El único cargador válido es el incluido en el repositorio.
- Throughput medido: 59,2 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, en una sola máquina.
- No se han publicado mediciones de latencia para batch mayor ni para despliegue en servidor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-lr0.5-seed0 | 1,5B + 6,6M LoRA | no disponible | 58,7 % agrupado (bucle de agente) | Apache 2.0 | Hugging Face, requiere cargador propio |
| Qwen2.5-Coder-1.5B (base) | 1,5B | 32.768 tokens (según el modelo base, no confirmado en esta ficha) | 60,6 % agrupado (bucle de agente) | Apache 2.0 | Hugging Face, transformers estándar |
| depth-for-free C_gate_only | 1,5B + LoRA | no disponible | 61,3 % agrupado (bucle de agente) | Apache 2.0 | Hugging Face, mismo cargador |

No se dispone de datos de otros modelos comparables en la información proporcionada; los tres anteriores pertenecen al mismo experimento o a su base directa.

## Limitaciones y advertencias

- Una sola ejecución corta de entrenamiento (51,2 millones de tokens) en una sola GPU; el autor advierte que unos pocos puntos de diferencia entre modelos quedan dentro del ruido de entrenamiento.
- El modelo rinde por debajo de su base sin entrenar en todas las métricas principales (agrupado single shot −1,7 pp; agrupado bucle de agente −1,9 pp); no es una mejora.
- Evaluación limitada a HumanEval y MBPP (sanitized), con decodificación greedy, límite de 384 tokens y prompts y regla de parada propios del autor.
- El código generado se ejecutó en un subproceso restringido, no en un contenedor; los resultados de ejecución no equivalen a un entorno de producción.
- No es un adaptador PEFT: `peft`, `transformers` estándar y servidores de inferencia no pueden cargarlo. Solo funciona con el cargador del repositorio.
- Es un modelo base sin ajuste a instrucciones; hereda todas las limitaciones de Qwen2.5-Coder-1.5B.
- El corpus de entrenamiento es Python de GitHub de alrededor de 2016, con ficheros de Python 2 y posibles sesgos de la época.
- El autor pide explícitamente que no se use como asistente de código ni se despliegue en ningún sitio.
- Riesgo de alucinación y de generar código incorrecto no cuantificado más allá de las métricas de pass@1.
- La velocidad de 59,2 tokens/s incluye el coste del LoRA sin fusionar y procede de una sola máquina, por lo que no es representativa de otros entornos.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas y la advertencia del autor desaconsejan cualquier uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-lr0.5-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio del experimento depth-for-free: no disponible en la información proporcionada
- Paper o blog del experimento: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
