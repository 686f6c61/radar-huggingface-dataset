# LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224

## Resumen

Qwen2.5-7B-SliceGPT-20pct-aligned-20261224 es un checkpoint derivado de Qwen/Qwen2.5-7B al que se le ha aplicado una poda estructurada mediante la tecnica SliceGPT, reduciendo el numero total de parametros en un 20,00714%. Lo publica el usuario LiamCarter en Hugging Face y conserva la licencia Apache 2.0 del modelo original. El resultado es un transformer de la familia Qwen2 con 6.091.949.824 parametros frente a los 7.615.616.512 originales, es decir, 1.523.666.688 parametros eliminados.

La relevancia de este checkpoint radica en que demuestra una reduccion de ancho (width sparsity de 0,2712) manteniendo la estructura del residual stream original en config.json pero con una anchura reconstruida de 2608. No es un modelo autocontenido en el sentido habitual: requiere un adaptador externo de QwenBaselines (slicegpt_qwen) para reconstruir la arquitectura podada, por lo que no puede cargarse con el auto-loading estandar de Transformers sin ese componente.

Se trata, por tanto, de un artefacto de investigacion orientado a experimentar con compresion de modelos, no de un modelo listo para produccion inmediata. La informacion disponible procede exclusivamente de la model card y de los metadatos del Hub; no hay benchmarks, datos de entrenamiento adicionales ni evaluaciones de calidad publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen2 con poda estructurada SliceGPT (residual stream reconstruido, anchura 2608) |
| Parametros totales | 6.091.949.824 (original: 7.615.616.512) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-7B, no confirmada en la model card) |
| Tipos de cuantizacion | FP16 safetensors en el repo; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), con shards, model.safetensors.index.json y slicing_config.json |
| Reduccion de parametros | 20,00714% (objetivo 20%) |
| Width sparsity | 0,2712 |
| Dataset de calibracion | WikiText2 train |
| Transformers registrado | 4.51.0 |
| Tamano del repo | 12,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B (revision d149729398750b98c0af14eb82c78cfe92750796) y se le aplica SliceGPT, una tecnica de poda estructurada que elimina filas y columnas de las matrices de pesos de forma consistente mediante transformaciones ortogonales, reduciendo la anchura del residual stream y de las conexiones de atencion y MLP sin romper la semantica de la red. El proceso se calibra con el split de entrenamiento de WikiText2, y la reduccion se mide sobre el total de parametros incluyendo embeddings y cabeza de salida.

No se documenta en la informacion disponible ningun entrenamiento adicional, ajuste fino posterior a la poda, RLHF ni DPO. La anchura del residual stream original se conserva en config.json, mientras que la anchura efectiva tras la poda es 2608. Los pesos originales se guardaron el 2026-12-19T07:48:20+00:00 segun el registro de trazabilidad del checkpoint. El autor indica que el archivo slicing_config.json, los shards y el indice deben mantenerse juntos en la raiz del directorio para reconstruir la arquitectura.

## Capacidades

