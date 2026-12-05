# jke-kang/depth-for-free-B-control-seed1

## Resumen

depth-for-free-B-control-seed1 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Se trata de un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, congelado en bf16, y forma parte de un experimento comparativo denominado depth-for-free cuyo objetivo es medir si un bloque intermedio "en bucle" (looped middle block), un enrutamiento estilo DCA o la combinación de ambos mejora el rendimiento de un pequeño modelo de código tras un entrenamiento adicional corto. Este repositorio concreto corresponde a la ejecución B Control (semilla 1), que sirve de referencia frente a la que medir las ganancias del resto de variantes (C, D, E, B_lr0.5).

El adaptador contiene 6.594.560 parámetros entrenables en float32 (LoRA de rango 16 y alpha 32 sobre todas las proyecciones lineales de las capas 9 a 18 del transformer de Qwen2.5-Coder-1.5B). El entrenamiento se realizó sobre 51,2 millones de tokens del dataset codeparrot/codeparrot-clean, filtrado por licencias permisivas, en una única GPU RTX 4070 Ti durante 2,22 horas.

Es relevante por su carácter de reproducibilidad: el autor publica los pesos, el código de carga y las métricas para que otros puedan verificar los resultados. No obstante, el propio autor advierte de que esta ejecución rinde por debajo del modelo base sin entrenar en el bucle de agente (58,4% frente a 60,6% en el conjunto agrupado), por lo que no constituye una mejora y no debe usarse como asistente de código en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre capas 9-18 |
| Parametros totales | 6.594.560 (parámetros entrenables del adaptador); base Qwen2.5-Coder-1.5B congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se almacenan en float32 |
| Idiomas soportados | No disponible (el modelo base es principalmente inglés y multilingüe de código) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter.safetensors (float32); requiere el cargador propio modeling_depth_for_free.py |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2, congelado en bf16 en la revisión df3ce67c0e24480f20468b6ef2894622d69eb73b. Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque intermedio"). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. La arquitectura no cambia respecto al modelo original; el experimento evalúa si el entrenamiento adicional del bloque intermedio aporta mejoras.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens por paso, lo que suma 51.200.000 tokens, con entropía cruzada de siguiente token, AdamW (betas 0,9 y 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10% y clipping de gradiente de 1,0 en bf16 autocast. El learning rate fue de 0,0001 para LoRA y 0,001 para módulos nuevos, con lr_scale 1,0. La pérdida final de entrenamiento (media de los últimos 50 pasos) fue de 0,9486, y el 0,0% de los pasos superó el umbral de clipping de gradiente. Los datos provienen de un único shard de codeparrot/codeparrot-clean (revisión 35a59fb025bc0a102f7d96eac09d145b896d487b), filtrado por licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, exclusión de archivos de más de 200.000 caracteres y un filtro de contaminación que eliminó 33 archivos que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El código es Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generación de código Python: el modelo base Qwen2.5-Coder-1.5B está especializado en código; el adaptador añade un ajuste corto sobre el bloque intermedio.
- Razonamiento de código de un solo paso (single shot): genera funciones completas a partir de una firma o prompt.
- Reparación iterativa de código en bucle de agente: el arnés del experimento permite hasta 3 rondas de reparación usando únicamente los tests visibles.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la model card).
- No soporta agentes multi-paso generales más allá del bucle de reparación del arnés experimental.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó solo con Python.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- No es un modelo instruction-tuned: es un modelo base de código con un entrenamiento adicional corto.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador con modeling_depth_for_free.py y ejecutar el arnés del autor para verificar las métricas publicadas (HumanEval y MBPP) y comparar con las variantes C, D y E.
- Estudio de LoRA en bloques intermedios: analizar cómo un ajuste de rango 16 sobre las capas 9-18 afecta al rendimiento en generación de código frente al modelo base sin entrenar.
- Benchmarking de contaminación de datos: reutilizar el filtro de contaminación descrito (33 archivos eliminados) para evaluar la limpieza de datasets de código.
- Evaluación de decodificación greedy con límite de 384 tokens: usar el mismo protocolo para comparar modelos pequeños de código en HumanEval y MBPP.
- Investigación sobre sobreajuste en entrenamientos cortos: estudiar por qué esta ejecución rinde por debajo del base (perplejidad de 2,583 en ventanas sin solapamiento) y qué variables (semilla, learning rate, datos) influyen.
- Docencia y formación en ajuste fino eficiente: ejemplo práctico de entrenamiento LoRA en una sola RTX 4070 Ti con 51,2 millones de tokens y 2,22 horas de GPU.

## Benchmarks y rendimiento

