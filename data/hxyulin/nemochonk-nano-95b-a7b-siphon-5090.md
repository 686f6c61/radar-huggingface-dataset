# hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090

## Resumen

NemoChonk-Nano-95B-A7B-Siphon-5090 es una cuantizacion de 8 bits del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario hxyulin. El checkpoint emplea una receta propia denominada `5090-maxq-v3-g256` que combina cuantizacion vectorial AbsVQ, rotaciones Hadamard por bloques, LDLQ (LDL quantization) y un formato de escalas por grupo de 256 elementos, con el objetivo de reducir el espacio en disco y en VRAM hasta unos 29,66 GiB para GPU, permitiendo ejecutar un modelo MoE de 95B parametros en una unica RTX 5090 de 32 GB.

El modelo base es un transformer MoE con atencion y capas de expertos enrutados (arquitectura etiquetada como `mistral5`), con 28 capas de MoE enrutado de tipo `clamped ReLU²`, 512 expertos por capa, routing top-8 y proyecciones `768 ↔ 4096`. El checkpoint cuantizado incluye un drafter MTP de 3 tokens empaquetado y soporta contextos de hasta 512K tokens en VRAM mediante una cache KV NVFP4 alojada en memoria unificada (UVA).

La relevancia de este checkpoint radica en que demuestra que un MoE de 95B parametros puede servirse en hardware de consumo con velocidades de decodificacion de 184-223 tok/s en RTX 5090 y 49-71 tok/s en Apple M5 Max, con una degradacion de calidad medida (MeanKL OOD de 0,0569 y Top-1 del 92,52% sobre un conjunto de 816 tokens de seis dominios). No obstante, la informacion disponible sobre el modelo base es limitada y procede casi exclusivamente de la model card del propio cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `mistral5`), 28 capas de MoE enrutado con `clamped ReLU²`, 512 expertos por capa, routing top-8; proyecciones `768 ↔ 4096` |
| Parametros totales | 32.219.949.535 segun metadatos del Hub (el nombre del repositorio indica 95B-A7B, discrepancia no aclarada en la informacion disponible) |
| Parametros activos | A7B segun el nombre del modelo; no se detalla el numero exacto en la informacion disponible |
| Longitud de contexto | Hasta 512K tokens (524.288) verificados en RTX 5090 con cache KV NVFP4 en UVA; la variante `Siphon-5090-1M` alcanza 1M en UVA |
| Tipos de cuantizacion | 8 bits (AbsVQ-8D-256 a 2,06 bpw en W2; AbsVQ-8D-16 a 1,56 bpw eliminado en V3); escalas FP16 `g256` por grupo de 256; cache KV NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors; libreria de inferencia `siphon` |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts con 28 capas de MoE enrutado que emplean activacion `clamped ReLU²` y un routing top-8 sobre 512 expertos por capa. Cada capa proyecta un vector latente compartido de 768 dimensiones (`h_lat`) hacia 512 expertos con matrices `W1_e ∈ R^{4096 × 768}`. La model card menciona un espacio rotado con Hadamard por bloques de la forma `H_768 = I_3 ⊗ H_256`, lo que sugiere una rotacion en tres bloques de 256 dimensiones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El checkpoint cuantizado aplica tres tecnicas principales. Primero, cuantizacion vectorial AbsVQ con grupos de 256 elementos a 2,06 bpw en `W2`, sustituyendo las capas de 1,56 bpw de versiones anteriores. Segundo, LDLQ de bloques completo de 768×768 con propagacion de error entre chunks (`ch = 2 → 1 → 0`) sobre `W1`, usando la matriz de segundos momentos `Σ_lat = E[h_lat h_lat^T]` calculada por capa (63 MiB en total). Tercero, LDLQ con `GH^0.5` de 26 bloques sobre `W2`. La model card afirma que el 66,5% de la energia de Frobenius de `Σ_lat` reside en los bloques fuera de la diagonal, lo que justifica el LDLQ entre chunks. El checkpoint incluye ademas un drafter MTP de 3 tokens de 0,64 GiB para decodificacion especulativa.

