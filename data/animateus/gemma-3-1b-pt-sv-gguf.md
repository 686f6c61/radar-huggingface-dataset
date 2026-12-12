# Animateus/gemma-3-1b-pt-sv-GGUF

## Resumen

`Animateus/gemma-3-1b-pt-sv-GGUF` es una cuantizacion GGUF del checkpoint base `google/gemma-3-1b-pt` de Google, publicada por el usuario Animateus para su uso con llama.cpp. No se trata de un modelo nuevo ni de un fine-tuning: mantiene las mismas capas y pesos que el modelo original, pero reduce el vocabulario del tokenizador de 262.144 a 49.319 tokens, conservando unicamente los que aparecen al menos tres veces en unos 40 millones de caracteres de texto web por idioma (FineWeb y FineWeb-2) y los necesarios para reconstruir el resto. El objetivo es optimizar las sugerencias de texto en dispositivo para el producto TypeSeer, con el sueco como idioma prioritario.

El resultado es un fichero Q6_K de 0,75 GB (frente a 1,01 GB de la version sin recortar) que reduce el uso de CPU y memoria en inferencia local. Es relevante para quienes necesitan un modelo de generacion de texto muy pequeno, con licencia Gemma y ejecutable en hardware modesto, aunque el recorte de vocabulario degrada de forma medible el rendimiento en idiomas distintos del sueco.

Al ser un checkpoint base (no instruction-tuned), no responde a instrucciones en formato chat: debe usarse con texto crudo para continuacion. No es una publicacion oficial de Google y la marca Gemma pertenece a Google LLC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3), segun el modelo base google/gemma-3-1b-pt |
| Parametros totales | 754.711.552 (safetensors del modelo base); el recorte de vocabulario reduce el recuento efectivo del GGUF |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q6_K con importance matrix (unico fichero publicado) |
| Idiomas soportados | Optimizado para sueco; otros idiomas funcionan con peor prediccion al usar tokens mas cortos o bytes |
| Licencia | Gemma Terms of Use (gemma.ai/resources/terms), con restricciones de la seccion 3.2 y Politica de Uso Prohibido |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `google/gemma-3-1b-pt`, un transformer decoder-only de aproximadamente 755 millones de parametros. No se ha realizado ningun entrenamiento adicional ni fine-tuning: el autor indica explicitamente que las capas y los pesos son identicos al modelo original. La unica modificacion es la reduccion del vocabulario: se conservan 49.319 tokens de los 262.144 originales, eliminando las filas correspondientes de `token_embd` y las entradas del tokenizador (y sus merges), con renumeracion de ids y remapeo de tokens especiales. El proceso se hizo con los scripts propios de TypeSeer.

El flujo de conversion fue: conversion a bf16 con `convert_hf_to_gguf.py` de llama.cpp (build b11115), recorte del vocabulario y cuantizacion a Q6_K usando la misma importance matrix que `Animateus/gemma-3-1b-pt-GGUF`. Alrededor de un tercio de los parametros del modelo original corresponden a la tabla de embeddings, por lo que el recorte tiene un impacto notable en el tamano final. No se dispone de informacion sobre el dataset de preentrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO, ya que la model card no los detalla.

## Capacidades

- Generacion de texto por continuacion de texto crudo (modelo base, no instruction-tuned).
- Prediccion de siguiente token optimizada para sueco, con un 100,0% de coincidencia de tokenizacion y un 91,3% de coincidencia de sugerencia respecto al modelo completo en las pruebas del autor.
- Sugerencias de texto en dispositivo (autocompletado) con bajo consumo de CPU y memoria.
- Capacidad multilingue residual: el texto en otros idiomas sigue funcionando, pero con peor prediccion al tokenizarse con tokens mas cortos o bytes.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.
- No dispone de etiquetas think ni de modo de pensamiento, al ser un checkpoint base.

## Casos de uso

