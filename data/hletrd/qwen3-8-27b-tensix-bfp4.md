# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen
hletrd/Qwen3.8-27B-Tensix-BFP4 es un empaquetado de pesos cuantizados en formato block-floating-point (BFP4 y BFP8) del modelo Qwen/Qwen3.8-27B, publicado por el usuario hletrd en Hugging Face para su despliegue sobre NPUs de Tenstorrent (arquitecturas Wormhole y Blackhole). El propósito del repositorio no es entrenar un modelo nuevo, sino ofrecer pesos ya empaquetados en el layout nativo de Tensix, de modo que puedan cargarse directamente con el runtime tensix-runner sin conversión previa.

El modelo base Qwen3.8-27B es un modelo causal denso de 27.000 millones de parámetros con codificador de visión nativo, orientado a razonamiento, generación de código, tareas agénticas de largo horizonte y comprensión de imagen y vídeo. Incorpora una arquitectura híbrida con capas Gated DeltaNet alternadas con capas de atención con compuerta (Gated Attention), y control flexible del modo de razonamiento mediante las etiquetas think.

El repositorio ocupa 47,9 GB e incluye dos variantes empaquetadas: bfp4-packed (19,414 GB, KL medio 0,02894 frente al modelo original) y bfp8-packed (32,770 GB, KL medio 0,00074). La cuantización reduce el peso en memoria para poder ejecutar el modelo en una TT-QuietBox 2 con uno, dos o cuatro chips Blackhole p300c.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con codificador de visión; 64 capas con layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 27B (modelo base); el tamaño del repositorio es 47,9 GB |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BFP4 (bfloat4_b y bfloat8_b) y BFP8 (bfloat8_b) en formato block-floating-point |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados (bfp4-packed y bfp8-packed), con opción de desempaquetado a bf16 |
| Dimensión oculta | 5120 |
| Embeddings de tokens | 248.320 (con relleno) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base es un modelo de lenguaje causal de 27B con codificador de visión. Su diseño híbrido alterna bloques de Gated DeltaNet (mecanismo de atención lineal recurrente) con bloques de Gated Attention en un esquema repetido 16 veces, cada uno seguido de una FFN. El modelo procedure de descargas oficial indica que es un modelo preentrenado y postentrenado, con un proceso de entrenamiento que el autor del repositorio no detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible).

Sobre el modelo base, este repositorio ha aplicado una cuantización block-floating-point orientada al hardware Tensix de Tenstorrent, cuyos formatos nativos bfloat4_b y bfloat8_b no son estándar en GPUs convencionales. En bfp4-packed, las matrices de atención, DeltaNet y MLP se almacenan en bfloat4_b, la LM head en bfloat8_b y el resto en bf16; en bfp8-packed, atención, DeltaNet y MLP usan bfloat8_b y el resto bf16. La pérdida de fidelidad se cuantifica mediante entropía cruzada media (KL): 0,02894 para BFP4 y 0,00074 para BFP8.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento activado por defecto y desactivable por petición.
- Ajuste de profundidad de razonamiento mediante el parámetro `reasoning_effort`.
- Retención de contexto de razonamiento entre mensajes históricos mediante `preserve_thinking`.
- Comprensión de imagen y vídeo nativa, incluyendo diagramas STEM, documentos y vídeo de hasta una hora.
- Ejecución agéntica autónoma: planificación, uso de herramientas y procesamiento de retroalimentación del entorno.
- Generación de código y tareas de trabajo profesional e investigación (según los highlights de Qwen3.8).
- Compatibilidad con harnesses y herramientas de desarrollo populares, y con frameworks de inferencia estándar (Transformers, vLLM, SGLang, TokenSpeed) para el modelo base.
- En este repositorio concreto, soporte de inferencia en NPUs Tenstorrent Blackhole mediante tensix-runner v0.2.0 o superior, incluyendo entradas de texto e imagen (`--image`).

