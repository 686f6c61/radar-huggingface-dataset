# Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16-Looped-Stage0

## Resumen

Qwen4-35B-A3B-AWQ-W4A16-Looped-Stage0 es un checkpoint experimental publicado por el usuario Mohammed-nabulsi que convierte el modelo base cuantizado Qwen4-35B-A3B-AWQ-W4A16 en un transformer con recurrencia por profundidad ("looped transformer"). Las capas 12 a 27 pueden ejecutarse r veces por token en lugar de una sola vez, lo que aumenta la profundidad efectiva y el cómputo por token sin anadir expertos nuevos ni pesos adicionales almacenados.

El modelo no es autonomo: requiere los pesos congelados del repositorio base y solo aporta un adaptador de 117,1 millones de parametros (LoRA, compuertas de bucle y adaptador de reinyeccion) entrenado con QLoRA sobre 49,9 millones de tokens de datos matematicos y web. Su proposito es servir como punto de partida para post-entrenamiento (SFT o RL) con r > 1 sin tener que adaptar el bucle desde cero.

Es relevante como demostracion tecnica de "retrofitted recurrence" sobre un MoE cuantizado en INT4: el autor documenta que, antes del entrenamiento, el bucle degradaba el modelo (unas 0,1 nats/token en matematicas a r = 3), y que tras la adaptacion el bucle resulta casi gratuito en perdida, aunque las pasadas adicionales todavia no aportan capacidad. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; no hay benchmarks de tareas ni datos de contexto o de idiomas disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con recurrencia por profundidad (looped transformer) sobre un MoE base; prelude de capas 0-11, bloque en bucle 12-27, coda 28-39 |
| Parametros totales | No disponible para el modelo completo; el adaptador entrenado tiene 117,1 M de parametros en fp32 (469 MB). El nombre del modelo base sugiere 35B totales, dato no confirmado en la informacion disponible |
| Parametros activos | No disponible (el nombre del modelo base sugiere 3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (INT4 en pesos, activaciones de 16 bits) en los expertos enrutados del modelo base; LoRA solo sobre pesos BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador `loop_adapter.safetensors` en fp32); requiere los pesos del repositorio base |

## Arquitectura y entrenamiento

