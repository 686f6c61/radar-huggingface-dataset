# Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16

## Resumen

Qwen3.5-9B-MXFP6-E2M3-W6A16 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B realizada por el usuario Koying mediante AMD Quark 0.12.post1. El checkpoint pesa aproximadamente 11 GB frente a los 19 GB del modelo en bf16, y mantiene las activaciones en 16 bits (W6A16) mientras cuantiza los pesos a OCP MXFP6 con formato E2M3. El objetivo declarado no es producir una cuantizacion afinada, sino servir como banco de pruebas del kernel nativo de linear MXFP6 W6A16 para AMD gfx950 (MI350X / MI355X) en vLLM.

El modelo base es un transformer multimodal de tipo image-text-to-text con 7.925.051.120 parametros reales en safetensors (etiquetado comercialmente como 9B), orientado a conversacion, razonamiento y comprension de imagenes. La cuantizacion excluye `embed_tokens`, `lm_head`, las proyecciones `linear_attn.in_proj_a` y `linear_attn.in_proj_b`, la torre de vision y el modulo MTP, de modo que las partes sensibles a precision permanecen en bf16.

Su relevancia es fundamentalmente de infraestructura: demuestra que la cuantizacion FP6 de 6 bits con bloques de 32 elementos y escala E8M0 puede superar en throughput al modelo bf16 en hardware AMD MI350X cuando se dispone del kernel adecuado, con una perdida de precision muy contenida en GSM8K (86,1 % frente a 86,6 %). Es, por tanto, un artefacto de interes para ingenieros de despliegue en ROCm mas que para usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; incluye torre de vision y modulo MTP |
| Parametros totales | 7.925.051.120 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 4096`) |
| Tipos de cuantizacion | Pesos OCP MXFP6 E2M3 en bloques de 32 elementos con escala E8M0; activaciones sin cuantizar en bf16 (W6A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El checkpoint no introduce entrenamiento nuevo: es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B. La arquitectura subyacente es un transformer multimodal con torre de vision, atencion con proyecciones `linear_attn.in_proj_a` y `linear_attn.in_proj_b`, y un modulo MTP (multi-token prediction). El proceso de cuantizacion aplica round-to-nearest (RTN) sin datos de calibracion sobre todas las capas lineales, excluyendo explicitamente las capas de embedding, la cabeza de salida, las proyecciones de atencion lineal mencionadas, la torre visual y el modulo MTP, que se conservan en bf16.

La innovacion tecnica del artefacto es el formato OCP MXFP6 E2M3: 6 bits por peso con 2 bits de exponente y 3 de mantisa, agrupados en bloques de 32 elementos con una escala compartida E8M0. Este esquema reduce el peso del checkpoint de unos 19 GB a unos 11 GB y habilita el kernel nativo de linear MXFP6 W6A16 para gfx950 en vLLM (PR #73006). Sin ese kernel, vLLM recurre a una ruta de emulacion que desquantiza cada peso a bf16 en cada llamada y decodifica a unos 8 tok/s con concurrencia 1. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.5-9B.
- Comprension de imagenes (pipeline image-text-to-text), aunque en el ejemplo de servicio el autor desactiva explicitamente imagen y video con `--limit-mm-per-prompt '{"image":0,"video":0}'`.
- Razonamiento y matematicas: el modelo base obtiene 86,6 % en GSM8K en bf16 y este checkpoint 86,1 %, lo que indica que la cuantizacion preserva buena parte de la capacidad aritmetica.
- Generacion de codigo: capacidad propia del modelo base; no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Modo thinking con etiquetas think: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modulo MTP (multi-token prediction) presente en la arquitectura, conservado en bf16.

## Casos de uso

- Evaluacion de kernels FP6 en AMD ROCm: servir el checkpoint con vLLM sobre MI350X o MI355X para medir el rendimiento del kernel nativo MXFP6 W6A16 frente a la ruta de emulacion y frente al modelo bf16. Es el caso de uso principal declarado por el autor.
- Benchmarking de infraestructura de inferencia: usar `vllm bench serve` con prompts aleatorios (512 tokens de entrada, 256 de salida) para comparar throughput a concurrencias 1, 8 y 32 entre bf16 y MXFP6 en el mismo nodo.
- Despliegue con restricciones de memoria: el checkpoint de 11 GB permite cargar el modelo en GPUs con menos VRAM que los 19 GB necesarios en bf16, manteniendo las activaciones en 16 bits para preservar calidad.
- Prototipado de asistentes conversacionales: al conservar el 86,1 % en GSM8K, el modelo sirve para validar flujos de razonamiento aritmetico y dialogo antes de pasar a produccion con el modelo completo.
- Canalizaciones de evaluacion de cuantizaciones: comparar la variante E2M3 con la variante E3M2 del mismo autor (85,9 % en GSM8K) para decidir el equilibrio entre rango dinamico y precision de mantisa en funcion de la carga.
- Investigacion sobre formatos OCP MX: usar el checkpoint como referencia reproducible (el script de Quark esta incluido en la model card) para estudiar el impacto de RTN sin calibracion en modelos multimodales de ~8B.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una MI350X con vLLM y el PR #73006, una sola ejecucion por configuracion y el mismo build y tipo de nodo para bf16 y MXFP6. GSM8K con `evaluate_gsm8k_offline` de vLLM: 5-shot, las 1319 preguntas, temperatura 0, maximo 256 tokens.

| Modelo | GSM8K |
|---|---|
| bf16 Qwen/Qwen3.5-9B | 86,6 % |
| Este checkpoint (MXFP6 E2M3) | 86,1 % |
| Variante MXFP6 E3M2 | 85,9 % |

Throughput con `vllm bench serve`, prompts aleatorios de 512 tokens de entrada y 256 de salida, `--ignore-eos`, 8 prompts por nivel de concurrencia:

| Concurrencia | bf16 (tok/s salida) | Este checkpoint (tok/s salida) | Aceleracion |
|---|---|---|---|
| 1 | 241,6 | 284,4 | 1,18x |
| 8 | 1352,6 | 1883,3 | 1,39x |
| 32 | 4291,9 | 5202,6 | 1,21x |

En la ruta de emulacion (sin el PR #73006), la decodificacion cae a unos 8 tok/s con concurrencia 1. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB solo para pesos; el consumo total depende de la longitud de contexto y del numero de secuencias concurrentes.
- GPUs validadas: AMD Instinct MI350X (gfx950). El autor menciona tambien MI355X como objetivo del kernel. No hay datos de validacion en otras GPU.
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs consumer; el kernel nativo esta dirigido a gfx950 y la ruta de emulacion es muy lenta (unos 8 tok/s).
- Opciones de despliegue: vLLM en ROCm con el PR vllm-project/vllm#73006 para el kernel nativo; vLLM sin ese PR funciona por emulacion. La libreria declarada es transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 284,4 tok/s de salida a concurrencia 1 y 5202,6 tok/s a concurrencia 32 en MI350X con el kernel nativo (ver tabla de benchmarks).
- Comando de servicio de referencia: `vllm serve <repo> --max-model-len 4096 --limit-mm-per-prompt '{"image":0,"video":0}'`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16 | 7.925.051.120 | no disponible | 86,1 % | Apache-2.0 | Hugging Face, 23 descargas |
| Qwen/Qwen3.5-9B (bf16) | 7.925.051.120 | no disponible | 86,6 % | Apache-2.0 | Hugging Face |
| Koying/Qwen3.5-9B-MXFP6-E3M2-W6A16 | 7.925.051.120 | no disponible | 85,9 % | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion es RTN sin datos de calibracion; el propio autor la describe como una linea base simple, no como una cuantizacion afinada. Puede degradar tareas distintas de GSM8K de forma no medida.
- El checkpoint esta pensado como banco de pruebas de un kernel concreto (gfx950). Sin el PR #73006, la ruta de emulacion desquantiza pesos a bf16 en cada llamada y decodifica a unos 8 tok/s, lo que lo hace inviable en produccion.
- El ejemplo de servicio desactiva imagen y video, por lo que el uso multimodal no esta validado en esta configuracion.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue especifico de este checkpoint; deben asumirse los del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar los terminos de Qwen/Qwen3.5-9B.
- El contexto maximo real del modelo base no se documenta en la informacion disponible; el ejemplo usa 4096 tokens.
- Solo hay una ejecucion por configuracion en los benchmarks, sin intervalos de confianza.
- El repositorio tiene 23 descargas y 0 likes, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Variante E3M2: https://huggingface.co/Koying/Qwen3.5-9B-MXFP6-E3M2-W6A16
- PR de vLLM con el kernel MXFP6 W6A16 para gfx950: https://github.com/vllm-project/vllm/pull/73006
- Documentacion de AMD Quark: https://quark.docs.amd.com/