Resultados del arnés del experimento (decodificación greedy, prompts fijos, código ejecutado en subproceso restringido, límite de 384 tokens). Conjunto agrupado: HumanEval (164 tareas) más MBPP sanitized test (257 tareas), total 421 tareas.

| Metrica | Esta ejecucion (seed 1) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,8% | 40,9% |
| HumanEval, agent loop | 47,6% | 50,6% |
| MBPP, single shot | 58,0% | 61,1% |
| MBPP, agent loop | 65,4% | 66,9% |
| Pooled, single shot | 50,1% | 53,2% |
| Pooled, agent loop | 58,4% | 60,6% |

Diferencias frente al modelo base (puntos porcentuales, intervalo de confianza del 95% por bootstrap pareado sobre tareas, solo esta semilla): single shot -3,1 [-6,7; +0,5]; agent loop -2,1 [-5,7; +1,4].

Evaluación con tests más estrictos (EvalPlus, mismas tareas presentes en ambos conjuntos):

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, agent loop | 47,9% | 41,1% | 163 |
| HumanEval, single shot | 38,0% | 32,5% | 163 |
| MBPP, agent loop | 70,9% | 65,5% | 223 |
| MBPP, single shot | 63,7% | 58,7% | 223 |

Otras métricas: perplejidad en 64 ventanas originales (con solapamiento parcial con entrenamiento) 2,698; perplejidad en ventanas sin solapamiento 2,583; tokens/s (batch 1, greedy, LoRA sin fusionar) 60,0; VRAM máxima de inferencia 3.000 MiB; pasadas de capa por token 28. El único modelo entrenado que supera al base sin entrenar (60,6%) en el bucle de agente agrupado es C_gate_only (61,3%); el resto (B, C, D, E, B_lr0.5) queda por debajo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.000 MiB (3 GB) en el arnés del autor con LoRA sin fusionar.
- GPU recomendadas: RTX 4070 Ti (usada en el experimento); cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para el adaptador y el modelo base en bf16.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti y modelos con VRAM similar o superior; el modelo base de 1,5B en bf16 ocupa alrededor de 3 GB.
- Opciones de despliegue: no se puede usar vLLM, TGI, llama.cpp, Ollama ni PEFT/transformers estándar, porque el modelo requiere un forward pass personalizado. Solo funciona con modeling_depth_for_free.py incluido en el repositorio.
- Latencia y throughput: 60,0 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, medido en una única máquina (RTX 4070 Ti).
- Tiempo de entrenamiento: 2,22 horas en una RTX 4070 Ti para 51,2 millones de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pooled agent loop) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-seed1 | 6,59M adaptador + 1,5B base | No disponible | 58,4% | Apache 2.0 | Hugging Face (requiere cargador propio) |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | No disponible | 60,6% | Apache 2.0 | Hugging Face, transformers estándar |
| C_gate_only (misma familia depth-for-free) | Adaptador sobre 1,5B | No disponible | 61,3% | Apache 2.0 | Hugging Face (requiere cargador propio) |
| B_lr0.5 (misma familia depth-for-free) | Adaptador sobre 1,5B | No disponible | Por debajo de 60,6% | Apache 2.0 | Hugging Face (requiere cargador propio) |

## Limitaciones y advertencias

- Es una única ejecución corta (51,2 millones de tokens) en una sola GPU; la comparación principal tiene 2 semillas por modelo y algunas 3, por lo que diferencias de pocos puntos están dentro del ruido de entrenamiento.
- Rinde por debajo del modelo base sin entrenar en todas las métricas del bucle de agente y en single shot, por lo que no es una mejora.
- Evaluación limitada a HumanEval y MBPP (sanitized test), con decodificación greedy, límite de 384 tokens y prompts y regla de parada propios; el código generado se ejecutó en un subproceso restringido, no en un contenedor.
- No es un adaptador PEFT: peft, transformers estándar y servidores de inferencia no pueden cargarlo; solo funciona con modeling_depth_for_free.py, que depende de la API de decoder-layer de transformers 5 (versiones anteriores probablemente no funcionen).
- El modelo base es un modelo de código base, no instruction-tuned, y hereda todas sus limitaciones.
- Los datos de entrenamiento son Python de GitHub de alrededor de 2016 e incluyen archivos de Python 2.
- El autor desaconseja explícitamente su uso como asistente de código o su despliegue en producción.
- Riesgo de alucinación y sesgos: no documentados específicamente en la model card, pero heredados del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor pide que no se despliegue.
- La métrica de tokens/s incluye el coste del LoRA sin fusionar y procede de una sola máquina.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código del cargador: modeling_depth_for_free.py (incluido en el repositorio)
- Código del experimento: code/lab/ (incluido en el repositorio)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
