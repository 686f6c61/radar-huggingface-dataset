# kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4

## Resumen

Qwen4-35B-A3B-exlr8-k2-k3-k4 es una cuantización multiancho del modelo multimodal Qwen4-35B-A3B, desarrollada por kindlingai mediante su formato propietario exlr8 v4. No se trata de un modelo nuevo entrenado desde cero, sino de una reempaquetación del modelo base de Qwen con todos los expertos enrutados almacenados en cuatro anchos de trellis independientes (k2, k3, k4 y k4.5), seleccionables en tiempo de carga. El objetivo es reducir el peso del modelo para que quepa en GPUs de consumo y estaciones compactas sin renunciar a la fidelidad del modelo original.

El modelo base es un MoE híbrido multimodal con 40 capas de decodificación, de las cuales 30 son de atención lineal Gated DeltaNet y 10 son de atención completa GQA. Cuenta con 256 expertos enrutados (top-8 activos por token), un experto compartido por capa, torre de visión de 27 capas y un drafter MTP nativo para decodificación especulativa. La ventana de contexto nativa alcanza 1.048.576 tokens.

La relevancia de esta ficha radica en que ofrece cinco manifiestos con distintos compromisos entre tamaño y calidad, desde 13,90 GB de pesos en GPU (k2) hasta 23,97 GB (k4.5), lo que permite desplegar un modelo de 35B parámetros con visión y contexto de un millón de tokens en hardware que va desde una RTX 3090 hasta una DGX Spark. El repositorio acumula más de 17.000 descargas pese a tener solo 3 likes, lo que sugiere un uso instrumental más que comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido multimodal (Gated DeltaNet + GQA, `qwen4_moe`) |
| Parametros totales | 35B (denominación del modelo base) |
| Parametros activos | 3B (top-8 de 256 expertos enrutados) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | exlr8 v4 multiancho: k2 (2,00 bpw), bit250 (2,50 bpw), k3 (3,00 bpw), k4 (4,00 bpw), k4.5 (4,50 bpw) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (manifiestos v4) y JSON (manifiestos mul1); codebooks `mul1` (FP8 E4M3) y `pmul1x-f16` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida: 40 capas de decodificación, de las cuales 30 son capas de atención lineal Gated DeltaNet y 10 son capas de atención completa GQA situadas en las posiciones 3, 7, …, 39, con 16 cabezas de atención, 2 cabezas KV, dimensión de cabeza 256 e indexadores dispersos QSA de bloque 4. Incorpora Hyper-Connections de 4 flujos con rango bajo (`hc_count=4`, `hc_lowrank=256`, `hidden_size=2048`), 256 expertos enrutados con top-8 activo por token (`moe_intermediate_size=512`) y un experto compartido con compuerta por capa. El vocabulario y el `lm_head` están desacoplados con 248.320 tokens.

La cuantización exlr8 v4 almacena los 256 expertos enrutados de las 40 capas MoE (10.240 slots) en cuatro anchos de trellis independientes, con manifiestos uniformes y un manifiesto de ancho mixto asignado por Hessiano (`bit250`). Los pesos no expertos (decodificador denso, expertos compartidos, vocabulario, torre de visión y drafter MTP) permanecen en BF16 verbatim. La tabla PLE de Layer-1 (2/3-gramas, 160.003.584 × 128 en BF16, 40,96 GB en disco) se empaqueta como binario alineado a 4 KiB que se transmite desde RAM de host o NVMe sin ocupar VRAM. Los manifiestos k4 y k4.5 incluyen 440 tensores de calibración de anulación in-place (240 de escala de expertos y 200 densos) que se aplican en carga sin coste adicional de VRAM. No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre el proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: pipeline `image-text-to-text`, con torre de visión de 27 capas en BF16 (`patch_size=16`, `spatial_merge_size=2`).
- Procesamiento de imágenes junto a texto en una única ventana de contexto de hasta 1.048.576 tokens.
- Decodificación especulativa nativa mediante drafter MTP de 1 capa de atención completa (`dense/exlr8-mtp.safetensors`).
- Razonamiento multi-paso y agentes: la arquitectura MoE con top-8 activo y el contexto largo permiten cadenas de razonamiento extensas.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: el manifiesto k2 (13,90 GB de pesos en GPU, 16,53 GB con visión y MTP) permite ejecutar el modelo en GPUs de 16-24 GiB y en Apple Silicon de 24 GB, ideal para prototipado e investigación individual.
- Inferencia de alta fidelidad en estación compacta: k4 (21,96 GB texto, 24,59 GB con visión y MTP) está pensado para RTX 5090 de 32 GiB o una DGX Spark GB10, ofreciendo la mejor relación calidad/tamaño para producción en un solo nodo.
- Análisis de documentos largos con imágenes: la ventana de 1.048.576 tokens y la torre de visión permiten procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada, sin fragmentación.
- Asistentes de código y razonamiento técnico: el MoE con 3B activos reduce el coste por token frente a un denso de 35B, adecuado para generación de código y explicaciones técnicas en pipelines de CI/CD.
- Investigación en cuantización: los cinco manifiestos con distintos bpw permiten estudiar empíricamente la degradación de calidad frente al modelo base BF16, comparando k2, bit250, k3, k4 y k4.5 sobre las mismas tareas.
- Servicio multiusuario con decodificación especulativa: el drafter MTP nativo y el contexto de 256K con 4 slots en 24 GiB (bit250) permiten atender varias conversaciones concurrentes con baja latencia en una sola GPU.
- Procesamiento de textos en inglés y chino: útil para aplicaciones bilingües de atención al cliente o extracción de información en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base BF16.

