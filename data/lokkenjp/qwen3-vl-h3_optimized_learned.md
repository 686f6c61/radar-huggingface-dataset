# LokkenJP/Qwen3-VL-H3_optimized_learned

## Resumen

Qwen3-VL-H3_optimized_learned es un text encoder cuantizado derivado del encoder Qwen3-VL de 32B que Comfy-Org distribuye para MiniMax H3, un modelo de generacion de video. Lo publica el usuario LokkenJP como componentes de acondicionamiento (conditioning) para flujos de ComfyUI, no como un modelo conversacional autonomo. El autor ha ajustado ("fitted") las 350 proyecciones del bloque de lenguaje sobre activaciones de tokens capturadas, con el objetivo de reproducir las salidas del encoder BF16 original tras cuantizarlo.

Se ofrecen tres niveles de precision en formato safetensors: Micro (13,10 GB, con proyecciones W3 a W6 e INT8 en ocho matrices del vision merger), Compact (17,15 GB, W4/W6 en lenguaje e INT8 en la tabla de embeddings) y HQ (22,25 GB, W6/INT8 en lenguaje). Todos mantienen la torre de vision en BF16. La relevancia actual reside en que permiten ejecutar el acondicionamiento de H3 en GPUs con menos VRAM que el encoder BF16 completo, manteniendo una fidelidad medida frente a la referencia.

