# barozp/Inkling-2-Mini-MTPLX-3bit

## Resumen

Inkling-2-Mini-MTPLX-3bit es un empaquetado cuantizado del modelo thinkingmachines/Inkling-2-Mini, preparado por el usuario barozp para su uso con MTPLX 2.13 o superior en Macs con Apple Silicon y 24 GB de memoria unificada. Incluye la cabeza de borrador DSpark propia del modelo original, lo que permite decodificacion especulativa manteniendo la distribucion de salida del modelo completo. El paquete ocupa 15,24 GB en disco, por debajo de los 16,0 GB del pack oficial Bare Speed de MTPLX.

El modelo subyacente es una arquitectura MoE con transformer con bucles (looped transformer), capacidades de vision y pipeline image-text-to-text. La cuantizacion es mixta de 3 bits con atencion a 8 bits, codigos GPTQ heredados bit a bit del release MLX-3bit del mismo autor, sin paso de desquantizacion y recuantizacion entre repositorios. La licencia es Apache 2.0.

La relevancia de este release reside en que reduce el umbral de memoria para ejecutar un modelo MoE multimodal con decodificacion especulativa en hardware de consumo Apple, con una perdida de calidad medida muy pequena respecto al checkpoint original (promedio de tareas de -0,0036 puntos) y una aceleracion de hasta 1,88x en generacion de codigo gracias a DSpark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer con bucles (looped transformer), vision tower incluida |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han validado recuperaciones needle a 31.543 tokens) |
| Tipos de cuantizacion | Mixta 3/4/5/6/8 bits y BF16 segun modulo; GPTQ act-order, NVFP4 original, grupos 64 y 128 |
| Idiomas soportados | no disponible (se ha probado con preguntas en turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano en disco | 15,24 GB |
| Cabeza de borrador | DSpark, 3 capas, `mtp.safetensors`, 0,64 GB, BF16 |
| Memoria pico en inferencia | 17,1 GB (18,1 GB con prompt de 3.779 tokens) |
| Hardware objetivo | Apple Silicon con 24 GB de memoria unificada |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE sobre un transformer con bucles: las capas 6 a 17 forman un nucleo que se reutiliza en bucle, mientras que las capas 0 a 5 y 18 a 23 son especificas. Incluye una torre de vision de 422 tensores, enrutadores MoE, controladores de bucle y normas. El modelo original incorpora DSpark, una cabeza de borrador de 3 capas que propone hasta siete tokens que el modelo completo verifica en una sola pasada, preservando la distribucion de salida. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion de este pack es mixta y selectiva: las proyecciones gate/up de expertos en capas 0-5 y 18-23 usan 3 bits con grupo 64 y GPTQ act-order; el nucleo en bucle 6-17 usa 4 bits con grupo 128; las proyecciones down de expertos en capas 0-19 conservan el NVFP4 original byte a byte y las capas 20-23 usan 4 bits con grupo 64; las proyecciones de atencion (q, k, v, r, gate, o) se mantienen a 8 bits; las proyecciones de attention sink y short-conv quedan en BF16 del origen; los embeddings y la cabeza de salida usan 5 y 6 bits respectivamente; la torre de vision, enrutadores, controladores de bucle y normas conservan la precision del origen. La cabeza DSpark se incluye en BF16 byte-identica al original.

## Capacidades

- Generacion de texto conversacional con plantilla de chat.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en MMLU, ARC Challenge, WinoGrande y HellaSwag).
- Generacion de codigo en Python y JavaScript (medida velocidad de 47,6 tok/s en prompts de codigo).
- Capacidades de vision: pipeline image-text-to-text con torre de vision a precision original.
- Decodificacion especulativa mediante la cabeza DSpark integrada, con hasta siete tokens propuestos por ronda de verificacion.
- Recuperacion de informacion en contexto largo: needle retrieval 3/3 a 7.931 y 31.543 tokens.
- Soporte multilingue parcial (se ha probado con preguntas en turco).
- No se dispone de informacion sobre soporte de tool calling, function calling ni modo de razonamiento explicito en la documentacion proporcionada.