## Casos de uso
- Inferencia en NPU Tenstorrent sin GPU: cargar bfp4-packed con tensix-runner en una TT-QuietBox 2 (1, 2 o 4 chips Blackhole) permite obtener hasta 51,56 tok/s en tg128 y 2.231 PP tokens/s en pp512 con 4 chips, evitando la dependencia de GPUs NVIDIA.
- Investigación de cuantización block-floating-point: el repositorio complementa al proyecto tensix-bfp-gptq, que permite desempaquetar los pesos a bf16 para comparar la fidelidad frente al modelo original.
- Despliegue en entornos con límite de potencia: la configuración de 4 chips Blackhole consume 231,6 W (BFP4) en generación a batch 1, con una eficiencia de 4,781 J/tok, lo que puede interesar en entornos con presupuesto energético estricto.
- Evaluación de modelos en hardware alternativo: el repo incluye verificaciones de coincidencia codiciosa (32/32 en 1 y 2 chips, PCC por capa ≥ 0,999978) útiles para validar portabilidades en un lab de arquitecturas.
- Aplicaciones de visión-lenguaje en el borde: el modelo base soporta comprensión de imágenes y vídeo (documentos, diagramas STEM, vídeo largo), adecuado en un escenario donde el NPU ejecute análisis de documentos en local sin depender de servicios externos.
- Prototipado de agentes con razonamiento controlable: el control de `reasoning_effort` y `preserve_thinking` permite ajustar coste y latencia en flujos agénticos multietapa sobre hardware Blackhole.

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa 180 W, batch 1, decodificación trazada simple sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| bfp4-packed | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| bfp4-packed | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| bfp8-packed | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Fidelidad frente al modelo base: KL media 0,02894 (BFP4) y 0,00074 (BFP8). Coincidencia greedy de 32 tokens en 1 y 2 chips: 32/32, con PCC por capa ≥ 0,999978. No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM: no aplica directamente; el destino es la NPU Tensix de Tenstorrent. El tamaño empaquetado es 19,414 GB (bfp4-packed) y 32,770 GB (bfp8-packed).
- GPU recomendadas: no disponible en la información proporcionada; no hay tabla de VRAM para GPU NVIDIA/AMD.
- GPU de consumo: no disponible.
- Plataformas de despliegue: Tenstorrent Blackhole (TT-QuietBox 2 con 1, 2 o 4 chips p300c) mediante tensix-runner y tensix-kernels, sobre TT-NN 0.83.0. Para el modelo base sin empaquetar, la model card de Qwen indica compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia/throughput: pp512 entre 1.007,73 y 2.231,02 tok/s y tg128 entre 21,26 y 51,56 tok/s según número de chips y formato (ver tabla). Consumo: 77,8 a 252,9 W.
- Inferencia con imagen: disponible con tensix-runner v0.2.0 o superior en Blackhole (`--image`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | No disponible | Apache 2.0 | pesos en Transformers HF |
| hletrd/Qwen3.8-27B-Tensix-BFP4 | 27B (cuantizado) | No disponible | Apache 2.0 | safetensors empaquetados Tensix, 19,414 GB |
| hletrd/Qwen3.8-27B-Tensix-BFP8 | 27B (cuantizado) | No disponible | Apache 2.0 | safetensors empaquetados Tensix, 32,770 GB |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Este repositorio contiene pesos específicos para el layout y formatos numéricos de Tenstorrent Tensix (bfloat4_b, bfloat8_b); no son cargables en vLLM, llama.cpp ni Ollama sin el proceso de desempaquetado a bf16 mediante tensix-bfp-gptq.
- La cuantización BFP4 introduce una pérdida no despreciable: KL media 0,02894 frente a 0,00074 del BFP8, lo que puede degradar la calidad en tareas sensibles.
- Los datos de rendimiento corresponden a Blackhole p300c con límite de placa de 180 W y batch 1; no hay datos para otras configuraciones u otros modelos de placa.
- El modelo base es un modelo de lenguaje, por lo que puede alucinar y arrastrar sesgos propios del entrenamiento; esas características se heredan en la versión cuantizada.
- Licencia Apache 2.0, sin restricciones comerciales adicionales conocidas; las modificaciones están documentadas en el archivo NOTICE.
- El repositorio es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc. Las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Número de descargas bajo (41) y cero likes en el momento de la consulta; la madurez del soporte comunitario es limitada.
- El soporte de imagen requiere tensix-runner v0.2.0 o superior en Blackhole.
- No se dispone de información sobre idiomas soportados por el modelo base en esta ficha.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecución en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- Runner de Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels de Tensix: https://github.com/XylolabsInc/tensix-kernels
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
