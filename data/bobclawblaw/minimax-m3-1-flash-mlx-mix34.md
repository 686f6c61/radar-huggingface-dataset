# BobClawblaw/MiniMax-M3.1-Flash-MLX-mix34

## Resumen

MiniMax-M3.1-Flash-MLX-mix34 es un checkpoint comunitario de cuantizacion mixta del modelo MiniMax-M3.1-Flash de MiniMaxAI, publicado por el usuario BobClawblaw. No es un modelo entrenado desde cero, sino una conversion con perdida (lossy) del release original a un formato MLX affine quantization pensado para ejecutarse en Apple Silicon mediante el motor Metal nativo de TensorFold, en la familia `minimax_m3_vl`.

El objetivo es servir el modelo completo en una unica maquina Apple M5 Ultra con 256 GB de memoria unificada, con una ventana de contexto de 32.768 tokens en esa configuracion. El repo ocupa 218,7 GB e incluye pesos del modelo de lenguaje, torre de vision, proyector y dos drafters (DSpark y DFlash2) para decodificacion especulativa.

Su relevancia es de nicho pero tecnica: demuestra una estrategia de cuantizacion por capas (4 bits en los expertos enrutados de las 26 capas con mayor error de salida, 3 bits en el resto, 8 bits en atencion y capas densas) que degrada la calidad de forma medible y acotada (KL medio de 0,244 y 80,7 % de acuerdo top-1 frente a los pesos NVFP4 originales). No es un checkpoint para produccion general: no carga en mlx-lm ni mlx-vlm y requiere el motor TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer VL con expertos enrutados (MoE) y lightning indexer; `model_type` `minimax_m3_vl`, LM bajo `text_config` |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en 256 GB (variante mix256k con contexto mayor) |
| Tipos de cuantizacion | MLX affine: 4 bits (grupos de 128) en expertos enrutados de 26 capas; 3 bits (grupos de 64) en el resto de expertos; 8 bits (grupos de 64) en atencion, experto compartido, capas densas, embeddings y head; router en fp32; vision tower y proyector en bf16 (convolucion de patch en fp32) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax Community License (uso no comercial gratuito; uso comercial con atribucion y aviso o autorizacion); el drafter DFlash2 es Apache-2.0 de incoai |
| Formato de pesos | safetensors (layout MLX affine), libreria `tensorfold`; ficheros `model-vision.safetensors`, `model-dspark.safetensors`, `model-dflash2.safetensors` |

## Arquitectura y entrenamiento

El checkpoint parte del release MiniMaxAI/MiniMax-M3.1-Flash (revision `54e4e69d`). La arquitectura es un transformer multimodal con mezcla de expertos: 60 capas, con expertos enrutados y un experto compartido, ademas de un lightning indexer en la atencion y una torre de vision con proyector. El `config.json` es el del release, con el bloque `quantization` de MLX sustituyendo al original y los bloques `dflash2` y `dspark` de los drafters al lado.

La conversion no es un redondeo simple: cada anchura de bits es un reajuste por minimos cuadrados de los expertos NVFP4 originales (escalas y sesgos ajustados a los valores NVFP4), y las capas de atencion, experto compartido, capas densas, embeddings y head derivan de MXFP8 (exacto en bf16 antes de cuantizar). Las 26 capas con expertos a 4 bits (19-31, 33, 40, 42-44, 48-50, 52, 53, 57-59) se eligieron ordenando cada capa por su error de salida sobre activaciones capturadas. El router se mantiene en fp32. No hay datos de entrenamiento adicional: es una conversion de pesos, no un finetune, aunque el Hub la etiqueta como `base_model:finetune`.

## Capacidades

