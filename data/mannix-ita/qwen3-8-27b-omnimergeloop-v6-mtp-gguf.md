# ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF

## Resumen

Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF es una distribucion en formato GGUF de un modelo derivado de la familia Qwen 3.8, publicado por el usuario ManniX-ITA. Se trata de un merge (Omnimerge-v6) sobre el que se aplica un adaptador de profundidad recurrente denominado loop adapter, que hace que las capas 24 a 39 se ejecuten T veces (por defecto T=3, lo que da 96 capas efectivas). El adaptador es un modulo de 62,8 millones de parametros entrenado por Jason Titus sobre el Qwen3.8-27B original y reutilizado aqui sin reentrenar, mientras que los pesos base permanecen congelados.

El modelo resuelve un problema concreto: el razonamiento desbocado (runaway thinking) en tareas de codigo y matematicas con modo thinking activado. Segun los datos del autor, con T=3 desaparecen las generaciones que agotaban el limite de 16k tokens y el consumo total de tokens en HumanEval+ cae un 54 % (de 323,7k a 150,4k), con una mejora de 89,0 % a 90,9 % en esa prueba. La contrapartida es un mayor coste por pasada: el decode por stream rinde aproximadamente el 63 % de T=1 en una RTX PRO 6000 y 47,1 frente a 70,9 tok/s en una RTX 3090.

El repositorio ocupa 417,5 GB e incluye cuantizaciones desde F16 hasta IQ2_XXS, el adaptador en GGUF F32 (251 MB, 682 tensores), el proyector de vision mmproj en F16 y la cabeza MTP (NextN) para autodrafting especulativo. La licencia del modelo base es Apache-2.0 y la del adaptador es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador de profundidad recurrente (looped-transformer); capas 24..39 repetidas T veces |
| Parametros totales | 62.853.632 (adaptador); parametros del modelo base no disponibles en la informacion proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 hasta IQ2_XXS (incluye Q4_K_M); adaptador en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (modelo base); MIT (adaptador loop) |
| Formato de pesos | GGUF (modelo, adaptador, mmproj) y safetensors bf16 + adaptador en el repo del modelo sin cuantizar |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer denso de 64 capas (Qwen3.8-27B) al que se superpone un adaptador de profundidad recurrente con espacio de trabajo con compuertas (gated-workspace), de 62,8 millones de parametros. El adaptador, denominado LoopCD-Hidden, se aplica sobre las capas 24 a 39: cada pasada adicional reutiliza esas capas con un estado de referencia (omega 0,15, referencia `prev` por defecto). Con T=1 el comportamiento es bit-identico a Omnimerge-v6; con T=3 se obtienen 96 capas efectivas. Los pesos base estan congelados y no se modifican durante el bucle.

El adaptador fue entrenado por el upstream (Looped Qwen3.8-27B v3.1, checkpoint `ckpt_200`) sobre el Qwen3.8-27B original, no sobre Omnimerge-v6, y aqui se usa sin reentrenar. El autor indica como siguiente paso reentrenar el adaptador sobre Omnimerge-v6 con la receta upstream. El modelo incorpora una cabeza MTP (Multi-Token Prediction, NextN) que permite autodrafting especulativo con una tasa de aceptacion de aproximadamente el 60 % a T=3. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable.
- Generacion de codigo: 90,9 % en HumanEval+ con thinking activado y T=3.
- Razonamiento en ciberseguridad: 95,0 % en CyberMetric y 65,6 % en WMDP-cyber (thinking desactivado).
- Vision: incluye proyector mmproj en F16, lo que habilita entrada de imagenes.
- Autodrafting especulativo mediante cabeza MTP (NextN), con aceptacion de borradores de aproximadamente el 60 %.
- Control de profundidad de computo en tiempo de inferencia mediante el parametro `--loop-passes` (1 a 8).
- Soporte de plantillas Jinja (`--jinja`) para formateo de conversaciones.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion con thinking acotado: usar T=3 para evitar que el modelo agote el limite de tokens en problemas complejos; en HumanEval+ se eliminan las 10 generaciones desbocadas de T=1 y se resuelven 3 problemas adicionales.
- Evaluacion de seguridad y ciberseguridad: con thinking desactivado y T=3 se obtienen 95,0 % en CyberMetric y 65,6 % en WMDP-cyber, adecuado para clasificacion de amenazas o analisis de vulnerabilidades en pipelines internos.
- Servicio de inferencia con latencia ajustable: el parametro `--loop-passes` permite degradar a T=1 (comportamiento identico al base) en cargas sensibles a latencia y subir a T=3 en cargas sensibles a calidad, usando el mismo fichero de pesos.
- Despliegue en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M e inferiores permiten ejecutar el modelo en una RTX 3090 a 47,1 tok/s con MTP activo y T=3.
- Procesamiento de documentos con imagenes: el proyector mmproj F16 habilita tareas de vision junto con el modelo de texto en el mismo motor.
- Investigacion sobre profundidad recurrente: el par (modelo base congelado + adaptador de 62,8 M) permite comparar T=1 frente a T=3 sobre los mismos pesos, aislando el efecto del bucle en calidad y consumo de tokens.
- Despliegue en entornos con requisitos de licencia permisiva: la combinacion Apache-2.0 (base) y MIT (adaptador) facilita el uso comercial sin restricciones adicionales.