## Casos de uso

- Asistencia de codigo en local para desarrolladores con Mac: el pack alcanza 47,6 tok/s en generacion de funciones Python con DSpark activo, lo que lo hace viable para autocompletado y generacion de funciones en un portatil Apple Silicon de 24 GB sin conexion a servicios en la nube.
- Analisis de documentos largos con recuperacion: la validacion needle a 31.543 tokens y la ventana de contexto permiten resumir o extraer datos de informes extensos, contratos o documentacion tecnica en una sola pasada.
- Procesamiento de imagenes y texto combinados: al ser un modelo image-text-to-text con torre de vision, puede describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas en flujos de trabajo locales.
- Prototipado de agentes conversacionales offline: la plantilla de chat y el contexto largo permiten mantener conversaciones multi-turno con historial extenso en entornos sin conectividad.
- Evaluacion e investigacion de tecnicas de decodificacion especulativa: el pack incluye la cabeza DSpark y permite comparar directamente el rendimiento con y sin drafting (25,6 frente a 36,5 tok/s de media) sobre el mismo hardware.
- Despliegue en estaciones de trabajo Apple para tareas de clasificacion y respuesta de opcion multiple: los resultados en MMLU, ARC, WinoGrande y HellaSwag con perdida minima respecto al original lo hacen adecuado para pipelines de evaluacion internos.
- Generacion de listas y contenido estructurado en JavaScript: el prompt de consejos JavaScript alcanza 33,2 tok/s con drafting, suficiente para generar listas y snippets en herramientas de documentacion.

## Benchmarks y rendimiento

Resultados de tareas con `lm-evaluation-harness` 0.4.13, 0-shot, loglikelihood, plantilla de chat desactivada, mismas preguntas para todos los modelos:

| Tarea | Metrica | Fuente (20 GB) | Este trunk | Delta | ± stderr |
|---|---|---:|---:|---:|---:|
| mmlu (2.847 preguntas) | acc | 0,7954 | 0,7940 | -0,0014 | 0,0072 |
| arc_challenge (1.172 preguntas) | acc_norm | 0,6971 | 0,6911 | -0,0060 | 0,0135 |
| winogrande (1.267 preguntas) | acc | 0,7253 | 0,7245 | -0,0008 | 0,0126 |
| hellaswag (1.000 preguntas) | acc_norm | 0,6620 | 0,6560 | -0,0060 | 0,0150 |
| Promedio | | 0,7200 | 0,7164 | -0,0036 | |

Fidelidad respecto al checkpoint original (teacher forcing en mlx-lm, referencia en A100 80 GB con backend MLX CUDA): divergencia KL de 0,0125 en texto crudo (24.576 tokens, wikitext-2 y Python) y 0,0729 en conversaciones con plantilla de chat (12 conversaciones de UltraChat, 12.288 tokens); acuerdo top-1 del 96,36% y 91,17% respectivamente.

Velocidad en Apple M5 Pro, 24 GB, macOS 27.2.1, MTPLX 2.13.0, decodificacion greedy, profundidad DSpark 3, 256 tokens nuevos por prompt:

| Prompt | AR tok/s | DSpark tok/s | Aceleracion | Tokens por ronda | Borradores aceptados |
|---|---:|---:|---:|---:|---:|
| Funcion Python (codigo) | 25,3 | 47,6 | 1,88x | 3,31 | 178/230 |
| Por que el cielo es azul | 25,7 | 34,6 | 1,35x | 2,37 | 148/323 |
| Pregunta en turco | 25,8 | 30,6 | 1,19x | 2,10 | 134/365 |
| Consejos JavaScript | 25,4 | 33,2 | 1,31x | 2,31 | 145/330 |
| Media | 25,6 | 36,5 | 1,43x | 2,52 | 605/1248 (48,5%) |

