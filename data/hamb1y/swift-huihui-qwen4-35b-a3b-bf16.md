# Hamb1y/Swift-Huihui-Qwen4-35B-A3B-BF16

## Resumen

Swift-Huihui-Qwen4-35B-A3B-BF16 es un checkpoint fusionado (merge) en BF16 publicado por el usuario Hamb1y en Hugging Face, construido a partir de tres modelos: el base Qwen/Qwen4-35B-A3B, el fine-tune ukisai/Swift-Qwen4-35B-A3B y la variante abliterated huihui-ai/Huihui-Qwen4-35B-A3B-abliterated. El resultado combina las capacidades del fine-tune Swift con la eliminacion de rechazos (abliteration) del modelo de huihui-ai, partiendo de la arquitectura MoE Qwen4 de 35B parametros totales y 3B activos.

El modelo conserva la arquitectura qwen4_moe del base y se distribuye en 34 shards safetensors en BF16 con un total de 56.823.261.843 parametros en los metadatos del Hub y un tamano de repositorio de 113,7 GB. La fusion se realizo en FP32 mediante proyeccion en subespacio SVD sobre los pesos de proyeccion de las capas 3 a 31 del modelo de lenguaje (self_attn.o_proj, linear_attn.out_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj), guardando el resultado en BF16.

Su relevancia es limitada y experimental: se trata de un merge de terceros con cero descargas y cero likes en el momento de la ficha, sin model card tecnica detallada ni benchmarks publicados. Es util para quien quiera evaluar el efecto combinado de un fine-tune Swift y una abliteration sobre el Qwen4-35B-A3B, pero no debe tratarse como un modelo listo para produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE transformer, segun tag del Hub) |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun el nombre del modelo; no confirmado en metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado); no se indican otras |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (34 shards, con SHA256SUMS) |

## Arquitectura y entrenamiento

El checkpoint es un merge de pesos, no un entrenamiento nuevo. Parte de Qwen/Qwen4-35B-A3B (commit c93e56b88723044caa5fb44d752795e41f7a0cc8) como referencia comun, y fusiona ukisai/Swift-Qwen4-35B-A3B (commit b4be5d497ee6c2ac312aa32f88fdfead364422e) con huihui-ai/Huihui-Qwen4-35B-A3B-abliterated (commit ab982bc91941d8fb1404683ba9e8d3baef3ebe39). La arquitectura subyacente es qwen4_moe, un transformer con mezcla de expertos segun la etiqueta del Hub; no se dispone de detalles adicionales sobre atencion lineal, numero de expertos o configuracion de capas.

La innovacion tecnica documentada es el procedimiento de merge: los pesos de proyeccion de las capas 3 a 31 del modelo de lenguaje (self_attn.o_proj, linear_attn.out_proj, mlp.shared_expert.down_proj y mlp.experts.down_proj) se fusionaron en FP32 mediante proyeccion en subespacio SVD y se guardaron en BF16. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el fine-tune Swift o en la abliteration. Tampoco se especifica el metodo exacto de abliteration aplicado por huihui-ai.

## Capacidades

- Generacion de texto y razonamiento: heredadas del base Qwen4-35B-A3B, sin documentacion especifica en este checkpoint.
- Codigo y matematicas: no disponible de forma explicita; dependera del fine-tune Swift y del base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no listados en el Hub).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Efecto de la abliteration: se espera una reduccion de rechazos en respuestas, por la herencia de huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, aunque no hay evaluacion publicada que lo cuantifique.
- Compatibilidad de tokenizer: se incluyen archivos tokenizer.json, tokenizer_config.json y chat_template.jinja en el directorio tokenizer-compat/ para compatibilidad con Hugging Face.

## Casos de uso

- Evaluacion comparativa de merges: usar el checkpoint como punto de comparacion frente a Qwen/Qwen4-35B-A3B, ukisai/Swift-Qwen4-35B-A3B y huihui-ai/Huihui-Qwen4-35B-A3B-abliterated para medir el efecto de la fusion SVD en calidad y coherencia.
- Investigacion sobre abliteration: analizar si la fusion de un modelo abliterated con un fine-tune Swift mantiene la reduccion de rechazos sin degradar el razonamiento, mediante baterias de prompts controladas.
- Generacion de texto en entornos de investigacion: servir el modelo en BF16 con vLLM o TGI en un nodo con GPU de gran memoria para experimentos de generacion abierta.
- Fine-tuning posterior: utilizar el checkpoint como base para nuevos fine-tunes, aprovechando la licencia Apache-2.0 y el formato safetensors estandar.
- Pruebas de robustez y seguridad: evaluar el comportamiento del modelo fusionado ante prompts sensibles, dado que incorpora una variante abliterated.
- Integracion en pipelines de evaluacion de modelos MoE: comparar el rendimiento de un MoE de 3B activos frente a modelos densos en tareas de generacion y razonamiento.
- Prototipado de asistentes conversacionales: usar el chat_template incluido en tokenizer-compat/ para desplegar un asistente basico en entornos de prueba, siempre con validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 113,7 GB de pesos, por lo que se necesita al menos un nodo con 140-160 GB de VRAM para cargar el modelo completo con margen para KV cache.
- GPU recomendadas: H100 de 80 GB en configuracion multi-GPU (2x H100), A100 de 80 GB en multi-GPU, o GPUs con mayor memoria como H200 o B200.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en BF16. Seria necesario cuantizar a 4 bits o menos y repartir entre varias GPUs, algo no documentado para este checkpoint.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF, no incluida en el repo). No se proporcionan recetas de despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Huihui-Qwen4-35B-A3B-BF16 | 56,8B totales / 3B activos (segun nombre) | no disponible | Apache-2.0 | Repo Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B | 35B-A3B (segun nombre) | no disponible | no disponible | Modelo base oficial |
| ukisai/Swift-Qwen4-35B-A3B | 35B-A3B (segun nombre) | no disponible | no disponible | Fine-tune de terceros |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B-A3B (segun nombre) | no disponible | no disponible | Variante abliterated de terceros |

El checkpoint fusionado no aporta mejoras documentadas frente a sus tres antecesores; su interes es experimental. No se dispone de datos de benchmarks ni de contexto para una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo abliterated, puede presentar sesgos y respuestas menos filtradas que el base.
- Riesgo de alucinacion: no evaluado en este checkpoint; el merge SVD de pesos puede introducir degradaciones no cuantificadas.
- Limitaciones de contexto o idioma: no disponibles; no se listan idiomas soportados ni longitud de contexto.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo fusionado ni sobre los derechos de los checkpoints de origen mas alla de lo indicado.
- Caveat para produccion: se trata de un merge de terceros con cero descargas y cero likes, sin model card tecnica ni evaluaciones; no es recomendable para produccion sin validacion exhaustiva propia.
- La fusion se aplico solo a las capas 3 a 31 y a proyecciones especificas; el resto de pesos proviene de los checkpoints de origen, lo que puede generar inconsistencias no medidas.
- El directorio tokenizer-compat/ es un anadido de compatibilidad; conviene verificar que el chat_template funciona correctamente con el stack de inferencia elegido.
- El numero de parametros en metadatos (56,8B) no coincide con el nombre del modelo (35B-A3B); hay que verificar la configuracion real antes de planificar hardware.

## Enlaces

- Hugging Face: https://huggingface.co/Hamb1y/Swift-Huihui-Qwen4-35B-A3B-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