## Benchmarks y rendimiento

Datos publicados por el autor. Configuracion: Omnimerge-v6 Q4_K_M, motor opencoti c14 r24, greedy, RTX PRO 6000, MTP self-drafting activo.

| Benchmark | T=1 (v6) | T=3 + LoopCD | Tiempo T=1 -> T=3 |
|---|---|---|---|
| HumanEval+ (164, thinking on) | 89,0 % | 90,9 % | 14:54 -> 7:31 |
| CyberMetric (500, thinking off) | 94,6 % | 95,0 % | 3:45 -> 4:57 |
| WMDP-cyber (500, thinking off) | 62,8 % | 65,6 % | 4:56 -> 7:03 |
| AIME 2024 (30, thinking on) | en ejecucion | en ejecucion | no disponible |

Metricas adicionales de HumanEval+:
- Generaciones desbocadas: 10 en T=1 (9 alcanzaron el limite de 16k sin respuesta) frente a 0 en T=3 (la mas larga, 3,4k tokens).
- Tokens totales: 323,7k en T=1 frente a 150,4k en T=3 (-54 %); en problemas sin desbordamiento, T=3 usa entre un 7 % y un 28 % menos de tokens, con una mediana por problema de 1,03.
- Velocidad: el decode por stream a T=3 es aproximadamente el 63 % de T=1 en RTX PRO 6000; en RTX 3090, 47,1 frente a 70,9 tok/s (66 %). Con thinking desactivado, T=3 es aproximadamente un 30 % mas lento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; depende de la cuantizacion elegida y de la longitud de contexto. El KV cache a T=3 es aproximadamente 1,5 veces el del modelo base.
- GPU recomendadas: RTX PRO 6000 (referencia de las mediciones del autor) y RTX 3090 (47,1 tok/s con Q4_K_M, una peticion, MTP activo).
- GPU consumer: si, segun las pruebas del autor en RTX 3090 con Q4_K_M; las cuantizaciones IQ2_XXS a Q4_K_M reducen el requisito de VRAM, aunque no se publican cifras exactas.
- Opciones de despliegue: motor opencoti llamafile (build `components/engine/2612041620001/`, Linux `-bare.llamafile` y Windows `.exe`), con flags `--loop-adapter`, `--loop-passes`, `--loop-cd-omega`, `--loop-cd-ref`, `--gpu nvidia`, `-ngl 99`, `-fa on`, `--jinja`. No se indica compatibilidad con vLLM, llama.cpp estandar, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: medidos en HumanEval+ (14:54 -> 7:31) y en CyberMetric/WMDP-cyber (incrementos de 3:45 a 4:57 y de 4:56 a 7:03). Decode por stream a T=3: aproximadamente el 63 % de T=1 en RTX PRO 6000 y 47,1 tok/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-27B-OmnimergeLoop-v6 (T=3) | 62,8 M de adaptador sobre base de 27B (no confirmado) | No disponible | 90,9 % | Apache-2.0 + MIT | GGUF, safetensors |
| Qwen3.8-27B-OmnimergeLoop-v6 (T=1) | Igual que el anterior | No disponible | 89,0 % | Apache-2.0 + MIT | GGUF, safetensors |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6 | No disponible | No disponible | 89,0 % (T=1) | Apache-2.0 | No disponible |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | No disponible | No disponible | No disponible (cuantizaciones identicas) | Apache-2.0 | GGUF |

Las alternativas de otros autores no estan cubiertas en la informacion proporcionada; no se dispone de datos comparativos con modelos de la competencia.

## Limitaciones y advertencias

- El adaptador se entreno sobre Qwen3.8-27B original, no sobre Omnimerge-v6; el autor reconoce que el siguiente paso es reentrenarlo sobre el merge, por lo que el rendimiento actual puede estar por debajo del optimo.
- Mayor coste computacional por pasada: el decode por stream cae al 63 % en RTX PRO 6000 y a 47,1 tok/s en RTX 3090; con thinking desactivado, T=3 es aproximadamente un 30 % mas lento.
- El KV cache a T=3 ocupa aproximadamente 1,5 veces mas que el modelo base.
- Dependencia de un motor no estandar (opencoti llamafile); no se documenta soporte en vLLM, llama.cpp upstream, Ollama ni TGI.
- Repositorio de 417,5 GB, lo que dificulta su descarga y almacenamiento.
- No se publican datos de sesgos, idiomas soportados ni resultados en AIME 2024 (en ejecucion en el momento de la model card).
- Riesgo de alucinacion no cuantificado en la informacion proporcionada.
- El campo de parametros totales de safetensors (62.853.632) corresponde al adaptador, no al modelo completo; no debe interpretarse como el tamano del modelo base.
- Uso comercial permitido por las licencias Apache-2.0 y MIT, pero conviene verificar las condiciones del modelo base original de Qwen y del merge Omnimerge-v6 antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-OmnimergeLoop-v6-MTP-GGUF
- Modelo base sin cuantizar: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6
- Repositorio del adaptador (Looped Qwen3.8-27B v3.1): https://github.com/jasontitus/loopedqwen
- Motor opencoti llamafile: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Cuantizaciones MTP del base: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- Kit de evaluacion: https://github.com/mann1x/omnimergekit
