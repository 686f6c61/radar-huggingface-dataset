# Aitherium/AitherZeal-35B-v2-LB2-v2

## Resumen

AitherZeal-35B-v2-LB2-v2 es una cuantización sub-1-bit (0,787 bits por parámetro) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por Aitherium. El checkpoint ocupa 5,207 GiB en formato GGUF y utiliza el tipo de cuantización propietario `TYPE_LB2_BIN` (tipo GGUF 150), con un esquema de importancia ponderada y rango mixto aplicado a los pesos de los expertos enrutados. El objetivo declarado es ejecutar un modelo MoE de 35B parámetros íntegramente dentro de una pestaña de navegador Chromium con WebGPU sobre una GPU de portátil de 12 GB.

La relevancia del modelo reside en su estrategia de despliegue: combina el checkpoint GGUF con streaming por rangos de bytes desde Cloudflare R2 y streaming de Edge Per-Layer Embedding (PLE) a razón de 1.408 B por token desde `ple.a30.services`. Con PLE en caché alcanza 20,88 tok/s en decodificación, y entre 3,31 y 4,03 tok/s con PLE en vivo por WAN. El autor reporta paridad exacta de tokens en decodificación greedy (44 de 44) frente al runtime CUDA nativo `awzeal-core` v1.5.0+.

