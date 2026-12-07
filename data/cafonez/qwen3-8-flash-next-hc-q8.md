# cafonez/Qwen3.8-Flash-Next-HC-Q8

## Resumen

Qwen3.8-Flash-Next-HC-Q8 es una cuantizacion GGUF no oficial del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario cafonez. El modelo base lo desarrolla el equipo Qwen (Alibaba) y esta disenado para generacion de texto conversacional, con una ventana de contexto entrenada de 262.144 tokens. Esta version concreta pesa 179.551 millones de parametros y emplea un esquema de cuantizacion hibrido poco convencional: la red principal (incluidos los expertos) se almacena en Q4_0_ROCMI4, las matrices de hiperconexion en Q8_0, las inyecciones en BF16 y una tabla N-gram en Q3_0_ROCMFPX, con una media de 4,11 bits por peso.

La peculiaridad tecnica mas relevante es que no se trata de un GGUF estandar de llama.cpp: los tipos de cuantizacion ROCmI4 y ROCmFPX pertenecen al ecosistema ROCmFPX y requieren un binario llama-server compilado con soporte HIP especifico. Ademas, el archivo incluye la cabeza MTP (multi-token prediction) dentro del propio GGUF, lo que habilita decodificacion especulativa sin fichero auxiliar.

Por su tamano (179,5B) y su contexto de 262k, el modelo apunta a despliegues en hardware de gama alta con gran cantidad de memoria unificada o VRAM, como Strix Halo con 128 GB, mas que a GPUs de consumo convencionales. La licencia es la Qwen Community License 1.0, no una licencia open source estandar, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer con expertos, segun el identificador de arquitectura del GGUF) |
| Parametros totales | 179.551.050.368 (179,55B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens entrenados (servible a 65.536 o 262.144 segun `-c`) |
| Tipos de cuantizacion | Q4_0_ROCMI4 (red y expertos), Q3_0_ROCMFPX (tabla N-gram), Q8_0 (hiperconexion), BF16 (inyecciones), Q6_K (un tensor); media 4,11 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | GGUF (`Qwen3.8-Flash-Next-HC-Q8.gguf`, 92.347.778.272 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea la arquitectura identificada como `qwen4exp`, que en el GGUF se materializa con una red de expertos (126,33B de parametros en Q4_0_ROCMI4), una tabla N-gram de 51,20B en Q3_0_ROCMFPX, 200 matrices de hiperconexion up/down de 0,655B en Q8_0, 98 tensores de inyeccion de 0,661B en BF16 y un tensor adicional de 0,636B en Q6_K. La presencia de una tabla N-gram de gran tamano y de matrices de hiperconexion sugiere un diseno hibrido que combina atencion/FFN con mecanismos de recuperacion y conexiones residuales especializadas, aunque la model card no detalla la composicion interna completa.

Esta cuantizacion parte de un quant Q4_0_ROCMI4 y restaura las 200 matrices de hiperconexion desde los tensores BF16 originales de la revision `de4b8e4d` de Qwen, almacenandolas como Q8_0 para preservar precision en esas conexiones. Los 98 tensores de inyeccion se mantienen en BF16. El resto conserva los bytes ROCmI4. El archivo incorpora la cabeza MTP, lo que permite usar decodificacion especulativa con `--spec-type ngram-mod,draft-mtp` sin pasar un fichero MTP separado. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla Jinja (`--jinja`) y formato de razonamiento `deepseek`.
- Razonamiento de varios pasos y modo de pensamiento, segun el formato de razonamiento configurado en el servidor.
- Capacidad de vision: requiere el proyector F16 original del repositorio Qwen, seleccionado con `--mmproj`; el proyector no esta incluido en este repo.
- Decodificacion especulativa integrada mediante cabeza MTP y N-gram modificado (`ngram-mod`).
- Contexto largo de hasta 262.144 tokens para prompts extensos.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card; no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).

## Casos de uso

- Analisis de documentos extensos: con 262.144 tokens de contexto entrenado, el modelo puede procesar informes, expedientes o bases de codigo completas en una sola pasada, siempre que el servidor se arranque con `-c 262144` y se disponga de memoria suficiente (unos 106 GiB en Strix Halo de 128 GB).
- Asistentes conversacionales de largo alcance: la ventana de 65.536 tokens por defecto permite mantener historiales de conversacion muy largos sin truncar, adecuado para atencion al cliente o tutoria tecnica.
- Procesamiento con vision en pipelines documentales: usando el proyector F16 con `--mmproj`, se pueden enviar imagenes junto al texto para extraccion de informacion de capturas, formularios o diagramas.
- Generacion asistida con decodificacion especulativa: la cabeza MTP y el N-gram modificado aceleran la decodificacion en tareas con patrones repetitivos o predecibles, como generacion de codigo estructurado o plantillas.
- Despliegue local en hardware ROCm de gama alta: con un llama-server HIP de ROCmFPX y memoria unificada, el modelo puede servir en estaciones de trabajo con Strix Halo (gfx1151) o GPUs RDNA 3/RDNA 4, sin depender de CUDA.
- Investigacion sobre cuantizacion hibrida: el esquema HC-Q8 (mezcla de ROCmI4, ROCmFPX, Q8_0, BF16 y Q6_K) sirve como banco de pruebas para estudiar el impacto de preservar tensores criticos en mayor precision dentro de un quant agresivo.
- Servicio de inferencia con cache de prompt: las opciones `--cache-prompt`, `--cache-idle-slots` y `--ctx-checkpoints 32` permiten reutilizar prefijos largos en entornos con prompts compartidos, reduciendo el coste de prefill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento medidos por el autor son de inferencia: con 262.012 tokens en cache, la decodificacion alcanzo 33 tokens/s en un Strix Halo de 128 GB. Un prefill ininterrumpido de 262.016 tokens aborto al superar la longitud de clave 262.140 dentro de un lote de 8192 tokens con QSA decode activado; rellenar 253.824 tokens y extender la cache en pasos inferiores a 128 tokens completo correctamente.

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GGUF ocupa 92,3 GB. Servido a `-c 262144` con cache KV F16, el autor reporta unos 106 GiB de uso total en una maquina de 128 GB, dejando unos 10 GiB libres.
- GPU recomendadas: Strix Halo (gfx1151, RDNA 3.5) con 128 GB de memoria unificada; GPUs RDNA 3 y RDNA 4 como la Radeon AI Pro R9700 (sin `HSA_OVERRIDE_GFX_VERSION`). No se mencionan A100/H100 porque el runtime es ROCmFPX HIP, no CUDA.
- GPU de consumo: no cabe en GPUs de consumo convencionales de 16-24 GB; requiere memoria unificada o agregada de gama alta.
- Despliegue: exclusivamente `llama-server` compilado desde ROCmFPX/ROCmFPX con soporte HIP. llama.cpp estandar no carga el archivo. Variables relevantes: `GGML_CUDA_ENABLE_UNIFIED_MEMORY=1`, `GGML_HIP_ENABLE_UNIFIED_MEMORY=1`, `MALLOC_ARENA_MAX=2`, y en Strix Halo `HSA_OVERRIDE_GFX_VERSION=11.5.1`.
- Grafo HIP en Strix Halo: para mantener la captura de grafo, `export ROCMFPX_HIP_GRAPH_COPY_KERNEL=1` y `unset GGML_CUDA_DISABLE_GRAPHS`. Fallback de correccion: `unset ROCMFPX_HIP_GRAPH_COPY_KERNEL` y `export GGML_CUDA_DISABLE_GRAPHS=1` (puede reducir la velocidad de decodificacion).
- Latencia/throughput: 33 tokens/s de decodificacion con cache casi llena (262.012 tokens) en Strix Halo. El autor advierte que desactivar grafos puede reducir la velocidad; no se dan cifras de prefill.
- Vision: requiere el proyector F16 original de Qwen, no incluido en el repo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-HC-Q8 (este) | 179,55B | 262.144 | GGUF hibrido ROCmFPX | qwen-community-1.0 | llama-server ROCmFPX HIP |
| Qwen/Qwen3.8-Flash-Next (base) | 179,55B | 262.144 | safetensors BF16 | qwen-community-1.0 | transformers, vLLM, TGI |
| Cuantizaciones GGUF estandar del base | 179,55B | 262.144 | GGUF (Q4_K_M, Q5_K_M, etc.) | qwen-community-1.0 | llama.cpp estandar |

No se dispone de datos de benchmarks para comparar rendimiento entre estas variantes. La diferencia principal frente a cuantizaciones GGUF convencionales es el esquema hibrido ROCmFPX y la dependencia de un runtime no estandar; frente al modelo base, la ventaja es el menor espacio (92,3 GB frente a un BF16 de aproximadamente 359 GB) a costa de perdida de precision en la red y los expertos.

## Limitaciones y advertencias

- No es una release oficial de Qwen; es una cuantizacion de terceros (cafonez) con 356 descargas y 9 likes en el momento de la consulta.
- llama.cpp estandar no carga el archivo: los tipos Q4_0_ROCMI4 y Q3_0_ROCMFPX son especificos de ROCmFPX y requieren un binario HIP concreto.
- El esquema de cuantizacion es agresivo en la red principal (4,25 bits/peso) y en la tabla N-gram (3,50 bits/peso), lo que puede degradar calidad frente al BF16 original; solo hiperconexion e inyecciones se preservan en mayor precision.
- Riesgo de salida repetitiva o corrupta en Strix Halo con grafos HIP activados; el autor documenta un fallback que desactiva la captura de grafo.
- Se reporto un aborto en prefill de 262.016 tokens con QSA decode en un lote de 8192; conviene usar lotes menores (`-b 2048 -ub 512`) y verificar en el propio hardware.
- La licencia Qwen Community License 1.0 no es open source estandar y puede imponer restricciones al uso comercial; revisar el fichero LICENSE antes de desplegar en produccion.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificar.
- No hay datos publicados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.), por lo que la evaluacion comparativa queda pendiente de pruebas propias.
- La vision requiere un proyector externo que no se distribuye en este repo.
- El contexto maximo practico depende de la memoria: a 262.144 tokens con KV F16 se necesitan cerca de 106 GiB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cafonez/Qwen3.8-Flash-Next-HC-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime ROCmFPX: https://github.com/ROCmFPX/ROCmFPX
- Commit de referencia del runtime: `721db4193c9736c4d48f508993fcdfc6c75e180a` (rama `main` de ROCmFPX)
- Revision del modelo base usada para restaurar hiperconexiones: `de4b8e4d` (repo Qwen/Qwen3.8-Flash-Next)
