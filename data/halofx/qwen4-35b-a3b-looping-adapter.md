# halofx/Qwen4-35B-A3B-Looping-Adapter

## Resumen

Qwen4-35B-A3B-Looping-Adapter es un adaptador experimental de "recurrent depth" (profundidad recurrente) para el modelo base Qwen4-35B-A3B, desarrollado por el usuario halofx. Se trata de un sidecar de tan solo 3 MiB que contiene 1.572.869 parametros entrenables y que debe cargarse junto al modelo base congelado mediante un plugin especifico para vLLM incluido en el repositorio. El adaptador hace que un bloque de capas del decodificador se ejecute varias veces (pasadas repetidas) reutilizando pesos congelados, con el objetivo de aumentar la capacidad de razonamiento sin incrementar el numero de parametros.

El modelo base Qwen4-35B-A3B es un transformer MoE (segun la nomenclatura A3B, con aproximadamente 3.000 millones de parametros activos) que emplea capas Gated DeltaNet y QSA (atención con indexer) e incorpora un mecanismo de "hyper-connection streams" de cuatro flujos. El adaptador actua sobre las capas 16 a 23 (indexadas desde cero), que cubren dos grupos de tres capas Gated DeltaNet y una capa QSA cada uno.

La relevancia de esta ficha es acotada: se trata de un trabajo en curso (etiqueta wip), sin licencia declarada, sin idiomas declarados, sin descargas ni likes, con un unico piloto de evaluacion sobre 60 problemas de LiveCodeBench v6. La diferencia medida frente al modelo base es de un solo problema resuelto (32/60 frente a 31/60), lo que el propio autor califica de muestra pequena. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente (looped transformer) sobre transformer MoE con capas Gated DeltaNet y QSA; bloque de capas 16-23 repetido T veces |
| Parametros totales | 1.572.869 parametros entrenables en el adaptador (3 MiB); el modelo base Qwen4-35B-A3B no se incluye en el repo |
| Parametros activos | No disponible (el modelo base es MoE con nomenclatura A3B; el adaptador no declara el desglose) |
| Longitud de contexto | 18.432 tokens en la configuracion evaluada (limite del piloto, no necesariamente el maximo del modelo base) |
| Tipos de cuantizacion | No disponible; la evaluacion se realizo en BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible para el adaptador; se incluye la licencia del modelo base en BASE_MODEL_LICENSE |
| Formato de pesos | safetensors (adaptador.safetensors, SHA-256 4ea16df1a5733d08c03d3d92845636d8f5f300ddf807a3cbe6c62cb3238a3647) |

## Arquitectura y entrenamiento

El adaptador implementa un bucle de profundidad recurrente sobre las capas 16 a 23 del decodificador de texto del modelo base. Cada pasada repetida parte de la entrada original del bloque; un "carry" aprendido por flujo y una proyeccion de rango 32 trasladan informacion de la pasada anterior. Tras las capas 19 y 23, un mezclador residual de rango 32 lee el estado de la pasada previa y anade una actualizacion escalada por RMS al estado actual, operando sobre los cuatro flujos de hyper-connection de Qwen4. Una compuerta de salida escalar aprendida de 0,274351 combina la salida de la primera pasada y la de la ultima, de modo que las capas posteriores reciben aproximadamente el 72,6% del estado de la primera pasada y el 27,4% del de la ultima. Cada repeticion mantiene su propio estado Gated DeltaNet, su cache KV de QSA y sus caches de indexer QSA. El tallo PLE y las capas posteriores al bucle se ejecutan una sola vez.

El entrenamiento partio de un bucle de dos pasadas inicializado a la identidad y uso 800 ejemplos de GSM8K y 200 de MBPP de sus splits de entrenamiento. Despues, un warm-start de 15 pasos aprendio la compuerta de salida y refino el adaptador con 25 completions verificadas y cuatro ejemplos solo-KL de CodeContests; los terminos KL alinean los logits con los del modelo congelado original sobre los mismos prefijos. El checkpoint se entreno a T=2, y la evaluacion a T=3 anade una repeticion en inferencia con el mismo checkpoint y la misma compuerta. El diseno se inspira en trabajos previos de profundidad recurrente sobre Qwen (Looped Qwen3.8-27B y el diseno de bucle Flash-Next).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B; el adaptador anade profundidad computacional efectiva mediante repeticion de capas.
- Codigo: evaluado en LiveCodeBench v6 (problemas de programacion competitiva) y entrenado parcialmente con MBPP y CodeContests.
- Matematicas: entrenado con 800 ejemplos de GSM8K.
- Razonamiento multi-paso: el modo "high reasoning effort" se uso en el piloto de evaluacion.
- Servicio compatible con OpenAI: el plugin de vLLM expone un endpoint compatible con la API de OpenAI en el puerto configurado.
- Sin soporte declarado de tool calling, function calling, agentes, vision, audio ni modo thinking propio del adaptador (dependen del modelo base, no documentados en esta model card).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en profundidad recurrente: el adaptador sirve como banco de pruebas para estudiar si repetir un bloque de capas con pesos compartidos mejora el razonamiento en codigo y matematicas, con un coste de checkpoint minimo (3 MiB).
- Experimentos controlados de inferencia: permite comparar el modelo base con T=1, T=2 y T=3 usando el mismo checkpoint y la misma compuerta, aislando el efecto de la profundidad efectiva.
- Evaluacion de tecnicas de mezcla de estados: los mezcladores residuales de rango 32 y la compuerta de salida escalar son candidatos a estudiar en tareas de programacion competitiva con el evaluador de LiveCodeBench.
- Pruebas de integracion con vLLM: el plugin incluido y el script serve.sh permiten validar despliegues personalizados del backend NVIDIA Qwen4 vLLM con configuracion de contexto, TP y memoria de GPU.
- Generacion de codigo en entornos de investigacion: puede usarse para generar soluciones a problemas de programacion en un pipeline de evaluacion con Pass@1, aunque la mejora medida es marginal.
- Reproduccion de resultados: el repositorio documenta la revision exacta del modelo base, la imagen de Docker por digest y el SHA-256 del adaptador, lo que facilita reproducir el piloto de 60 problemas.

