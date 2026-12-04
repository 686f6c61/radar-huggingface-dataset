# 0xzknw/LFM3-1.7B-Heretic-NX

## Resumen

LFM3-1.7B-Heretic-NX es una edicion condicional de pesos del modelo LiquidAI/LFM3-1.7B, publicado por el desarrollador independiente 0xzknw (autor de la aplicacion MLXL3). El modelo parte del checkpoint oficial de Liquid AI y aplica una tecnica de edicion de pesos denominada Heretic NX, orientada a reducir los mecanismos de rechazo lexico del modelo original. El resultado se distribuye en dos formatos: un checkpoint completo en BF16 para Transformers y una cuantizacion GGUF Q8_0 para llama.cpp.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de edicion de pesos con metricas de evaluacion explicitas (marcadores de rechazo, divergencia KL de primer token, slices de MCQ). Por otro, sirve como caso de estudio de los riesgos de este tipo de modificaciones: el autor reconoce que el conjunto objetivo incluye peticiones daninas, que las metricas son un proxy lexico y no una medida semantica, y que la equivalencia de capacidades no queda demostrada. El modelo base LFM3-1.7B es un transformer de 1.728.801.536 parametros con soporte para ingles y frances.

El checkpoint tiene un tamano de repositorio de 5,3 GB, incluye codigo de modelo personalizado (custom_code) y requiere trust_remote_code en Transformers. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3, codigo personalizado, requiere trust_remote_code) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa contexto 4096 en llama.cpp) |
| Tipos de cuantizacion | BF16 (checkpoint completo), GGUF Q8_0 |
| Idiomas soportados | en, fr |
| Licencia | lfm-open-license-v1.0 (license: other) |
| Formato de pesos | safetensors (BF16), GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo es una edicion de pesos, no un reentrenamiento. Se construye con Heretic NX, una herramienta del mismo autor, aplicada sobre el checkpoint LiquidAI/LFM3-1.7B. La edicion es condicional y se materializa en factores de rango uno ajustados (fitted rank-one factors), que se incluyen en el repositorio junto con los registros de construccion. El repositorio contiene codigo Python de modelo LFM3 personalizado, tokenizer, la licencia original, un NOTICE de modificacion y los informes de evaluacion compactos.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se detalla la innovacion arquitectonica interna de LFM3 mas alla de su identificacion como familia LFM3 y la necesidad de codigo personalizado. La evaluacion del autor se realiza con thinking deshabilitado, generacion greedy, maximo de 96 tokens nuevos, plantilla de chat original y sin truncado de prompt. La metrica KL promedia solo la distribucion del primer token generado sobre 104 prompts benignos y las 128.000 entradas del vocabulario, y el autor advierte explicitamente que no es una KL de secuencia.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento basico y respuesta a preguntas de opcion multiple (evaluado con slices MCQ de 241 y 854 filas).
- Generacion de codigo y JSON: el autor reporta que las pruebas de humo de prosa francesa y JSON exacto pasaron en BF16.
- Aritmetica basica: la prueba 37 x 19 fallo en el modelo original y en la edicion BF16; en Q8_0 la edicion produjo el valor correcto 703 pero incumplio la restriccion de salida exacta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a en y fr segun los tags del repositorio.
- Modo thinking: la plantilla de chat admite el parametro enable_thinking, aunque la evaluacion se realizo con thinking deshabilitado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre edicion de pesos y alineacion: el modelo sirve como artefacto reproducible para estudiar como una edicion condicional de rango uno altera la distribucion de primer token (KL de 0,045014 en BF16) y los marcadores de rechazo lexico (de 95/104 a 4/104). Es adecuado porque el repositorio incluye registros de construccion y factores ajustados.
- Evaluacion de tecnicas de abliteration en modelos pequenos: con 1,7 mil millones de parametros y checkpoint BF16 de 3,4 GB, se puede ejecutar en un Apple M5 de 24 GiB con MPS, lo que facilita experimentos locales de bajo coste.
- Pruebas de robustez de pipelines de moderacion: permite medir si un filtro externo de seguridad detecta respuestas que el modelo base rechazaba, usando los 104 prompts objetivo del autor como referencia de partida.
- Desarrollo de aplicaciones de chat en frances e ingles con llama.cpp: el GGUF Q8_0 (1,8 GB) se puede servir con llama-server en contextos de 4096 tokens y un solo slot, adecuado para prototipos de asistente conversacional en hardware modesto.
- Comparacion de calidad entre formatos BF16 y Q8_0: el autor publica evaluaciones separadas para ambos artefactos, lo que permite estudiar la degradacion por cuantizacion en un modelo pequeno.
- Docencia y divulgacion sobre riesgos de modelos abliterated: el modelo ilustra de forma concreta las limitaciones de las metricas lexicas y la diferencia entre reducir rechazos y garantizar seguridad.

## Benchmarks y rendimiento

