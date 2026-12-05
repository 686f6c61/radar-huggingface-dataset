# 0xSero/Qwen4-35B-A3B-EXL3-MCG3

## Resumen

Qwen4-35B-A3B-EXL3-MCG3 es una cuantización de 3 bits del modelo Qwen/Qwen4-35B-A3B (35B parámetros totales, 3B activos), un transformer de mezcla de expertos (MoE) multimodal desarrollado por Alibaba Qwen. La cuantización la firma 0xSero y utiliza el formato EXL3 de ExLlamaV3, un esquema de cuantización con codebook trellis orientado a la inferencia eficiente en GPU. El objetivo es reducir los 113,6 GB del checkpoint BF16 original a 19,2 GB de pesos cuantizados, manteniendo el resto de componentes (atención, routers, expertos compartidos, embeddings, LM head, torre de visión, capa MTP y tabla n-gram) en precisión original.

La particularidad de esta receta es que solo se cuantizan los expertos enrutados del MoE (31.488 capas lineales en 40 capas de texto más la capa MTP), a 3,0 bpw uniformes con codebook mcg, mientras que el resto se conserva en 16 bits. Adicionalmente, la tabla n-gram (41,0 GB) se mantiene byte a byte en BF16 y se puede transmitir desde NVMe en tiempo de ejecución, lo que permite cargar el modelo en GPUs de 24 GB. El checkpoint se declara como intermedio: carga y genera texto coherente, pero el despliegue objetivo (RTX 3090 de 24 GB con 500K de contexto, visión y MTP activos) aún no se ha validado.

El modelo es relevante porque demuestra una vía práctica para ejecutar un MoE multimodal de 35B en hardware de consumo, con métricas de fidelidad medidas frente al original (KLD medio de 0,0229 nats y 95,26% de acuerdo top-1). La licencia Apache-2.0 heredada facilita su uso comercial, aunque el estado "work in progress" y los problemas conocidos (fallo en prefill de 500K tokens) aconsejan cautela en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-MoE), con torre de visión y capa MTP (multi-token prediction) |
| Parametros totales | 9.596.643.987 (según safetensors del repo cuantizado); el modelo base declara 35B totales y 3B activos |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Objetivo de despliegue 500.224 tokens (no validado); el ejemplo de ejecución usa caché de 8.192 tokens |
| Tipos de cuantizacion | EXL3 trellis con codebook mcg a 3,0 bpw uniforme solo en expertos enrutados; resto en BF16/FP16; tabla n-gram en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), con `quantization_config.json` e índice; requiere exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incluye una torre de visión (pipeline image-text-to-text), una capa MTP para decodificación especulativa y una tabla de embeddings n-gram (PLE) de 41,0 GB en BF16. La cuantización EXL3 sustituye los pesos de los expertos enrutados por representaciones trellis de 3 bits con codebook mcg, mientras que atención, routers, expertos compartidos, embeddings, LM head, torre de visión y las partes no expertas de la capa MTP se copian sin cambios desde el checkpoint fuente.

El proceso de cuantización se realizó con ExLlamaV3 v1.6.9 y un adaptador de arquitectura Qwen4-MoE incluido en el repo (parche `runtime/exllamav3-qwen4-moe.patch`). La calibración usó 2.000 ventanas de 2.048 tokens (4,1M tokens) del dataset `reap-calibration-data-v1` más un 6% de `structured-outputs-calibration-v1`, con filtrado de duplicados exactos y casi duplicados para evitar solapamiento con el panel de evaluación. Las capas se cuantizaron una a una sobre las activaciones del propio modelo cuantizado. La tabla n-gram se transmitió byte a byte mediante un modo `--ngram_bits 16`, sin cuantizar. No se dispone de información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional: el checkpoint carga y genera texto coherente, según el autor.
- Procesamiento multimodal imagen-texto: pipeline `image-text-to-text` y torre de visión incluida en el checkpoint (calidad y velocidad no medidas aún).
- Razonamiento multi-paso y decodificación especulativa: capa MTP incluida con expertos enrutados a 3,0 bpw (rendimiento no validado).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: con 19,2 GB de pesos cuantizados y la tabla n-gram transmitida desde NVMe, el modelo puede cargarse en una RTX 3090 de 24 GB, lo que permite experimentar con un modelo grande en hardware asequible.
- Investigación en cuantización: el repo incluye métricas de fidelidad (KLD, acuerdo top-1/3/5, perplejidad) y artefactos de procedencia, lo que lo convierte en un banco de pruebas para estudiar el impacto de EXL3 a 3 bpw en MoE multimodales.
- Evaluación de decodificación especulativa: la capa MTP cuantizada permite medir la ganancia de velocidad frente a decodificación autoregresiva estándar, una vez validada.
- Procesamiento de documentos largos: el objetivo de 500K de contexto (pendiente de validación) apunta a tareas de resumen y pregunta-respuesta sobre corpus extensos, aunque hoy debe operarse con ventanas de 8K en el ejemplo publicado.
- Prototipado de asistentes multimodales: la torre de visión incluida permite construir demos de descripción de imágenes y VQA en local, siempre que se acepten las limitaciones de estado intermedio.
- Formación y divulgación técnica: el parche de exllamav3 y la receta de cuantización documentada sirven como material didáctico para entender cómo se adapta un runtime a una arquitectura MoE nueva.

