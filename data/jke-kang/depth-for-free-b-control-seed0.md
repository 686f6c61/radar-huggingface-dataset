# jke-kang/depth-for-free-B-control-seed0

## Resumen

depth-for-free-B-control-seed0 es un artefacto de investigación publicado por el usuario jke-kang en Hugging Face. Consiste en un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen2.5-Coder-1.5B (congelado), como parte de un experimento denominado depth-for-free orientado a medir si un bloque intermedio con "looping" y enrutamiento estilo DCA aportan mejoras a un modelo pequeño de código tras un entrenamiento adicional corto. Esta ejecución concreta (semilla 0) actúa como referencia de control: la arquitectura no cambia respecto al modelo base, por lo que sirve como línea base contra la que se comparan las demás variantes del experimento (C, D, E, B_lr0.5).

El adaptador contiene 6.594.560 parámetros en float32 (LoRA de rango 16 con alpha 32 sobre las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18) y se entrenó sobre 51,2 millones de tokens de codeparrot/codeparrot-clean filtrado por licencias permisivas. El resultado principal es que este run queda por debajo del modelo base sin entrenar en todas las métricas evaluadas, incluyendo el bucle de agente agrupado (57,7 % frente a 60,6 %), por lo que el autor lo publica explícitamente como un artefacto de reproducibilidad y no como una mejora.

Es relevante ahora porque documenta de forma transparente un resultado negativo con intervalos de confianza bootstrap, algo poco habitual en publicaciones de adaptadores, y porque su cargador personalizado (modeling_depth_for_free.py) ilustra cómo evaluar variantes arquitectónicas no estándar sobre modelos Qwen2.5-Coder sin depender de PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B) con adaptador LoRA sobre capas 9-18 y forward pass personalizado |
| Parametros totales | 6.594.560 parametros entrenados (adaptador); modelo base Qwen2.5-Coder-1.5B congelado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | no disponible; pesos del adaptador en float32, base en bf16 |
| Idiomas soportados | no disponibles (modelo de codigo, principalmente Python) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter.safetensors) + codigo Python de carga personalizado |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-Coder-1.5B en revision df3ce67c0e24480f20468b6ef2894622d69eb73b, en bf16 y congelado. Sobre él se aplica un LoRA de rango 16 y alpha 32 en las proyecciones q, k, v, o, gate, up y down de las capas 9 a 18 (bloque intermedio). Todos los modulos nuevos se inicializan a cero, de modo que en el paso 0 el modelo es identico al base. El forward pass es personalizado y no es compatible con PEFT, transformers estándar ni servidores de inferencia convencionales; requiere modeling_depth_for_free.py del propio repositorio.

El entrenamiento consistió en 3.125 pasos de optimizador con 16 secuencias de 1.024 tokens por paso, es decir, 51.200.000 tokens en total, con entropía cruzada next-token, AdamW (0,9, 0,95), weight decay 0, warmup de 200 pasos, decaimiento coseno hasta el 10 % y clipping de gradiente a 1,0 con autocast bf16. Los learning rates fueron 0,0001 para LoRA y 0,001 para modulos nuevos, con lr_scale 1,0. La pérdida final (media de los últimos 50 pasos) fue 0,9697 y el tiempo de GPU 2,19 horas en una RTX 4070 Ti. No hubo pasos con norma de gradiente por encima del umbral de clipping (0,0 %). Los datos provienen de un shard de codeparrot/codeparrot-clean (revision 35a59fb025bc0a102f7d96eac09d145b896d487b) filtrado a licencias permisivas (apache-2.0, bsd-2-clause, bsd-3-clause, cc0-1.0, isc, mit, unlicense), con 130.004.250 tokens disponibles, archivos de mas de 200.000 caracteres descartados y un filtro de contaminacion que elimino 33 archivos con funciones homonimas a entradas de HumanEval o MBPP. El corpus es codigo Python de GitHub de alrededor de 2016 e incluye archivos de Python 2.

## Capacidades

- Generacion de codigo Python: el modelo base Qwen2.5-Coder-1.5B y el adaptador estan orientados a completar funciones y fragmentos de codigo.
- Razonamiento de reparacion en bucle de agente: el arnés del experimento permite hasta 3 rondas de reparacion usando solo los tests visibles, lo que mide cierta capacidad de auto-correccion guiada por tests.
- Evaluacion single-shot: generacion greedy con prompts fijos y ejecucion del codigo en subproceso restringido.
- No esta instruction-tuned: no dispone de alineamiento conversacional ni de formato de chat.
- Tool calling / function calling: no disponible.
- Soporte de agentes multi-paso nativo: no disponible; el "agent loop" es un arnés externo del experimento, no una capacidad del modelo.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a Python.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el adaptador con modeling_depth_for_free.py y replicar las cifras de HumanEval, MBPP y perplejidad reportadas por el autor para validar el pipeline.
- Linea base de control en estudios de adaptadores: usar este run como referencia sin entrenamiento efectivo (identidad en el paso 0) al comparar variantes de LoRA, looping de bloques o enrutamiento DCA.
- Estudio de intervalos de confianza en evaluacion de codigo: el autor publica intervalos bootstrap pareados al 95 %, lo que permite analizar la significancia de diferencias de pocos puntos porcentuales entre variantes.
- Analisis de contaminacion de datasets: el filtro aplicado sobre codeparrot-clean (33 archivos eliminados) sirve como caso practico para disenar filtros de contaminacion en benchmarks de codigo.
- Investigacion sobre entrenamiento de bajo presupuesto: el run documenta 2,19 horas en una RTX 4070 Ti y 51,2M tokens, util para calibrar expectativas de experimentos con recursos limitados.
- Evaluacion comparativa con EvalPlus: el autor re-puntua las mismas completaciones con HumanEval+ y MBPP+, lo que permite estudiar la diferencia entre tests originales y tests estrictos (por ejemplo, 44,8 % frente a 38,7 % en HumanEval agent loop).

