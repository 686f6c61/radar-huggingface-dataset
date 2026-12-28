# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit es una cuantización en 3 bits para MLX del modelo NemoChonk Nano Uncensored (a su vez derivado de mistralai/NemoChonk-Nano-95B-A7B-Preview), publicada por el usuario hletrd. Se trata de un modelo de mezcla de expertos (MoE) de 95,2B parámetros totales con 6,7B parámetros activos, multimodal (entrada de texto e imagen, salida de texto) y con una ventana de contexto de 1M tokens. La variante "Uncensored" ha sido sometida a un proceso de abliteración para reducir los rechazos del modelo base.

La relevancia de esta publicación concreta reside en el formato: pesos MLX de 3 bits (con los pesos de visión en BF16) que ocupan 48,16 GB en el repositorio, pensados para ejecutarse en Apple Silicon. El autor incluye scripts propios (`mlx_mistral_large5.py`) y `tekken.json` para cargar el modelo con la librería `mlx` y `mistral-common`. El modelo original está licenciado bajo la Mistral 5 Ecosystem Open-Weight License.

El modelo está orientado a desarrolladores que necesitan capacidades de razonamiento, visión y contexto largo en hardware de gama alta de Apple, con la particularidad de ser una versión sin censura y con un esfuerzo de razonamiento configurable (low, high, max).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), familia Mistral 5 / NemoChonk, multimodal texto-imagen |
| Parametros totales | 95,2B (según model card del modelo base) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 3-bit (pesos de texto) + 8-bit; pesos de visión en BF16 |
| Idiomas soportados | Aproximadamente 50 idiomas (según model card del base); no se detallan en la ficha del repo |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | safetensors en formato MLX; tokenizer `tekken.json` (n4-v6, ~262k vocabulario) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos de 95,2B parámetros totales con 6,7B activos por token, lo que reduce el coste de inferencia a la vez que mantiene capacidad. Según la model card del modelo base, Mistral 5 Nano Preview es el primer modelo preentrenado conjuntamente con NVIDIA en el marco de la Nemotron Coalition. Soporta entrada multimodal (texto e imagen) y salida de texto, y dispone de un mecanismo de "reasoning effort" configurable en tres niveles (low, high, max, con high por defecto) que permite intercambiar latencia por precisión por petición.

Esta publicación es una cuantización MLX de 3 bits del modelo "Uncensored" de hletrd, que a su vez es una versión abliterada del modelo base de Mistral. Los pesos de visión se mantienen en BF16. El autor reporta métricas de fidelidad de la cuantización frente al checkpoint original de Mistral evaluando divergencia KL y acuerdo top-1 sobre WikiText-2, Mistral v15 chat y texto held-out (160 × 512 tokens). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (low, high, max).
- Entrada multimodal: texto e imagen, con salida de texto.
- Comprensión de documentos largos y sesiones agénticas extendidas gracias a la ventana de 1M tokens.
- Soporte multilingüe (aproximadamente 50 idiomas según el modelo base).
- Razonamiento multi-paso y flujos agénticos (la model card menciona prompting para workflows agénticos; el detalle del soporte de tool calling no se explicita en la información disponible).
- Modo de razonamiento con etiquetas think, que pueden cerrarse en inferencia (`[THINK][/THINK]`), según los experimentos reportados.
- Capacidad de seguir instrucciones estructuradas (evaluado con IFEval).

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto muy largo gracias a la ventana de 1M tokens, ejecutándose localmente en un Mac con Apple Silicon mediante MLX.
- Análisis de documentos extensos: resumen y extracción de información de contratos, informes o manuales que superan la ventana típica de otros modelos, sin sacrificar contexto.
- Generación de código asistida en local: el modelo puede integrarse en flujos de desarrollo sobre Apple Silicon para autocompletado y generación de funciones, ajustando el esfuerzo de razonamiento según la complejidad.
- Procesamiento de imágenes con texto asociado: descripción, extracción de datos o respuesta a preguntas sobre capturas, diagramas o documentos escaneados (entrada texto-imagen).
- Flujos agénticos de varios pasos: tareas que requieren mantener estado durante sesiones largas, aprovechando el contexto de 1M tokens y el modo de razonamiento configurable.
- Investigación y experimentación con modelos abliterados: evaluación de comportamiento sin censura en entornos controlados, comparando con el modelo base para estudiar el efecto de la abliteración.
- Traducción y resumen multilingüe: cobertura de aproximadamente 50 idiomas en un único modelo ejecutado en hardware local.
- Prototipado de asistentes multimodales en Mac: uso de `mlx_mistral_large5.py` y `tekken.json` para cargar el modelo y probar prototipos sin infraestructura GPU en la nube.

