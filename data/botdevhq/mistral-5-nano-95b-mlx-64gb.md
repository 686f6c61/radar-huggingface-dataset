# botdevhq/Mistral-5-Nano-95B-MLX-64GB

## Resumen

Mistral-5-Nano-95B-MLX-64GB es una cuantización comunitaria del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de lenguaje de tipo MoE (mixture of experts) desarrollado conjuntamente por Mistral AI y NVIDIA en el marco de la Nemotron Coalition. La versión publicada por botdevhq aplica una compresión de dos niveles (BG4v3, trellis quantization) sobre los 28 bancos de expertos MoE, manteniendo intactos los 512/512 expertos enrutados y la cabeza especulativa MTP nativa de 3 pasos, con el objetivo de reducir el peso total de 57,6 GiB a 42,0 GiB para que el modelo pueda ejecutarse íntegramente en RAM en Macs Apple Silicon de 64 GB sin offloading a SSD.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de ~95B parámetros totales con ~7B activos puede servirse en hardware de consumo (un Mac mini M4 Pro de 64 GB) con una divergencia KL de 0,0484 respecto a la versión sin pérdida y una tasa de acierto Top-1 del 88,34%. El modelo está orientado a generación de texto multilingüe (más de 50 idiomas) y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDP linear y cabeza especulativa MTP de 3 pasos |
| Parametros totales | 95B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | ~7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (se mencionan pruebas con prompts de 129K tokens) |
| Tipos de cuantizacion | BG4v3 (trellis de 2 niveles: 3,0/3,0 bits por peso en 384 expertos calientes por capa y 2,0/2,0 bits por peso en 128 expertos fríos); tensores no enrutados en MXFP8 nativo |
| Idiomas soportados | Más de 50: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 28 bancos de expertos enrutados, cada uno con 512 expertos (384 de alto tráfico y 128 fríos en esta cuantización). Incluye una columna vertebral de atención MXFP8, atención linear GDP, embeddings y cabeza de salida no atados, routers y una cabeza especulativa MTP (multi-token prediction) nativa de 3 pasos. La cuantización BG4v3 comprime los bancos de expertos mediante trellis quantization de dos niveles, dejando el resto de tensores en precisión nativa. Los 512/512 expertos se conservan sin poda.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base fue preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition.

## Capacidades

- Generación de texto multilingüe en más de 50 idiomas.
- Razonamiento y resolución de tareas de código y matemáticas (se menciona una suite de 12 tareas de coding, reasoning y tool use con 10/12 y 11/12 de acierto).
- Soporte de tool calling y function calling (verificado en pruebas en vivo según la model card).
- Capacidades de agentes y razonamiento multi-paso.
- Decodificación especulativa nativa mediante cabeza MTP de 3 pasos, con aceleración de 1,20x a 1,67x en M4 Pro y 1,34x en M5 Ultra.
- Capacidad de visión mencionada en el modelo base (torre Pixtral de 3,11 GiB), aunque esta versión de texto la omite al arrancar.
- Modo de esfuerzo configurable (high/low) según las pruebas de la model card.

## Casos de uso

- Asistente de código en local para desarrolladores en Mac: el modelo puede ejecutarse íntegramente en RAM en un Mac de 64 GB con 28-36 tok/s en decodificación individual, lo que permite autocompletado de código y generación de funciones sin conexión a la nube.
- Atención al cliente multilingüe: con más de 50 idiomas soportados y ventana de contexto larga (se han verificado pruebas con 129K tokens), el modelo puede gestionar conversaciones multi-turno en varios idiomas en una sola instancia.
- Agentes autónomos con tool calling: la model card verifica soporte de tool calling y razonamiento multi-paso, adecuado para pipelines de agentes que consultan APIs o ejecutan acciones.
- Procesamiento de documentos largos en local: las pruebas de NIAH (planted-fact) con 4K, 32K y 129K tokens indican capacidad para extraer información de documentos extensos sin salir del equipo.
- Prototipado de investigación en IA: al ser un modelo MoE de ~95B con ~7B activos y licencia open weight, es útil para experimentar con arquitecturas MoE y técnicas de cuantización en hardware de consumo.
- Servicio de inferencia multiusuario en Mac: la model card reporta 46,7 tok/s con 4 chats concurrentes en M4 Pro y 234,1 tok/s con 8 chats en M5 Ultra, lo que permite servir a un pequeño equipo desde un solo equipo.
- Evaluación de cuantizaciones: la ficha y los datos de KL divergence y flips confiables sirven como referencia para estudiar el impacto de la compresión BG4v3 frente a la versión lossless.

