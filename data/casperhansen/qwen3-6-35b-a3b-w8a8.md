# casperhansen/Qwen3.6-35B-A3B-W8A8

## Resumen

Qwen3.6-35B-A3B-W8A8 es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario casperhansen. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de arquitectura MoE (mixture of experts) con 35.951.822.704 parametros totales y 3.000 millones de parametros activos por token (indicado por el sufijo A3B), disenado para tareas de texto e imagen a texto (pipeline image-text-to-text).

Esta version concreta aplica cuantizacion W8A8: pesos en INT8 con una escala simetrica bfloat16 por canal de salida y activaciones dinamicas INT8 por token, todo en el formato estandar `int-quantized` de compressed-tensors. El objetivo es reducir el espacio en disco y la memoria necesaria para inferencia manteniendo una fidelidad alta respecto al modelo de referencia en FP8, lo que la hace relevante para despliegues en vLLM con GPUs de capacidad media.

El repositorio ocupa 38,4 GB y se publico el 10 de diciembre de 2026 bajo licencia Apache 2.0, la misma que el modelo base. Al ser una cuantizacion derivada, hereda las capacidades del modelo original (razonamiento, codigo, matematicas, vision y modo thinking) y anade la ventaja de un formato de pesos listo para servir sin kernels personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con atencion completa y atencion lineal, mas codificador visual |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3.000 millones (aproximado, segun sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos INT8 por canal (simetrico) y activaciones INT8 dinamicas por token; modulos no cuantizados en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors `int-quantized` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina atencion completa con atencion lineal, e incorpora un codificador visual para entrada de imagenes. Cada capa contiene 256 expertos enrutados mas un experto compartido; el enrutador (`mlp.gate`) y la compuerta del experto compartido (`mlp.shared_expert_gate`) permanecen en bfloat16. Tambien incluye una capa MTP (multi-token prediction), que en esta cuantizacion se mantiene sin cuantizar.

La cuantizacion afecta a 30.970 capas lineales del decodificador: proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), de atencion lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`), del MLP del experto compartido y del MLP de los 256 expertos enrutados (`gate_proj`, `up_proj`, `down_proj`). Quedan en bfloat16 `embed_tokens`, `lm_head`, routers, `in_proj_a`/`in_proj_b`, `conv1d`, normas, `A_log`, `dt_bias`, la capa MTP y el codificador visual; las queries de atencion y la cache KV tambien se mantienen en bfloat16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo thinking (etiquetas think) activable o desactivable en la plantilla de chat.
- Codigo y matematicas: la evaluacion de calidad cubre matematicas, programacion, programacion competitiva, ingenieria de software e instrucciones.
- Vision: pipeline image-text-to-text con codificador visual integrado, apto para tareas que combinan imagen y texto.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la informacion disponible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Inferencia en vLLM con formato compressed-tensors sin kernels personalizados.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de matematicas paso a paso activando el modo thinking, util para tutoria o generacion de soluciones verificables.
- Generacion de codigo en produccion: con soporte de tool calling heredado, puede integrarse en pipelines de CI/CD para revision de parches, generacion de tests o explicacion de errores.
- Programacion competitiva y algoritmia: su evaluacion incluye programacion competitiva, lo que lo hace adecuado para generar soluciones optimizadas y analizar complejidad.
- Ingenieria de software asistida: analisis de repositorios, refactorizacion y respuesta a preguntas sobre codigo en conversaciones multi-turno.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con texto.
- Asistentes conversacionales con contexto largo: su naturaleza MoE con 3.000 millones de parametros activos reduce el coste por token en despliegues de chat con muchas peticiones concurrentes.
- Despliegue en infraestructura con VRAM limitada: la cuantizacion W8A8 reduce el peso en memoria frente a bfloat16, permitiendo servir el modelo en GPUs de gama alta de consumo o profesionales.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), pero si una evaluacion de fidelidad de la cuantizacion frente a la version FP8 del modelo base, con 448 respuestas de referencia y 1.011.564 tokens generados:

| Modelo | EAR [IC 95%] | Likelihood kept [IC 95%] |
|---|---:|---:|
| FP8 (referencia, ruido entre ejecuciones) | 99,85% [99,82; 99,88] | 100,00% [100,00; 100,00] |
| Qwen3.6-35B-A3B-W8A8 | 97,66% [97,52; 97,79] | 99,78% [99,75; 99,81] |

EAR (Expected Acceptance Rate) mide la superposicion media de probabilidad por token sobre los 64 tokens mas probables de la referencia; likelihood kept es el cociente de perplejidad entre la referencia y la cuantizacion sobre los tokens generados. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 38,4 GB, por lo que la inferencia en W8A8 requiere aproximadamente 40 GB solo para pesos, mas cache KV y overhead del runtime.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB; en GPUs de 48 GB puede quedar poco margen para contexto largo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading a CPU o sin reducir drasticamente el contexto; no se recomienda para estas tarjetas en produccion.
- Despliegue: vLLM es la opcion documentada y soporta el formato compressed-tensors directamente; no se mencionan llama.cpp, Ollama ni TGI para este formato W8A8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-W8A8 | 35,95 B totales / 3 B activos | no disponible | W8A8 INT8 | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen3.6-35B-A3B-FP8 | 35,95 B totales / 3 B activos | no disponible | FP8 | Apache 2.0 | Hugging Face (referencia de calidad) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95 B totales / 3 B activos | no disponible | bfloat16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas frente a otras familias. La W8A8 ofrece mayor compresion que la FP8 a costa de una perdida de fidelidad medida del 2,19% en EAR y del 0,22% en likelihood kept.

## Limitaciones y advertencias

- Perdida de fidelidad respecto al modelo base: EAR del 97,66% frente a FP8 implica que aproximadamente 1 de cada 43 tokens puede diferir en la distribucion de referencia.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas soportados no documentados en el repositorio; conviene validar el comportamiento multilingue antes de produccion.
- Longitud de contexto no especificada; planificar el despliegue con margen de VRAM para la cache KV en bfloat16.
- El codificador visual y la capa MTP permanecen en bfloat16, por lo que no se benefician de la reduccion de memoria de la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion derivada conviene revisar los terminos del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni garantias de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/casperhansen/Qwen3.6-35B-A3B-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Referencia de calidad FP8: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Paper EAR: https://arxiv.org/abs/2605.02404
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