El modelo está etiquetado como text-generation, con soporte únicamente para inglés, licencia `orrl-1.0` (categoría "other") y 6.748 descargas en el Hub. La model card advierte explícitamente de que esta edición sub-1-bit está pensada para navegador y que, para GPUs locales de 12 a 32 GB, deben usarse las variantes PTQ1_0 del mismo autor, con hasta 20,7 puntos más de precisión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) basada en Qwen/Qwen4-35B-A3B; 40 capas × 256 expertos enrutados |
| Parámetros totales | 35B (modelo base); pesos completos en metadatos del Hub: 5.992.756.352 |
| Parámetros activos | no disponible (el modelo base es A3B, pero la cifra exacta de activos no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible para esta variante (la variante Orchestrator del mismo autor declara 1M) |
| Tipos de cuantización | Sub-1-bit `TYPE_LB2_BIN` (tipo GGUF 150), 0,787 bpp global y 0,7866 bpp en expertos enrutados; cuantización con importancia ponderada y rango mixto; QAT e imatrix mencionados en tags |
| Idiomas soportados | inglés (en) |
| Licencia | orrl-1.0 (etiqueta "other") |
| Formato de pesos | GGUF (5,207 GiB / 5.591.492.480 bytes); 2,950 GiB corresponden a los 32,21B de pesos de expertos enrutados |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen4-35B-A3B (licencia Apache-2.0) y conserva su topología MoE: 40 capas con 256 expertos enrutados por capa, sumando 32,21B parámetros en pesos de expertos. Sobre esa base, Aitherium aplica una cuantización de tipo sub-1-bit denominada LB2 v2, descrita como "importance-weighted mixed-rank", que asigna distinto rango efectivo según la importancia de cada peso y comprime el conjunto a 0,787 bits por parámetro. La model card menciona QAT e imatrix entre las técnicas asociadas al proceso.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. La innovación técnica destacable no está en el entrenamiento sino en el runtime: el checkpoint se apoya en streaming por rangos de bytes (Cloudflare R2) y en el streaming de Edge Per-Layer Embedding (PLE) a 1.408 B/token, lo que permite cargar el modelo de forma incremental en un navegador. El autor declara paridad exacta de tokens greedy (44/44) con el runtime CUDA nativo `awzeal-core`, lo que sugiere que la cuantización preserva el comportamiento de decodificación del modelo original en la prueba realizada.

## Capacidades

- Generación de texto en inglés con arquitectura MoE de 35B parámetros.
- Ejecución en navegador mediante WebGPU, con streaming de pesos y de embeddings PLE.
- Decodificación greedy con paridad declarada frente al runtime CUDA nativo (44/44 tokens).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline text-generation.
- Cuantización sub-1-bit orientada a reducir huella de VRAM y ancho de banda.
- No se documentan en la información disponible capacidades de visión, audio, tool calling, agentes, modo de razonamiento ni multilingüismo más allá del inglés.

## Casos de uso

- Inferencia local en navegador: el modelo está diseñado para ejecutarse en una pestaña de Chromium con WebGPU sobre una GPU de portátil de 12 GB, con 20,88 tok/s en decodificación con PLE en caché. Es adecuado para demos y aplicaciones web que no quieran depender de una API externa.
- Streaming de pesos bajo demanda: gracias al streaming por rangos de bytes desde Cloudflare R2 y al PLE de 1.408 B/token, se puede servir el modelo a clientes sin descargar los 5,2 GiB completos, lo que encaja en entornos con ancho de banda limitado.
- Evaluación de cuantizaciones extremas: investigadores que estudien el impacto de cuantizaciones sub-1-bit en modelos MoE pueden usar este checkpoint como referencia, comparando su paridad greedy (44/44) frente al runtime CUDA nativo.
- Prototipado de asistentes conversacionales en inglés: el tag `conversational` y el pipeline text-generation permiten usarlo como base para chats de un solo idioma en entornos de escritorio.
- Integración en pipelines compatibles con endpoints: al estar marcado como `endpoints_compatible`, puede conectarse a servidores de inferencia que acepten GGUF y el tipo 150.
- Benchmarking de runtimes WebGPU: sirve para medir latencia y throughput (20,88 tok/s en caché, 3,31–4,03 tok/s en WAN) en comparación con runtimes nativos como `awzeal-core`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de rendimiento de ejecución: 20,88 tok/s con PLE en caché, 3,31–4,03 tok/s con PLE en vivo por WAN, 5,207 GiB de huella y 0,787 bpp. También menciona cifras de AitherBench para otras variantes de la familia (por ejemplo, 66,7 % para la variante 128E y 73,8 % para la Orchestrator), pero no para este checkpoint sub-1-bit.

## Requisitos de hardware

- VRAM estimada: 5,207 GiB de pesos en GPU para la variante sub-1-bit, según la model card; el autor indica que cabe en una GPU de portátil de 12 GB con WebGPU.
- GPU recomendadas: el caso de uso declarado es una GPU de portátil de 12 GB en navegador Chromium; para GPUs locales de 12 a 32 GB el autor recomienda las variantes PTQ1_0 en lugar de esta edición sub-1-bit.
- Cabe en GPU de consumo: sí, en el rango de 12 GB o superior según el autor; no se especifican modelos concretos de GPU de consumo compatibles con WebGPU.
- Opciones de despliegue: navegador Chromium con WebGPU, streaming de pesos desde Cloudflare R2 y PLE desde `ple.a30.services`; runtime nativo `awzeal-core` v1.5.0+ para CUDA; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: 20,88 tok/s en decodificación con PLE en caché; 3,31–4,03 tok/s con PLE en vivo por WAN.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2-LB2-v2 (este) | 35B MoE (5,99B en pesos del Hub) | no disponible | 20,88 tok/s en navegador; paridad greedy 44/44 | orrl-1.0 | Hugging Face, GGUF |
| AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE | 35B MoE | 1M | 8,81 GiB en GPU, 148–179 tok/s en RTX 5090, 73,8 % AitherBench | no disponible | Hugging Face |
| AitherZeal-35B-v2-128E | 35B MoE | no disponible | 5,49 GiB en GPU, 66,7 % AitherBench | no disponible | GitHub (release) |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa muestra que la edición sub-1-bit prioriza la huella mínima (5,2 GiB) y la ejecución en navegador, a costa de precisión frente a las variantes PTQ1_0 del mismo autor (hasta 20,7 puntos menos según la model card).

## Limitaciones y advertencias

- El autor advierte de que esta edición sub-1-bit no debe usarse en GPUs locales de 12 a 32 GB; recomienda las variantes PTQ1_0, con hasta 20,7 puntos más de precisión.
- La cuantización sub-1-bit (0,787 bpp) implica una pérdida de precisión no cuantificada con benchmarks estándar en la información disponible.
- Soporte exclusivo de inglés; no se documentan otros idiomas.
- No se documenta longitud de contexto para esta variante.
- Licencia `orrl-1.0` (categoría "other"), con restricciones comerciales no detalladas en la información proporcionada; el modelo base es Apache-2.0, pero la licencia del derivado es distinta.
- El despliegue en navegador depende de servicios externos (Cloudflare R2 y `ple.a30.services`), lo que introduce dependencia de red y de terceros.
- No se documentan capacidades de tool calling, agentes, visión ni audio para este checkpoint.
- La model card incluye cifras y afirmaciones del autor (paridad 44/44, throughput) que no están verificadas por benchmarks independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2-LB2-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Orchestrator PTQ1_0: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Variante 128E (release): https://github.com/Aitherium/aitherkvcache/releases/tag/aitherzeal-35b-v2-128e-ptq1-mote
- Runtime nativo: https://github.com/Aitherium/awzeal-core
- Servicio PLE: https://ple.a30.services
- Forge de modelos: https://app.aitherium.com/forge/models
