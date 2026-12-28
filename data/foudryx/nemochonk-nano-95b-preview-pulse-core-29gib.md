# foudryx/NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB

## Resumen

NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB es una versión cuantizada y comprimida del checkpoint multimodal MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral, publicada por el usuario `foudryx` bajo el runtime propio `pulse-runtime` (versión `v2.44.0`). El modelo combina 95,2B parámetros totales con 6,7B activos en una arquitectura MoE de 72 capas y 512 expertos por capa, más un codificador de visión Pixtral de 30 capas, y se distribuye en un repositorio de 31,4 GB con el objetivo explícito de ejecutarse en GPUs de consumo de 16 GB de VRAM.

La propuesta central es la compresión: el checkpoint llama a reducir el almacenamiento desde 58,94 GiB en MXFP4 hasta 29,24 GiB con visión (2,02 veces menor), manteniendo una ventana de contexto de hasta 128K tokens con KV INT8 y un indexador disperso nativo (`dsa.topk = 2048`) que permite paging de KV comprimido en CPU. La model card reporta mediciones en una RTX 4060 Ti de 16 GB, con picos de asignación cercanos a 14,26 GiB y velocidades de prefill de 160–265 tok/s según longitud.

Es relevante ahora porque propone un esquema híbrido de memoria a largo plazo (1M tokens con memoria HMLM perezosa) y aislamiento físico de KV frente a inyecciones de prompt, capacidades poco comunes en modelos abiertos de este tamaño. No obstante, se trata de un checkpoint derivado no oficial, construido sobre pesos en estado Preview, con licencia heredada y sin datos de idiomas declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con 72 capas, 512 expertos por capa y codificador de visión Pixtral de 30 capas; 8 capas de atención global NoPE DSA y 40 capas recurrentes GDP con estado en GPU O(1) |
| Parámetros totales | 95,2B |
| Parámetros activos | 6,7B |
| Longitud de contexto | Hasta 128K tokens nativos con KV INT8 y sparse Lightning Indexer (`dsa.topk = 2048`); memoria unificada lazy HMLM de hasta 1M tokens a nivel de repositorio |
| Tipos de cuantización | MXFP4 de origen recomprimido a 29,24 GiB (texto + visión); KV INT8; cuantización INT8 del codificador de visión (`vision_int8.pulse_bin`, 1,56 GiB) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | Propietario de `pulse-runtime` (`.pulse_bin`, `.l24kv` para KV); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un Mixture of Experts de 72 capas con 512 expertos por capa y 6,7B parámetros activos, derivado del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La atención combina 8 capas globales NoPE con un indexador disperso nativo de top-2048 (`dsa.topk = 2048`) y 40 capas recurrentes GDP cuyo estado ocupa tamaño constante en GPU; el resto de capas completa las 72 del total. El componente multimodal es un codificador de visión Pixtral de 30 capas que se carga bajo demanda y se cuantiza a INT8.

La model card describe el trabajo de `pulse-runtime` como una recompresión de los pesos tras el entrenamiento original, no como un reentrenamiento: los expertos se almacenan en un formato comprimido sin pérdida de aproximadamente 23,995 GiB que se descomprime a unos 25,5 GiB en RAM, con el resto del ahorro procedente del KV INT8, el paging de páginas comprimidas en CPU y la ejecución dispersa. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Las innovaciones técnicas declaradas incluyen decodificación especulativa `SAM K=3`, memoria HMLM perezosa de 1M tokens, aislamiento físico de Split-KV frente a inyecciones de prompt y un modo de ejecución estricto `--mode t1` para decodificación T=1.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (`pipeline_tag: image-text-to-text`).
- Razonamiento matemático con modo de pensamiento limitado por `thinkcap` (la model card usa etiquetas think).
- Generación de código, con evaluación reportada sobre HumanEval.
- Capacidades de visión bajo demanda mediante el codificador Pixtral de 30 capas, con 0 MiB de VRAM persistente cuando no se usa.
- Manejo de contexto largo: 64K y 128K con recuperación verificada, y 1M tokens mediante memoria unificada lazy HMLM.
- Aislamiento de defensa frente a inyección de prompt mediante Split-KV físico.
- Decodificación especulativa con aceptación greedy (`SAM K=3`).
- No se declara información sobre soporte de tool calling, function calling ni agentes multi-paso.
- No se declara información sobre idiomas soportados ni multilingüismo.

## Casos de uso

- Recuperación de información en documentos muy largos: el modelo permite ingerir 1M tokens en 1,385 segundos y responder preguntas sobre ellos con memoria HMLM perezosa, evitando construir un pipeline RAG externo.
- Análisis de contratos y expedientes extensos de hasta 128K tokens: con KV INT8 y paging disperso mantiene la VRAM por debajo de 15 GiB, lo que lo hace viable en una estación de trabajo con GPU de consumo.
- Asistente de código local: el modelo obtiene 16/16 en HumanEval[0:16] a 25,9 tok/s de decodificación, por lo que puede integrarse en editores y entornos de desarrollo en una sola GPU de 16 GB.
- Transcripción y razonamiento sobre capturas, diagramas o documentos escaneados: el codificador Pixtral se invoca bajo demanda con 0 MiB de VRAM persistente, ideal para cargas de trabajo esporádicas de visión.
- Despliegue en entornos con restricciones de memoria: la compresión de 58,94 a 29,24 GiB permite servir el modelo en máquinas con 32 GB de VRAM o menos, con opciones de `k_hot` ajustables (192 o 211) según presupuesto.
- Generación de código repetitivo o autocompletado en bucles: la decodificación especulativa SAM K=3 reporta hasta 2,2 veces de aceleración en tramos repetitivos.
- Aplicaciones expuestas a entrada de usuario hostil: el aislamiento físico de Split-KV reporta 0,000000 de deriva máxima de logits frente a inyecciones, un mecanismo útil en asistentes con contexto no confiable.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre una NVIDIA RTX 4060 Ti de 16 GB:

| Métrica | Baseline MXFP4 (58,94 GiB) | NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB |
|---|---|---|
| Tamaño en disco (texto / con visión) | 55,83 / 58,94 GiB | 27,681 / 29,238 GiB |
| VRAM de trabajo (`k_hot=211` automático) | ~15,3 GiB | 13,82 GiB lista / 13,98 GiB pico |
| VRAM de trabajo (`k_hot=192` fijo) | — | 12,91 GiB lista / 13,07 GiB pico |
| WikiText-2 PPL (256 / 1.024 tokens) | 8,0161 / 4,6119 | 8,9291 / 4,8872 |
| HumanEval[0:16] (N=16, thinkcap=256) | — | 16/16 (100,0 %) a 25,9 tok/s |
| GSM8K[768:784] (N=16, match exacto) | — | 14/16 (87,5 %) a 24,5 tok/s |
| 64K con distractores (63.838 tokens) | — | 6/6 aciertos, `absent=True`, 160,4 tok/s prefill |
| 128K nativo (125.359 tokens) | — | 3/3 aciertos, 165,6 tok/s prefill, 18,086 tok/s decode |
| 1M con HMLM perezoso | — | 1,385 s de ingesta, 5/5 aciertos |
| Visión Pixtral 30L bajo demanda (N=3) | — | 3/3 correctas, 0,000 MiB de VRAM persistente, 234–266 ms |
| Recuperación de aguja en 128K con NoPE DSA | — | 2/2 literales, 117,5 MiB de L3 |

Control negativo relevante: con un slab corrompido, la perplejidad en WikiText-2-256 sube a 10.484,41, y con páginas aleatorias la recuperación cae a 0/5 y 0/2. No se dispone de comparación con otros modelos en la información facilitada.

## Requisitos de hardware

- VRAM mínima para inferencia: aproximadamente 13 GiB de asignación pico con `k_hot=192` (13,6651 GiB en la ejecución extendida) y 14,26 GiB con `k_hot=211` automático; con visión activa se suma el codificador Pixtral de 1,56 GiB en RAM, no en GPU.
- GPU recomendadas: NVIDIA RTX 4060 Ti de 16 GB como referencia medida por el autor; cualquier GPU de 16 GB o más debería poder ejecutarlo según las cifras declaradas; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más, con paging de KV en RAM del sistema (117,5 MiB de L3 a 128K).
- Opciones de despliegue: el modelo usa exclusivamente el runtime propietario `pulse-runtime`; no se declara soporte para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos en safetensors o GGUF.
- Latencia y rendimiento declarados: prefill de 160,4 tok/s a 64K y 165,6 tok/s a 128K; decodificación de 18,086 tok/s a 128K y 24,5–25,9 tok/s en tareas cortas; hasta 2,2 veces de aceleración con decodificación especulativa en tramos repetitivos.
- Requiere RAM del sistema para los expertos descomprimidos (unos 25,5 GiB) y para las páginas de KV en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Runtime | Disponibilidad en el repo |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB | 95,2B | 6,7B | 128K (1M con HMLM) | `mistral-5-ecosystem-open-weight-license` | `pulse-runtime` | 31,4 GB, 0 descargas |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (modelo base) | 95,2B | 7B (según nombre) | No disponible en la información | No disponible en la información | No disponible | Fuente del finetune |
| Alternativas comparables de otros proveedores | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- El checkpoint se construye sobre pesos en estado Preview de Mistral; si Mistral publica pesos finales, este modelo no los incorporará hasta que exista una nueva release de Pulse.
- Licencia `mistral-5-ecosystem-open-weight-license` con campos `license: other`; las condiciones de uso comercial no están detalladas en la información disponible y conviene revisar `LICENSE.md` antes de producción.
- El ahorro de perplejidad no es nulo: WikiText-2 pasa de 8,0161 a 8,9291 a 256 tokens, un aumento de 0,275 de PPL.
- No hay datos declarados sobre idiomas soportados; no se puede asumir cobertura multilingüe.
- No se declara información sobre sesgos conocidos ni sobre tasas de alucinación.
- El decodificado especulativo tiene una advertencia: la aceptación greedy con T=4 frente a T=1 presenta diferencias de empate en BF16; para ejecución determinista T=1 hay que usar `--mode t1`.
- La ejecución está atada a un runtime propietario (`pulse-runtime`), lo que impide desplegarlo con los runners estándar de la industria y dificulta su replicabilidad.
- El modelo es de autoría comunitaria (`foudryx`) con 0 descargas y 0 me gusta en el momento de la ficha; conviene validar los resultados en propio hardware antes de usarlo en producción.
- La recuperación a 1M tokens depende de memoria HMLM a nivel de repositorio, no de la ventana de atención clásica; no es equivalente a un contexto nativo de 1M.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/NemoChonk-Nano-95B-Preview-Pulse-Core-29GiB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: archivo `LICENSE.md` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
