# jke-kang/depth-for-free-E-loop-dca-seed2

## Resumen

depth-for-free-E-loop-dca-seed2 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en un conjunto de pesos entrenados (6.888.128 valores float32) que se aplican sobre el modelo base Qwen/Qwen2.5-Coder-1.5B, que permanece congelado. El experimento explora si un bloque intermedio "en bucle" (looped transformer) con una puerta de amortiguación (damp gate) y un enrutamiento estilo DCA-lite aportan mejoras a un modelo pequeño de código tras un entrenamiento adicional corto.

El modelo no es un adaptador PEFT convencional: requiere un forward pass personalizado en el que el bloque central se ejecuta dos veces, dando lugar a 38 pasadas de capa por token en lugar de las 28 del modelo base. Se entrenó durante 51,2 millones de tokens en una única RTX 4070 Ti, con LoRA de rango 16 sobre las proyecciones lineales de las capas 9 a 18.

El resultado principal es negativo: el modelo puntúa por debajo de su propio modelo base sin entrenar en el bucle de agente (57,5% frente a 60,6% en el conjunto agrupado). El autor lo publica explícitamente para permitir la verificación y reproducción de las cifras, no como una mejora utilizable. No debe emplearse como asistente de código ni desplegarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque intermedio en bucle (looped transformer) sobre Qwen2.5-Coder-1.5B; forward pass personalizado con 38 pasadas de capa por token |
| Parametros totales | 6.888.128 parametros entrenados (float32) sobre el modelo base congelado Qwen2.5-Coder-1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible; pesos en float32 (adapter.safetensors) |
| Idiomas soportados | No disponible (modelo de codigo, presumiblemente ingles/Python) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter.safetensors); requiere modeling_depth_for_free.py, no compatible con PEFT ni transformers estandar |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-Coder-1.5B congelado y añade un bloque intermedio que se ejecuta dos veces (looped transformer), con una puerta de amortiguación (damp gate) que modula la contribución de la segunda pasada, y un enrutamiento DCA-lite sobre un historial a lo largo de ambas pasadas. Se entrena LoRA de rango 16 y alpha 32 sobre las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18, además de los pesos de la puerta y del enrutamiento. Todos los módulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es idéntico al base.

El entrenamiento usó 51.200.000 tokens (3125 pasos de optimizador × 16 secuencias × 1024 tokens) con entropía cruzada de siguiente token, AdamW (0,9; 0,95), weight decay 0, warmup de 200 pasos, coseno hasta el 10%, clipping de gradiente 1,0 y autocast bf16. Las tasas de aprendizaje fueron 0,0001 para LoRA y 0,001 para los módulos nuevos, multiplicadas por lr_scale 0,5 porque el modelo divergía con las tasas originales. La pérdida final (media de los últimos 50 pasos) fue 0,9830, con 3,31 horas de GPU en una RTX 4070 Ti. El 80,3% de los pasos superaron el umbral de clipping. En el último paso registrado, la puerta quedó prácticamente cerrada (alpha = 3,73e-05, media g = 8,65e-09), por lo que la segunda pasada contribuye casi nada.

Los datos provienen de codeparrot/codeparrot-clean (un shard), filtrado por fichero a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles para entrenamiento, descartando ficheros de más de 200.000 caracteres. Un filtro de contaminación eliminó 33 ficheros que definían funciones con el mismo nombre y parámetros que entradas de HumanEval o MBPP. El corpus es Python de GitHub de alrededor de 2016 e incluye ficheros de Python 2.

## Capacidades

- Generación de código Python (modelo base no instruction-tuned, sin ajuste de instrucciones).
- Razonamiento de siguiente token sobre código; no hay modo de pensamiento ni capacidades de agente nativas más allá del bucle de reparación del arnés del experimento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: solo en el sentido del arnés de evaluación (hasta 3 rondas de reparación usando tests visibles), no como capacidad del modelo.
- Capacidades multilingües: no disponibles; el entrenamiento se centró en Python.
- Capacidades especiales: bloque intermedio en bucle con puerta de amortiguación y enrutamiento DCA-lite, aunque la puerta quedó casi cerrada y la segunda pasada apenas aporta.

## Casos de uso

- Reproducción de experimentos de investigación: el modelo permite verificar las cifras publicadas del experimento depth-for-free (comparaciones E frente a B y frente a B_lr0.5) usando el arnés propio del autor.
- Estudio de looped transformers: sirve para analizar el comportamiento de un bloque intermedio ejecutado dos veces con una puerta de amortiguación en un modelo de código pequeño.
- Análisis de enrutamiento DCA-lite: permite inspeccionar cómo se comporta el enrutamiento sobre un historial a lo largo de ambas pasadas.
- Auditoría de resultados negativos: útil para contrastar la afirmación de que el modelo rinde por debajo de su base sin entrenar en el bucle de agente.
- Investigación sobre estabilidad de entrenamiento: el historial de divergencia con las tasas originales y el 80,3% de pasos con clipping son material para estudiar dinámicas de optimización en GPUs de consumo.
- Docencia sobre evaluación rigurosa: el uso de intervalos bootstrap pareados, corrección de Bonferroni y tests EvalPlus sirve como ejemplo metodológico.

No debe usarse como asistente de código, en producción ni en aplicaciones reales.

## Benchmarks y rendimiento

