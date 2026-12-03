# fingaz/Inkling-2-Mini-Unbound-AntiLoop-GGUF

## Resumen

Inkling-2-Mini-Unbound-AntiLoop es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 26.070.391.296 parametros totales, publicado originalmente por Chris0105 y reempaquetado en formato GGUF por fingaz para el motor de inferencia Strata (`strata-inkling`). El checkpoint base se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto conversacional en ingles, con la particularidad de haber sido ajustado para evitar bucles degenerados de generacion (de ahi el sufijo "AntiLoop") y sin filtros de rechazo (marcado como "uncensored").

Esta ficha describe concretamente la conversion GGUF `Inkling-2-Mini-Unbound-AntiLoop-v5-NVFP4.gguf`, un unico fichero de 15,6 GB que mantiene los tensores de expertos en NVFP4 y la parte densa (atencion, embeddings, cabeza de salida) en Q8_0. La conversion no altera el significado de los pesos: solo reorganiza la disposicion de tensores para que el motor Strata pueda ejecutarlos correctamente, incluyendo correcciones de layout en las convoluciones de cuatro taps y en las queries de bucle que, de no aplicarse, rompen la recuperacion en contexto largo.

El interes actual del modelo radica en su perfil de despliegue: es una de las pocas conversiones GGUF que aprovecha kernels NVFP4 en GPUs Volta (sm_70) como la Tesla V100, ademas de Ampere y Ada, con soporte de contexto de hasta 262.144 tokens y decodificacion especulativa opcional mediante un drafter DFlash 2. El autor documenta mediciones de rendimiento y decisiones de cuantizacion poco habituales (rechazo explicito de builds Q3/Q4 por perdida de prefill de hasta 10x), lo que la convierte en una referencia tecnica util para quien evalua MoE de ~26B en hardware no necesariamente de ultima generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion de cuatro taps en capas globales y mecanismo de bucle entre pasadas (`loop_msg_query`) |
| Parametros totales | 26.070.391.296 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (cargado con `--kv fp8` en el motor Strata) |
| Tipos de cuantizacion | NVFP4 en tensores de expertos, Q8_0 en parte densa, F32 en normas, biases y tensores de router |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (752 tensores, fichero unico de 15,6 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de 26.070.391.296 parametros cuyo checkpoint original almacena los expertos en dos formatos: unos en NVFP4 y otros en MXFP8. La conversion a GGUF preserva los expertos NVFP4 tal cual, con una escala por experto calculada como `amax / outer_scale_denominator`, y dequantiza los expertos MXFP8 para recodificarlos como NVFP4 con escala 1.0 por experto (el encoder normaliza cada bloque de 64 valores). La parte densa (atencion, embeddings y cabeza de salida) se convierte a Q8_0, mientras que normas, biases y tensores de router permanecen en F32.

Un detalle arquitectonico relevante son las capas de atencion global situadas en los bloques 5, 11, 17 y 23, que incorporan convoluciones de cuatro taps (`attn_k_conv` y `attn_v_conv`). En el checkpoint estos tensores tienen forma `(4, N)` y en el GGUF se almacenan como `(N, 4)` con las cuatro filas invertidas; escribir los tensores en plano corrompe estas capas y provoca que el texto corto siga siendo fluido pero falle silenciosamente la recuperacion en contexto largo. El modelo incorpora ademas un mecanismo de bucle entre pasadas mediante `blk.N.loop_msg_query.weight`, de forma `[4, 2304]`, construido a partir de las queries `middle_cycle_cross_pass_queries` y `..._kv_queries` con el patron `cp[2i], kv[2i], kv[2i+1], cp[2i+1]`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el checkpoint base. El ajuste "AntiLoop" y la ausencia de censura se reflejan en el nombre y en las etiquetas del repositorio, pero no se documenta la metodologia concreta.

## Capacidades

- Generacion de texto conversacional en ingles con contexto muy largo (hasta 262.144 tokens).
- Recuperacion de informacion en contexto extenso: validado con una aguja de 119.141 tokens en un pajar sintetico, respondida correctamente a temperatura 0.
- Razonamiento multi-turno y conversacional, segun la etiqueta `conversational` del repositorio.
- Generacion sin bucles degenerados gracias al ajuste AntiLoop del checkpoint base.
- Modelo sin censura (uncensored): no aplica rechazos por contenido en la generacion.
- Decodificacion especulativa opcional con drafter DFlash 2, activable mediante `--draft auto`.
- Soporte de kv cache en FP8 (`--kv fp8`) para reducir el consumo de VRAM en contextos largos.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito.

## Casos de uso

- Analisis de documentos extensos: el modelo puede ingerir hasta 262.144 tokens en una sola pasada, lo que permite resumir o extraer informacion de contratos, informes o bases de codigo completas sin fragmentacion ni perdida de contexto entre trozos.
- Recuperacion aumentada de contexto largo (RAG de ventana amplia): en lugar de recuperar fragmentos y concatenarlos, se puede volcar un corpus entero en el prompt y dejar que el modelo localice la informacion relevante, aprovechando su rendimiento validado en needle-in-a-haystack a 119k tokens.
- Despliegue en hardware Volta heredado: organizaciones con Tesla V100 pueden ejecutar un MoE de 26B con kernels NVFP4 nativos, sin necesidad de migrar a Ampere o Ada, gracias a los PRs de kernels Volta del motor Strata.
- Generacion creativa sin filtros: el caracter uncensored del checkpoint lo hace adecuado para escritura de ficcion, guiones o contenido que otros modelos rechazarian por politicas de seguridad, siempre que el operador asuma la responsabilidad editorial.
- Servicio conversacional de baja latencia en una sola GPU: con decodificacion especulativa alcanza ~85 tok/s en prompts cortos en una V100-PCIE-32GB, suficiente para atencion al cliente o asistentes interactivos en despliegues de un solo nodo.
- Experimentacion e investigacion en cuantizacion: el repositorio documenta con detalle las decisiones de layout, las mediciones de prefill/decode y la comparativa NVFP4 frente a Q4, lo que lo convierte en un caso de estudio util para quien investiga tecnicas de cuantizacion en MoE.
- Procesamiento por lotes con contexto largo en GPUs de 16 GB: mediante `--vram-experts-gb` se puede mantener parte del pool de expertos en VRAM y el resto en RAM del host, decodificando a 77 tok/s con 9 GB de expertos residentes en una RTX 3090.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del motor, no resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks estandar en la informacion disponible.

Rendimiento medido del fichero NVFP4 en Tesla V100-PCIE-32GB, un solo slot, `--kv fp8`, sin drafter:

| Metrica | Valor |
|---|---|
| Prefill a 512 tokens | 2.044 tok/s |
| Prefill a 8.192 tokens | 2.430 tok/s |
| Decode a 512 tokens | 112 tok/s |
| Decode a 8.192 tokens | 62,9 tok/s |
| Decode con drafter (API, prompts cortos) | ~85 tok/s |
| Aguja de 119.141 tokens en pajar sintetico | respondida correctamente (temp. 0) |
| Contexto de 262.144 tokens | carga con `--kv fp8`, 22,4 GB de VRAM con dos slots |

Comparativa NVFP4 frente al build Q4 retirado en RTX 3090 (sm_86, CUDA 13.4), mismo motor:

| Fichero | Prefill 512 / 2.048 / 8.192 tok/s | Decode 512 / 2.048 / 8.192 tok/s |
|---|---|---|
| NVFP4 (este repo) | 2.474 / 2.854 / 2.658 | 88,6 / 85,8 / 82,8 |
| Q4 (retirado) | 250 / 268 / 263 | 71,7 / 69,7 / 66,9 |

Rendimiento con offload de expertos a RAM en RTX 3090, prompt de 512 tokens:

| Expertos en VRAM | Prefill tok/s | Decode tok/s |
|---|---|---|
| 13 GB (todos) | 2.526 | 88,5 |
| 11 GB | 1.968 | 85,7 |
| 9 GB | 1.545 | 77,1 |
| 6 GB | 438 | 53,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 15,6 GB; con dos slots y contexto de 262.144 tokens en `--kv fp8` el motor ocupa 22,4 GB en una V100 de 32 GB. Para una sola ranura y contexto moderado, el autor indica que los pesos mas ~2,2 GiB de buffers de runtime deben caber en la tarjeta.
- GPU recomendadas: Tesla V100 (sm_70) validada oficialmente; Ampere y Ada funcionan con el binario de motor correspondiente (el GGUF es el mismo). RTX 3090 (sm_86) medida con resultados de prefill y decode documentados.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas mediante offload de expertos a RAM con `--vram-experts-gb`. En una RTX 3090 con 9 GB de expertos residentes se obtienen 77,1 tok/s de decode; con 13 GB (todos los expertos) se alcanzan 88,5 tok/s.
- Opciones de despliegue: exclusivamente el motor Strata (`strata-inkling`), compilado con los PRs de kernels Volta/Turing (Niko1221/Strata#7517 y #7518), CUDA 12.9 y `CMAKE_CUDA_ARCHITECTURES=70`. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: prefill de 2.044 a 2.430 tok/s y decode de 62,9 a 112 tok/s en V100 segun longitud de contexto; ~85 tok/s con drafter en prompts cortos. En pre-Ampere el motor deja de hacer drafting a partir de 3.072 tokens por diseno (`kDraftPlainCtxSlowArch`), aunque `--draft on` lo fuerza y resulto ~10% mas rapido a 4,6k tokens en la prueba del autor.
- Almacenamiento: el repositorio completo ocupa 50,7 GB, aunque solo es necesario descargar el fichero GGUF de 15,6 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks academicos ni de especificaciones completas de modelos comparables en la informacion proporcionada. La unica comparativa documentada es interna al propio repositorio, entre el fichero NVFP4 y el build Q4 retirado (ver seccion de benchmarks), que no constituye una comparacion con modelos alternativos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-AntiLoop (este) | 26.070.391.296 | 262.144 | Apache 2.0 | GGUF NVFP4/Q8_0 | Motor Strata, V100/Ampere/Ada |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; no hay evidencia de capacidades multilingues.
- Modelo uncensored: no aplica rechazos por contenido, lo que traslada al operador toda la responsabilidad sobre el uso y la moderacion de las salidas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el autor no publica evaluaciones de factualidad ni de calibracion.
- El fallo de layout en las convoluciones de cuatro taps es silencioso: si se convierte la familia por cuenta propia y se escriben esos tensores en plano, el texto corto sigue siendo fluido pero la recuperacion en contexto largo falla sin error visible. Cualquier conversion propia debe verificar este punto.
- No se puede usar con llama.cpp, vLLM, Ollama ni TGI: requiere el motor Strata y, en Volta/Turing, compilar con PRs especificos de kernels.
- El drafting especulativo se desactiva automaticamente a partir de 3.072 tokens en tarjetas pre-Ampere, lo que reduce el throughput en contextos medios si no se fuerza con `--draft on`.
- Los builds Q3/Q4 no son viables en este modelo: la geometria de `ffn_down_exps` (`[1152, 2304, 128]`) impide el tileado en super-bloques de 256 valores, los cuantizadores caen silenciosamente a q8_0 y el resultado es mas grande y hasta 10x mas lento en prefill. Para reducir huella hay que usar offload de expertos, no menor precision.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint base y el ajuste AntiLoop no documentan la procedencia de los datos de entrenamiento, lo que puede afectar a la evaluacion de riesgo legal en produccion.
- El repositorio tiene muy poca traccion (1 like, 2.656 descargas en la fecha de consulta) y un unico mantenedor de la conversion; no hay garantias de soporte ni de actualizaciones.
- El contexto maximo de 262.144 tokens requiere `--kv fp8` y consume 22,4 GB en dos slots, lo que limita el despliegue a GPUs de 32 GB o superiores si se quiere contexto completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fingaz/Inkling-2-Mini-Unbound-AntiLoop-GGUF
- Modelo base: https://huggingface.co/Chris0105/Inkling-2-Mini-Unbound-AntiLoop
- Motor Strata: https://github.com/Niko1221/Strata
- PR de kernels Volta/Turing: Niko1221/Strata#7517 y Niko1221/Strata#7518 (referenciados en la model card, sin URL directa en la informacion disponible)