## Capacidades

- Generacion de texto en modo `text-generation`.
- Razonamiento cientifico de nivel doctoral: la model card reporta 24/30 (80,0%) en GPQA-Diamond con `n=30`.
- Razonamiento multi-paso y decodificacion especulativa mediante el drafter MTP de 3 tokens empaquetado.
- Contexto largo: hasta 512K tokens verificados en RTX 5090 y 1M en la variante `Siphon-5090-1M`.
- Ejecucion en hardware de consumo: RTX 5090 (32 GB) y Apple Silicon M5 Max (128 GB).
- Compatibilidad con kernels CUDA (`sm_120a`, `sm_89`) y Metal (MSL 3.1) compilados desde `stdlib/mistral5.lam`.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE de gran tamano en una unica GPU de consumo: el checkpoint ocupa 29,66 GiB de VRAM (incluyendo el drafter MTP) y cabe en una RTX 5090 de 32 GB, lo que permite servir el modelo sin infraestructura de centro de datos.
- Analisis de documentos largos: con 512K tokens de contexto en VRAM, el modelo puede procesar libros completos, bases de codigo o expedientes extensos en una sola pasada sin tecnicas de chunking.
- Evaluacion de razonamiento cientifico: el rendimiento de 24/30 en GPQA-Diamond a 183,9 tok/s sostenidos lo hace adecuado para pipelines de evaluacion automatizada de preguntas de nivel doctoral.
- Prototipado de investigacion en cuantizacion: el checkpoint sirve como referencia reproducible para estudiar el impacto de AbsVQ, Hadamard y LDLQ sobre la calidad de un MoE, con metricas OOD de MeanKL y Top-1 publicadas.
- Despliegue en Apple Silicon: con 49-71 tok/s en M5 Max y carga en caliente de 6-14 s, es viable para asistentes locales en portatiles de gama alta.
- Servicio de generacion de codigo en entornos con restricciones de privacidad: la model card menciona pruebas con codigo Rust y la licencia Apache 2.0 permite uso comercial, aunque no se documenta soporte de tool calling.
- Comparacion de recetas de cuantizacion: la linea de checkpoints companion (`Siphon-5090`, `Siphon-5090-1M`, `Siphon-24G`, `NVFP4`) permite medir el compromiso entre tamano, contexto y calidad (MeanKL de 0,0569 a ~0,0000).

## Benchmarks y rendimiento

| Metrica | Siphon-5090 (V3) | Siphon-5090-1M (V3) | Siphon-24G (V3) | NVFP4 (lossless) | Nativo 53 GiB |
|---|---:|---:|---:|---:|---:|
| MeanKL OOD (816 tokens, 6 dominios) | 0,0569 | 0,0950 | 0,1594 | ~0,0000 (132,8 dB) | no disponible |
| Top-1 OOD | 92,52% (755/816) | 88,97% | 86,76% | ~100% | no disponible |
| Top-5 OOD | 99,88% (815/816) | no disponible | no disponible | no disponible | no disponible |
| MaxKL OOD | 0,9750 | no disponible | no disponible | no disponible | no disponible |
| GPQA-Diamond (`n=30`) | 24/30 (80,0%, 92,3% parsed) | 21/30 (70,0%) | no disponible | 23/30 (76,7%) | 23/30 (92,0% parsed) |
| VRAM / disco | 29,66 GiB | 26,28 GiB | 23,10 GiB | 58,39 GiB | 53 GiB |
| Velocidad RTX 5090 | 184-223 tok/s | 183-240 tok/s | no disponible | no disponible | no disponible |
| Velocidad M5 Max | 49-71 tok/s | no disponible | 49-65 tok/s | 37 tok/s | no disponible |

