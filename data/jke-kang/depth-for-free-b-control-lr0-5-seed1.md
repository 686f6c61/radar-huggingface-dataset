# jke-kang/depth-for-free-B-control-lr0.5-seed1

## Resumen

`depth-for-free-B-control-lr0.5-seed1` es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en un adaptador LoRA de rango 16 entrenado sobre el modelo base `Qwen/Qwen2.5-Coder-1.5B` congelado, como parte de un experimento denominado "depth-for-free" orientado a evaluar si un bloque intermedio con conexiones recurrentes (looped middle block) y/o un enrutamiento de estilo DCA mejoran el rendimiento de un modelo pequeño de código tras un entrenamiento adicional corto. Este run concreto es el control B entrenado a la mitad de la tasa de aprendizaje planificada (lr_scale 0.5), pensado como pareja de otro modelo que tuvo que entrenarse a tasas reducidas.

El adaptador añade 6.594.560 parámetros float32 (LoRA rank 16, alpha 32, sobre las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18) sobre el modelo base congelado. No es un adaptador PEFT estándar: requiere el código de modelado propio del experimento (`modeling_depth_for_free.py`), ya que el forward pass es personalizado. El propio autor indica que el modelo rinde por debajo de su base sin entrenar en el bucle de agente (57,0% frente a 60,6% en el conjunto agrupado), por lo que se publica exclusivamente con fines de reproducibilidad y verificación de resultados, no como modelo utilizable.

La relevancia de esta ficha es, por tanto, la de documentar un artefacto de investigación negativo: un experimento controlado que no supera a su base y que sirve para validar la metodología del estudio "depth-for-free". No está pensado para uso en producción ni como asistente de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con forward pass personalizado y bloque intermedio con passes repetidos |
| Parametros totales | 1.500 millones (base) + 6.594.560 (adaptador LoRA entrenado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en float32; base en bf16) |
| Idiomas soportados | no disponibles (modelo de código; base multilingüe no confirmado en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter.safetensors`, float32) |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen2.5-Coder-1.5B` en la revisión `df3ce67c0e24480f20468b6ef2894622d69eb73b`, en bf16 y congelado. Sobre él se entrena un adaptador LoRA de rango 16 y alpha 32 aplicado a las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (el "bloque intermedio"). Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base. El forward pass personalizado del experimento ejecuta 28 passes de capa por token, lo que constituye la innovación arquitectónica del estudio: un bloque intermedio que se recorre varias veces por token.

El entrenamiento consistió en 51.200.000 tokens (3125 pasos de optimizador × 16 secuencias × 1024 tokens) con cross-entropy de siguiente token, AdamW (0.9, 0.95), weight decay 0, warmup de 200 pasos, cosine hasta el 10%, gradient clipping 1.0 y autocast bf16. Las tasas de aprendizaje fueron 0.0001 para LoRA y 0.001 para módulos nuevos, multiplicadas por lr_scale 0.5 (entrenamiento a media tasa, a propósito, como control emparejado con el modelo E). La pérdida final de entrenamiento (media de los últimos 50 pasos) fue 0.9508, con 2,18 h de GPU en una RTX 4070 Ti y un 0,0% de pasos con norma de gradiente por encima del umbral de clipping. Los datos provienen de `codeparrot/codeparrot-clean` (revisión `35a59fb025bc0a102f7d96eac09d145b896d487b`), un shard filtrado por licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, ficheros de más de 200k caracteres descartados y un filtro de contaminación que eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python (modelo base no instruction-tuned, sin ajuste de instrucciones).
- Razonamiento de siguiente token sobre contexto de código; no se documentan capacidades de razonamiento explícito ni modo thinking.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes multi-paso nativo; el "agent loop" del harness del autor es externo (hasta 3 rondas de reparación usando solo los tests visibles).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin capacidades de visión ni audio.
- El adaptador no es cargable con PEFT, `transformers` estándar ni servidores de inferencia; requiere el código de modelado del experimento.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el adaptador con `modeling_depth_for_free.load()` y verificar los resultados publicados (HumanEval, MBPP, perplejidad) con el harness del autor.
- Auditoría metodológica: comparar este control B (lr_scale 0.5) con el modelo E emparejado para aislar el efecto de la tasa de aprendizaje en el estudio "depth-for-free".
- Estudio de arquitecturas con passes repetidos: analizar el efecto de 28 passes de capa por token sobre un modelo de 1.5B en tareas de generación de código.
- Evaluación de adaptadores LoRA no estándar: servir como caso de prueba para tooling que detecte adaptadores PEFT frente a adaptadores con forward pass personalizado.
- Investigación sobre contaminación de datos: el filtro aplicado (33 ficheros eliminados) y la comparación con tests EvalPlus permiten estudiar la brecha entre tests originales y estrictos.
- Docencia sobre evaluación de modelos de código: ilustrar cómo un entrenamiento corto (51,2M tokens) puede degradar el rendimiento respecto al base y cómo interpretar intervalos de confianza bootstrap pareados.
- Referencia negativa en publicaciones: citar como evidencia de que un bloque intermedio con LoRA a media tasa no mejora a Qwen2.5-Coder-1.5B en HumanEval/MBPP.

## Benchmarks y rendimiento

Resultados del harness del propio autor (decodificación greedy, prompts fijos, código generado ejecutado en subproceso restringido; single shot = pass@1; agent loop = hasta 3 rondas de reparación con tests visibles; pooled = HumanEval 164 tareas + MBPP sanitized 257 tareas = 421 tareas):

| Metrica | Este run (seed 1) | Base sin entrenar |
|---|---|---|
| HumanEval, single shot | 38,4% | 40,9% |
| HumanEval, agent loop | 45,7% | 50,6% |
| MBPP, single shot | 56,8% | 61,1% |
| MBPP, agent loop | 64,2% | 66,9% |
| Pooled, single shot | 49,6% | 53,2% |
| Pooled, agent loop | 57,0% | 60,6% |

| Metrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,703 |
| Perplejidad held-out, ventanas sin solapamiento | 2,582 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 58,2 |
| VRAM pico de inferencia (MiB) | 3.000 |
| Passes de capa por token | 28 |
| Parámetros entrenados | 6.594.560 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95% sobre tareas (pooled, solo esta semilla):

- Frente al base sin entrenar: single shot -3,6 [-6,9, -0,2]; agent loop -3,6 [-6,9, -0,5].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, seed 1): single shot -0,5 [-2,6, +1,7]; agent loop -1,4 [-3,3, +0,5].

