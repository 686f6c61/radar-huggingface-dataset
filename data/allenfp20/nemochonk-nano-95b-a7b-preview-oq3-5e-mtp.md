# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp es una cuantizacion en formato MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, creada por el usuario allenfp20 con el cuantizador de precision mixta oQ de oMLX (nivel oQ3.5e, variante enhanced con matriz de importancia). El resultado conserva la cabeza de prediccion multi-token (MTP) y la torre de vision del modelo base, y esta empaquetado en safetensors para Apple silicon.

El checkpoint tiene un total de 100,162 mil millones de parametros logicos (95,192B del modelo de lenguaje, 1,670B de vision y 3,300B de la cabeza MTP) y ocupa 52,4 GB en disco, con un promedio efectivo de 4,182 bits por peso. Reparte los pesos en una mezcla de 3 bits afines (47,6% de los pesos), MXFP4 (48,2%), 6 y 8 bits afines y BF16, lo que permite ejecutar un modelo de casi 100B en computadoras Apple con memoria unificada de gama alta.

Su relevancia actual es practica: ofrece una alternativa de despliegue local en Mac para un modelo multimodal y de razonamiento de clase 95B que en precision completa no cabria en la mayoria de equipos consumer. El autor publica tambien una familia completa de niveles de cuantizacion (oQ2e a oQ4e) con evaluaciones en LiveCodeBench v6, lo que facilita elegir el compromiso entre tamano en disco, calidad y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos mezclados (MoE) segun el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; incluye torre de vision y cabeza MTP |
| Parametros totales | 100,162B logicos en el checkpoint (95,192B LM + 1,670B vision + 3,300B MTP) |
| Parametros activos | no disponible (el nombre del modelo base indica A7B, pero no hay detalle en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ3.5e (precision mixta: affine 3-bit grupo 64, MXFP4 grupo 32, affine 4/6/8-bit grupo 64, BF16); 4,182 bits/peso efectivos |
| Idiomas soportados | 50 idiomas segun la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors MLX (para Apple silicon) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion pura de pesos: no hay ajuste fino ni modificaciones respecto al modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. La arquitectura subyacente corresponde al modelo base, con un componente de lenguaje de 95,192B parametros logicos, una torre de vision de 1,670B y una cabeza de prediccion multi-token (MTP) de 3,300B. El reparto de bits por tensor se registra en config.json y combina capas de 3 bits afines (47,6% de los pesos logicos), MXFP4 (48,2%), y una pequena proporcion en 6 y 8 bits afines y BF16 (aproximadamente 4% combinado), lo que da un promedio de 4,182 bits por peso.

La cuantizacion se realizo con oMLX v0.8.6rc2 en modo oQ3.5e, que aplica una matriz de importancia para asignar mas precision a los pesos mas sensibles. La calibracion uso el conjunto integrado oqe_code_multilingual (128 muestras de 512 tokens, semilla por defecto) y tamano de grupo 64. El proceso es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos identicos bit a bit. No hay datos en la informacion proporcionada sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto multilingue en 50 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchos otros.
- Procesamiento de imagenes y texto (pipeline image-text-to-text), con torre de vision incluida en el checkpoint.
- Generacion de codigo con modo de razonamiento activado: en la evaluacion con LiveCodeBench v6 el autor indica que se ejecuto con pensamiento activado, muestreo determinista y 32.768 tokens maximos de salida.
- Capacidad de prediccion multi-token (cabeza MTP preservada), que puede usarse para decodificacion especulativa o generacion acelerada segun el runtime.
- Conversacion multi-turno (etiqueta conversational en la metadata de Hugging Face).
- Razonamiento multi-paso y resolver problemas de programacion con verificacion de tests publicos y ocultos, segun la evaluacion del autor.
- Soporte de tool calling y function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte explicito de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo resuelve problemas de programacion competitiva con un 72,6% en LiveCodeBench v6 en este nivel de cuantizacion; puede usarse como asistente offline en un Mac Studio con 64 GB o mas de memoria unificada, ejecutando tareas de generacion de codigo y depuracion con modo de pensamiento.
- Procesamiento multimodal de documentos: al incluir torre de vision y 50 idiomas, sirve para describir imagenes, extraer informacion de capturas o digitalizar documentos escaneados en un flujo local sin dependencia de la nube.
- Atencion al cliente multilingue: con soporte para 50 idiomas y generacion conversacional, puede gestionar conversaciones multi-turno en espanol, frances, aleman o portugues en despliegues on-premise sobre hardware Apple.
- Investigacion academica sin conexion: investigadores que trabajan con datos sensibles pueden ejecutar un modelo de casi 100B en un Mac Studio (el autor reporta picos de 55,1 GB de memoria para este nivel en la evaluacion), evitando enviar prompts a servicios externos.
- Generacion acelerada con MTP: la cabeza de prediccion multi-token preservada permite tecnicas de decodificacion especulativa en runtimes compatibles, reduciendo latencia en tareas de salida larga (hasta 32.768 tokens en la configuracion evaluada).
- Prototipado de pipelines multimodales: desarrolladores que quieren validar arquitecturas image-text-to-text antes de desplegar en produccion pueden usar este checkpoint para comparar niveles de cuantizacion (oQ2e a oQ4e) y medir el impacto en calidad con LiveCodeBench v6.
- Traduccion y localizacion multilingue: con cobertura de 50 idiomas, incluidos hindi, arabe, tailandes y coreano, es adecuado para tareas de traduccion asistida en equipos que trabajan con contenido internacional.

## Benchmarks y rendimiento

El autor publica una evaluacion local en LiveCodeBench v6 (175 problemas, con tests publicos y ocultos) para toda la familia de niveles oQ. No es una entrada oficial de leaderboard.

| Nivel | Tamano | Score LiveCodeBench v6 | Cortes por limite de tokens | Minutos/ejecucion | Memoria pico | Tokens generados |
|---|---|---|---|---|---|---|
| oQ2e-mtp | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB | 2.603.539 |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB | 2.278.574 |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB | 2.209.259 |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB | 2.222.377 |
| oQ3.5e-mtp (este repo) | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB | 2.265.703 |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB | 2.121.184 |

Las tres ejecuciones de este repo dieron 72,6%, 72,6% y 73,1%. El autor advierte que la varianza entre semillas de calibracion puede mover varios puntos (al reconstruir oQ2.7e-mtp con otras semillas se obtuvieron 76,0%, 73,1%, 76,0% y 76,6% frente al 72,0% de la semilla por defecto), por lo que las diferencias de pocos puntos entre niveles no son significativas; solo oQ2e-mtp es claramente peor.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2:

| Prompt | Peticiones paralelas | Prefill (tok/s) | Salida (tok/s) | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.494 | 114 | 9,0 s | 56,2 GB |
| 8K | 2 | 4.114 | 126 | 16,2 s | 58,5 GB |

No hay resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el checkpoint ocupa 52,4 GB en disco (48,763 GiB de pesos).
- Memoria para inferencia: en las pruebas del autor, con prompts de 8K y 1.024 tokens de salida, la memoria pico fue de 56,2 GB (una peticion) y 58,5 GB (dos en paralelo). En la evaluacion de LiveCodeBench v6 con 32.768 tokens maximos de salida, la memoria pico fue de 55,1 GB.
- Hardware recomendado: Mac Studio con M5 Ultra y 256 GB de memoria unificada (entorno donde se midieron los datos). Para una ejecucion comoda se necesita al menos 64 GB de memoria unificada; con 128 GB o 192 GB hay mas margen para contexto largo y peticiones paralelas.
- GPU consumer: al estar en formato MLX, esta orientado a Apple silicon; en GPU NVIDIA o AMD no es ejecutable directamente sin conversion. En MacBook Pro con 64 GB o 128 GB de memoria unificada puede caber, aunque el autor no publica mediciones en ese hardware.
- Opciones de despliegue: libreria mlx y el servidor oMLX (el autor lo uso para medir). vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato sin conversion previa a otro formato, cosa que no se documenta en la informacion disponible.
- Latencia y throughput: con prompt de 8K y 1.024 tokens de salida, el autor reporta 114 tok/s de salida con una peticion y 126 tok/s con dos en paralelo, incluyendo el procesamiento del prompt en la medida.

## Comparativa con modelos similares

| Modelo | Formato / condicion | Tamano en disco | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp (este repo) | MLX safetensors, oQ3.5e | 52,4 GB | 72,6% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (allenfp20) |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | MLX safetensors, oQ3e | 50,0 GB | 73,7% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (allenfp20) |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | MLX safetensors, oQ4e | 58,5 GB | 73,7% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (allenfp20) |
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp | MLX safetensors, oQ2e | 38,7 GB | 69,1% | Mistral 5 Ecosystem Open-Weight License | Hugging Face (allenfp20) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base (precision original) | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |

No se comparan en la informacion proporcionada modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion de pesos: la precision se degrada respecto al modelo base. El autor documenta que la diferencia de 72,6% a 73,7% con niveles superiores es pequena, pero segun la semilla de calibracion la varianza puede ser de varios puntos; solo el nivel oQ2e es claramente inferior.
- Licencia restrictiva: Mistral 5 Ecosystem Open-Weight License. Antes de usar en produccion o comercialmente hay que revisar los terminos de LICENSE.md del repositorio.
- El modelo se empaqueta en MLX y esta pensado para Apple silicon; usarlo en otros hardware requiere conversion no documentada en la informacion disponible.
- La evaluacion es un run local del autor, no una entrada oficial de leaderboard: los numeros no son directamente comparables con puntuaciones publicadas de otros modelos.
- Riesgo de alucinacion: no hay informacion sobre tasas de alucinacion ni datos de evaluacion en tareas factuales o de chat en la informacion disponible.
- Sesgos conocidos: no disponible.
- Contexto e idiomas: la longitud de contexto no consta en la informacion disponible; la calibracion de la cuantizacion se hizo principalmente con muestras de codigo multilingue, por lo que la calidad en tareas ajenas al codigo no esta medida.
- Si los pesos se distribuyen en un formato no MLX, la compatibilidad con runtimes como llama.cpp o vLLM no esta garantizada sin validacion propia.
- La cabeza MTP anade 3,300B parametros y 1,676 GiB de almacenamiento; si el runtime no la usa para decodificacion especulativa, ese espacio extra es un coste sin beneficio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia (LICENSE.md del repo): https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp/blob/main/LICENSE.md
- Niveles alternativos del mismo autor:
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
  - https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
