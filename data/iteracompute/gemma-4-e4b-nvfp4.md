# IteraCompute/gemma-4-E4B-NVFP4

## Resumen
gemma-4-E4B-NVFP4 es la cuantizacion NVFP4 (W4A16, formato `compressed-tensors`) del modelo multimodal any-to-any `google/gemma-4-E4B` de Google, publicada por IteraCompute. El modelo base combina texto, vision y audio en una arquitectura `Gemma4ForConditionalGeneration` con Per-Layer Embeddings (PLE); esta variante reduce el peso en disco de 14,89 GiB en BF16 a 9,61 GiB (-35,5 %) mediante 294 matrices lineales cuantizadas a FP4.

El objetivo es hacer viable la inferencia del modelo completo en una unica GPU de consumo de 12 GB, algo que el checkpoint BF16 original no permite. Para preservar la calidad multimodal, las torres de vision y audio, las proyecciones PLE, los embeddings y todas las normalizaciones se mantienen en BF16 nativo.

Es relevante ahora porque permite desplegar un modelo multimodal de Google con licencia Apache 2.0 en hardware consumer con kernels Marlin FP4 en vLLM, sin depender de GPUs de 24 GB o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Gemma4ForConditionalGeneration`) con Per-Layer Embeddings (PLE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens (valor sugerido en el comando de despliegue) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, grupo 16, escala FP8 E4M3 por bloque y escala global FP32) |
| Idiomas soportados | ingles, chino y multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors cuantizado (`compressed-tensors`, `nvfp4-pack-quantized`), 3 shards, 10,4 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es `Gemma4ForConditionalGeneration`, el modelo multimodal compacto de Google que integra un backbone de lenguaje con Per-Layer Embeddings (PLE), una torre de vision y una torre de audio. Las PLE inyectan embeddings por capa mediante `embed_tokens_per_layer`, `per_layer_model_projection`, `per_layer_input_gate` y `per_layer_projection`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base se entreno con RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones de atencion o decodificacion especulativa en la informacion proporcionada.

La cuantizacion aplicada por IteraCompute es de dos niveles: los pesos se codifican en FP4 E2M1 con grupos de 16 elementos, escalas de bloque en FP8 E4M3 y una escala global FP32, generando un artefacto que se sirve con activaciones en BF16 (W4A16). Se cuantizan 294 matrices lineales del backbone (2,07 GiB empaquetados) frente a 2.130 tensores BF16 en el modelo original. El SQNR medio medido en la reconstruccion de pesos es de 20,468 dB (minimo 20,16 dB, RMSE equivalente del 9,48 %) sobre 2.718 tensores de salida comparados con el commit `google/gemma-4-E4B@11b8250e`. El repositorio declara auditoria de integridad con `SHA256SUMS` y ausencia de NaN/Inf.

## Capacidades
- Generacion de texto y razonamiento multimodal con entradas de imagen y audio (pipeline `any-to-any`).
- Procesamiento de vision mediante `vision_tower` y `embed_vision` en BF16 nativo.
- Procesamiento de audio mediante `audio_tower` y `embed_audio` en BF16 nativo.
- Soporte multilingue (ingles, chino y otros idiomas recogidos bajo la etiqueta `multilingual`).
- Compatible con `transformers` como libreria de salida.
- Descarga en formato compatible con `vLLM` mediante `compressed-tensors`.
- No se documenta soporte de tool calling, function calling, modo agente ni thinking mode en la informacion disponible.

## Casos de uso
- Atencion al cliente con entrada multimodal: el modelo acepta imagenes y audio ademas de texto, por lo que puede gestionar conversaciones en las que el usuario envia capturas de pantalla o notas de voz, con ventana sugerida de 32.768 tokens.
- Analisis de imagenes en aplicaciones de escritorio: integrable en un asistente local (IteraCompute comercializa IteraBot Desktop) para tareas de descripcion y preguntas sobre imagenes en una unica GPU de 12 GB.
- Transcripcion y comprension de audio en riguroso local: la torre de audio conservada en BF16 permite procesar notas de voz o grabaciones en entornos sin acceso a APIs externas.
- Procesamiento en lote en una unica GPU de consumo: al reducir el peso a 9,61 GiB, el modelo cabe en RTX 3060 12G, RTX 4070 o RTX 5070, habilitando servidores de inferencia economicos para prototipos y demos.
- Documentacion bilingue ingles-chino: el modelo soporta ambos idiomas explicitamente, util para extraccion y resumen de contenido mixto.
- Integracion en pipelines de vLLM: el repo indica un comando de arranque directo con `vllm serve`, apto para entornos de pruebas con endpoints compatibles (`endpoints_compatible`).
- Investigacion de tecnicas de cuantizacion: el artefacto publica metricas de SQNR por tensor y un notebook de reproduccion en Colab, util como caso de estudio de NVFP4 aplicado a modelos multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo del autor es la metrica de reconstruccion de pesos: SQNR medio de 20,468 dB (minimo 20,16 dB, RMSE 9,48 %) medida sobre 2.718 tensores de salida frente al modelo base en el commit `11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd`.

## Requisitos de hardware
- Peso en disco del checkpoint cuantizado: 9,61 GiB (10,32 GB) en 3 shards.
- Peso del modelo base BF16: 14,89 GiB (15,99 GB).
- VRAM estimada para inferencia: el autor indica que cabe en una unica GPU de 12 GB; el comando de vLLM sugiere `--gpu-memory-utilization 0.90`, lo que deja aproximadamente 10,8 GB disponibles en una tarjeta de 12 GB.
- GPU recomendadas segun el autor: RTX 3060 12G, RTX 4070 y RTX 5070 para el objetivo minimo de 12 GB; el kernel Marlin FP4 esta disponible en las arquitecturas Ampere, Ada, Hopper y Blackwell.
- Despliegue: `vLLM >= 0.8.5` con `transformers >= 4.51.0` y `compressed-tensors`; compatible tambien con `transformers` para carga directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/gemma-4-E4B-NVFP4 | no disponible | hasta 32.768 tokens | NVFP4 W4A16 (9,61 GiB) | Apache 2.0 | Cuantizacion del modelo base; cabe en 12 GB |
| google/gemma-4-E4B | no disponible | no disponible | BF16 (14,89 GiB) | Apache 2.0 | Modelo base original; requiere 24 GB |
| IteraCompute/gemma-4-E4B-MXFP4 | no disponible | no disponible | MXFP4 (formato OCP) | Apache 2.0 | Variante alternativa de cuantizacion del mismo modelo |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | No se han documentado modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- La cuantizacion FP4 introduce degradacion medible en la reconstruccion de pesos (SQNR medio de 20,468 dB, RMSE del 9,48 %); no se documenta la perdida de calidad en tareas especificas.
- El modelo base es un modelo de lenguaje y la generacion de texto conlleva riesgo de alucinacion; no se ofrece informacion sobre mitigaciones.
- La longitud de contexto documentada es el valor sugerido de despliegue (32.768 tokens), no necesariamente el maximo del modelo base.
- No hay datos de sesgos conocidos en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos aplicables al modelo original de Google.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 31 de diciembre de 2026: es un artefacto muy reciente, con poca validacion externa.
- El tamano declarado en la cabecera de Hugging Face (10,4 GB) no debe usarse para estimar VRAM; el autor cifra el peso real en 9,61 GiB.
- Requiere `vLLM >= 0.8.5` y kernels Marlin FP4; en hardware anterior a Ampere la ejecucion puede no ser posible o requerir otra ruta de cuantizacion.

## Enlaces
- https://huggingface.co/IteraCompute/gemma-4-E4B-NVFP4
- https://huggingface.co/google/gemma-4-E4B
- https://huggingface.co/IteraCompute/gemma-4-E4B-MXFP4
- https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- https://huggingface.co/IteraCompute
- https://github.com/vllm-project/compressed-tensors
- https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/59_colab_gemma_4_e4b_nvfp4_mxfp4.ipynb
- https://iteracompute.com/
- https://iteracompute.com/models/
- https://iteracompute.com/harness/
- https://iteracompute.com/free/