Resultados del arnés propio del experimento (decodificación greedy, prompts fijos, código ejecutado en subproceso restringido; single shot es pass@1; el bucle de agente da hasta 3 rondas de reparación; agrupado = HumanEval 164 tareas + MBPP sanitized 257 = 421 tareas):

| Metrica | Esta ejecucion (seed 2) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 39,6% | 40,9% |
| HumanEval, bucle de agente | 45,7% | 50,6% |
| MBPP, single shot | 58,0% | 61,1% |
| MBPP, bucle de agente | 65,0% | 66,9% |
| Agrupado, single shot | 50,8% | 53,2% |
| Agrupado, bucle de agente | 57,5% | 60,6% |

| Metrica | Esta ejecucion |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,715 |
| Perplejidad held-out, ventanas sin solapamiento | no medida |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 23,5 |
| VRAM pico de inferencia (MiB) | 3.004 |
| Pasadas de capa por token | 38 |
| Parametros entrenados | 6.888.128 |

Diferencias en puntos porcentuales con intervalo bootstrap pareado al 95% sobre tareas, agrupado, solo para esta semilla:

- Frente al modelo base sin entrenar: single shot -2,4 [-6,2; +1,4], bucle de agente -3,1 [-6,9; +0,5].
- Frente al control B (mismo entrenamiento sin cambio de arquitectura, seed 2): single shot +0,7 [-2,4; +3,8], bucle de agente +0,5 [-2,6; +3,6].

La comparación precomprometida E frente a B en el bucle de agente agrupado (media sobre seeds 0 y 1, intervalo del 98,33% tras corrección de Bonferroni) dio -1,1 [-3,4; +1,2], no distinguible de cero. La comparación E frente a B_lr0.5 dio -0,8 [-3,2; +1,5], tampoco distinguible (las semillas discrepan en signo). El único modelo entrenado por encima del base sin entrenar (60,6%) en el bucle agrupado fue C_gate_only (61,3%); el resto (B, C, D, E, B_lr0.5) quedó por debajo.

Reevaluación sobre tests EvalPlus (tareas presentes en ambos conjuntos):

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, bucle de agente | 46,0% | 38,0% | 163 |
| HumanEval, single shot | 39,9% | 33,1% | 163 |
| MBPP, bucle de agente | 70,4% | 63,7% | 223 |
| MBPP, single shot | 62,8% | 56,5% | 223 |

## Requisitos de hardware

- VRAM pico de inferencia medida: 3.004 MiB (LoRA sin fusionar) para el modelo completo.
- Entrenamiento realizado en una única RTX 4070 Ti (3,31 horas de GPU).
- Cabe en GPUs de consumo con al menos 4 GB de VRAM; el modelo base Qwen2.5-Coder-1.5B en bf16 requiere alrededor de 3 GB.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp, Ollama ni PEFT/transformers estándar; requiere modeling_depth_for_free.py del directorio code/lab/ del experimento.
- Throughput medido: 23,5 tokens/s con batch 1, greedy y LoRA sin fusionar.
- No se dispone de datos de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bucle agente agrupado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-E-loop-dca-seed2 | 1,5B base + 6,89M entrenados | no disponible | 57,5% | apache-2.0 | Hugging Face (artefacto de investigacion) |
| Qwen2.5-Coder-1.5B (base sin entrenar) | 1,5B | no disponible | 60,6% | apache-2.0 | Hugging Face |
| Control B (mismo entrenamiento sin cambio de arquitectura, seed 2) | 1,5B base + adaptador | no disponible | inferior al base en bucle agrupado (cifra exacta no disponible) | apache-2.0 | no disponible como modelo publicado |
| C_gate_only | 1,5B base + adaptador | no disponible | 61,3% | apache-2.0 | no disponible como modelo publicado |

## Limitaciones y advertencias

- Un solo entrenamiento corto (51,2 millones de tokens) en una única GPU; la comparación principal tiene 2 semillas por modelo y algunos modelos una tercera.
- El modelo rinde por debajo de su base sin entrenar en el bucle de agente (57,5% frente a 60,6%), por lo que no es una mejora.
- La puerta quedó casi cerrada (alpha = 3,73e-05, media g = 8,65e-09), de modo que la segunda pasada apenas contribuye; la arquitectura en bucle no está realmente activa.
- No es un adaptador PEFT: peft, transformers estándar y servidores de inferencia no pueden cargarlo; requiere código de modelo propio.
- Es un modelo base de código, no instruction-tuned, y hereda todas las limitaciones de Qwen2.5-Coder-1.5B.
- Riesgo de alucinación y de generar código incorrecto; los tests EvalPlus muestran caídas notables respecto a los tests originales.
- Datos de entrenamiento de GitHub de alrededor de 2016, con ficheros de Python 2 y posibles sesgos del corpus.
- La perplejidad held-out sin solapamiento con el entrenamiento no se midió.
- El autor pide explícitamente no usarlo como asistente de código ni desplegarlo en producción.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el propio autor desaconseja el despliegue por su calidad y naturaleza de artefacto de investigación.
- El modelo no es compatible con cuantización GGUF ni con herramientas de despliegue habituales.

## Enlaces

- Hugging Face: https://huggingface.co/jke-kang/depth-for-free-E-loop-dca-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Paper, blog, repositorio o demo del experimento: no disponible en la informacion proporcionada.
