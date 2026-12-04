# liodon-ai/Mellum2.1-12B-A2.5B-Instruct-FP8

## Resumen

Mellum2.1-12B-A2.5B-Instruct-FP8 es una cuantización en FP8 del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, publicada por Liodon AI. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE), según se deduce del sufijo A2.5B del nombre (parámetros activos), con 12.149.923.072 parámetros totales confirmados por los pesos en safetensors. La cuantización reduce el tamaño de los pesos de 24,3 GB a 12,6 GB, lo que facilita su despliegue en GPUs con menor VRAM.

El esquema de cuantización empleado es FP8_DYNAMIC mediante llm-compressor: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token en tiempo de inferencia. Este esquema no requiere dataset de calibración, por lo que los pesos cuantizados son una conversión directa de los originales, sin sesgo introducido por el conjunto de calibración. La capa lm_head se deja sin cuantizar.

Es relevante para desarrolladores que necesiten ejecutar el modelo base de JetBrains con menor huella de memoria y mayor throughput en hardware NVIDIA moderno (compute capability ≥ 8.9), manteniendo en teoría una calidad cercana al original. El modelo está pensado para inferencia con vLLM, TGI o SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura del modelo base (no confirmado en la model card) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2.5B (segun el nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinamica: pesos por canal, activaciones por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La model card de esta cuantización no detalla la arquitectura interna del modelo base, más allá de lo que sugiere su nombre: un modelo MoE con aproximadamente 12.150 millones de parámetros totales y 2.500 millones de parámetros activos por token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO, ya que esos datos pertenecen a la model card del modelo original de JetBrains, que no se incluye en la información proporcionada.

La innovación técnica de esta publicación es la cuantización FP8 con el esquema FP8_DYNAMIC de llm-compressor. Los pesos se convierten a FP8 E4M3 por canal de forma anticipada y las activaciones se cuantizan dinámicamente por token durante la inferencia, sin necesidad de calibración. La ejecución en FP8 requiere GPUs NVIDIA con compute capability ≥ 8.9 (Ada, Hopper o Blackwell); en GPUs anteriores, vLLM y TGI descomprimen el modelo para ejecutarlo, perdiendo las ventajas de velocidad y memoria.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y generación de código, presumiblemente heredados del modelo base de JetBrains (no detallado en la model card de la cuantización).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Compatible con endpoints (etiqueta endpoints_compatible) y con vLLM, TGI y SGLang.

## Casos de uso

- Despliegue de inferencia en producción con vLLM: al ocupar 12,6 GB en FP8, el modelo cabe en GPUs de 16 GB o 24 GB, lo que permite servirlo con mayor densidad de réplicas por nodo que la versión de 24,3 GB.
- Servicio conversacional de bajo coste: la cuantización FP8 reduce la memoria y aumenta el throughput en GPUs Ada/Hopper, adecuado para chatbots multi-turno donde el coste por token es crítico.
- Evaluación rápida del modelo base de JetBrains: permite probar el comportamiento de Mellum2.1 sin descargar los 24,3 GB del original, útil en entornos de investigación con recursos limitados.
- Integración en pipelines con TGI o SGLang: la model card ofrece comandos listos para ambos servidores, lo que facilita montar un endpoint HTTP compatible con clientes OpenAI.
- Prototipado en estaciones de trabajo con RTX 40-series: al requerir compute capability ≥ 8.9, una RTX 4090 (24 GB) puede ejecutar el modelo en FP8 sin descompresión.
- Benchmarking comparativo de cuantizaciones: sirve para medir la degradación de calidad frente al modelo original en tareas concretas, dado que el esquema es una conversión directa sin calibración.
- Fine-tuning o adaptación ligera: no disponible en la información proporcionada; la model card no menciona soporte de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,6 GB de pesos en FP8; con overhead de activaciones y caché KV, se recomienda al menos 16 GB de VRAM para contextos cortos y 24 GB para contextos más largos (estimación, no confirmada en la model card).
- GPU recomendadas: NVIDIA con compute capability ≥ 8.9, es decir, RTX 40-series (4090, 4080), L4, L40S, H100, H200, B100, B200, GB10.
- GPUs consumer compatibles: RTX 4090 y 4080 (Ada) ejecutan FP8 nativamente; en GPUs anteriores (Ampere, Turing) vLLM/TGI descomprimen el modelo y se pierde la ventaja de memoria y velocidad.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Mellum2.1-12B-A2.5B-Instruct-FP8`), TGI (imagen `ghcr.io/huggingface/text-generation-inference`), SGLang (`python -m sglang.launch_server`).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| liodon-ai/Mellum2.1-12B-A2.5B-Instruct-FP8 | 12,15B | 2,5B (segun nombre) | no disponible | safetensors FP8 | other |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12,15B | 2,5B (segun nombre) | no disponible | safetensors BF16 (24,3 GB) | other |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other" y se hereda del modelo base; es imprescindible revisar los términos de JetBrains antes de cualquier uso comercial.
- La model card de esta cuantización no documenta sesgos, idiomas soportados ni comportamiento en tareas específicas; esos datos deben consultarse en la model card del modelo original.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado en la información disponible.
- La cuantización FP8 puede introducir una degradación de calidad respecto al modelo BF16 original, aunque el esquema dinámico sin calibración busca minimizarla; no se han publicado evaluaciones que lo confirmen.
- En GPUs con compute capability < 8.9, el modelo se descomprime en tiempo de ejecución, lo que anula las ventajas de memoria y velocidad y puede provocar un rendimiento inferior al esperado.
- El repositorio tiene solo 23 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- No se dispone de información sobre la longitud de contexto, lo que limita la planificación de despliegues con contextos largos.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/liodon-ai/Mellum2.1-12B-A2.5B-Instruct-FP8
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- llm-compressor (herramienta de cuantización): https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