## Benchmarks y rendimiento

| Benchmark / métrica | Resultado |
|---|---|
| KL divergence vs Lossless (lower bound) | 0,0484 |
| Total variation vs Lossless (lower bound) | 0,0772 |
| Top-1 match vs Lossless | 88,34% |
| Top-5 match vs Lossless | 99,45% |
| Confident token flips (p >= 0,90) | 1/518 (0,19%) |
| Suite de 12 tareas coding/reasoning/tool (high effort) | 10/12 (83,3%) |
| Suite de 12 tareas coding/reasoning/tool (low effort) | 11/12 (91,7%) |
| Throughput solo MTP en M4 Pro | 28,1 a 36,0 tok/s |
| Throughput 4 chats concurrentes en M4 Pro | 46,7 tok/s |
| Throughput solo Python MTP en M5 Ultra | 101,7 tok/s |
| Throughput 8 chats concurrentes en M5 Ultra | 234,1 tok/s |
| Prefill en M4 Pro | ~90 tok/s (prompt de 36K tokens ~6,7 min) |
| Prefill en M5 Ultra | 4.181 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones propias del autor de la cuantización frente a su versión lossless.

## Requisitos de hardware

- VRAM/RAM estimada: 42,0 GiB de tensores totales (38,88 GiB de pesos de texto y MTP si se omite la torre de visión). En M4 Pro de 64 GB, la memoria wired tras la carga fue de 40,4 GiB y el pico de 42,1 GiB.
- GPU recomendadas: Apple Silicon con memoria unificada; verificado en Mac mini M4 Pro de 64 GB y Mac M5 Ultra de 256 GB. No hay datos de GPUs NVIDIA en la información proporcionada.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 64 GB o más; no hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: botdevhq/mlx-serve (v26.12.4-botdev.6), librería MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,1-36,0 tok/s solo con MTP en M4 Pro; 46,7 tok/s con 4 chats; 101,7 tok/s en M5 Ultra; prefill de ~90 tok/s en M4 Pro (sin tiling) y 4.181 tok/s en M5 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-MLX-64GB (BG4v3) | ~95B totales / ~7B activos | No disponible | KL 0,0484 vs Lossless; 10-11/12 en suite de 12 tareas | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) |
| Mistral-5-Nano-95B-MLX-Lossless | ~95B totales / ~7B activos | No disponible | Referencia sin pérdida | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) |
| Mistral-5-Nano-95B-MLX-48GB (BG4v3) | ~95B totales / ~7B activos | No disponible | KL 0,1665; 79,16% Top-1; 18/518 flips | mistral-5-ecosystem-open-weight-license | Hugging Face (botdevhq) |

No se dispone de comparativas con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de calidad (KL divergence y flips) es in-sample: los 384 expertos de alto tier se seleccionaron con conteos de routing del mismo corpus de 64 documentos usado para la medición, por lo que los números pueden ser optimistas.
- El prefill en chips M1 a M4 está sin tiling y rinde ~90 tok/s en M4 Pro, lo que implica latencias altas para prompts largos (un prompt de 36K tokens tarda ~6,7 minutos).
- La torre de visión (Pixtral, 3,11 GiB) se omite al arrancar en modo texto; no hay datos sobre el rendimiento con visión activada en esta cuantización.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer restricciones para uso comercial; es necesario revisar el archivo LICENSE.md.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks estándar (MMLU, HumanEval, GSM8K) no se han publicado.
- El modelo está orientado a Apple Silicon y MLX; no hay soporte documentado para CUDA, vLLM o llama.cpp en esta versión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-64GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Versión lossless: https://huggingface.co/botdevhq/Mistral-5-Nano-95B-MLX-Lossless
- Repositorio de inferencia: https://github.com/botdevhq/mlx-serve
- Guía de configuración: https://bot.dev/local
