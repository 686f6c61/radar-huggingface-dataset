# kingjones777/KnowLine-31B-Gen1.5-ROCmFP4-GGUF

## Resumen

KnowLine-31B-Gen1.5-ROCmFP4-GGUF es una cuantizacion GGUF de 4 bits del modelo multimodal PelaAI/KnowLine-31B-Gen1.5, publicada por el usuario kingjones777. El modelo base pertenece a la familia Gemma 4 31B Instruct, con 30.697.345.596 parametros (31,27B segun la model card) y licencia Apache-2.0. La cuantizacion emplea el formato Q4_0_ROCMFP4_COHERENT (ftype 102), disenado especificamente para GPU AMD, con un peso medio de 4,6 bits por peso y un tamano de 17,64 GB para los pesos principales.

El repositorio incluye, ademas del modelo principal, un proyector de vision en BF16 (mmproj-BF16.gguf, 1,2 GB) necesario para entrada de imagen, y un drafter MTP Q8_0 (mtp-gemma-4-31B-it-Q8_0.gguf, 0,5 GB) que permite decodificacion especulativa. El pipeline declarado es image-text-to-text.

Su relevancia radica en que esta optimizado para AMD Strix Halo (gfx1151), es decir, Ryzen AI MAX+ 395 con 128 GB de memoria unificada, un caso de uso de inferencia local en hardware AMD. Requiere una build de llama.cpp que implemente los tipos Q4_0_ROCMFP4_*, por lo que no carga en llama.cpp estandar, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4 31B Instruct); detalles de capas no disponibles |
| Parametros totales | 30.697.345.596 (31,27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens probados con `-c 32768`; contexto maximo nativo no disponible |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits/peso en feed-forward y atencion), Q6_K en token_embd, FP32 en normas y escalas; media 4,60 BPW |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (drafter bajo terminos de uso de Gemma) |
| Formato de pesos | GGUF (Q4_0_ROCMFP4_COHERENT, ftype 102); proyector vision BF16; drafter Q8_0 |
| Tamano del repo | 19,4 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es PelaAI/KnowLine-31B-Gen1.5, de la familia Gemma 4 31B Instruct, con 31,27B parametros y licencia Apache-2.0. No se dispone de informacion sobre la arquitectura interna concreta (numero de capas, dimensiones, atencion lineal o estandar), ni sobre el volumen o composicion de los datos de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card de esta cuantizacion no incluye esos detalles.

La innovacion destacable reside en el formato de cuantizacion ROCmFP4: 4 bits con dos escalas por cada 32 pesos, optimizado para GPU AMD. La conversion se realizo desde los safetensors originales con `convert_hf_to_gguf.py --outtype bf16`, dejando `token_embd.weight` en q6_K (con `tie_word_embeddings = true`, por lo que no existe `output.weight`). Se incluye ademas un drafter MTP de Gemma 4 31B Instruct para decodificacion especulativa, y un proyector multimodal BF16/FP32 para entrada de imagen.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno.
- Razonamiento en modo think: segun la model card, las respuestas de ciertas pruebas quedaron en el canal de razonamiento con contenido visible vacio.
- Soporte de entrada de imagen (image-text-to-text) mediante `mmproj-BF16.gguf`, aunque requiere `-fa off` y no puede combinarse con MTP.
- Tool calling / function calling: la model card reporta 7/8 en suite de tools en modo requerido y 7/8 en auto; ejemplo verificado de llamada `get_weather` con `{"city":"Paris"}`.
- Decodificacion especulativa mediante drafter MTP (aceptacion media reportada de 3,68 tokens).
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local en AMD Strix Halo: el modelo esta disenado para Ryzen AI MAX+ 395 con 128 GB de memoria unificada, donde puede cargarse con `-ngl 999` y operar en memoria unificada, aprovechando el formato ROCmFP4 para reducir el ancho de banda de memoria.
- Asistente multimodal con imagen: usando `mmproj-BF16.gguf` y `-fa off`, puede procesar imagenes junto con texto (descripcion, extraccion de informacion, preguntas sobre imagenes) en un equipo de escritorio con GPU AMD.
- Agente con tool calling en local: la suite de tools verificada (7/8) permite integrarlo en flujos de automatizacion donde el modelo decide que funcion invocar, con el servidor llama.cpp (`--jinja`) exponiendo la API compatible con endpoints.
- Generacion de codigo asistida: la model card reporta decodificacion media de 11,65 tok/s en prompts de codigo en Strix Halo, adecuado para asistencia interactiva en local sin depender de la nube.
- Experimentacion con decodificacion especulativa: el drafter MTP incluido permite medir y probar tecnicas de speculative decoding en contexto corto, con aceptaciones de 0,718 a 0,846 segun el prompt.
- Servidor de chat privado: con `llama-server`, `--parallel 1` y contexto de 4.096 a 32.768 tokens, puede desplegarse como backend conversacional en local respetando la licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se reportan metricas de calidad y velocidad medidas en el propio repositorio:

| Metrica | Valor |
|---|---|
| Perplejidad (holdout, n_ctx=4096) Q8_0 referencia | 89,9893 |
| Perplejidad (holdout, n_ctx=4096) este archivo | 93,2653 (1,0364x Q8_0) |
| Decode con drafter, prompt 2.111 tok | 24,61 tok/s (aceptacion 56/78) |
| Decode con drafter, prompt 26 tok | 32,04 tok/s (aceptacion 11/13) |
| Prefill, p1k (1.600 tok) | 264,5 tok/s |
| Prefill, p8k (14.064 tok) | 230,4 tok/s |
| Prefill, p16k (28.225 tok) | 193,1 tok/s |
| Decode sin drafter, p1k | 10,8 tok/s |
| Decode sin drafter, p8k | 10,2 tok/s |
| Decode sin drafter, p16k | 9,5 tok/s |
| Decode medio en prompts de codigo | 11,65 tok/s |
| Suite de tool calling | 7/8 requerido, 7/8 auto |

## Requisitos de hardware

- VRAM/memoria estimada: 17,64 GB para los pesos principales (4,60 BPW), mas 1,2 GB del proyector de vision y 0,5 GB del drafter MTP; aproximadamente 19,4 GB en total sin contar la cache KV.
- Hardware objetivo: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada.
- GPU recomendadas: AMD Strix Halo (gfx1151) con soporte ROCm en llama.cpp; no se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible para GPU NVIDIA o consumer estandar; el formato es especifico de AMD.
- Opciones de despliegue: llama.cpp con una build que implemente Q4_0_ROCMFP4_* y `llama-server`; no funcional en llama.cpp estandar, Ollama ni LM Studio segun la model card.
- Nota de plataforma: el repositorio declara que, con `-fa on` y `-c 32768`, obtiene 264,5 tok/s de prefill y 9,5-10,8 tok/s de decode en Strix Halo; con MTP los prompts largos (aprox. 1k-16k) abortan el servidor (`MTP boundary missing`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KnowLine-31B-Gen1.5-ROCmFP4-GGUF | 31,27B | hasta 32.768 probado | Q4_0_ROCMFP4_COHERENT + Q6_K | Apache-2.0 | GGUF solo para llama.cpp con ROCmFP4 |
| Q8_0 de referencia del mismo modelo | 31,27B | no disponible | Q8_0 GGUF | Apache-2.0 | llama.cpp estandar |
| PelaAI/KnowLine-31B-Gen1.5 (base) | 31,27B | no disponible | safetensors | Apache-2.0 | Hugging Face (transformers) |

No se dispone de datos de benchmarks para comparar el rendimiento relativo con otros modelos de la misma categoria mas alla de la comparativa de perplejidad frente a Q8_0 (1,0364x).

## Limitaciones y advertencias

- Requiere una build especifica de llama.cpp con soporte Q4_0_ROCMFP4_*; no funciona en llama.cpp estandar, Ollama ni LM Studio.
- MTP y entrada de imagen son incompatibles en este stack: el uso de vision exige desactivar `-fa` y eliminar las flags `--spec-type`.
- Los prompts largos con MTP (aprox. 1k-16k) y la restauracion de cache de prompt con MTP pueden abortar el servidor (`MTP boundary missing`, `spec-boundary-mismatch`); se recomienda usar el comando sin drafter para contexto largo.
- El formato ROCmFP4 no es reconocido por Hugging Face, por lo que las etiquetas de tamano del hub pueden mostrar cifras distintas a las reales.
- Perdida de calidad frente a Q8_0: 1,0364x en perplejidad sobre el corpus de prueba; no se reportan evaluaciones de calidad en tareas complejas.
- El drafter MTP es de Gemma 4 31B Instruct y permanece bajo los terminos de uso de Gemma, no solo bajo Apache-2.0; revisar restricciones de licencia si se usa comercialmente el drafter.
- Riesgo de alucinacion no cuantificado; no hay informacion sobre sesgos ni sobre idiomas soportados.
- En pruebas de chat, las respuestas quedaron en el canal de razonamiento con contenido visible vacio, lo que puede requerir configuracion de plantilla para exponer la salida final.
- El repositorio tiene 0 likes y 897 descargas en el momento de la consulta, con lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/KnowLine-31B-Gen1.5-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/PelaAI/KnowLine-31B-Gen1.5
- Repositorio de llama.cpp (implementacion de Q4_0_ROCMFP4_*): no disponible en la informacion proporcionada
- Paper o documentacion de ROCmFP4: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
