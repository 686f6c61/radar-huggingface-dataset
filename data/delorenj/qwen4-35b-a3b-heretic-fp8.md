# delorenj/Qwen4-35B-A3B-heretic-FP8

## Resumen

Qwen4-35B-A3B-heretic-FP8 es una cuantizacion en FP8 por bloques del modelo jakejb53/Qwen4-35B-A3B-heretic, que a su vez es una version "decensored" (abliterated) del Qwen4-35B-A3B de Alibaba Qwen. El autor de esta build es delorenj, que reproduce la receta de cuantizacion oficial de Qwen (block FP8 e4m3 de 128x128 sobre los expertos enrutados) aplicada a los pesos heretic en lugar de a los originales. El resultado es un checkpoint de aproximadamente 60 GB frente a los 112 GB de la version BF16, lo que permite cargarlo en una sola GPU de 96 GB.

El modelo es un transformer MoE multimodal (pipeline image-text-to-text) con 56.823.261.843 parametros totales, de los cuales 3B estan activos por token segun la nomenclatura A3B. Incorpora atencion hibrida (linear attention en parte de las capas), un shared expert en el MLP y una cabeza MTP (multi-token prediction) para decodificacion especulativa. La licencia es Apache 2.0.

Su relevancia practica es doble: por un lado ofrece una via de despliegue eficiente en memoria del Qwen4-35B-A3B (FP8 en lugar de BF16), y por otro elimina el comportamiento de rechazo del modelo original (la model card reporta 0/100 rechazos y una divergencia KL de 0.044 respecto al original). Esta orientado a entornos donde se necesita el modelo sin filtros de rechazo, con la advertencia explicita de responsabilidad de uso que acompania a este tipo de variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida (self-attention + linear attention) y shared expert |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 por bloques 128x128 (e4m3) en expertos enrutados; embedding n-gram en FP8 con escala por tensor; resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers >= 5.27 con backend FP8 fine-grained) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. La variante heretic introduce modificaciones en las capas 19 a 35 (rango de ablacion reportado), afectando a 31 tensores BF16: 17 tensores `mlp.shared_expert.down_proj.weight`, 10 tensores `linear_attn.out_proj.weight` y 4 tensores `self_attn.o_proj.weight`. La presencia de `linear_attn` confirma una arquitectura hibrida que combina atencion lineal con atencion clasica en distintas capas.

La cuantizacion FP8 de esta build reproduce bit a bit la receta oficial de Qwen/Qwen4-35B-A3B-FP8: escala calculada como `bf16(amax / 448)` almacenada en fp32 y division en bf16. El informe de construccion indica que 62.765 tensores rederivados desde los pesos heretic resultaron byte-identicos al checkpoint FP8 oficial de Qwen, lo que valida la receta y el desempaquetado de expertos fusionados. Los 31 tensores modificados por heretic se escriben sin perdida desde los pesos heretic. La cabeza MTP (1.565 tensores), ausente en la exportacion heretic porque transformers la descarta al guardar, se hereda sin cambios del checkpoint FP8 de Qwen y solo se emplea para decodificacion especulativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking controlable mediante el parametro `reasoning_effort` (valores `off`, `low`, `high`, `xhigh`).
- Procesamiento multimodal image-text-to-text (entrada de imagenes y texto).
- Mezcla de expertos con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de tamano similar.
- Decodificacion especulativa mediante la cabeza MTP heredada del checkpoint oficial.
- Comportamiento sin rechazos (0/100 refusals reportados), orientado a casos donde el modelo original declinaria responder.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: la reduccion de 112 GB a aproximadamente 60 GB permite servir el modelo en hardware como A100 80 GB (con margen limitado) o H100/H200 de 96 GB sin necesidad de sharding multi-GPU, simplificando la infraestructura.
- Investigacion sobre alineacion y rechazo: la variante heretic con 0/100 rechazos y divergencia KL de 0.044 permite estudiar como la ablacion de direcciones de activacion afecta al comportamiento del modelo manteniendo gran parte de sus capacidades originales.
- Evaluacion de robustez de filtros: util para medir la eficacia de capas de seguridad externas (guardrails, clasificadores) cuando el modelo subyacente no incorpora rechazos propios.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse en pipelines de extraccion y descripcion de contenido visual combinado con texto, siempre que el caso de uso no requiera moderacion integrada.
- Generacion de codigo y texto tecnico en entornos controlados: con 3B parametros activos y FP8, el coste por token es bajo, adecuado para tareas de generacion de alto volumen en infraestructura propia.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida permite probar tecnicas de aceleracion de inferencia sobre un modelo MoE de 35B.
- Fine-tuning o destilacion sobre una base sin rechazos: util como punto de partida para proyectos de investigacion que necesiten un modelo base permisivo con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL de 0.044 respecto al modelo original y la tasa de 0/100 rechazos del proceso heretic.

## Requisitos de hardware

- VRAM estimada: aproximadamente 60 GB para los pesos en FP8; se recomienda al menos 64-80 GB efectivos para margen de activaciones y cache KV.
- GPU recomendadas: H100 96 GB o H200 (ajuste holgado), A100 80 GB (ajuste ajustado), GPUs con 96 GB o mas para evitar offloading.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantizacion adicional o sharding; requeriria conversion a formatos de menor precision no incluidos en este repo.
- Opciones de despliegue: transformers >= 5.27 con backend FP8 fine-grained (requiere el paquete `kernels`) y vLLM (usando el comando del modelo original con `--model delorenj/Qwen4-35B-A3B-heretic-FP8` y sin `--dtype bfloat16`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Existe una demo en ZeroGPU (Hugging Face Spaces) para pruebas puntuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| delorenj/Qwen4-35B-A3B-heretic-FP8 | 56,8B totales / 3B activos | no disponible | FP8 block 128x128 | Apache 2.0 | Sin rechazos, ~60 GB |
| jakejb53/Qwen4-35B-A3B-heretic | 56,8B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar, ~112 GB |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | no disponible | FP8 block 128x128 | Apache 2.0 | Version oficial con rechazos, misma receta de cuantizacion |

## Limitaciones y advertencias

- Ausencia total de comportamiento de rechazo: el modelo respondera a practicamente cualquier peticion, lo que traslada toda la responsabilidad de moderacion al despliegue. La model card lo advierte explicitamente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser una ablacion del modelo original, puede degradar ligeramente la coherencia en tareas sensibles a la alineacion.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue sin evaluacion propia.
- Longitud de contexto no disponible: imprescindible verificarla antes de disenar pipelines con documentos largos.
- La cabeza MTP proviene del checkpoint oficial de Qwen, no de los pesos heretic; su comportamiento con la version ablacionada no ha sido validado de forma independiente.
- El ajuste en A100 80 GB es ajustado; conviene medir el consumo real de activaciones y cache KV antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del contenido generado puede incumplir politicas de plataformas o normativa aplicable; se recomienda auditoria previa.
- Modelo con muy pocas descargas (4) y sin likes en el momento de la consulta: no hay validacion comunitaria amplia de su calidad o estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delorenj/Qwen4-35B-A3B-heretic-FP8
- Modelo base heretic: https://huggingface.co/jakejb53/Qwen4-35B-A3B-heretic
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Demo en ZeroGPU: https://huggingface.co/spaces/delorenj/Qwen4-35B-A3B-heretic
- Proyecto Heretic: https://heretic-project.org
- Procesador: https://huggingface.co/huggingface/Qwen4-35B-A3B-processor