## Benchmarks y rendimiento

Fidelidad de la cuantización (comparada con el checkpoint original de Mistral):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX-3bit (3-bit + 8-bit) | 48,16 GB | 0,07734 | 0,07160 | 0,06119 | 0,09922 | 89,11% |

Capacidad frente al modelo base (evaluado en GGUF `MXFP4_MOE` con `llama.cpp`, decodificación greedy, `reasoning_effort="low"`, etiquetas think cerradas, `max_length=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- El repositorio ocupa 48,2 GB en disco; esa es la referencia de almacenamiento para los pesos MLX de 3 bits.
- Diseñado para ejecutarse en Apple Silicon con la librería `mlx`; requiere instalar `mlx`, `mistral-common` y `huggingface-hub`.
- El modelo base (sin cuantizar) se sirve según su model card en 1× H100 o 1× H200 en FP8; esta cuantización está orientada a hardware Apple, no a GPU CUDA.
- No se proporcionan estimaciones de VRAM ni de memoria unificada mínima en la información disponible.
- No se reportan latencias ni throughput en la información disponible.
- Opciones de despliegue: `mlx` con los scripts incluidos (`mlx_mistral_large5.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta cuantización MLX.
- Los benchmarks de capacidad se evaluaron en GGUF `MXFP4_MOE` con `llama.cpp`, no con la cuantización MLX de 3 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MLX 3-bit, Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | MXFP4, 1× H100/H200 |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored (base de esta cuantización) | 95,2B totales / 6,7B activos | 1M tokens | Mistral 5 Ecosystem Open-Weight License | formato no especificado en la ficha |
| Otras cuantizaciones MLX del mismo modelo | no disponible | 1M tokens | Mistral 5 Ecosystem Open-Weight License | comparativa de KL/top-1 en las gráficas del repo |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El proceso de abliteración ("Uncensored") elimina mecanismos de rechazo; esto puede incrementar la generación de contenido dañino o inapropiado y debe considerarse en despliegues en producción.
- La abliteración degrada el rendimiento: MMLU baja 1,82 pp y GSM8K Flex baja 9,78 pp respecto al modelo base.
- La cuantización de 3 bits introduce divergencia respecto al checkpoint original (KL medio 0,07734; acuerdo top-1 del 89,11%), lo que afecta a tareas sensibles a la precisión.
- No está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana (según la model card del base).
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso que deben revisarse en `LICENSE.md` y `NOTICE` antes de uso comercial.
- Los pesos de visión se mantienen en BF16; el consumo de memoria puede ser mayor de lo que sugiere el tamaño de 48,2 GB.
- No se especifican los idiomas soportados en la ficha del repo; la cifra de ~50 idiomas proviene del modelo base.
- Los benchmarks de capacidad se evaluaron en GGUF MXFP4 con `llama.cpp`, no en la cuantización MLX de 3 bits, por lo que los números pueden no reflejar el rendimiento exacto de esta versión.
- El repositorio tiene muy pocas descargas (57) y ningún "like"; es una publicación reciente y poco validada por la comunidad.
- El tamaño de parámetros del recuento del repo está marcado como no verificado; las cifras de 95,2B/6,7B provienen de la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit
- Modelo base (Uncensored): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmark de precisión: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/LICENSE.md
- Aviso legal: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/blob/main/NOTICE
- Gráfica de KL media: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de acuerdo top-1: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-top1-dark.png
