# Flakily6416/Inkling-2-Mini-NInfer

## Resumen

Inkling-2-Mini-NInfer es una conversión cuantizada del modelo `thinkingmachines/Inkling-2-Mini`, empaquetada como artefacto NInfer v3 por el usuario Flakily6416. El objetivo es ejecutar el modelo completo, incluyendo su torre de visión y el drafter especulativo DSpark, en una única GPU Turing de 22 GB (RTX 2080 Ti, `sm_75`), algo que el checkpoint original en BF16 no permite. El resultado ocupa 16,29 GB y mantiene una perplejidad de corpus prácticamente idéntica a la de una cuantización Q4_K_M GGUF de referencia que pesa 3,4 GB más.

El modelo base es un transformer MoE con arquitectura "looped": 24 capas almacenadas que se ejecutan como 48 visitas (preludio, núcleo repetido tres veces y coda). Tiene 2304 de anchura, 24 cabezas de consulta y 8 de clave/valor de 128 dimensiones, atención completa en las capas 5/11/17/23 y ventana de 1024 en el resto, enrutador sigmoide top-8 sobre 128 expertos de anchura 1152 y un vocabulario de 200.058 tokens.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización mixta NVFP4/MXFP8/Q4_K/Q8_0 sin reentrenamiento que preserva la calidad; por otro, demuestra que un modelo con 262.144 tokens de contexto nativo puede caber en hardware consumer de gama alta de la generación Turing, con decodificación especulativa y caché KV en 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE), atención completa en capas 5/11/17/23 y ventana deslizante de 1024 en el resto |
| Parametros totales | no disponible (24 capas almacenadas, anchura 2304, 128 expertos de anchura 1152; el recuento total no se publica en la informacion disponible) |
| Parametros activos | top-8 de 128 expertos por token (el recuento exacto de parametros activos no esta disponible) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q4_K (gate/up capas 20-23 y LM head), Q4_0 (down capas 20-23), Q8_0 (atención, router, controlador, glue denso), Q6_G64 (embeddings), BF16 (tensores densos y cabezas); cache KV en MXFP8 o INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (16,29 GB, propietario del motor NInfer) y `inkling_2_mini_unbound_attn_edit.bin` opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovación estructural poco habitual: el bucle de capas. Solo hay 24 capas con pesos almacenados, pero el grafo de cómputo las visita 48 veces (preludio 0-5, núcleo 6-17 tres veces, coda 18-23). Esto reduce el número de parámetros almacenados sin reducir la profundidad efectiva del cómputo, a costa de leer los pesos de atención, enrutador, controlador y cabezas en cada una de las 48 visitas. La atención usa 24 cabezas de consulta y 8 de clave/valor de 128 dimensiones, con atención completa solo en cuatro capas y ventana deslizante de 1024 en el resto, lo que abarata el coste a contextos largos.

El enrutador es sigmoide con selección top-8 sobre 128 expertos de anchura 1152. El checkpoint original almacena los expertos de las capas 0-19 en NVFP4 (escala E4M3 por cada 16 valores, escala global por experto `amax/2688`) y los de las capas 20-23 en MXFP8; los tensores densos están en BF16. La conversión a NInfer es sin entrenamiento: parte del paquete de release y reempaqueta los expertos NVFP4 de forma sin pérdida (permutación de bytes por grupo de 16 al orden `block_nvfp4` de ggml, desintercalado gate/up por experto), convierte MXFP8 a Q8_0 con escala UE8M0 exacta para |code| ≥ 32 y Q4_K/Q4_0 para las capas 20-23. Las activaciones se cuantizan a q8_1 por grupo consumidor (W8A8 para expertos int8, W4A8 para NVFP4). No se documentan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de presupuesto de pensamiento ("thinking budget") respetado también bajo decodificación especulativa.
- Generación de código: la comparativa del autor incluye un prompt de función Python y un puzzle de razonamiento, con rendimiento medido en ambos.
- Visión: el paquete incluye la torre de visión en el mismo artefacto de 16,29 GB, con opción de asignarla a una GPU distinta mediante `--vision-device`.
- Decodificación especulativa integrada con el drafter DSpark (matrices Q8_0, 0,40 GB), dos borradores por ronda, con salida idéntica token a token a la decodificación plana en greedy y muestreo con semilla.
- Soporte de contexto largo nativo de 262.144 tokens, con caché KV en MXFP8 o INT8 y prefill por chunks configurable.
- Capacidades multilingües: no disponible (el vocabulario es de 200.058 tokens, pero no se detallan los idiomas cubiertos).
- No se documenta en la información disponible soporte explícito de tool calling ni de function calling.

## Casos de uso

- Análisis de documentos largos en una sola GPU consumer: con 262.144 tokens de contexto y caché KV INT8 de 4,1 GiB a plena longitud, se puede procesar un libro técnico completo o un expediente jurídico en una RTX 2080 Ti de 22 GB, usando `--prefill-chunk 1024` para que el plan de memoria encaje.
- Asistente de código en estación de trabajo local: el modelo genera funciones Python y razona sobre problemas; con el drafter DSpark alcanza 97,0 tokens/s en la batería del autor frente a 71,7 sin él, lo que hace viable la autocompletación interactiva en hardware de gama alta de 2018.
- Procesamiento por lotes de resúmenes y explicaciones factuales: el motor mantiene 45,4 tokens/s de decodificación incluso a 249k de contexto, adecuado para pipelines nocturnos de resumen de corpus sin depender de la nube.
- Transcripción y descripción de imágenes combinada con texto: la torre de visión incluida permite tareas multimodales, y `--vision-device` permite aislarla en una segunda GPU si se dispone de ella.
- Evaluación de calidad de cuantizaciones: el parquet de métricas (perplejidad 6,3168 frente a 6,3112 del Q4_K_M de referencia, con 15,25 GB frente a 18,67 GB) sirve como caso de estudio reproducible para investigadores que comparan esquemas de cuantización.
- Despliegue en entornos con restricciones de memoria: el motor planifica 19,6 GiB a 262.144 tokens con chunk 1024 sin drafter, y avisa del déficit y de la configuración más cercana que sí encaja, lo que simplifica el ajuste en máquinas de 22 GB.
- Investigación sobre decodificación especulativa: la garantía de equivalencia token a token con decodificación plana, incluidos stop tokens y cadenas de parada, permite usar el drafter en producción sin cambiar la semántica de las respuestas.

## Benchmarks y rendimiento

Calidad sobre los primeros 60.000 tokens de wikitext-2-raw, contexto 4096, stride 2048, 29 ventanas, caché KV MXFP8:

| Configuracion | Tamano (GB) | Perplejidad | NLL | Decodificacion (ms/token) |
|---|---|---|---|---|
| Q4_K_M GGUF de referencia | 18,67 | 6,3112 | 1,84232 | 14,3 |
| NInfer, base 8 bits en coda | 17,65 | 6,2972 | 1,84011 | 15,2 |
| NInfer, configuracion publicada | 15,25 | 6,3168 | 1,84321 | 14,5 |
| NInfer, con atención Q4_K | 14,93 | 6,3566 | 1,84950 | 13,3 |

Decodificación y prefill en profundidad (prompts de aguja, `--max-context 262144 --prefill-chunk 1024`, `--spec none`):

| Contexto | Decodificacion (tok/s) | Prefill (s) |
|---|---|---|
| 35k | 66,0 | no disponible |
| 68k | 61,6 | 62 |
| 138k | 54,3 | 139 |
| 249k | 45,4 | 289 (248k) |

Decodificación especulativa: 97,0 tok/s con DSpark frente a 71,7 sin él (contexto 4096, 256 tokens generados, cuatro prompts). Frente al motor ggml ninfer-all sobre su conversión Q4_K_M del mismo base, misma tarjeta y prompts: 71,8 frente a 69,5 tok/s en plano, y 97,3 frente a 95,6 tok/s con drafter; el motor ggml es más rápido en los prompts de código y razonamiento, y este en los de tipo factual e itinerario. Prefill de un prompt de 2.099 tokens con chunk 2048: 1,25k frente a 1,28k tok/s.

## Requisitos de hardware

- VRAM: 15,3 GiB en contexto 4096 sin drafter y 15,8 GiB con DSpark; 19,6 GiB planificados a 262.144 tokens con chunk 1024 y sin drafter (presupuesto de 20,8 GiB en una tarjeta de 22 GB).
- GPU objetivo: una única RTX 2080 Ti de 22 GB con `sm_75` (Turing). El motor decodifica NVFP4 sin hardware FP4, mediante tablas de permutación de bytes, DP4A e IMMA para prefill.
- Configuración multi-GPU: `--vision-device N` permite mover la torre de visión a otra GPU; la documentación del drafter queda truncada en la información disponible.
- Cabe en GPU consumer de 22 GB; no se documentan requisitos para tarjetas de menor memoria ni para Ampere, Ada o Hopper.
- Despliegue: exclusivamente mediante el motor `ninfer-2080ti-22g` (opciones en su guía CLI). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Rendimiento: 14,5 ms/token en decodificación batch-1 con CUDA graphs (desviación típica de 0,09 a 0,19 ms); 66,0 tok/s a 35k de contexto bajando a 45,4 tok/s a 249k; 97,0 tok/s con drafter en la batería corta.
- A 262.144 tokens con el chunk 2048 por defecto el plan de memoria no encaja; es obligatorio pasar `--prefill-chunk 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ppl wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-NInfer (esta ficha) | MoE top-8/128, 24 capas en bucle | 262.144 | 6,3168 | Apache 2.0 | Hugging Face, motor NInfer |
| Inkling-2-Mini en Q4_K_M GGUF (referencia del autor) | mismo base | 262.144 (no confirmado en la informacion) | 6,3112 | Apache 2.0 (heredada) | motor ggml ninfer-all |
| Inkling-2-Mini original en BF16 | mismo base | 262.144 | no disponible | Apache 2.0 | checkpoint de thinkingmachines |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- La licencia Apache 2.0 se hereda del modelo base; conviene verificar las condiciones del checkpoint original de thinkingmachines antes de un uso comercial.
- La calidad más allá de 4096 tokens de contexto no está medida para ninguna de las dos cachés KV (MXFP8 e INT8), según el propio autor.
- La caché KV INT8 tiene un error de salida de atención aproximadamente 3,5 veces menor que MXFP8 en la emulación del autor (mediana 0,48 % frente a 1,7 %), pero la perplejidad de corpus es ligeramente peor (6,3139 frente a 6,3168 en decodificación), así que la elección no es trivial.
- El motor es específico para Turing `sm_75`; no hay evidencia de funcionamiento en otras arquitecturas y el artefacto no es portable a vLLM, llama.cpp ni Ollama.
- El uso de chunk 2048 por defecto a contexto completo provoca fallo de planificación de memoria; hay que configurar explícitamente el chunk.
- La cuantización NVFP4 se decodifica en entero sin hardware FP4, lo que añade coste de CPU/GPU en la ruta de decodificación; el rendimiento medido es específico de esa tarjeta y ese motor.
- El modelo tiene solo 8 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura de idiomas; el vocabulario de 200.058 tokens no implica multilingüismo verificado.
- Las solicitudes con penalización de presencia o frecuencia decodifican sin drafter, con la consiguiente pérdida de velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Flakily6416/Inkling-2-Mini-NInfer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor NInfer para RTX 2080 Ti de 22 GB: https://github.com/mr-september/ninfer-2080ti-22g
- Guía CLI del motor (sección Inkling-2-Mini): https://github.com/mr-september/ninfer-2080ti-22g/blob/master/docs/cli.md#inkling-2-mini
