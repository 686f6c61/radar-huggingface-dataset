# Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090

## Resumen

Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090 es un artefacto de inferencia derivado de `synthetic0x/Qwen4-35B-A3B-Heretic`, un modelo Mixture-of-Experts (MoE) multimodal de la familia Qwen4 con 35 mil millones de parametros totales y 3 mil millones activos por token. Lo publica el usuario Gabt123 empaquetado para el motor propietario `ninfer-3090`, orientado a tarjetas de la linea sm_86 (RTX 3090) y posteriores, con residencia parcial en RAM del host para los expertos que no caben en VRAM.

El modelo base es una variante "abliterated": se ha aplicado una busqueda multiobjetivo tipo Heretic (minimizando rechazos y divergencia KL de forma conjunta) para eliminar el comportamiento de rechazo del checkpoint original. El artefacto conserva los pesos Q8_0 del GGUF publicado sin recuantizar y anade la torre de vision del `mmproj` correspondiente, por lo que soporta entrada image-text-to-text ademas de texto.

La relevancia de este checkpoint es fundamentalmente practica: demuestra como servir un MoE de 35B con cuantizacion Q8_0 en una GPU de 24 GB mediante cache de expertos en memoria fijada del host, con una tabla n-gram PLE separada de 21,8 GB en SSD. No es un modelo entrenado desde cero, sino un artefacto de despliegue de un modelo ya existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision y tabla n-gram PLE; clase `Qwen4ExpForCausalLM`, 40 bloques |
| Parametros totales | 35B (aproximado por el nombre; no disponible el desglose exacto) |
| Parametros activos | 3B (aproximado por el nombre A3B) |
| Longitud de contexto | Validado a 8192 tokens en la prueba del autor; maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 en el artefacto (el repo base publica Q8_0, Q6_K, Q5_K, Q4_K, Q3_K, Q2_K, IQ4_NL, IQ4_XS, IQ3, IQ2 y SM) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor v3) + `.ninfer.ngram`; origen GGUF Q8_0 y mmproj BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con 40 bloques, sin bloque `nextn` (drafter MTP) en el GGUF de origen. El artefacto incluye la torre de vision proveniente del `mmproj-Qwen4-35B-A3B-Heretic-BF16.gguf`, lo que habilita la pipeline image-text-to-text. La innovacion tecnica mas destacable del empaquetado es la separacion de la tabla n-gram PLE en un volumen independiente (`.ninfer.ngram`, 21,8 GB) que se lee bajo demanda desde SSD, y la gestion de los bancos de expertos en cuantizacion Q8_0 con residencia parcial en RAM fijada del host.

No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. El proceso de "abliteration" del checkpoint base se realizo mediante una implementacion dedicada `qwen4_moe` de la busqueda multiobjetivo de Heretic, que minimiza conjuntamente la tasa de rechazos y la divergencia KL respecto al modelo original. El artefacto se construyo a partir de los pesos **V1**; el trabajo **V2** de synthetic0x es un LoRA DenseOnly de 1,30 MiB publicado por separado y no esta fusionado en estos pesos.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Entrada multimodal image-text-to-text mediante la torre de vision incluida.
- Comportamiento de rechazo eliminado (abliterated, refusal-removed), orientado a respuestas sin filtros de seguridad.
- Soporte de cuantizacion Q8_0 con bloques GGML copiados sin recuantizar.
- Inferencia con cache KV en INT8 (`--kv-dtype int8`).
- Residencia parcial de expertos en RAM del host (`--partial-ram-residency`) con cache de expertos configurable.
- Tabla n-gram PLE separada para decodificacion asistida por n-gramas.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en una RTX 3090 de 24 GB: usando `--partial-ram-residency` y una cache de expertos de ~14-24 GB, el motor mantiene el resto de expertos en RAM fijada del host, permitiendo servir el modelo en hardware de consumo.
- Investigacion sobre abliteration y eliminacion de rechazos: util para estudiar el equilibrio entre tasa de rechazo y divergencia KL en modelos MoE multimodales, comparando los pesos V1 con el LoRA V2 DenseOnly publicado aparte.
- Procesamiento de documentos con imagenes en ingles y chino: la pipeline image-text-to-text permite extraer y razonar sobre contenido visual junto con texto en entornos donde no se requiere el filtrado de seguridad del checkpoint original.
- Evaluacion de motores de inferencia alternativos: sirve como banco de pruebas para `ninfer-3090`, midiendo tasa de aciertos de cache de expertos (81,8 % en la prueba del autor) y promociones de expertos.
- Generacion de texto bilingue en entornos controlados: el soporte en/zh cubre casos de traduccion, resumen y redaccion tecnica sin restricciones de contenido.
- Pruebas de decodificacion asistida por n-gramas: el volumen `.ninfer.ngram` permite experimentar con tablas PLE en SSD para reducir latencia de decodificacion en contextos largos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas funcionales de la prueba de carga en una tarjeta Blackwell de 32 GB (no en sm_86):