La arquitectura es un transformer con recurrencia por profundidad: los tokens pasan una vez por las capas 0-11 (prelude), luego r veces por el bloque de capas 12-27 y finalmente una vez por las capas 28-39 (coda) antes de producir los logits. A partir de la segunda pasada, la salida del bloque se realimenta junto con una reinyeccion controlada por compuerta de la salida del prelude: un adaptador de rango 128 normalizado en RMS respecto al estado oculto, con una compuerta aprendida por pasada y por flujo de hiperconexion. Las compuertas arrancan en cero, de modo que en r = 1 el modelo no entrenado es exactamente el modelo base. Se aplica LoRA compartido (rango 64, alpha 32) en las 40 capas sobre atencion completa (q/k/v/o), las proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj` de Gated DeltaNet y el experto compartido; ademas hay LoRA por pasada (rango 16) en las capas 12-27 para las pasadas 2 a 6. Quedan congelados los expertos enrutados en INT4, el router, el indexador de atencion dispersa, los embeddings, la cabeza LM, la tabla de n-gramas PLE, los mezcladores de hiperconexion y las normalizaciones. No se uso cabeza MTP ni perdida auxiliar de router.

El entrenamiento de la etapa 0 (adaptacion al bucle) uso 49,9 millones de tokens (762 pasos x 32 secuencias empaquetadas x 2048 tokens) con la siguiente composicion: FineMath-3+ 47,5 %, OpenWebMath 19 %, FineWeb-Edu 30 % y trazas de razonamiento propias del modelo base sobre problemas de DeepScaleR 3,5 %. Se aplico descontaminacion por coincidencia exacta y de 13-gramas contra todos los conjuntos de evaluacion (AIME 2025/2026, HMMT, BeyondAIME, GPQA, MATH-500, GSM8K y otros). Durante el entrenamiento, el 15 % de las secuencias se procesaron con r = 1 y el resto con r = 1 + Poisson(lognormal, sigma 0,5), con la media escalando de 1 a 3 durante el primer 60 % y tope en 6. La retropropagacion se trunco en las dos ultimas pasadas y se anadio un termino KL(base || modelo) con peso 0,1 en las secuencias con r = 1 para limitar la deriva. Optimizador AdamW (0,9 y 0,95), sin decaimiento de pesos, LR 3e-4 (1e-3 para las compuertas), con warmup-stable-decay (3 % de warmup, estable hasta el 80 %, decaimiento lineal hasta 0). Todo se ejecuto en una unica GPU de 32 GB durante unas 22 horas; el LR se eligio con un barrido corto (1e-4, 3e-4, 6e-4, 2M tokens cada uno).

## Capacidades

- Generacion de texto autorregresiva mediante prediccion del siguiente token; el checkpoint se ha adaptado especificamente a ese objetivo.
- Inferencia con profundidad configurable: el bloque de capas 12-27 puede ejecutarse r veces por token (r = 1, 2, 3, 4, 6 documentados en evaluacion).
- Capacidad matematica y de texto web reforzada respecto al base por la distribucion de datos de entrenamiento (FineMath, OpenWebMath, FineWeb-Edu).
- Razonamiento: el modelo base genera trazas de razonamiento propias que se usaron como datos de entrenamiento; el checkpoint no ha sido evaluado en tareas de razonamiento.
- Compatibilidad con post-entrenamiento directo (SFT o RL) con r > 1 sin necesidad de adaptar el bucle previamente.
- Tool calling y agentes: no disponible; la model card indica expresamente que no se han ejecutado benchmarks de instrucciones ni de tool calling.
- Capacidades multilingues: no disponible.
- Vision, audio y modo de pensamiento: no disponible.

## Casos de uso

- Punto de partida para investigacion en recurrencia por profundidad: el checkpoint permite entrenar SFT o RL con r > 1 directamente, sin repetir la etapa de adaptacion al bucle, lo que ahorra el coste de las 22 horas de GPU de la etapa 0.
- Experimentos de eficiencia computacional en inferencia: permite medir el coste real de pasar de r = 1 a r = 2 o r = 3 en un MoE cuantizado W4A16, usando los datos de perdida en texto retenido como referencia.
- Estudio de "retrofitted recurrence" sobre modelos ya entrenados: sirve para validar si un modelo preexistente puede tolerar pasadas recurrentes adicionales con un presupuesto de entrenamiento pequeno (50M tokens) y un unico adaptador de 117,1 M de parametros.
- Base para evaluacion de capacidad matematica tras post-entrenamiento: los datos de la etapa 0 estan sesgados hacia matematicas (66,5 % combinado entre FineMath y OpenWebMath), por lo que es un punto de partida razonable para tareas de MATH, GSM8K o AIME una vez aplicado SFT.
- Investigacion sobre compuertas y reinyeccion en hiperconexiones: el diseno de compuertas por pasada y por flujo, inicializadas en cero, permite analizar la contribucion de cada pasada de forma aislada.
- Reproducibilidad de entrenamiento de bajo coste: el repositorio incluye el script de entrenamiento de referencia, los datos de evaluacion retenidos en `stage0_heldout_evals.jsonl` y la configuracion completa, lo que facilita replicar la etapa 0 en una sola GPU de 32 GB.
- No es adecuado para despliegue en produccion de atencion al cliente, generacion de codigo ni agentes: no hay benchmarks de tareas y el propio autor indica que el bucle no anade capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, AIME, GPQA, tool calling) en la informacion disponible. La model card lo indica de forma explicita. Los unicos datos publicados son perdidas de siguiente token en texto retenido (nats/token, menor es mejor), antes y despues del entrenamiento:

| Conjunto retenido | Antes, r=1 | Antes, r=2 | Antes, r=3 | Despues, r=1 | Despues, r=2 | Despues, r=3 |
|---|---|---|---|---|---|---|
| FineMath | 1,3045 | 1,3343 | 1,4074 | 1,2297 | 1,2296 | 1,2311 |
| OpenWebMath | 1,4906 | 1,5210 | 1,5946 | 1,4172 | 1,4175 | 1,4189 |
| FineWeb-Edu | 2,0969 | 2,1326 | 2,2150 | 1,9707 | 1,9701 | 1,9718 |
| Trazas de razonamiento propias | 0,1073 | 0,1499 | 0,2159 | 0,1027 | 0,1061 | 0,1095 |

Checkpoint final sobre un conjunto retenido mayor (3 x 100k tokens por fuente):

| Conjunto retenido | r=1 | r=2 | r=3 | r=4 | r=6 |
|---|---|---|---|---|---|
| FineMath | 1,3086 | 1,3089 | 1,3103 | 1,3118 | 1,3152 |
| OpenWebMath | 1,4570 | 1,4570 | 1,4587 | 1,4601 | 1,4639 |
| FineWeb-Edu | 1,9865 | 1,9868 | 1,9884 | 1,9898 | 1,9940 |
| Trazas de razonamiento propias | 0,1106 | 0,1139 | 0,1173 | 0,1205 | 0,1269 |

Lectura de los datos segun el autor: antes del entrenamiento, el bucle degradaba el modelo (r = 3 costaba unos 0,1 nats/token en matematicas); despues, el bucle es casi gratuito en perdida (r = 2 iguala a r = 1 y r = 6 cuesta menos de 0,01 nats en texto), pero las pasadas adicionales no reducen la perdida. La mejora sobre el base (aproximadamente -0,07 en matematicas y -0,13 en FineWeb-Edu) procede de los datos de entrenamiento y del LoRA, no del bucle.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se ejecuto en una GPU de 32 GB. El adaptador ocupa 469 MB en fp32. Los pesos del modelo base, cuantizados en W4A16, no se detallan en la informacion disponible.
- GPU recomendadas: no disponible; el autor solo documenta una GPU de 32 GB para el entrenamiento.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio incluye `load_looped.py` para cargar el modelo, puntuar texto con cualquier valor de r y generar una demo corta, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El coste relativo de r = 2 frente a r = 1 no se cuantifica en tiempo, solo en perdida.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Los unicos puntos de referencia documentados son el propio modelo base (Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16) antes de la adaptacion al bucle, cuyas perdidas figuran en la tabla de benchmarks, y el mismo modelo con distintos valores de r. No hay datos de parametros totales, contexto, licencia ni disponibilidad de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es autonomo: necesita los pesos congelados del repositorio base Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16; el repositorio solo contiene el adaptador y el codigo.
- Las pasadas adicionales del bucle no aportan capacidad: la perdida es minima en r = 1 o r = 2 y aumenta lentamente con mas pasadas. El checkpoint ha aprendido a tolerar el bucle, no a aprovecharlo.
- No se han ejecutado benchmarks de tareas (AIME, HMMT, GPQA, instrucciones, tool calling); no hay evidencia de rendimiento en tareas reales.
- El checkpoint es una etapa 0 de adaptacion al bucle, no un modelo post-entrenado para instrucciones ni para agentes.
- La cabeza MTP se descarto durante el entrenamiento, por lo que no hay decodificacion especulativa disponible.
- El router esta congelado y no se uso perdida auxiliar de router; el comportamiento de enrutamiento no se ha ajustado para el bucle.
- La distribucion de datos de entrenamiento esta muy sesgada hacia matematicas y texto web educativo (66,5 % entre FineMath y OpenWebMath), lo que puede degradar el rendimiento en otros dominios.
- La retropropagacion se trunco en las dos ultimas pasadas, lo que limita el aprendizaje en profundidades altas.
- Idiomas soportados: no disponible; no hay informacion sobre cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que debe verificarse antes de redistribuir.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16-Looped-Stage0
- Modelo base: https://huggingface.co/Mohammed-nabulsi/Qwen4-35B-A3B-AWQ-W4A16
- Articulo arXiv 2511.07384: https://arxiv.org/abs/2511.07384
- Articulo arXiv 2502.05171: https://arxiv.org/abs/2502.05171
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset open-web-math/open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset agentica-org/DeepScaleR-Preview-Dataset: https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset
