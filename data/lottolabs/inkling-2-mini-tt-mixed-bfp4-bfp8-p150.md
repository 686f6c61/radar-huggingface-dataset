# Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150

## Resumen

Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 es un checkpoint cuantizado y un runtime personalizado de Lottolabs para el modelo base thinkingmachines/Inkling-2-Mini, orientado especificamente al acelerador Tenstorrent Blackhole P150 de 32 GB. No es un checkpoint generico de Transformers ni un GGUF: requiere el stack ttnn/tt-metal y se sirve a traves de la API compatible con OpenAI de vLLM. El modelo base es de arquitectura MoE y acepta entradas multimodales, pero este port sirve unicamente texto y rechaza imagen, audio y video con HTTP 400.

La propuesta tecnica combina cuantizacion mixta BFP4/BFP8 con GPTQ por experto en determinadas capas, cache KV en bfp8:bfp8 por defecto y decodificacion especulativa por lotes con solapamiento asincrono. El objetivo es servir hasta 16 usuarios concurrentes con contexto nativo de hasta 1M tokens en una sola tarjeta P150, con metricas de calidad medidas frente a una referencia BF16 en CPU (KL 0.01076, Top-1 96.52%).

Es una release experimental de comunidad, no oficial de Thinking Machines Lab ni de Tenstorrent, publicada bajo licencia Apache 2.0. Su relevancia actual radica en demostrar inferencia de un MoE de contexto largo sobre hardware no-CUDA con perdida de calidad acotada y throughput competitivo en un unico dispositivo de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M tokens nativos; configuracion de servicio por defecto con pool KV de 262.144 tokens y max_num_seqs=16 |
| Tipos de cuantizacion | Mixta BFP4/BFP8 con GPTQ por experto (layers 0-5 y 18-23); LM head en BFP8 (preset 5,4,4,3,2); cache KV bfp8:bfp8 por defecto hasta 512K y bfp8:bfp4 en 1M single-stream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout nativo Tenstorrent (checkpoint/ y native/gptq/); no compatible con from_pretrained() ni con Inference Providers |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos (MoE). Este port no reentrena el modelo: aplica cuantizacion GPTQ por experto a BFP4 en las capas 0-5 y 18-23 usando 248 secuencias de calibracion (con peso 2x en datos de instruccion), validada sobre un conjunto held-out de 16 secuencias con reducciones de error relativo MoE de entre -3.2% y -6.8%. El resto de pesos se mantiene en BFP8, y el LM head vuelve a BFP8 tras comprobar que el ahorro de ~0.45 ms con BFP4 provenia del ancho de banda DRAM y no del numero de nucleos, a costa de un +9.4% de KL en la KV nativa.

El runtime incorpora decodificacion especulativa por lotes con verificacion asincrona (BatchSpec, BatchDecoder.verify_submit y UserInputs.write vectorizado con buffers mask_embed prellenados, inv_freq de RoPE precalculado y comprobaciones O(1) de page-table). Esto reduce la traza de draft un 25-29% en proceso (B=1: 3.18 a 2.40 ms/pass; B=4: 4.29 a 3.04 ms/pass) y solapa verify y draft con el scheduling de CPU de vLLM y el streaming HTTP. Los pesos son byte-identicos entre las releases gptq4x-head8-kv88-20261202 y bspec-pipe-20261204, con prueba de recarga bit-exacta (max_abs_diff = 0.0 en logits de prefill, decode y tokens).

## Capacidades

- Generacion de texto en modo chat e instruccion, con evaluacion de calidad por dominios (chat, instruct, code, book).
- Razonamiento de contexto largo: ventana nativa de hasta 1M tokens, con cache KV configurable y prefix caching.
- Inferencia por lotes con hasta 16 secuencias concurrentes (max_num_seqs=16) y decodificacion especulativa automatica (--spec auto).
- Servicio mediante API compatible con OpenAI a traves de vLLM, con streaming HTTP.
- Decodificacion greedy y con temperatura (T=1.0) verificadas en pruebas de concurrencia.
- Solo texto: rechaza entradas de imagen, audio y video con HTTP 400, aunque el modelo base sea multimodal.
- No se documentan tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Servicio de chat multi-turno en contexto largo: con 262.144 tokens de pool KV por defecto y hasta 16 usuarios concurrentes, el modelo puede mantener conversaciones extensas con historial completo en una sola P150, sin fragmentar el contexto.
- Analisis de documentos largos (hasta 1M tokens en single-stream): resumen, extraccion de entidades o preguntas y respuestas sobre libros, informes o bases de codigo completas, usando el modo bfp8:bfp4 para maximizar la ventana.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: el dominio code muestra KL 0.01180 y Top-1 superior al 96% en la evaluacion interna, adecuado para autocompletado y explicacion de codigo en pipelines internos.
- Procesamiento por lotes de instrucciones: con C=4 se alcanzan 265.61 tok/s en greedy a 128 tokens, lo que permite clasificar, resumir o reescribir lotes de textos en una unica tarjeta.
- Despliegue en infraestructura no-CUDA: organizaciones con Blackhole P150 pueden servir un MoE de contexto largo sin depender de GPUs NVIDIA, usando la imagen lottolabs/inkling2-mini-tt-p150:bspec-pipe.
- Evaluacion comparativa de cuantizacion: el paquete incluye evidencias de calidad (KL, Top-1, delta PPL) y pruebas de equivalencia bit-exacta, util para investigar el impacto de BFP4/BFP8 en MoE.
- Prototipado de decodificacion especulativa: el runtime expone BatchSpec y verify_submit, sirviendo como banco de pruebas para tecnicas de spec decoding en hardware Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento y calidad disponibles son internos del port:

| Metrica | Valor |
|---|---|
| KL global (17 registros, 10.656 tokens) | 0.01076 (antes 0.01565) |
| Top-1 global | 96.52% (antes 95.71%) |
| Delta PPL | +0.475% |
| KL contexto largo (9.728 tokens) | 0.01283 (antes 0.02119) |
| Top-1 contexto largo | 95.02% (antes 93.95%) |
| KL por dominio | chat 0.00727; instruct 0.00699; code 0.01180; book 0.01887 |
| Throughput greedy C=1 (8 prompts) | 103.97 tok/s (antes 89.69, +15.9%) |
| Throughput greedy C=1 (128 tokens) | 123.59 tok/s (+43.3%) |
| Throughput greedy C=2 | 200.43 tok/s (+6.0%) |
| Throughput greedy C=4 | 265.61 tok/s (+2.8%) |
| Throughput T=1.0 C=1 | 106.86 tok/s (+31.7%) |
| Throughput T=1.0 C=2 | 139.47 tok/s (+11.5%) |
| Decode single-stream 64K | 69.73 tok/s (antes 71.88) |
| Decode single-stream 128K | 57.84 tok/s (antes 62.08) |
| LM head BFP8 | 11.116 ms / 89.96 tok/s (c=5) |
| Pruebas de verificacion | 240/240 random, 5.760/5.760 cross, 15/15 http_smoke a concurrencia 16 |

## Requisitos de hardware

- VRAM: 32 GB de DRAM en una unica Tenstorrent Blackhole P150. El pool KV por defecto (262.144 tokens, max_num_seqs=16) deja 1.20 GiB de margen; a 128K el cambio a KV bfp8:bfp8 anade 0.50 GiB.
- GPU recomendadas: exclusivamente Tenstorrent Blackhole P150; no soporta CUDA (no es NVFP4 ni un checkpoint para GPUs NVIDIA).
- Consumer GPU: no cabe ni es compatible; el formato de pesos y el runtime son especificos de tt-metal/ttnn.
- Despliegue: imagen de contenedor lottolabs/inkling2-mini-tt-p150:bspec-pipe con vLLM y API OpenAI-compatible; no soporta llama.cpp, Ollama, TGI ni transformers.from_pretrained().
- Latencia y throughput: draft de 2.0-2.7 ms por traza en P150; 103.97-133.85 tok/s en greedy C=1 segun prompt; 265.61 tok/s en C=4; 57.84-69.73 tok/s en decode single-stream con 128K y 64K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150 | no disponible (MoE) | hasta 1M | Apache 2.0 | Solo Tenstorrent P150, runtime propio |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | no disponible | Hugging Face; multimodal; revision 6e7c8248 |
| Alternativas CUDA de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Release experimental de comunidad: no es oficial de Thinking Machines Lab ni de Tenstorrent y puede cambiar sin aviso.
- Solo texto: cualquier entrada de imagen, audio o video se rechaza con HTTP 400, pese a que el modelo base acepta imagenes.
- Compatibilidad restringida: no funciona con from_pretrained(), Inference Providers, GGUF, AWQ, AutoGPTQ/GPTQModel int4 ni NVFP4; requiere el runtime y la imagen de contenedor especificos.
- Perdida de calidad por cuantizacion: KL 0.01076 global y 0.01283 en contexto largo frente a referencia BF16; el delta PPL es +0.475%.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de sesgos en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de calibracion.
- Dependencia de hardware unico: el rendimiento medido (103-265 tok/s) corresponde a una P150; no hay datos para otras configuraciones.
- La cache KV bfp8:bfp8 reduce el throughput en single-stream (hasta -6.8% a 128K) a cambio de menor KL; el modo 1M usa bfp8:bfp4 por defecto.

## Enlaces

- Hugging Face: https://huggingface.co/Lottolabs/Inkling-2-Mini-TT-Mixed-BFP4-BFP8-P150
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Evidencias de calidad: evidence/quality/gptq4x-head8-kv88.json (en el repositorio)
- Prueba de equivalencia bit-exacta: native/gptq/equivalence.json (en el repositorio)
- Imagen de runtime: lottolabs/inkling2-mini-tt-p150:bspec-pipe