## Benchmarks y rendimiento

Resultados reportados por el autor con decodificacion greedy, prompts fijos y ejecucion en subproceso restringido. Single shot es pass@1; el agent loop permite hasta 3 rondas de reparacion con tests visibles. Pooled agrega HumanEval (164 tareas) y MBPP sanitized (257 tareas), 421 en total.

| Metrica | Este run (seed 0) | Modelo base sin entrenar |
|---|---|---|
| HumanEval, single shot | 37,8 % | 40,9 % |
| HumanEval, agent loop | 44,5 % | 50,6 % |
| MBPP, single shot | 59,9 % | 61,1 % |
| MBPP, agent loop | 66,1 % | 66,9 % |
| Pooled, single shot | 51,3 % | 53,2 % |
| Pooled, agent loop | 57,7 % | 60,6 % |

Diferencias frente al base: single shot -1,9 puntos [-5,5, +1,7]; agent loop -2,9 puntos [-6,4, +0,5] (intervalo bootstrap pareado al 95 %, solo esta semilla).

| Metrica adicional | Valor |
|---|---|
| Perplejidad held-out, 64 ventanas originales (solapan parcialmente con entrenamiento) | 2,700 |
| Perplejidad held-out, ventanas sin solapamiento | 2,583 |
| Tokens/s (batch 1, greedy, LoRA sin fusionar) | 59,8 |
| VRAM pico de inferencia | 3.000 MiB |
| Pasadas de capa por token | 28 |
| Parametros entrenados | 6.594.560 |

Re-puntuacion con tests EvalPlus sobre las mismas completaciones:

| Metrica | Tests originales | Tests EvalPlus | Tareas |
|---|---|---|---|
| HumanEval, agent loop | 44,8 % | 38,7 % | 163 |
| HumanEval, single shot | 38,0 % | 31,9 % | 163 |
| MBPP, agent loop | 71,3 % | 64,6 % | 223 |
| MBPP, single shot | 65,0 % | 58,7 % | 223 |

## Requisitos de hardware

- VRAM estimada para inferencia: 3.000 MiB de pico segun la medicion del autor (LoRA sin fusionar, batch 1).
- GPU recomendadas: el autor entrenó y evaluó en una RTX 4070 Ti; cualquier GPU con al menos 3-4 GB de VRAM libre deberia poder ejecutar la inferencia segun esa medicion.
- Cabe en GPU de consumo: si, segun el dato de VRAM pico reportado.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp, Ollama ni PEFT; requiere el cargador modeling_depth_for_free.py del repositorio con torch 2.14.1, transformers 5.25.0 y safetensors 0.8.0 (la API de decoder-layer de transformers 5 es necesaria).
- Latencia y throughput: 59,8 tokens/s con batch 1, greedy y LoRA sin fusionar, medido en una sola maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| depth-for-free-B-control-seed0 | 6,59M entrenados sobre base 1.5B | no disponible | Pooled agent loop 57,7 % | apache-2.0 | Hugging Face, requiere cargador propio |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible en la informacion | Pooled agent loop 60,6 % | apache-2.0 | Hugging Face, transformers estandar |
| C_gate_only (misma familia, autor) | adaptador LoRA comparable | no disponible | Pooled agent loop 61,3 % | no disponible en la informacion | Referenciado en el README, no verificado |
| Otras variantes B, C, D, E, B_lr0.5 | adaptadores LoRA comparables | no disponible | Por debajo del base en pooled agent loop | no disponible en la informacion | Referenciadas en el README |

## Limitaciones y advertencias

- Resultado negativo: el run queda por debajo del modelo base sin entrenar en todas las metricas reportadas, incluido el pooled agent loop (57,7 % frente a 60,6 %).
- Una sola semilla: la comparacion principal del experimento tiene 2 semillas por modelo y algunas tienen una tercera; diferencias de pocos puntos estan dentro del ruido de entrenamiento.
- Entrenamiento corto: 51,2M tokens en una sola GPU, insuficiente para extraer conclusiones generales sobre la arquitectura.
- No instruction-tuned: es un modelo base de codigo con un entrenamiento adicional corto; hereda todas las limitaciones de Qwen2.5-Coder-1.5B.
- Uso previsto exclusivamente de investigacion: el autor pide explicitamente no usarlo como asistente de codigo ni desplegarlo en produccion.
- Evaluacion limitada: solo HumanEval y MBPP sanitized, decodificacion greedy, tope de 384 tokens, prompts y regla de parada propios, y ejecucion en subproceso restringido en lugar de contenedor.
- Compatibilidad restringida: solo el cargador incluido puede ejecutar los pesos; no funciona con PEFT, transformers estandar ni servidores de inferencia.
- Datos de entrenamiento anticuados: codigo Python de GitHub de alrededor de 2016, con archivos de Python 2, filtrado a licencias permisivas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; al ser un modelo de codigo sin alineamiento, la generacion puede producir APIs inexistentes o codigo incorrecto.
- Idiomas: no se documenta soporte multilingue; el entrenamiento se limita a Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jke-kang/depth-for-free-B-control-seed0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Repositorio del codigo del experimento (code/lab/, modeling_depth_for_free.py): no disponible como enlace publico en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
