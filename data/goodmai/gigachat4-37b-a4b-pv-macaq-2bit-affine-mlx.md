# goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX

## Resumen

GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX es una cuantizacion experimental del modelo ai-sage/GigaChat4-37B-A4B-bf16, publicada por el usuario goodmai. Se trata de una conversion a formato MLX (Apple Silicon) mediante la receta PV-MACaQ, que combina rotacion Walsh-Hadamard por bloques de 64, normalizacion previa con pre_scale = std^0.5, barrido de clipping MSE, pulido V-step de +-1 y reajuste por minimos cuadrados del pre_scale. El resultado es un checkpoint de 11,72 GB distribuido en 33 shards, con un sidecar dflash_draft incluido.

El modelo base es un MoE de 37B parametros totales con 4B activos (denominacion A4B), orientado a inferencia eficiente en hardware de consumo. La cuantizacion aplica 2 bits a los expertos enrutados, 4 bits a las capas densas, GDN y experto compartido, y 6 bits affine a embeddings y LM head. El autor reporta un SQNR medio de 18,11 dB en los expertos enrutados frente a 16,47 dB de una cuantizacion affine RTN ingenua.

Su relevancia radica en demostrar que un MoE de 37B puede ejecutarse en un Mac con 24 GB de memoria unificada (M4 Pro), alcanzando 385 tok/s de prefill y 50,43 tok/s de decode en modo residente, con un pico de GPU de 13,82 GB. Es una ficha de interes para desarrolladores que quieran evaluar modelos grandes en Apple Silicon sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, capas GDN y experto compartido) |
| Parametros totales | 37B (segun denominacion del modelo base) |
| Parametros activos | 4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit PV-MACaQ (expertos enrutados), 4-bit PV-MACaQ (densas/GDN/shared), 6-bit affine (embeddings/LM head) |
| Idiomas soportados | no disponible |
| Licencia | Noncommercial License 1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (MLX), 33 shards + sidecar dflash_draft |

## Arquitectura y entrenamiento

El modelo base GigaChat4-37B-A4B es un Mixture of Experts de 37B parametros totales y 4B activos por token, con capas densas, capas GDN (probablemente Gated DeltaNet o similar) y un experto compartido, segun la descripcion de la receta de cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta ficha es la receta PV-MACaQ aplicada por el autor goodmai: rotacion Walsh-Hadamard de bloque 64 (WHT-64) para redistribuir la energia de los pesos, normalizacion previa con pre_scale = std^0.5 para homogeneizar escalas, barrido de clipping basado en MSE, pulido V-step de +-1 y reajuste final del pre_scale por minimos cuadrados. Esta combinacion permite bajar los expertos enrutados a 2 bits manteniendo un SQNR medio de 18,11 dB, superior al 16,47 dB de una cuantizacion affine RTN convencional. El checkpoint incluye un sidecar dflash_draft para decodificacion especulativa (DFlash2), aunque el autor recomienda no usarlo en modo MoE a 2 bits porque la verificacion de bloques draft amplia el numero de expertos activos por paso.

## Capacidades

- Generacion de texto autoregresiva en un MoE de 37B con 4B activos.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base GigaChat4 sugiere soporte de ruso e ingles, pero no se confirma en la model card.
- Decodificacion especulativa opcional mediante el sidecar dflash_draft (modo --mtp), con la advertencia de que degrada el rendimiento en MoE a 2 bits.
- Ejecucion en Apple Silicon mediante MLX y el runtime basalt.

## Casos de uso