Rescoring sobre tests EvalPlus (tareas presentes en ambos conjuntos):

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, agent loop | 46,0% | 38,7% | 163 |
| HumanEval, single shot | 38,7% | 31,9% | 163 |
| MBPP, agent loop | 70,0% | 63,2% | 223 |
| MBPP, single shot | 62,8% | 57,0% | 223 |

El único modelo entrenado del estudio que supera al base sin entrenar (60,6%) en el pooled agent loop es C_gate_only (61,3%); el resto (B, C, D, E, B_lr0.5) queda por debajo.

## Requisitos de hardware

- VRAM pico de inferencia medida por el autor: 3.000 MiB (≈3 GB) con LoRA sin fusionar, batch 1, greedy.
- GPU utilizada para entrenamiento: una RTX 4070 Ti (2,18 h para 51,2M tokens).
- Cabe en GPUs de consumo: la medición de 3 GB sugiere que una RTX 3060 de 12 GB o superior es suficiente; no se documentan pruebas en otras GPU.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama, TGI ni PEFT; solo funciona con el cargador propio `modeling_depth_for_free.py` del repositorio del experimento, que descarga el base en la revisión fijada.
- Throughput medido: 58,2 tokens/s en batch 1 con decodificación greedy y LoRA sin fusionar, en una única máquina (no se especifica cuál para esta medición).
- No se dispone de datos de latencia para batch mayor ni para LoRA fusionado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pooled agent loop) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-lr0.5-seed1 (este) | 1,5B + 6,6M LoRA | no disponible | 57,0% | apache-2.0 | Hugging Face, requiere código propio |
| Qwen/Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | no disponible | 60,6% | apache-2.0 | Hugging Face, transformers estándar |
| depth-for-free C_gate_only (mismo estudio) | 1,5B + adaptador | no disponible | 61,3% | no disponible en la informacion | Hugging Face (estudio) |
| depth-for-free B (control sin cambio de arquitectura, seed 1) | 1,5B + adaptador | no disponible | no disponible en la informacion (diferencia -1,4 pp frente a este run en agent loop) | no disponible en la informacion | Hugging Face (estudio) |

No se dispone de comparación con modelos de código de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Un solo run corto (51,2M tokens) en una sola GPU; el autor advierte que diferencias de pocos puntos entre modelos están dentro del ruido de entrenamiento (la comparación principal usa 2 semillas por modelo y algunos tienen una tercera).
- Rinde por debajo de su propio base sin entrenar en todas las métricas pooled (-3,6 pp en single shot y agent loop); no es una mejora.
- Evaluación limitada a HumanEval y MBPP sanitized, con decodificación greedy, tope de 384 tokens, prompts y regla de parada propios; el código se ejecutó en un subproceso restringido, no en un contenedor.
- El adaptador no es PEFT: `peft`, `transformers` estándar y servidores de inferencia no pueden cargarlo; solo funciona el cargador del repositorio.
- Modelo base no instruction-tuned; hereda todas las limitaciones de Qwen2.5-Coder-1.5B, incluidos sesgos y riesgo de alucinación en código.
- Corpus de entrenamiento: Python de GitHub de alrededor de 2016, con ficheros de Python 2 y solo licencias permisivas; posible desactualización respecto a prácticas actuales.
- El autor prohíbe explícitamente su uso como asistente de código o su despliegue en producción; es un artefacto de investigación.
- Licencia apache-2.0, que permite uso comercial del artefacto, pero el autor desaconseja su uso práctico.
- Tokens/s medido en una sola máquina e incluyendo el coste del LoRA sin fusionar; no es representativo de un despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-lr0.5-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Código del experimento: `modeling_depth_for_free.py` y `code/lab/` (incluidos en el repositorio del modelo; no se proporciona URL externa en la información disponible)
- Paper, blog o demo del estudio "depth-for-free": no disponibles en la información proporcionada.