## Benchmarks y rendimiento

Piloto de LiveCodeBench v6 sobre un subconjunto fijo de 60 problemas nuevos (20 por dificultad), una muestra por tarea, BF16, contexto de 18.432 tokens y limite de 16.384 tokens de completion:

| Metrica | Base BF16 | Bucle T=3 |
|---|---:|---:|
| Pass@1 | 31/60 (51,7%) | 32/60 (53,3%) |
| Aciertos facil / medio / dificil | 19 / 9 / 3 | 19 / 10 / 3 |
| Respuestas en el limite de tokens | 18 | 18 |
| Tiempo mediano por peticion | 87,1 s | 103,2 s |

El bucle T=3 resolvio cuatro problemas que el base fallo y perdio tres que el base resolvio. El autor califica la diferencia de un problema como pequena para esta muestra. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la evaluacion se ejecuto en una GPU de 80 GiB (CMP) con memoria de host para el tallo PLE; no se documenta el consumo exacto del adaptador por separado.
- GPU recomendadas: una GPU de 80 GiB (A100 80GB, H100 80GB o CMP equivalente) para el modelo base en BF16; el adaptador anade coste por las pasadas extra y sus caches.
- GPU de consumo: no disponible; el modelo base de 35B en BF16 no cabe en GPUs de consumo tipicas (24 GiB) sin cuantizacion, y la cuantizacion no se ha evaluado.
- Despliegue: vLLM con el backend NVIDIA Qwen4 (build 0.1.dev26393+gf247de72b), imagen Docker vllm/vllm-openai por digest, plugin incluido en el repo y script serve.sh; se configura QWEN4_LOOP_PASSES=3, QWEN4_TP=1, QWEN4_CONTEXT=18432 y QWEN4_GPU_MEMORY=0.95.
- Latencia y throughput: tiempo mediano por peticion de 103,2 s con T=3 frente a 87,1 s del base en el piloto (unas 1,18 veces mas lento); no se documenta throughput agregado. El limite de max-num-seqs es 12 y max-num-batched-tokens 1024 en la configuracion probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looping-Adapter (T=3) | 1,57 M entrenables sobre base 35B-A3B | 18.432 en el piloto | Pass@1 53,3% en 60 problemas de LCB v6 | No disponible (base en BASE_MODEL_LICENSE) | Hugging Face, WIP |
| Qwen4-35B-A3B (base, BF16) | 35B totales, A3B activos | No disponible | Pass@1 51,7% en el mismo piloto | Segun modelo base | Hugging Face |
| Looped Qwen3.8-27B | No disponible | No disponible | No disponible | No disponible | Hugging Face (inspiracion del diseno) |
| Diseno de bucle Flash-Next | No disponible | No disponible | No disponible | No disponible | Repositorio GitHub (inspiracion del diseno) |

## Limitaciones y advertencias

- Trabajo en curso (wip): el autor no lo presenta como listo para produccion y la unica evaluacion es un piloto de 60 problemas.
- Mejora marginal: la diferencia de Pass@1 es de un solo problema sobre 60, con cuatro ganados y tres perdidos; no es estadisticamente concluyente.
- Coste de inferencia: T=3 ejecuta el bloque tres veces y mantiene caches adicionales por repeticion, con un tiempo mediano por peticion un 18% superior en el piloto.
- Requiere cargador personalizado: no funciona con vLLM estandar; necesita el plugin del repositorio y una build concreta del backend NVIDIA Qwen4.
- Licencia del adaptador no disponible: solo se incluye la licencia del modelo base, por lo que el uso comercial del adaptador queda sin regular explicitamente.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue del adaptador.
- Riesgo de alucinacion: no documentado especificamente para el adaptador; hereda el del modelo base.
- Sesgos: no documentados.
- Reproducibilidad: depende de la revision exacta del modelo base (849378c8db0d4537b7c6731738147378729d8920) y de la imagen Docker por digest; cambios en el backend pueden alterar los resultados.
- El checkpoint se entreno a T=2 pero se evalua a T=3, lo que introduce una discrepancia entre entrenamiento e inferencia no cuantificada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/halofx/Qwen4-35B-A3B-Looping-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Looped Qwen3.8-27B (inspiracion): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Diseno de bucle Flash-Next (inspiracion): https://github.com/jasontitus/loopedqwen/blob/main/docs/QWEN38_FLASH_LOOP_DESIGN.md
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset CodeContests: https://huggingface.co/datasets/deepmind/code_contests
- Evaluador LiveCodeBench: https://github.com/LiveCodeBench/LiveCodeBench