- Inferencia local en Mac con 24 GB: el checkpoint ocupa 11,72 GB y cabe en un M4 Pro con 24 GB de memoria unificada, permitiendo ejecutar un MoE de 37B en un portatil sin GPU dedicada. El modo residente alcanza 50,43 tok/s de decode y 385,35 tok/s de prefill.
- Prototipado de agentes en local: al soportar un modelo de 37B con 4B activos, es adecuado para probar flujos de razonamiento multi-paso en estaciones de trabajo Apple sin coste de API, siempre que se valide la calidad frente al modelo base bf16.
- Evaluacion de tecnicas de cuantizacion extrema: la ficha sirve como referencia reproducible para investigadores que quieran comparar PV-MACaQ a 2 bits frente a affine RTN, gracias a las metricas de SQNR reportadas (18,11 dB vs 16,47 dB).
- Generacion de texto en entornos con restricciones de memoria: el footprint de 11,72 GB permite desplegar el modelo en equipos con 16-24 GB de RAM unificada, donde un bf16 de 37B (aproximadamente 74 GB) seria inviable.
- Servicio local con basalt serve: el comando basalt serve goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX expone el modelo como servidor HTTP, util para integrarlo en herramientas de desarrollo locales.
- Benchmarking de decodificacion especulativa: el sidecar dflash_draft permite medir el impacto de DFlash2 en MoE a 2 bits; el autor reporta que empeora el decode (26,83 tok/s frente a 50,43 tok/s) por el mayor numero de expertos activos por paso.

## Benchmarks y rendimiento

El autor publica un benchmark medido en un M4 Pro de 24 GB con Basalt 49bba20 (Release Gate C):

| Modo | Prefill | Decode SLO | Ultima req. decode | ITL p50 / p95 | TTFT p50 | GPU peak | Estado |
|---|---:|---:|---:|---:|---:|---:|---|
| Resident (--no-streaming) | 385,35 tok/s | 50,43 tok/s | 51,34 tok/s | 19,4 ms / 21,2 ms | 0,480 s | 13,82 GB | 0 non-finite / 0 saturated |
| Resident + DFlash2 (--mtp) | 409,42 tok/s | 26,83 tok/s | 26,48 tok/s | 37,8 ms / 41,2 ms | 0,486 s | 15,22 GB | 0 non-finite / 0 saturated |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,82 GB de pico de GPU en modo residente segun el benchmark del autor; el checkpoint pesa 11,72 GB.
- GPU recomendadas: Apple Silicon M4 Pro con 24 GB de memoria unificada (configuracion medida). Para otros chips Apple no hay datos publicados.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada. No hay datos para GPUs NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: basalt serve (runtime del autor), MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato MLX y la cuantizacion PV-MACaQ son especificos de Apple Silicon.
- Latencia y throughput: prefill 385,35 tok/s, decode 50,43 tok/s, TTFT p50 0,480 s, ITL p50/p95 19,4/21,2 ms en modo residente (M4 Pro 24 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX (esta ficha) | 37B totales / 4B activos | no disponible | MLX safetensors | Noncommercial 1.0 | Hugging Face, 35 descargas |
| ai-sage/GigaChat4-37B-A4B-bf16 (modelo base) | 37B totales / 4B activos | no disponible | safetensors bf16 | Noncommercial 1.0 | Hugging Face |
| Cuantizacion affine RTN 2-bit del mismo base | 37B totales / 4B activos | no disponible | MLX | Noncommercial 1.0 | no disponible como checkpoint publicado |

La comparativa se limita al modelo base y a la alternativa de cuantizacion affine RTN citada en la model card (SQNR 16,47 dB frente a 18,11 dB de PV-MACaQ). No se dispone de datos de otros modelos MoE comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Noncommercial License 1.0 heredada del modelo base: no se permite uso comercial sin autorizacion expresa de ai-sage.
- Cuantizacion a 2 bits en expertos enrutados: aunque el SQNR medio es 18,11 dB, la perdida de calidad frente al bf16 no esta cuantificada con benchmarks de tarea; se recomienda validar antes de produccion.
- El modo de decodificacion especulativa (--mtp con DFlash2) degrada el decode de 50,43 a 26,83 tok/s en MoE a 2 bits; el autor recomienda el modo residente sin streaming.
- Formato MLX exclusivo para Apple Silicon: no es portable a CUDA ni a otros runtimes sin reconversion.
- No se dispone de informacion sobre contexto maximo, idiomas soportados ni sesgos del modelo base en la model card.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una cuantizacion agresiva, puede amplificarse respecto al bf16.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El checkpoint incluye codigo personalizado (custom_code) y depende del runtime basalt del autor; la reproducibilidad fuera de ese entorno no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/GigaChat4-37B-A4B-PV-MACaQ-2bit-Affine-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaChat4-37B-A4B-bf16
- Runtime basalt (referenciado en la model card): goodmai/basalt (repositorio no enlazado en la informacion disponible)
