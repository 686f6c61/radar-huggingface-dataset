# jayleaton/Qwen4-35B-A3B-EXL3

## Resumen

Qwen4-35B-A3B-EXL3 es una cuantización EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario jayleaton. El modelo base es un transformer de tipo Mixture of Experts (MoE) de Qwen, con 256 expertos enrutados por capa y activación top-8, al que se le añaden componentes poco habituales: una tabla de embeddings n-grama de gran tamaño, una capa MTP (multi-token prediction) y una torre de visión. Esta versión cuantizada reduce el peso de los shards destinados a GPU a 20,1 GB, lo que permite ejecutar un modelo de esa categoría en hardware de consumo con suficiente VRAM.

La relevancia de esta ficha es doble. Por un lado, demuestra el estado del arte en cuantización de modelos MoE con EXL3, con una pérdida de calidad medida (KL de 0,0219 frente al BF16 de referencia y un 95,85% de acuerdo top-1). Por otro, expone una limitación práctica importante: la versión actual de exllamav3 (v1.6.9) no reconoce el nombre de arquitectura `Qwen4MoeForConditionalGeneration`, por lo que el repositorio no se puede cargar tal cual sin parchear el runtime.

El modelo está pensado para inferencia local en GPU con exllamav3, no para despliegues estándar con transformers, vLLM o llama.cpp. Su licencia Apache-2.0 facilita el uso comercial, pero la madurez del ecosistema de ejecución es todavía limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con Gated DeltaNet, capa MTP y torre de visión |
| Parametros totales | 10.495.511.024 (según safetensors del repo cuantizado); el nombre del modelo base indica 35B |
| Parametros activos | No disponible (top-8 de 256 expertos enrutados por capa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3: 4,0 bpw en expertos enrutados y capa MTP; 6,0 bpw en atención, Gated DeltaNet y expertos compartidos; 8,0 bpw en `lm_head`; embeddings de token en 16 bits; tabla n-grama y torre de visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), más `model-vision.safetensors` y `ngram_embedding.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 256 expertos enrutados por capa y activación top-8, combinado con capas de atención y Gated DeltaNet. Incorpora además una capa de multi-token prediction (MTP) y una tabla de embeddings n-grama independiente, lo que sugiere un diseño orientado a mejorar la eficiencia de decodificación y el modelado de secuencias largas. La torre de visión es un componente separado en BF16.

Esta publicación no entrena el modelo: es una cuantización EXL3 del checkpoint BF16 de Qwen (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). La calibración se realizó con 250 filas de 2.048 tokens formateadas con la plantilla de chat del modelo, y los expertos enrutados se calibraron únicamente con los tokens que les fueron asignados. 23 expertos enrutados no recibieron tokens de calibración, por lo que su `down_proj` se cuantizó sin calibrar; sus `gate_proj` y `up_proj` sí se calibraron con las estadísticas de entrada de la capa. El comando de conversión fue `convert.py -b 4.0 --hq -hb 8 -mb 4 -ngb 16 -rc -cb mul1 -cr 250 -cc 2048`, ejecutado con exllamav3 1.6.4 y soporte añadido para Qwen4-MoE.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Capacidades de visión: la torre de visión en BF16 está incluida y, según el autor, describió correctamente dos imágenes de prueba, aunque la calidad de imagen no se ha medido más allá de eso.
- Predicción multi-token (MTP): la capa MTP está cuantizada a 4,0 bpw e incluida en los shards de GPU.
- Modelado n-grama: tabla de embeddings n-grama de 41,0 GB en BF16, pensada para residir en RAM de host o en NVMe con memory-mapping.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de gran VRAM: el modelo cabe en 20,1 GB de pesos en GPU, por lo que una RTX 4090 (24 GB) o una RTX 5090 pueden alojarlo, dejando margen para caché KV según contexto.
- Investigación en cuantización MoE: sirve como referencia para estudiar el impacto de cuantizar expertos enrutados a 4,0 bpw frente a atención y expertos compartidos a 6,0 bpw, con métricas KL y acuerdo top-1 publicadas.
- Evaluación de runtimes exllamav3: útil para probar el soporte de arquitecturas Qwen4-MoE y el mapeo de `Qwen4MoeForConditionalGeneration` en versiones parcheadas del runtime.
- Prototipado de asistentes multimodales: la torre de visión permite experimentar con descripción de imágenes en local, aunque con soporte experimental y sin métricas de calidad publicadas.
- Procesamiento de documentos largos con memoria externa: la tabla n-grama en RAM o NVMe permite explorar técnicas de recuperación léxica sin consumir VRAM.
- Despliegue en estaciones de trabajo con CPU y GPU combinadas: al mantener la tabla n-grama fuera de la GPU, el modelo se adapta a equipos con 24 GB de VRAM y 64 GB o más de RAM.

## Benchmarks y rendimiento

| Modelo | KL medio vs HF BF16 | Acuerdo top-1 |
|---|---|---|
| EXL3 4,08 bpw (este repo) | 0,0219 | 95,85% |
| Deriva de referencia: exllamav3 con pesos BF16 sin cuantizar | 0,0134 | 96,85% |

La comparación cubre 16.384 tokens (8 secuencias de 2.048 tokens) y solo la ruta de texto; la torre de visión y la capa MTP no se evaluaron. Parte del KL de 0,0219 corresponde a la deriva entre runtimes (0,0134), no a la cuantización.

## Requisitos de hardware

- VRAM estimada: 20,1 GB para los shards de pesos en GPU (texto y capa MTP). Hay que sumar la caché KV, que depende del contexto y no se especifica.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090 (32 GB), A100 40/80 GB, H100. En GPUs de 24 GB el margen para contexto es ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores, siempre que se mantenga la tabla n-grama fuera de la GPU.
- RAM/NVMe: la tabla n-grama ocupa 41,0 GB en BF16 y debe residir en RAM de host o en NVMe con memory-mapping; se recomiendan 64 GB de RAM o más.
- Opciones de despliegue: exclusivamente exllamav3 (versión parcheada para reconocer `Qwen4MoeForConditionalGeneration` y `qwen4_moe_vision`). No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3 (este repo) | 10,5B en safetensors del repo; nombre del base 35B | No disponible | EXL3 4,08 bpw | Apache-2.0 | Hugging Face, requiere exllamav3 parcheado |
| Qwen/Qwen4-35B-A3B (base) | 35B según nombre | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El runtime exllamav3 v1.6.9 no reconoce el nombre de arquitectura `Qwen4MoeForConditionalGeneration`; el repositorio no se carga tal cual sin modificar el runtime.
- El soporte de visión es experimental y solo se validó con dos imágenes de prueba; no hay métricas de calidad de imagen.
- 23 expertos enrutados se cuantizaron sin calibrar en su `down_proj`, lo que puede introducir degradación localizada no medida.
- Las métricas de precisión cubren solo la ruta de texto; la capa MTP y la visión no se evaluaron.
- La tabla n-grama de 41,0 GB exige RAM o NVMe adicionales y una gestión cuidadosa del memory-mapping.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de soporte en runtimes maduros limita su uso en producción.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/jayleaton/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Perfil X del autor: https://x.com/jayleaton
- Apoyo al autor: https://buymeacoffee.com/jayleaton y https://ko-fi.com/jayleaton