La model card reporta tambien que la version V3 reduce el MeanKL OOD un 48,7% respecto a v1 (de 0,1107 a 0,0569) y mejora el Top-1 del 86,52% al 92,52%. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 29,66 GiB en GPU para el checkpoint `Siphon-5090` V3, incluyendo los 40 bloques transformer y el drafter MTP de 0,64 GiB; los 1,50 GiB de `embed_tokens` se fijan en memoria de host en GPUs de 36 GB o menos.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, `sm_120a`) para el checkpoint principal; GPUs de 24 GB (RTX 4090, RTX 3090) con la variante `Siphon-24G` (23,10 GiB); GPUs de 64-128 GB o PRO 6000 para el repack NVFP4 (58,39 GiB).
- Apple Silicon: M5 Max de 128 GB con Metal, cargando 31,16 GiB en memoria unificada.
- Opciones de despliegue: motor `siphon` con kernels CUDA y Metal generados desde Laminar (`stdlib/mistral5.lam`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: carga en frio de 1,88-1,91 s en RTX 5090; decodificacion plana de 184,36 tok/s y con MTP de 3 tokens de 188,11 tok/s (2,08 tok/rd); en M5 Max, carga en frio de 32,77 s (6-14 s en caliente), 49,11 tok/s plana y 70,91 tok/s con MTP (1,44×, 2,54 tok/rd). En la evaluacion GPQA-Diamond se sostuvieron 183,9 tok/s de media con pico de 223,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad OOD (MeanKL / Top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Siphon-5090 (V3) | 95B-A7B (32,2B en metadatos Hub) | 512K en VRAM | 0,0569 / 92,52% | Apache 2.0 | Hugging Face, 41 descargas |
| Siphon-5090-1M (V3) | 95B-A7B | 512K VRAM / 1M UVA | 0,0950 / 88,97% | Apache 2.0 | Hugging Face |
| Siphon-24G (V3) | 95B-A7B | 24 GB GPUs | 0,1594 / 86,76% | Apache 2.0 | Empaquetable via CLI |
| NVFP4 (lossless) | 95B-A7B | 64-128 GB Mac / PRO 6000 | ~0,0000 / ~100% | Apache 2.0 | Hugging Face |
| Modelo base `NemoChonk-Nano-95B-A7B-Preview` | 95B-A7B | no disponible | referencia nativa (53 GiB) | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion procede casi exclusivamente de la model card del cuantizador; no hay documentacion independiente sobre el modelo base ni sobre sesgos conocidos.
- Existe una discrepancia entre el nombre del repositorio (95B-A7B) y los parametros totales reportados por los metadatos del Hub (32.219.949.535), no aclarada en la informacion disponible.
- La cuantizacion introduce degradacion medible: MeanKL OOD de 0,0569 y Top-1 del 92,52% frente al ~100% del repack NVFP4; en GPQA-Diamond el modelo cuantizado obtiene 24/30 frente a 23/30 del nativo, diferencia dentro de un `n=30` pequeno.
- Las evaluaciones publicadas son de tamano reducido (816 tokens OOD y 30 preguntas GPQA-Diamond), por lo que la generalizacion a otras tareas no esta verificada.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- No se documenta soporte de tool calling, function calling ni uso agentico, lo que limita su integracion en pipelines que requieran esas capacidades.
- El despliegue depende de los motores propios `siphon` y `laminar`, con kernels compilados para `sm_120a`, `sm_89` y Metal; no se menciona compatibilidad con stacks estandar como vLLM o llama.cpp.
- El contexto maximo de 512K en RTX 5090 depende de la cache KV NVFP4 en memoria unificada (UVA), una configuracion especifica del motor que puede no ser portable.
- La licencia Apache 2.0 permite uso comercial, pero la cadena de licencias del modelo base no se detalla en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Checkpoint Siphon-5090-1M: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-Siphon-5090-1M
- Checkpoint NVFP4: https://huggingface.co/hxyulin/NemoChonk-Nano-95B-A7B-NVFP4
- Motor Siphon: https://github.com/hxyulin/siphon-engine
- Lenguaje Laminar: https://github.com/hxyulin/laminar
- Kernels Mistral 5 en Laminar: https://github.com/hxyulin/laminar/blob/main/stdlib/mistral5.lam