El repositorio ocupa 139,1 GB en total y acumula 12.187 descargas y 14 likes en el momento de la consulta. La licencia es la MiniMax-H3 Community License Agreement, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen3-VL (torre de vision + bloque de lenguaje), adaptado como text encoder de MiniMax H3 |
| Parametros totales | 32B (segun el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8, W4A8, W5A8, W6A8, INT8, ConvRot, activation-aware; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (tres variantes: Micro 13,10 GB, Compact 17,15 GB, HQ 22,25 GB) |

## Arquitectura y entrenamiento

El modelo parte del encoder Qwen3-VL de 32B especifico para H3 distribuido por Comfy-Org en BF16 (`qwen3vl_32b_minimax_h3_bf16.safetensors`). Sobre esa base, el autor aplica cuantizacion activation-aware con esquemas ConvRot e INT8, y ajusta las 350 proyecciones del bloque de lenguaje sobre activaciones de tokens capturadas para minimizar la deriva respecto al BF16 original. La torre de vision se mantiene en BF16 en las tres variantes.

No se documentan en la informacion disponible datos de entrenamiento (numero de tokens, composicion del dataset) ni procesos de RLHF o DPO, ya que se trata de un proceso de cuantizacion y ajuste post-entrenamiento, no de un entrenamiento desde cero. La innovacion tecnica destacable es el ajuste ("learned") de las proyecciones cuantizadas para preservar la precision del acondicionamiento aguas abajo, medido tanto a la salida de Qwen como tras la proyeccion BF16 de H3, el token refiner y la normalizacion final.

## Capacidades

- Generacion de embeddings de texto y vision para acondicionar el transformer de MiniMax H3 en ComfyUI.
- Procesamiento de prompts de texto e imagenes de referencia (torre de vision en BF16).
- Soporte de prompts simples, de continuacion y largos segun los flujos de trabajo de ejemplo.
- Compatibilidad con el transformer ErosMax y otros transformers H3 que acepten el mismo encoder Qwen3-VL de MiniMax.
- Mezcla libre de niveles de precision (Micro, Compact, HQ) dentro de un mismo flujo.
- No incluye transformer de video ni interfaz de chat: es un componente de acondicionamiento.
- No se documentan capacidades de tool calling, agentes o modo de razonamiento, al no ser un modelo conversacional.

## Casos de uso

- Generacion de video en ComfyUI con presupuesto de VRAM reducido: usar Micro (13,10 GB) permite cargar el encoder junto al transformer de difusion en GPUs de 24 GB, dejando margen para el resto del grafo.
- Flujos de trabajo con prompts complejos y multiples referencias: HQ (22,25 GB) ofrece el mejor ajuste medio al BF16 y se recomienda para prompts detallados con varias imagenes de referencia.
- Uso general en produccion de video: Compact (17,15 GB) equilibra fidelidad y memoria, siendo la opcion por defecto en los flujos Simple, Continuation y Long.
- Pipelines de generacion de video con continuidad: el encoder procesa prompts de continuacion para mantener coherencia entre clips encadenados en H3.
- Despliegue en entornos con presupuesto de memoria ajustado: Micro con W3A8/W5A8 en ComfyUI 0.46.0 nightly y Comfy Kitchen 0.2.42 o superior.
- Verificacion de integridad en produccion: los ficheros SHA-256 y los mapas de cuantizacion JSON permiten validar los pesos antes de desplegarlos en un pipeline automatizado.
- Investigacion sobre cuantizacion activation-aware: el desglose capa por capa y las mediciones de error L2 relativo sirven como referencia para estudiar la deriva de acondicionamiento en modelos de difusion de video.

## Benchmarks y rendimiento

El autor publica mediciones de precision de acondicionamiento sobre 40 prompts solo de texto, comparando cada encoder frente al BF16 completo a la salida de Qwen y tras la proyeccion BF16 de H3, el token refiner y la normalizacion final, usando error L2 relativo (menor es mejor). Los valores numericos concretos no estan incluidos en la informacion disponible; solo se indica cualitativamente que HQ se acerca mas al BF16 en prompts complejos con varias referencias y que todos los niveles funcionaron bien con prompts simples.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la longitud del prompt, las referencias y el offloading; como referencia, los pesos ocupan 13,10 GB (Micro), 17,15 GB (Compact) y 22,25 GB (HQ) en disco.
- GPU recomendadas: no se especifican modelos concretos; por tamano de pesos, HQ encaja en GPUs de 24 GB o superiores con margen limitado, Compact en 24 GB, y Micro en GPUs de 16-24 GB segun el resto del grafo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (por ejemplo, RTX 3090/4090) con la variante Compact o Micro y gestion cuidadosa del offloading.
- Opciones de despliegue: ComfyUI con Comfy Kitchen; Micro requiere W3A8 y W5A8 y ComfyUI 0.46.0 nightly con Comfy Kitchen 0.2.42 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-H3 Micro (este repo) | 32B | no disponible | safetensors, 13,10 GB | MiniMax-H3 Community | W3-W6, INT8 en vision merger |
| Qwen3-VL-H3 Compact (este repo) | 32B | no disponible | safetensors, 17,15 GB | MiniMax-H3 Community | W4/W6, INT8 en embeddings |
| Qwen3-VL-H3 HQ (este repo) | 32B | no disponible | safetensors, 22,25 GB | MiniMax-H3 Community | W6/INT8, mayor fidelidad al BF16 |
| Encoder BF16 de Comfy-Org | 32B | no disponible | safetensors BF16 | MiniMax-H3 Community | Referencia de precision, mayor consumo de memoria |
| Cuantizaciones nativas del autor (v1) | 32B | no disponible | safetensors | MiniMax-H3 Community | No aprendidas, mapas de precision distintos |
| INT8 ConvRot / NVFP4 AWQ de Comfy-Org | 32B | no disponible | safetensors | MiniMax-H3 Community | Distribuidas por Comfy-Org |
| INT4 ConvRot de la comunidad | 32B | no disponible | safetensors | no disponible | Alternativa comunitaria |

## Limitaciones y advertencias

- Es un componente de acondicionamiento para H3, no un modelo de chat ni un generador de video; no debe usarse como modelo conversacional.
- La cuantizacion introduce deriva respecto al BF16; el autor solo ha medido la precision con prompts de texto, no con imagenes de referencia.
- La observacion de que HQ es mas preciso en prompts complejos es cualitativa, no una medicion sistematica.
- Requiere versiones concretas de ComfyUI y Comfy Kitchen para los formatos W3A8/W5A8 (Micro); versiones antiguas pueden no cargar los pesos.
- La licencia MiniMax-H3 Community License Agreement impone restricciones que deben revisarse antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de esta cuantizacion.
- El repositorio completo ocupa 139,1 GB; descargar solo el safetensors necesario y los ficheros de verificacion opcionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned
- Modelo base: https://huggingface.co/Comfy-Org/MiniMax-H3
- Encoder BF16 de referencia: https://huggingface.co/Comfy-Org/MiniMax-H3/blob/912b6e38b2092ec4d2e86d24183e0d59ea059d48/text_encoders/qwen3vl_32b_minimax_h3_bf16.safetensors
- Transformer ErosMax H3: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned
- Flujos de ejemplo ComfyUI: https://huggingface.co/LokkenJP/TenEros_Max_optimized_learned#sample-workflows
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Vision tecnica: ./QWEN3VL_H3_V2B_TECHNICAL_OVERVIEW.md (en el repositorio)
- Pesos Compact: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/resolve/main/qwen3vl_32b_minimax_h3_learned_compact_w4w6int8_v2b.safetensors
- Pesos HQ: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/resolve/main/qwen3vl_32b_minimax_h3_learned_hq_w6int8_v2b.safetensors
- Pesos Micro: https://huggingface.co/LokkenJP/Qwen3-VL-H3_optimized_learned/resolve/main/qwen3vl_32b_minimax_h3_learned_micro_w3w4w5_v2b.safetensors