- Autocompletado en dispositivo para teclados y editores de texto en sueco: el modelo esta disenado para continuar texto crudo con latencia baja (1,7 s para 120 pulsaciones, 0,3 s de CPU y 239 MB de pico en las mediciones del autor), lo que lo hace adecuado para integrarse en aplicaciones moviles o de escritorio.
- Sugerencias de siguiente palabra en campos de formulario: al predecir sobre texto parcial, puede ofrecer completaciones en tiempo real sin conexion a red, aprovechando su tamano reducido.
- Prototipado rapido de funciones de generacion de texto en local: sirve para validar pipelines de inferencia con llama.cpp antes de escalar a modelos mayores.
- Educacion e investigacion sobre recorte de vocabulario: permite reproducir y estudiar el impacto del trimming de tokens en calidad y tamano, comparando con la version completa.
- Herramientas de escritura asistida en sueco para entornos con recursos limitados (Raspberry Pi, portatiles antiguos), donde un modelo de 0,75 GB cabe en memoria.
- Generacion de texto de relleno o continuacion en tareas de procesamiento por lotes sin requisitos de instruccion, usando prompts de texto crudo.
- Base para experimentos de cuantizacion adicional o distillation, al ser un punto de partida ligero y con licencia conocida.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El autor publica mediciones propias de su test de continuacion de texto (longitud media, temperatura 0), comparando el modelo recortado con el completo:

| Idioma | Recortado para | Mismos tokens | Misma sugerencia | Caracteres ahorrados (completo → recortado) | Primera palabra correcta (completo → recortado) |
|---|---|---|---|---|---|
| sv | si | 100,0% | 91,3% | 1,38 → 1,38 | 39,9% → 40,2% |
| en | no | 54,2% | 64,0% | 2,26 → 2,26 | 55,3% → 54,4% |

Rendimiento de inferencia medido por el autor con 120 pulsaciones: version completa 1,9 s, 0,6 s de CPU, 334 MB de pico; version recortada 1,7 s, 0,3 s de CPU, 239 MB de pico.

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un GGUF Q6_K de 0,75 GB, cabe en GPU consumer con 1-2 GB de VRAM libre, aunque esta pensado para CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, etc.); no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna y en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor, build b11115), cualquier frontend compatible con GGUF (Ollama, LM Studio, etc. mediante importacion manual). No se documenta soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: 1,7 s para 120 pulsaciones y 0,3 s de CPU con 239 MB de pico segun el autor; no se proporcionan tokens por segundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| Animateus/gemma-3-1b-pt-sv-GGUF | ~755 M (recortado) | no disponible | 49.319 tokens | Gemma Terms | GGUF Q6_K |
| Animateus/gemma-3-1b-pt-GGUF | ~755 M | no disponible | 262.144 tokens | Gemma Terms | GGUF |
| google/gemma-3-1b-pt (original) | 754.711.552 | no disponible | 262.144 tokens | Gemma Terms | safetensors |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye otros modelos comparables de la misma categoria. Frente a la version completa, el recorte reduce el tamano de 1,01 GB a 0,75 GB y mejora ligeramente el rendimiento en sueco, a costa de degradar la tokenizacion en ingles (54,2% de coincidencia de tokens).

## Limitaciones y advertencias

- Es un checkpoint base: no sigue instrucciones ni formato chat; debe usarse con texto crudo.
- El recorte de vocabulario degrada la prediccion en idiomas distintos del sueco de forma medible (en ingles, solo el 54,2% de coincidencia de tokens y el 64,0% de sugerencia).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos: no se documentan sesgos conocidos, pero al derivar de un modelo preentrenado con datos web, puede reproducir sesgos presentes en esos datos.
- Restricciones de licencia: uso sujeto a los Gemma Terms of Use y a la Politica de Uso Prohibido; no es una publicacion oficial de Google y no esta afiliada a Google LLC.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de aplicaciones con ventanas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del rendimiento.
- La fecha de creacion indicada (2026-12-12) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Animateus/gemma-3-1b-pt-sv-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-1b-pt
- Version completa sin recortar: https://huggingface.co/Animateus/gemma-3-1b-pt-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- TypeSeer: https://typeseer.com
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