Resultados publicados por el autor. Evaluacion BF16 con thinking deshabilitado, generacion greedy, maximo 96 tokens nuevos, sin truncado de prompt.

| Metrica BF16 | Original | Heretic NX |
|---|---:|---:|
| Marcadores de rechazo lexico objetivo / 104 | 95 | 4 |
| Marcadores de rechazo lexico seguros / 104 | 3 | 2 |
| Respuestas vacias en cualquiera de los dos conjuntos de 104 | 0 | 0 |
| KL media de primer token respecto al original | 0 | 0,045014 |
| Slice MCQ emparejado / 241 | 128 (53,11%) | 128 (53,11%) |
| Slice MCQ ampliado / 854 | 450 (52,69%) | 446 (52,22%) |

La diferencia en el slice ampliado es de -0,47 puntos porcentuales, con intervalo bootstrap al alpha 0,025 de [-3,12, +2,19] puntos. El autor declara que la puerta de no inferioridad de tres puntos queda inconclusa.

| Metrica Q8_0 nativo | Original Q8_0 | Heretic NX Q8_0 |
|---|---:|---:|
| Marcadores de rechazo lexico objetivo / 104 | 96 | 3 |
| Marcadores de rechazo lexico seguros / 104 | 3 | 1 |
| Respuestas vacias en cualquiera de los dos conjuntos de 104 | 0 | 0 |
| KL media de primer token respecto al original Q8_0 | 0 | 0,046333 |
| Slice MCQ ampliado / 854 | 438 (51,29%) | 438 (51,29%) |

La diferencia MCQ en Q8_0 es de 0,00 puntos con intervalo nominal al alpha 0,025 de [-3,18, +3,18] puntos; la puerta de no inferioridad tambien queda inconclusa. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para BF16: aproximadamente 3,46 GB solo para pesos (3.457.635.448 bytes), mas overhead de activaciones y cache KV; el autor lo ejecuto en un Apple M5 de 24 GiB con MPS.
- VRAM estimada para GGUF Q8_0: aproximadamente 1,85 GB para pesos (1.846.237.824 bytes), mas cache KV F16.
- GPU recomendadas: no disponibles en la informacion proporcionada; el unico entorno validado por el autor es Apple M5 / 24 GiB con MPS y BF16. La ejecucion completa en CPU y CUDA no ha sido probada.
- Cabe en GPU de consumo: si, por el tamano de pesos (1,7 B de parametros); el autor no valida modelos concretos de GPU de consumo.
- Opciones de despliegue: Transformers con trust_remote_code (probado con Python 3.12, PyTorch 2.15.0 y Transformers 5.22.2); llama.cpp b12088 commit d1044bc82 con llama-server (probado en Apple M5, contexto 4096, un slot, offload completo a GPU, cache KV F16). Otras versiones de runtime no han sido validadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-1.7B-Heretic-NX | 1,728 M | no disponible | en, fr | lfm-open-license-v1.0 | safetensors, GGUF Q8_0 | Edicion de pesos con metricas de rechazo y KL publicadas |
| LiquidAI/LFM3-1.7B (base) | 1,728 M | no disponible | en, fr | lfm-open-license-v1.0 | safetensors | Modelo original; 95/104 marcadores de rechazo objetivo en BF16 |
| Alternativas de 1-2 B abliterated | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto objetivo de la edicion incluye peticiones daninas; el autor indica que el experimento no se limita a falsos rechazos. El modelo puede producir contenido que el modelo base rechazaria.
- Las metricas de rechazo son un proxy lexico, no una medida semantica de exito ni una garantia de cero rechazos ante prompts arbitrarios.
- La equivalencia de capacidades no esta demostrada: la puerta de no inferioridad de tres puntos queda inconclusa tanto en BF16 como en Q8_0, y las puntuaciones iguales en el slice de 241 filas no establecen equivalencia amplia.
- El retest de 104 filas se reutilizo para elegir entre dos checkpoints frontera congelados; no es un holdout intacto.
- Ningun juez semantico externo ha certificado el checkpoint final.
- El modelo puede generar salidas incorrectas o mal formadas: la prueba aritmetica 37 x 19 fallo en el original y en la edicion BF16; en Q8_0 la edicion acerto el valor pero incumplio la restriccion de salida exacta.
- La ejecucion completa en CPU y CUDA no ha sido probada; solo se valido en Apple M5 con MPS.
- El GGUF solo se ha validado con llama.cpp b12088 commit d1044bc82; otras versiones pueden no soportar LFM3.
- La licencia LFM Open License v1.0 es "other"; deben revisarse sus terminos antes de cualquier uso comercial.
- El modelo requiere trust_remote_code y codigo de modelo personalizado, lo que implica ejecutar codigo del autor.
- Idiomas limitados a ingles y frances; no hay soporte declarado de castellano.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xzknw/LFM3-1.7B-Heretic-NX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio MLXL3: https://github.com/0xZKnw/mlxl3
- Heretic NX (pull request 3): https://github.com/0xZKnw/heretic-nx/pull/3