## Benchmarks y rendimiento

Métricas de fidelidad frente al modelo BF16 original, medidas sobre 25 ventanas × 2.048 tokens (12.800 posiciones, stride 4):

| Metrica | Valor |
|---|---|
| KLD media (nats) | 0,0229 (IC 95%: 0,0188–0,0279) |
| KLD mediana / p95 por token | 0,0017 / 0,0957 |
| Acuerdo top-1 | 95,26% |
| Acuerdo top-3 / top-5 | 99,51% / 99,85% |
| Perplejidad fuente → cuantizado | 2,603 → 2,616 (+0,5%) |

Rendimiento medido el 2026-12-04 en una RTX PRO 6000 (SM120), con tabla n-gram desde NVMe y caché de 2K: asignación pico de torch de 16,1 GiB y aproximadamente 22 tok/s en decodificación, un solo stream, sin optimizar. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,2 GB de pesos cuantizados más caché KV y activaciones; el autor reporta 16,1 GiB de asignación pico de torch en una RTX PRO 6000 con caché de 2K y tabla n-gram transmitida desde disco.
- GPU recomendadas: RTX PRO 6000 (SM120) para las pruebas publicadas; objetivo declarado de RTX 3090 de 24 GB (no validado); GPUs profesionales tipo A100/H100 no aparecen en la información disponible.
- Cabe en GPU de consumo: sí, en teoría, en una RTX 3090 de 24 GB, siempre que la tabla n-gram de 41,0 GB se transmita desde NVMe (`ngram_stream_from_disk = True`) en lugar de residir en RAM del host.
- Opciones de despliegue: exclusivamente ExLlamaV3 v1.6.9 con el parche incluido; no hay soporte en vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: aproximadamente 22 tok/s de decodificación en RTX PRO 6000, single stream, sin optimizar; no hay datos de prefill ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-MCG3 (este) | 35B totales / 3B activos | 500K objetivo (no validado) | EXL3 3,0 bpw en expertos, safetensors | Apache-2.0 | Checkpoint intermedio |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16, safetensors (113,6 GB) | Apache-2.0 | Modelo oficial |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre cuantizaciones alternativas (GGUF, AWQ, GPTQ) del mismo modelo base ni de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Estado "work in progress": el autor lo declara checkpoint intermedio; el despliegue objetivo en RTX 3090 de 24 GB con 500K de contexto, visión y MTP activos no ha pasado validación.
- Fallo conocido: un prefill de 500.224 tokens con caché KV Q4 y n-gram transmitido provocó un acceso ilegal a memoria en Triton, en investigación.
- Calidad no medida en visión ni en MTP: ambas partes cargan, pero su calidad y velocidad no se han evaluado.
- Dependencia de un parche: requiere compilar ExLlamaV3 v1.6.9 (`b92508b`) con el parche incluido; el runtime estándar no soporta Qwen4.
- Degradación por cuantización: 95,26% de acuerdo top-1 y KLD media de 0,0229 nats implican divergencias en la distribución de salida que pueden acumularse en generaciones largas.
- Requiere NVMe para el modo de streaming de la tabla n-gram; sin él, la tabla de 41,0 GB debe residir en RAM del host.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; deben evaluarse antes de cualquier uso en producción.
- Licencia Apache-2.0 heredada del modelo base, con `NOTICE` de atribución; no se especifican restricciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/Qwen4-35B-A3B-EXL3-MCG3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Dataset de calibración: https://huggingface.co/datasets/0xSero/reap-calibration-data-v1
- Dataset de calibración de salidas estructuradas: https://huggingface.co/datasets/0xSero/structured-outputs-calibration-v1
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