Comparado con el hermano MLX-3bit en mlx-lm en el mismo Mac (38,2 tok/s en los mismos prompts, prefill de 956 tok/s): la ruta de un token de MTPLX es mas lenta en este pack (25,6 tok/s), pero DSpark supera a mlx-lm en un 25% en codigo y se acerca en chat general. El prefill es varias veces mas lento: 20,4 s para un prompt de 3.779 tokens mas 64 tokens frente a unos 6 s en mlx-lm.

## Requisitos de hardware

- Memoria: 24 GB de memoria unificada en Apple Silicon como minimo recomendado; memoria pico medida de 17,1 GB en los prompts de prueba y 18,1 GB con un prompt de 3.779 tokens.
- GPU: Apple M5 Pro validado; cualquier Mac Apple Silicon con 24 GB o mas de memoria unificada es el objetivo declarado. No se documenta soporte en GPU NVIDIA o AMD en la informacion disponible.
- Cabe en GPU de consumo Apple Silicon; no se dispone de datos para GPUs de consumo NVIDIA.
- Despliegue: MTPLX 2.13 o superior con perfil `serve` y `--prefill-chunk-tokens 512` en Macs de 24 GB. El hermano MLX-3bit funciona con mlx-lm. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 36,5 tok/s de media con drafting (47,6 en codigo) y 25,6 tok/s sin drafting en M5 Pro; prefill de aproximadamente 190 tok/s en el prompt largo medido (3.779 tokens en 20,4 s). El pack tarda unos 50 s en cargar.
- Advertencia de memoria: si se invoca el runtime de MTPLX desde Python sin el perfil `serve`, el prompt completo se preprocesa en una sola pasada y un prompt de 3.779 tokens alcanzo 24,5 GB y provoco swapping.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Cuantizacion | Contexto | Calidad (promedio tareas) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Inkling-2-Mini-MTPLX-3bit (este) | 15,24 GB | Mixta 3 bits + atencion 8 bits, con DSpark | no disponible | 0,7164 | Apache 2.0 | Hugging Face, MTPLX |
| Inkling-2-Mini-MLX-3bit | no disponible | Mixta 3 bits, sin cabeza de borrador | no disponible | 0,7164 (mismos codigos) | Apache 2.0 | Hugging Face, mlx-lm |
| mlx-community/Inkling-2-Mini-4bit | 17,3 GB | 4 bits | no disponible | 0,7136 | Apache 2.0 | Hugging Face, mlx-lm |
| Packs oficiales MTPLX Bare Speed | desde 16,0 GB | no disponible | no disponible | no comparado | Apache 2.0 | Hugging Face, MTPLX |

El pack oficial de MTPLX no fue comparado en calidad ni velocidad con este release. Frente al 4-bit de mlx-community, este trunk empata en calidad (0,7164 frente a 0,7136) con menor tamano en disco.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no deben inferirse el tamano total ni los parametros activos a partir de los pesos.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion medido ni limitaciones de idioma mas alla de la prueba puntual en turco.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse contra las condiciones del autor original.
- El prefill es notablemente mas lento que en mlx-lm (20,4 s frente a unos 6 s para un prompt de 3.779 tokens), lo que penaliza cargas con prompts largos.
- En Macs de 24 GB es obligatorio usar `--prefill-chunk-tokens 512` con el perfil `serve`; sin el, el prefill en una sola pasada provoca swapping.
- El rendimiento esta validado unicamente en Apple Silicon con MTPLX; no hay datos de latencia ni compatibilidad en otras plataformas.
- La decodificacion especulativa no altera la distribucion de salida, pero la calidad medida corresponde al trunk cuantizado, no a una verificacion independiente de la cabeza DSpark.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Inkling-2-Mini-MTPLX-3bit
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Hermano MLX-3bit sin cabeza de borrador: https://huggingface.co/barozp/Inkling-2-Mini-MLX-3bit
- Version sin censura con la misma receta: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MTPLX-3bit
- Alternativa 4-bit de mlx-community: https://huggingface.co/mlx-community/Inkling-2-Mini-4bit
- Repositorio MTPLX: https://github.com/youssofal/mtplx
