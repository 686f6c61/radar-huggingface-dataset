# jan1k/Inkling-2-Mini-Base-NVFP4-GGUF

## Resumen

Inkling-2-Mini-Base-NVFP4-GGUF es una cuantización en formato GGUF con precisión NVFP4 del modelo base `thinkingmachines/Inkling-2-Mini-Base`, publicado por el usuario jan1k. Se trata de un modelo multimodal de tipo Mixture of Experts (MoE) con aproximadamente 26.070 millones de parámetros totales, construido sobre la arquitectura propietaria `inkling2_loop`: 24 capas físicas con las capas 6 a 17 repetidas en tres pasadas (48 visitas efectivas de capa) y 128 expertos enrutados con top-8 activos.

El artefacto está pensado para su uso con llama.cpp y emplea una receta de cuantización orientada a la estabilidad: los expertos de las capas 0 a 19 se mantienen en NVFP4 nativo del checkpoint original sin recuantizar, mientras que los expertos de las capas 20 a 23 (originalmente MXFP8) se recuantizan a NVFP4. Las proyecciones de atención, el embedding de tokens y la cabeza de salida se guardan en Q8_0, y los controladores de bucle, convoluciones, normas y routers se conservan en F32/BF16.

Es relevante porque permite ejecutar un modelo MoE multimodal de ~26B en hardware con limitaciones de VRAM gracias a una huella de 15,6 GB para el modelo de texto (4,78 BPW) más 642 MB para el proyector de visión, con una degradación de perplejidad de solo +0,02 PPL respecto a la conversión BF16 de referencia. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | inkling2_loop (MoE multimodal; 24 capas fisicas, capas 6-17 en bucle 3 pasadas = 48 visitas efectivas) |
| Parametros totales | 26.070.391.296 (~26,4B) |
| Parametros activos | no disponible (128 expertos enrutados, top-8) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos), Q8_0 (atencion, embedding, output head), F32/BF16 (controllers, conv, norms, routers); 4,78 BPW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto: `Inkling-2-Mini-Base-NVFP4.gguf`, 15,6 GB; vision: `mmproj-Inkling-2-Mini-Base-BF16.gguf`, 642 MB) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini-Base` emplea la arquitectura `inkling2_loop`, una variante MoE de tipo transformer con 24 capas físicas donde las capas 6 a 17 se ejecutan en bucle tres veces, lo que da lugar a 48 visitas efectivas de capa. Cada capa MoE dispone de 128 expertos enrutados con activación top-8. El modelo es multimodal: incorpora una torre de visión y un proyector que se distribuyen por separado en el archivo `mmproj` en BF16.

El checkpoint base ya incluía expertos cuantizados nativamente en NVFP4 en las capas 0 a 19. Esta conversión a GGUF los preserva de forma bit-exacta (sin ciclo de descompresión/recompresión), mientras que los expertos MXFP8 de las capas 20 a 23 se recuantizan a NVFP4 mediante `advanced-gguf-quantizer-next` en modo de escalas inline compatibles con ggml. No se ha utilizado calibración con imatrix. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en modalidad de autocompletado (modelo base, sin ajuste por instrucciones).
- Comprensión de imágenes mediante la torre de visión y el proyector `mmproj` (verificado en una prueba de lectura de titular y subtitular de una portada de periódico).
- Razonamiento y generación de código: capacidades esperables en un modelo base de este tamaño, aunque no documentadas explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible (el modelo es base y no está ajustado para instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: arquitectura MoE con bucle de capas (loop-slot sharing), cuantización NVFP4 nativa de expertos.

## Casos de uso

- Evaluación de cuantizaciones NVFP4 en llama.cpp: este artefacto sirve como referencia para medir la degradación de perplejidad (+0,02 PPL frente a BF16) de una receta NVFP4 sin calibración imatrix en un MoE de ~26B, útil para investigadores que comparan esquemas de cuantización.
- Inferencia multimodal en equipos con VRAM limitada: con 15,6 GB de pesos de texto más 642 MB de proyector, permite ejecutar un modelo MoE de ~26B con visión en GPUs de 24 GB (por ejemplo, RTX 4090) o en configuraciones con offload parcial a CPU.
- Extracción y descripción de contenido de imágenes en pipelines de preprocesado: la prueba de lectura de portada de periódico indica que puede transcribir titulares en imágenes, aplicable a digitalización de documentos o catalogación.
- Autocompletado de texto y generación de continuaciones en entornos de desarrollo: al ser un modelo base, encaja en tareas de completion sin instrucciones, como generación de texto libre o prototipado de prompts.
- Base para fine-tuning posterior: al publicarse bajo Apache 2.0 y en formato GGUF, puede servir como punto de partida para ajustes específicos de dominio antes de cuantizar a otros formatos.
- Investigación sobre arquitecturas con capas en bucle: el modelo permite experimentar con la arquitectura `inkling2_loop` y el soporte de loop-slot sharing en llama.cpp, relevante para quienes estudian eficiencia de parámetros mediante reutilización de capas.

## Benchmarks y rendimiento

Perplejidad en un fragmento de corpus wikitext (~60 chunks de 512 tokens, ajustes idénticos, CPU, `llama-perplexity` de llama.cpp master):

| Modelo | PPL |
|---|---|
| Conversión BF16 (pre-cuantización) | 6,3104 ± 0,115 |
| Este artefacto (NVFP4 GGUF) | 6,3314 ± 0,115 |

La degradación es de +0,02 PPL, dentro del ruido de medición. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,6 GB para los pesos de texto en NVFP4 (4,78 BPW) más overhead de contexto y KV cache; ~642 MB adicionales si se usa la torre de visión en BF16.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, encaja en GPUs de 24 GB (RTX 4090, A5000) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en consumer GPU: sí, en GPUs de 24 GB o superiores con cuantización NVFP4; en GPUs de 16 GB requeriría offload parcial a CPU.
- Opciones de despliegue: llama.cpp (requiere build master posterior a los PR #32694 y #32704), `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base-NVFP4-GGUF (este) | ~26,4B (MoE, 128 expertos top-8) | no disponible | Apache 2.0 | GGUF NVFP4 + mmproj BF16 | Base, multimodal, requiere llama.cpp master |
| thinkingmachines/Inkling-2-Mini-Base (original) | ~26,4B | no disponible | Apache 2.0 | safetensors (checkpoint base) | Checkpoint sin cuantizar; expertos NVFP4 en capas 0-19, MXFP8 en 20-23 |
| Otros MoE de ~26B en GGUF | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos alternativos comparables en la búsqueda realizada.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado por instrucciones, no comprende la plantilla de chat de Inkling y funciona mejor con prompting de tipo completion.
- Requiere una build reciente de llama.cpp master (posterior a los PR #32694 y #32704); versiones anteriores no cargan o ejecutan incorrectamente la arquitectura con capas en bucle.
- La visión requiere el archivo `mmproj`; el uso solo de texto funciona sin él.
- Riesgo de alucinación: no documentado en la información disponible, pero esperable en un modelo base sin ajuste por instrucciones.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribución; no se indican restricciones adicionales.
- La cuantización NVFP4 sin calibración imatrix puede degradar tareas sensibles más allá de lo reflejado en la perplejidad; la verificación publicada se limita a wikitext y a una prueba cualitativa de visión.

## Enlaces

- Hugging Face: https://huggingface.co/jan1k/Inkling-2-Mini-Base-NVFP4-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Organización Thinking Machines: https://huggingface.co/thinkingmachines
- PR de llama.cpp #32694: https://github.com/ggml-org/llama.cpp/pull/32694
- PR de llama.cpp #32704: https://github.com/ggml-org/llama.cpp/pull/32704
- Herramienta de cuantización advanced-gguf-quantizer-next: https://github.com/pehmee/advanced-gguf-quantizer-next