- Generacion de texto autoregresiva, heredada de Qwen2.5-7B, aunque el efecto de la poda sobre la calidad no esta evaluado.
- Razonamiento, codigo y matematicas: el modelo base declara estas capacidades, pero no hay mediciones tras la poda.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el checkpoint podado; el modelo base lo soporta.
- Soporte multi-turno y conversacion: heredado del modelo base, no verificado tras la poda.
- Capacidades multilingues: no disponibles; la model card no las documenta.
- Capacidad especial: ninguna adicional documentada; el checkpoint mantiene el protocolo de carga del adaptador QwenBaselines.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en compression de LLM: comparar la calidad de generacion de este checkpoint frente al Qwen2.5-7B completo para medir el impacto de un 20% de poda en las tareas habituales del modelo base.
- Evaluacion de pipelines de poda estructurada: usar el checkpoint como referencia reproducible para validar implementaciones de SliceGPT con calibracion sobre WikiText2.
- Prototipado en entornos con VRAM limitada: el modelo necesita aproximadamente un 20% menos de memoria que el Qwen2.5-7B original, por lo que puede resultar util para experimentar con inferencia en GPU de 16 GB o 24 GB en cuantizacion.
- Despliegue experimental en entornos de investigacion sin requisitos de produccion: util para pruebas de carga con vLLM o llama.cpp si se logra exportar a formatos compatibles, aunque no esta documentado.
- Estudio de robustez frente a poda: analizar como se degradan tareas concretas (codigo, matematicas, razonamiento) al eliminar el 20% de parametros.
- Reproducibilidad de resultados: el checkpoint incluye checsums, provenance y pruning_metrics, lo que permite reproducir el pipeline de poda y auditar la trazabilidad del proceso.
- Base para ajuste fino posterior: emplear el modelo podado como punto de partida de un finetune ligero que recupere parte de la calidad perdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16: el checkpoint ocupa 12,2 GB en el Hub, por lo que la inferencia completa en FP16 necesita alrededor de 13-14 GB de VRAM mas overhead de contexto.
- Con cuantizacion a 4 bits: aprox. 4-5 GB, aunque no se distribuyen pesos cuantizados en el repo y habria que generarlos.
- GPU con 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, A4000 16 GB): cabe en FP16 en modelos de 16 GB con contexto moderado.
- GPU con 24 GB (RTX 3090, RTX 4090): cabe en FP16 con holgura.
- GPU de datacenter (A100 40 GB, H100): sobrada; util para experimentos con contexto largo.
- Ajuste en consumer GPU: si, en GPUs de 16 GB o superiores en FP16, o en GPUs de 8 GB generando una cuantizacion previa.
- Opciones de despliegue: el modelo requiere el adaptador slicegpt_qwen para cargarse; vLLM, llama.cpp, Ollama y TGI no estan documentados como compatibles con este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-7B (original) | 7.615.616.512 | no disponible en la model card | Apache 2.0 | Modelo base sin podar, carga estandar en Transformers |
| Qwen2.5-7B-SliceGPT-20pct-aligned-20261224 | 6.091.949.824 | no disponible | Apache 2.0 | Poda estructurada SliceGPT, requiere adaptador externo |
| Otros Qwen2.5-7B podados | no disponible | no disponible | no disponible | No se han encontrado modelos comparables en la informacion proporcionada |

No se dispone de modelos comparables con la misma tecnica de poda que aparezcan en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no se puede cargar con el auto-loading estandar de Transformers; requiere instalar el adaptador slicegpt_qwen y sus dependencias.
- No hay evaluaciones de calidad publicadas, por lo que se desconoce cuanto degrada la poda del 20% las capacidades originales.
- El checkpoint se ha calibrado solo con WikiText2 train; sesgos y comportamiento en dominios ajenos no estan documentados.
- Al estar el modelo podado, la semantica de tool calling, conversacion y otras capacidades de Qwen2.5-7B no esta garantizada.
- Riesgo de alucinacion: no hay mediciones al respecto; los modelos Qwen2.5 en general presentan alucinaciones, pero no se ha evaluado el efecto de la poda.
- Licencia Apache 2.0: permisiva para uso comercial, pero con las obligaciones habituales de atribucion y notificacion de cambios.
- El repo es un artefacto de investigacion con 0 descargas y 0 likes en el momento de su creacion; no existe validacion externa de la comunidad.
- El proceso de poda modifica la arquitectura, por lo que el checkpoint no es intercambiable con pesos Qwen2.5-7B estandar.
- No hay informacion sobre idiomas soportados ni sobre el comportamiento del modelo en castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen2.5-7B/tree/d149729398750b98c0af14eb82c78cfe92750796
- Archivo de metricas de poda: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224/blob/main/pruning_metrics.json
- Archivo de trazabilidad: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224/blob/main/provenance.json
- Checksums: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/LiamCarter/Qwen2.5-7B-SliceGPT-20pct-aligned-20261224/blob/main/LICENSE