| Metrica | Valor |
|---|---|
| Prefill (31 prompt + 17 generados) | 0,84 s |
| Decode | 1,13 s (14,12 tok/s) |
| Expert cache hit rate | 81,8 % de 8224 expertos enrutados |
| Promociones de expertos | 347 |
| VRAM modelo | 3,15 GiB |
| VRAM KV cache | 0,14 GiB |
| VRAM workspace | 0,53 GiB |
| VRAM expert cache | 23,4 GiB |
| Tiempo de arranque | 46,4 s (warmup 32,5 s) |

El autor advierte que estas cifras son evidencia funcional en PTX JIT sobre sm_86, no rendimiento real de una RTX 3090.

## Requisitos de hardware

- Almacenamiento: 38,5 GB para el artefacto `.ninfer` (dos ficheros por el corte a 32 GB) mas 21,8 GB para el volumen `.ninfer.ngram`, que debe residir en SSD por lectura bajo demanda.
- VRAM: los expertos en Q8_0 ocupan 38,5 GB, por lo que una tarjeta de 24 GB no puede retenerlos todos; se requiere `--partial-ram-residency`.
- RAM del host: ~21 GiB de slots con cache de 14 GB; ~9 GiB con cache de 24 GB, en memoria fijada (`ulimit -l unlimited` obligatorio).
- GPU: linea sm_86 (RTX 3090) y posteriores; el autor valido en una Blackwell de 32 GB via PTX JIT.
- Cache KV: tipo INT8 obligatorio (`--kv-dtype int8`).
- Motor: `ninfer-3090` en revision `3ed9869e0` o posterior (incluye el fix de conversion BF16 a FP32, PR #734).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para el formato `.ninfer`; el GGUF de origen si es compatible con llama.cpp desde `b12969`.
- Latencia y throughput: 14,12 tok/s de decode en la prueba funcional del autor; rendimiento real en RTX 3090 no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic (base) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face (synthetic0x) |
| Qwen4-35B-A3B-Heretic-GGUF (origen) | 35B / 3B activos | no disponible | Apache 2.0 | Hugging Face, formatos Q8_0 a IQ2 |
| Este artefacto NInfer v3 | 35B / 3B activos | 8192 validado | Apache 2.0 | Hugging Face (Gabt123), formato `.ninfer` |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterated: se ha eliminado el comportamiento de rechazo, lo que implica ausencia de filtros de seguridad y riesgo de generar contenido danino o inapropiado en produccion.
- Riesgo de alucinacion: no hay datos publicados sobre tasas de alucinacion en la informacion disponible.
- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin filtros traslada al desplegador toda la responsabilidad legal y etica sobre el contenido generado.
- El artefacto esta atado al motor `ninfer-3090` revision `3ed9869e0` o posterior; versiones anteriores lo rechazan en el bind.
- Requiere `ulimit -l unlimited` y memoria fijada; el motor no arranca con limite de memlock a 0.
- El volumen `.ninfer.ngram` debe acompanar al artefacto y coincidir en cabecera y filas muestreadas, o el motor lo rechaza.
- El artefacto se construyo con los pesos V1; el LoRA V2 DenseOnly no esta fusionado.
- La validacion se hizo en una Blackwell de 32 GB via PTX JIT, no en sm_86, por lo que el rendimiento en RTX 3090 no esta verificado.
- La vision no fue ejercitada en la validacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-Q8_0-NInfer-V3-3090
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- GGUF de origen: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Heretic (proyecto original): https://github.com/p-e-w/heretic
- Motor ninfer-3090: https://github.com/ashalliants/ninfer-3090
- PR #734 (fix de conversion BF16 a FP32): https://github.com/ashalliants/ninfer-3090/pull/734
- Issue #720: https://github.com/ashalliants/ninfer-3090/issues/720
- Soporte Qwen4 en llama.cpp (PR #33626): https://github.com/ggml-org/llama.cpp/pull/33626