## Requisitos de hardware

- VRAM estimada (pesos en GPU, solo texto): k2 13,90 GB; bit250 15,92 GB; k3 17,93 GB; k4 21,96 GB; k4.5 23,97 GB.
- VRAM estimada (con visión y MTP): k2 16,53 GB; bit250 18,55 GB; k3 20,56 GB; k4 24,59 GB; k4.5 26,60 GB.
- Espacio en disco por variante (incluye PLE): k2 57,52 GB; bit250 67,59 GB; k3 61,55 GB; k4 65,86 GB; k4.5 67,87 GB.
- GPU recomendadas: RTX 3090 / 4090 (24 GiB) para bit250 y k3; RTX 5090 (32 GiB) y RTX PRO 6000 para k4 y k4.5; DGX Spark GB10 (128 GB) para todos los manifiestos.
- Apple Silicon: 24 GB para k2; 32-48 GB para k3; 64 GB o más para k4.
- Consumer GPU: sí, el modelo cabe en GPUs de consumo con los manifiestos k2, bit250 y k3.
- Opciones de despliegue: Tessera (`tesserax --recipe kindling:qwen4-35b-a3b serve`, versión >= v0.6.0) con recetas de `kindlingai/recipes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que bit250 permite contexto de 256K con 4 slots y `--mtp 2` en 24 GiB, y k3 permite 256K sin MTP o 128K con MTP2 en 24 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-exlr8 (este) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, formato exlr8 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1.048.576 | Apache 2.0 | Hugging Face, BF16 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente al modelo base; la cuantización a 2,00 bpw (k2) puede incrementar la degradación de calidad frente a BF16, aunque no se han publicado métricas al respecto.
- Dependencia de herramienta: los manifiestos requieren Tessera >= v0.6.0 y el formato exlr8; no son compatibles con vLLM, llama.cpp u otros runners estándar según la información disponible.
- Requisito de formato: k2, bit250 y k3 usan el codebook `mul1` (FP8 E4M3) con manifiestos JSON; k4 y k4.5 usan `pmul1x-f16` con manifiestos `.safetensors` v4. Mezclar codebooks o manifiestos provoca fallo de carga.
- La tabla PLE (40,96 GB en disco) debe transmitirse desde RAM de host o NVMe, lo que exige almacenamiento rápido y suficiente memoria de sistema.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base conserva su propia licencia; conviene verificar los términos de Qwen/Qwen4-35B-A3B.
- Sin datos de benchmarks: no es posible cuantificar la pérdida de calidad de cada manifiesto frente al modelo base.
- Soporte de tool calling y agentes no confirmado en la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/Qwen4-35B-A3B-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Tessera: https://github.com/kindlingai/tessera
- Recetas: https://github.com/kindlingai/recipes
- Formato exlr8: https://github.com/kindlingai/exlr8
- Especificación del formato: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
