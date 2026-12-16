# hsam007/DeepSeek-V4.1-Flash-1214-EXL3-3bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3bpw es una cuantizacion de 3 bits en formato EXL3 (ExLlamaV3) del modelo base DeepSeek-V4.1-Flash-1214, publicado por el usuario hsam007. El modelo base es un modelo multimodal de tipo image-text-to-text con 763.000 millones de parametros, y esta version cuantizada reduce el peso de los expertos enrutados (routed experts) lo suficiente como para que el conjunto completo quepa en dos tarjetas RTX PRO 6000 Blackwell de 96 GB cada una y se sirva con vLLM en tensor-parallel 2.

La relevancia de esta ficha radica en que demuestra una estrategia de cuantizacion selectiva: los expertos enrutados se cuantizan a EXL3 de 3 bits con codebook MUL1 y calibracion por experto, mientras que las capas de atencion y densas se mantienen en FP8 (e4m3), las dos tablas Engram en int4 y el drafter DSpark (capas MTP) se cuantiza igual que los expertos para conservar la decodificacion especulativa. El pack ocupa 48 shards safetensors, unos 310 GB, y el repo del Hub pesa 331,8 GB.

El modelo esta pensado para despliegues de inferencia de gran contexto (hasta 1M de tokens con unos 4,25 GiB de KV cache gracias a la atencion MLA) sobre hardware Blackwell con kernels compilados para sm_120. La licencia es MIT tanto para el modelo base como para esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion MLA y expertos enrutados (MoE); incluye capas MTP (DSpark drafter) y tablas Engram |
| Parametros totales | 218.691.507.682 en los pesos del repo cuantizado; el modelo base declara 763B |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1M de tokens (KV cache de ~4,25 GiB con MLA) |
| Tipos de cuantizacion | EXL3 3-bit (MUL1 codebook) en expertos enrutados y drafter; FP8 (e4m3) en atencion y capas densas; int4 en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, ~310 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con atencion MLA (Multi-head Latent Attention), que reduce el tamano del KV cache y permite sostener contextos de hasta 1M de tokens con unos 4,25 GiB de cache. Es un modelo MoE con expertos enrutados, ademas de dos tablas Engram y un drafter DSpark en las capas MTP que habilita decodificacion especulativa. La cuantizacion EXL3 de 3 bits se aplica solo a los expertos enrutados, calibrada por experto sobre un corpus real; la atencion y las capas densas quedan en FP8 e4m3, las tablas Engram en int4 y el drafter se cuantiza igual que los expertos para que la decodificacion especulativa funcione tal cual se distribuye.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. Como innovacion tecnica destacable, la cuantizacion selectiva por tipo de capa permite reducir el modelo de 763B a unos 219B de pesos efectivos en el repo y servirlo en dos GPU de 96 GB con vLLM a tensor-parallel 2. El error proxy por experto durante la cuantizacion fue bajo: aproximadamente 0,001 en las proyecciones gate y up, y 0,003 en la proyeccion down.

## Capacidades

- Generacion de texto y razonamiento: el autor indica que el modelo responde correctamente a prompts de razonamiento y de seguimiento de instrucciones.
- Capacidad multimodal image-text-to-text, segun el pipeline declarado en el Hub.
- Decodificacion especulativa mediante el drafter DSpark (capas MTP), con una tasa de aceptacion cercana al 90% en chat y razonamiento ordinarios.
- Contexto largo de hasta 1M de tokens gracias a la atencion MLA y su KV cache reducido.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad de thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat de gran contexto en produccion: con 1M de tokens de ventana y un KV cache de ~4,25 GiB, el modelo puede mantener conversaciones largas o procesar documentos extensos en una sola pasada sobre dos RTX PRO 6000 Blackwell.
- Razonamiento y seguimiento de instrucciones en entornos de investigacion: el autor reporta respuestas correctas en pruebas de razonamiento e instrucciones, lo que permite usar el modelo para evaluacion de prompts complejos sin necesidad de los pesos FP8 originales.
- Procesamiento de imagenes y texto combinados: al declararse pipeline image-text-to-text, puede emplearse en tareas de comprension de imagenes acompanadas de texto, aunque no se detallan capacidades concretas.
- Despliegue con vLLM en tensor-parallel 2: el modelo se sirve con vLLM en dos GPU, lo que facilita integrarlo en infraestructuras existentes de inferencia con batching concurrente.
- Decodificacion especulativa de alto rendimiento: con una tasa de aceptacion cercana al 90% en chat y razonamiento, es adecuado para cargas interactivas donde la latencia por token es critica (unos 233 tokens/s en stream unico en caliente, con picos cercanos a 260).
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto de EXL3 3-bit frente a FP8 en modelos MoE de gran tamano, dado que el autor publica errores proxy por experto.
- Experimentacion con contextos muy largos: el KV cache reducido permite mantener varias sesiones concurrentes con contexto extendido sin agotar la VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que no ha ejecutado una comparacion completa de perplejidad o KL frente al original FP8. Los unicos datos de rendimiento son:

| Metrica | Valor |
|---|---|
| Throughput en stream unico (caliente, 2 GPU) | ~233 tokens/s de media, picos cercanos a 260 |
| Tasa de aceptacion de DSpark | ~90% en chat y razonamiento ordinarios |
| Error proxy por experto (gate y up) | ~0,001 |
| Error proxy por experto (down) | ~0,003 |
| KV cache para 1M de tokens | ~4,25 GiB |

## Requisitos de hardware

- VRAM estimada: dos RTX PRO 6000 Blackwell de 96 GB cada una (192 GB totales); no cabe en una sola tarjeta.
- GPU recomendadas: RTX PRO 6000 Blackwell (sm_120). Los kernels estan compilados para sm_120, por lo que otra GPU requiere recompilar los kernels y puede no funcionar.
- Camino de expertos en CPU: presupuesto de unos 230 GB de RAM de host; menos si se mantienen los expertos en las GPU.
- Opciones de despliegue: vLLM con tensor-parallel 2; el repositorio companion en GitHub incluye el comando de servicio y los parametros relevantes. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~233 tokens/s de media en stream unico en caliente, con picos cercanos a 260; el throughput agregado es mayor con varias peticiones en vuelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-3bpw | 218.691.507.682 en pesos del repo (base 763B) | hasta 1M | ~233 tokens/s en 2x RTX PRO 6000; sin benchmarks publicados | MIT | Hugging Face (hsam007) |
| DeepSeek-V4.1-Flash-1214 (original) | 763B | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha ejecutado una comparacion completa de perplejidad o KL frente al original FP8; si se necesita fidelidad bit a bit, hay que usar los pesos originales.
- Los kernels estan compilados para sm_120 (Blackwell); en otra GPU habria que recompilar y puede no funcionar.
- No cabe en una sola GPU de 96 GB; requiere dos tarjetas o el camino de expertos en CPU con ~230 GB de RAM.
- El modelo base declara 763B de parametros, mientras que los metadatos del Hub reportan 218.691.507.682; la diferencia refleja la cuantizacion, pero conviene verificarla antes de planificar recursos.
- No hay datos sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni rendimiento en benchmarks estandar.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base de DeepSeek.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/hsam007/DeepSeek-V4.1-Flash-1214-EXL3-3bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio companion: https://github.com/hsamrat007/DeepSeek-V4.1-Flash-1214-EXL3-3bpw