- Generacion de texto y razonamiento en el modelo de lenguaje subyacente (MiniMax-M3.1-Flash).
- Capacidades de vision: torre de vision y proyector incluidos en bf16, con la convolucion de patch en fp32.
- Decodificacion especulativa: incluye el head DSpark del release y el drafter DFlash2 de incoai (Apache-2.0); el motor carga uno de los dos.
- Atencion con lightning indexer, segun la arquitectura del release.
- Soporte de tool calling, agentes y razonamiento multi-paso: heredado del modelo base, no verificado en esta conversion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: servir el modelo completo en una M5 Ultra de 256 GB con el motor TensorFold y la receta `BobClawblaw/minimax-m31-flash-mlx-m5-ultra`, evitando GPUs dedicadas.
- Evaluacion de tecnicas de cuantizacion mixta: el checkpoint sirve como caso de estudio reproducible de asignacion de bits por capa segun error de salida, con metricas KL y acuerdo top-1 publicadas frente a los pesos NVFP4.
- Investigacion en decodificacion especulativa: permite comparar DSpark y DFlash2 sobre el mismo modelo cuantizado, cargando un drafter cada vez.
- Prototipado de asistentes multimodales con vision en local: la torre de vision en bf16 permite tareas de imagen-texto sin salir de la maquina.
- Desarrollo de kernels y motores Metal: el checkpoint esta pensado para validar la familia `minimax_m3` de TensorFold (PR #1235), util para quien contribuya al motor.
- Experimentos academicos no comerciales: la licencia MiniMax Community cubre uso no comercial gratuito, adecuado para laboratorios que quieran probar un MoE grande sin infraestructura de datacenter.
- Comparacion de compromisos calidad/contexto: mix34 frente a mix256k permite medir el coste de ampliar la ventana de contexto (KL 0,244 frente a 0,295).

## Benchmarks y rendimiento

Unica metrica publicada: divergencia KL de siguiente token y acuerdo top-1 frente a los pesos NVFP4 del release, sobre las 1.024 posiciones de un chat, teacher-forced, con cache key/value exacta en bf16 de TensorFold (engine cb35b7c28).

| Checkpoint | KL medio | Acuerdo top-1 |
|---|---|---|
| mix34 | 0,244 | 80,7 % |
| mix256k | 0,295 | 78,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: unos 204 GiB de pesos en total (DSpark y DFlash2 incluidos; el motor carga un solo drafter). El repo en disco ocupa 218,7 GB.
- Configuracion objetivo: una Apple M5 Ultra con 256 GB de memoria unificada, con ventana de 32.768 tokens.
- No cabe en GPU consumer (RTX 4090, 24 GB) ni en Apple Silicon de gama media; requiere memoria unificada de 256 GB o superior.
- Despliegue: exclusivamente mediante el motor TensorFold (familia `minimax_m3`, PR #1235 en revision) con la receta `BobClawblaw/minimax-m31-flash-mlx-m5-ultra`. No carga en mlx-lm ni mlx-vlm.
- vLLM, llama.cpp, Ollama y TGI no son compatibles con este layout.
- Latencia y throughput: no disponibles en la informacion proporcionada (la receta reporta velocidades, no incluidas aqui).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-M3.1-Flash-MLX-mix34 | no disponible (MoE, 60 capas) | 32.768 en 256 GB | KL 0,244 / top-1 80,7 % frente a NVFP4 | MiniMax Community | TensorFold, Apple Silicon |
| MiniMax-M3.1-Flash-MLX-mix256k | no disponible (mismo base) | mayor que 32.768 | KL 0,295 / top-1 78,4 % | MiniMax Community | TensorFold, Apple Silicon |
| MiniMaxAI/MiniMax-M3.1-Flash (release) | no disponible | no disponible | referencia NVFP4 | MiniMax Community | Pesos originales |
| incoai/MiniMax-M3.1-Flash-DFlash2 | drafter (no es LM completo) | no aplica | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion con perdida: el acuerdo top-1 del 80,7 % implica que aproximadamente una de cada cinco predicciones de siguiente token difiere del release NVFP4; no apto para tareas sensibles a fidelidad exacta.
- Solo funciona con TensorFold: no es compatible con mlx-lm, mlx-vlm, vLLM, llama.cpp ni Ollama; el PR del motor (#1235) esta en revision.
- Requiere hardware muy especifico: 256 GB de memoria unificada en Apple Silicon; no hay ruta de despliegue en GPU.
- Licencia restrictiva: uso comercial sujeto a atribucion y aviso o autorizacion segun la MiniMax Community License; revisar el fichero LICENSE antes de cualquier uso profesional.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue depende del modelo base y no esta verificado tras la cuantizacion.
- Riesgo de alucinacion inherente al modelo base, no medido en esta conversion.
- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Contexto limitado a 32.768 tokens en la configuracion de 256 GB; ampliarlo (mix256k) degrada la calidad.
- Los drafters tienen licencias distintas (DSpark del release, DFlash2 Apache-2.0 de incoai); verificar terminos si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/MiniMax-M3.1-Flash-MLX-mix34
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Drafter DFlash2: https://huggingface.co/incoai/MiniMax-M3.1-Flash-DFlash2
- Motor TensorFold: https://github.com/ashhart/TensorFold
- PR del motor (familia minimax_m3): https://github.com/ashhart/TensorFold/pull/1235
- Receta de serving: https://github.com/BobClawblaw/minimax-m31-flash-mlx-m5-ultra
- Mirror de la receta: https://recipes.c21r.com/recipe/minimax-m31-flash-mlx-m5-ultra/
- Mirror de recetas y telemetria: https://recipes.c21r.com/
