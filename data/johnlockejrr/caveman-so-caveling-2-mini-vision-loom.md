# johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom

## Resumen

Caveling-2-Mini vision (UD-Q4_K_XL) for AMD Loom es un paquete multimodal empaquetado para el runtime hrx-loom 0.3.0 de AMD, orientado a hardware Strix Halo. Deriva del fine-tune caveman-so/caveling-2-mini, una adaptacion de razonamiento conciso del modelo base thinkingmachines/Inkling-2-Mini de Thinking Machines Lab, que es una arquitectura MoE de 26.000 millones de parametros totales con aproximadamente 3.400 millones activos y 1M de tokens de contexto, con soporte de texto y vision.

El paquete combina los pesos de texto cuantizados en UD-Q4_K_XL, el proyector multimodal mmproj-F16.gguf y un drafter de decodificacion especulativa dspark, todo alineado con el formato intermedio (IR) de Loom. Su relevancia radica en que permite ejecutar inferencia multimodal con decodificacion especulativa sobre GPU integrada AMD Strix Halo, con mejoras de rendimiento sustanciales frente a llama.cpp segun los datos del propio autor.

El modelo resuelve el problema de desplegar un MoE multimodal de gran contexto en hardware de consumo AMD sin GPU dedicada, aprovechando el runtime Loom para acelerar prefill y decodificacion mediante especulacion y un formato de pesos especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con vision encoder CLS ViT y drafter MTP |
| Parametros totales | 26B (segun el modelo base Inkling-2-Mini) |
| Parametros activos | ~3.4B (segun el modelo base Inkling-2-Mini) |
| Longitud de contexto | 1M tokens (segun el modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj en F16; drafter dspark |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (empaquetado en IR de Loom) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Inkling-2-Mini de Thinking Machines Lab: un modelo MoE de 26B parametros totales con aproximadamente 3.4B activos, ventana de contexto de 1M tokens y capacidad multimodal texto+vision. El encoder de vision es un CLS ViT con pad-align, merge 2x2 patch-outer compatible con `build_patch_merge_permute` de llama.cpp y proyector GELU-ERF. El chat usa bloques `<|content_image|>` por parte con inyeccion de thinking-effort.

El fine-tune de Caveman (caveling-2-mini) es un ajuste attention-only que reduce el sobrepensamiento repetitivo, dejando los expertos, las compuertas de loop, el encoder de vision y el drafter MTP byte-identicos al modelo base. El paquete de Loom anade un drafter dspark para decodificacion especulativa y un mmproj-F16.gguf compartido. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking-effort inyectado).
- Comprension de imagenes mediante el encoder de vision inkling2v (CLS ViT con merge 2x2).
- Razonamiento multi-paso y cadenas de pensamiento concisas (fine-tune orientado a reducir sobrepensamiento).
- Decodificacion especulativa mediante drafter dspark para acelerar la generacion.
- Conversaciones multi-turno con contexto de hasta 1M tokens (segun el modelo base).
- Soporte de bloques de imagen por parte en el chat (`<|content_image|>`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en Strix Halo: el modelo puede procesar imagenes y texto en un equipo con GPU integrada AMD, usando Loom como runtime y aprovechando la decodificacion especulativa para respuestas interactivas.
- Analisis de documentos con imagenes y texto largo: gracias al contexto de hasta 1M tokens del modelo base, puede ingerir documentos extensos con figuras y responder preguntas sobre ellos.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y puede recibir imagenes del usuario (capturas, productos) mediante el endpoint OpenAI-style `image_url`.
- Clasificacion y descripcion de imagenes en pipelines locales: el encoder CLS ViT permite tareas de vision basicas (reconocimiento de color, objetos simples) verificadas en el smoke test del autor.
- Prototipado de agentes con razonamiento conciso: el fine-tune reduce el sobrepensamiento, lo que resulta util en bucles de agente donde la latencia y el coste de tokens importan.
- Inferencia en produccion sobre hardware AMD sin CUDA: despliegue via `loom-serve` con endpoint `/v1/chat/completions` compatible con OpenAI, adecuado para entornos que no disponen de GPUs NVIDIA.
- Evaluacion de decodificacion especulativa: el paquete incluye el drafter dspark, util para experimentar con tecnicas de aceleracion en MoE de gran contexto.

## Benchmarks y rendimiento

El autor publica metricas de rendimiento comparando llama.cpp y Loom sobre Strix Halo (llama.cpp con FA off, `-c 32768 -np 4 --kv-unified`, UD raw):

| Metrica | llama.cpp (Strix) | Loom |
|---|---:|---:|
| Decode | 25.0 (omp) | 48.5 (omp) |
| Streams4 aggregate | 54.7 (omp x4) | 108.1 (c4_steady) / 99.5 (omp x4) |
| Prefill | 228.8 (omp) | 2210.7 (omp) |

Smoke test cualitativo: texto `4`; imagenes solidas rojo/verde/azul respondidas como `red` / `Green` / `Blue`.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con cuantizacion UD-Q4_K_XL de un MoE de 26B parametros totales, la huella de pesos se situa en el orden de decenas de GB, pensada para memoria unificada de Strix Halo.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el objetivo declarado; no se indican GPUs NVIDIA.
- Cabe en consumer GPU: disenado para GPU integrada AMD Strix Halo; no se especifica compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: hrx-loom (`pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch`, `loom-serve`) con `--device=amdgpu://?completion_spin_ns=4294967295` y `--pool_backing=fixed`; endpoint `/v1/chat/completions` estilo OpenAI. En hrx-loom 0.3.x no anadir `--parameter_mode=preload`.
- Latencia y throughput: segun la tabla del autor, decode 48.5 tok/s (omp) y prefill 2210.7 (omp) en Loom frente a 25.0 y 228.8 en llama.cpp sobre Strix Halo.
- Nota de despliegue: servir con un unico servidor ligado a GPU en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Runtime |
|---|---|---|---|---|---|
| Caveling-2-Mini vision (Loom) | 26B MoE / ~3.4B activos | 1M | Si | Apache-2.0 | hrx-loom (AMD) |
| caveman-so/caveling-2-mini | 26B MoE / ~3.4B activos | 1M | Si | Apache-2.0 | GGUF / llama.cpp |
| thinkingmachines/Inkling-2-Mini | 26B MoE / ~3.4B activos | 1M | Si | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos GGUF del Hub de caveman-so/caveling-2-mini-GGUF (NVFP4 / Q4_K_M / mmproj BF16 / dspark) no son intercambiables directamente con este IR de Loom.
- El paquete esta orientado especificamente a hrx-loom 0.3.0 y Strix Halo; no se garantiza funcionamiento en otros runtimes o GPUs.
- En hrx-loom 0.3.x no se debe anadir `--parameter_mode=preload`.
- El modelo base tiene 1M de contexto, pero el rendimiento real con contextos muy largos no esta medido en la informacion disponible.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se confirma cobertura multilingue.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes upstream (Inkling-2-Mini y caveling-2-mini).
- El fine-tune de Caveman modifica solo atencion para reducir sobrepensamiento; el resto de componentes es byte-identico al base, por lo que hereda sus limitaciones.
- La model card incluye enlaces de donacion y contacto del autor; no son requisitos tecnicos.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-GGUF
- Fine-tune Caveling: https://huggingface.co/caveman-so/caveling-2-mini
- Upstream GGUF: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Ko-fi del autor: https://ko-fi.com/johnlockejrr
