# 0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14

## Resumen

TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14 es una cuantización EXL3 completa y autocontenida del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario 0xBakeer para el motor de inferencia TandemEngine (v0.23.0 o superior) sobre NVIDIA DGX Spark (GB10, 128 GB de memoria unificada). El modelo base es un transformer MoE (mixture of experts) de 95B de parámetros totales con 7B activos por token, orientado a tareas de imagen-texto a texto (pipeline `image-text-to-text`), con torre de visión Pixtral de 30 capas y predicción multi-token (MTP).

La ficha corresponde al pack "balanced" por defecto de una colección de tres cuantizaciones: las 28 capas MoE enrutadas se almacenan en formato EXL3 trellis calibrado con Hessian, con las 8 capas más sensibles a 3,5 bits por peso y las 20 restantes a 3,0 bits (media de 3,14 bits en expertos enrutados). El trunk usa EXL3 de 4 y 6 bits, la cabeza de salida 5 bits EXL3 y el borrador MTP un draft head NVFP4 de 48k de vocabulario.

Es relevante porque permite ejecutar un modelo MoE de 95B con visión, modo thinking, tool calling y contexto de hasta 64k (con recall 4/4 en needles) en una única GPU con 128 GB de memoria unificada, cargando en 42,7 GB y con pico de 47,9 GB a 64k de contexto, sin descargar los ~60 GB del modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención linear GDP-3, MQA dispersa, MLPs densos, expertos compartidos, MTP y torre de visión Pixtral de 30 capas |
| Parametros totales | 95B (según nombre del modelo base; no verificado en esta ficha) |
| Parametros activos | 7B (según nombre del modelo base; no verificado en esta ficha) |
| Longitud de contexto | 64k verificado en benchmarks (recall 4/4); el servidor admite `--max-len` hasta 1.048.576 en la configuración de ejemplo |
| Tipos de cuantizacion | EXL3 trellis calibrado con Hessian: 3,5 bits (8 capas sensibles) y 3,0 bits (20 capas) en expertos; trunk 4 y 6 bits; cabeza de salida 5 bits; draft head NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (shards `model-00001-of-00002.safetensors` y `model-00002-of-00002.safetensors`, `exl3_h2_full.safetensors`, `lm_head_5b.safetensors`, `draft_head_48k.safetensors`, y shards en `experts_exl3/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas de expertos enrutados, atención linear GDP-3, MQA dispersa, MLPs densos y expertos compartidos. Incluye una torre de visión Pixtral de 30 capas y una capa MTP (multi-token prediction) para decodificación especulativa secuencial. La cuantización EXL3 se aplica con calibración Hessiana sobre las 28 capas MoE: las 8 capas más sensibles (`L03`, `L04`, `L05`, `L07`, `L10`, `L12`, `L32`, `L33`) se almacenan a 3,5 bits y las 20 restantes a 3,0 bits, con una media de 3,14 bits en expertos enrutados. El trunk usa EXL3 de 4 y 6 bits (313 proyecciones), la cabeza de salida 5 bits EXL3 y el draft head NVFP4 de 49.152 de vocabulario.

No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO). La innovación destacable de esta ficha es la cuantización híbrida por capas: respecto al pack uniforme de 3,0 bits, subir las 8 capas sensibles reduce el KL de código un 14,8 % (de 0,0628 a 0,0535) y el NMSE por capa entre un 21 % y un 50 %, a cambio de 1,5 GiB de memoria adicional. El pack incluye además un `self_check` de carga con 35 casos bit-exactos, todos superados.

## Capacidades

- Generación de texto con modo thinking (etiquetas think) y tool calling.
- Razonamiento multi-paso y soporte de agentes.
- Generación y comprensión de código (evaluado con métrica KL de código).
- Comprensión de imágenes mediante la torre de visión Pixtral de 30 capas (pipeline `image-text-to-text`).
- Decodificación especulativa MTP secuencial con draft head NVFP4 de 48k de vocabulario.
- Contexto largo verificado a 64k con recall 4/4 en needles.
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 64k tokens verificado, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Generación de código en producción: soporta tool calling y modo thinking, y puede integrarse en pipelines de CI/CD con el servidor HTTP de TandemEngine en el puerto 8000 con `--parallel 8`.
- Análisis de documentos con imágenes: la torre de visión Pixtral permite procesar capturas, diagramas o páginas escaneadas junto con texto en un único pipeline `image-text-to-text`.
- Asistentes con razonamiento multi-paso: el modo thinking y el soporte de agentes permiten descomponer tareas complejas en pasos intermedios verificables.
- Despliegue en hardware de memoria unificada: con 42,7 GB de carga y 47,9 GB de pico a 64k, cabe en una DGX Spark GB10 de 128 GB dejando más de 73 GB libres para otros procesos.
- Inferencia de alto rendimiento con decodificación especulativa: con `--drafter mtp` y `--parallel 8` alcanza 208,4 tok/s en modo x8 wall y 247,9 tok/s en x8 steady en el pack balanced.
- Búsqueda y recuperación sobre contextos largos: el recall 4/4 en needles a 64k lo hace adecuado para tareas de needle-in-a-haystack y resumen de documentos extensos.

## Benchmarks y rendimiento

Medidos en una NVIDIA DGX Spark (GB10, 128 GB de memoria unificada, 121,6 GiB utilizables) con TandemEngine v0.23.0, HTTP en vivo en el puerto 8000, `--max-len 131072 --parallel 8 --drafter mtp --vision on`, thinking activado, `T=1.0`, `top_p=1.0`, `min_p=0.005`, prosa de 256 tokens salvo indicación.

| Tier | Perfil | Carga GPU / pico 64k | Plain M=1 | Verify M=32 | x1 Prose / Greedy / Code | x2 | x3 | x4 Prose / Greedy | x8 Wall / Steady | Prefill 8k / 32k / 64k | KL medio (prose / code / think / multi) | Needles 64k |
|-|-|-|-|-|-|-|-|-|-|-|-|-|
| Quality | `nemochonk-exl3-h2-mxfp4` | ~54,0 GB | 48,9 tok/s | 65,6 ms | 70,8 / 70,5 / 78,9 | 103,3 | 125,2 | 142,2 / 147,7 | 180,6 / 226,1 | 3.431 / 3.447 / 3.376 | 0,0182 (0,0165 / 0,0222 / 0,0218 / 0,0122) | 4/4 |
| Balanced (por defecto) | `nemochonk-exl3-hybrid-3.14` | 42,7 / 47,9 GB | 50,9 tok/s | 43,2 ms | 72,3 / 77,0 / 80,2 | 107,9 | 137,3 | 151,5 / 160,5 | 208,4 / 247,9 | 2.950 / 2.995 / 2.926 | 0,0437 (0,0437 / 0,0535 / 0,0447 / 0,0327) | 4/4 |
| Max speed | `nemochonk-exl3-3.0` | 41,1 / 46,3 GB | 51,4 tok/s | 42,7 ms | 74,9 / 81,4 / 78,8 | 109,9 | 137,5 | 159,3 / 163,2 | 214,1 | 2.982 / 3.028 / 2.971 | 0,0489 (0,0469 / 0,0628 / 0,0492 / 0,0367) | 4/4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 42,7 GB de carga en el pack balanced; pico de 47,9 GB a 64k de contexto. El pack quality ocupa ~54,0 GB y el pack max speed 41,1 GB (pico 46,3 GB).
- GPU recomendada: NVIDIA DGX Spark (GB10, 128 GB de memoria unificada, 121,6 GiB utilizables), único hardware con benchmarks publicados.
- Cabe en GPU consumer: no disponible (no hay datos para RTX 4090 u otras GPU consumer).
- Despliegue: TandemEngine v0.23.0 o superior (librería `tandemengine`), con `ops/use-profile.sh nemochonk-exl3-hybrid-3.14` o `python -m server.app` con `--drafter mtp --vision on`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 50,9 tok/s en Plain M=1; verify M=32 en 43,2 ms; 72,3 tok/s en prosa x1; 208,4 tok/s en x8 wall y 247,9 tok/s en x8 steady; prefill de 2.950 / 2.995 / 2.926 tok/s a 8k / 32k / 64k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|-|-|-|-|-|-|
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14 (este) | 95B totales / 7B activos | 64k verificado | 50,9 tok/s Plain M=1; KL code 0,0535; needles 4/4 | Apache-2.0 | Hugging Face, 45,9 GB de repo |
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0 | 95B / 7B | 64k verificado | 51,4 tok/s Plain M=1; KL code 0,0628; needles 4/4 | Apache-2.0 | Hugging Face, 41,1 GB de carga |
| TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4 | 95B / 7B | 64k verificado | 48,9 tok/s Plain M=1; KL code 0,0222; needles 4/4 | Apache-2.0 | Hugging Face, overlay de 3,27 GB sobre el base (~54 GB de carga) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | no disponible | Apache-2.0 | Hugging Face (~60 GB) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el pack balanced tiene un KL medio de 0,0437 frente a 0,0182 del pack quality, por lo que la fidelidad respecto al modelo base es menor que en el tier de calidad.
- Limitaciones de contexto o idioma: el contexto verificado en benchmarks es de 64k; el servidor admite `--max-len` mayor en la configuración de ejemplo, pero no hay verificación publicada por encima de 64k. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache-2.0, compatible con uso comercial, pero debe conservarse el aviso de licencia y el archivo LICENSE del repositorio.
- Caveats para producción: requiere TandemEngine v0.23.0 o superior y hardware con memoria unificada suficiente (DGX Spark GB10 con 128 GB); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI. El recuento de parámetros (95B totales, 7B activos) proviene del nombre del modelo y no está verificado. El pack tiene 0 descargas y 2 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-Hybrid-3.14
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección de packs EXL3: https://huggingface.co/collections/0xBakeer/nemochonk-nano-95b-a7b-exl3-for-tandemllm-6b255072b7c63ab4a5b0a106
- Pack max speed: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-3.0
- Overlay quality: https://huggingface.co/0xBakeer/TandemLLM-NemoChonk-Nano-95B-A7B-EXL3-H2-MXFP4
- Repositorio TandemEngine: https://github.com/TandemLLM/TandemEngine
