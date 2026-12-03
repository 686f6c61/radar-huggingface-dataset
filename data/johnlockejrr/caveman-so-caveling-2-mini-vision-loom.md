# johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom

## Resumen

Caveling-2-Mini vision (UD-Q4_K_XL) for AMD Loom es un paquete de inferencia multimodal publicado por johnlockejrr que empaqueta el fine-tune Caveling-2-Mini de Caveman en formato Loom IR para su ejecución en hardware AMD Strix Halo. El modelo subyacente es un fine-tune de Inkling-2-Mini de Thinking Machines Lab, un transformer MoE de 26 000 millones de parámetros totales con aproximadamente 3400 millones activos por token y una ventana de contexto de 1 millón de tokens, con capacidades de texto y visión.

La aportación de Caveling es un ajuste fino "attention-only" que recorta el razonamiento repetitivo y el sobrepensamiento del modelo base, manteniendo los expertos, las compuertas de bucle (loop gates), el codificador visual y el drafter MTP byte a byte idénticos al original. Este paquete concreto añade el camino de imagen mediante el codificador inkling2v (ViT con CLS, alineado por padding y fusión de parches 2×2 con proyector GELU-ERF) y el drafter de decodificación especulativa dspark.

El interés del repositorio es fundamentalmente de despliegue: no es un modelo nuevo, sino una distribución optimizada para el runtime hrx-loom 0.3.0 sobre GPU integrada AMD Strix Halo, con ganancias medidas frente a llama.cpp tanto en decodificación (48,5 vs 25,0 tok/s) como, sobre todo, en prefill (2210,7 vs 228,8 tok/s). Está pensado para desarrolladores que quieran ejecutar un MoE multimodal de 26B en hardware de consumo AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Inkling-2-Mini) con codificador visual ViT (inkling2v) y drafter MTP |
| Parametros totales | 26 000 millones (26B) |
| Parametros activos | ~3400 millones (~3,4B) |
| Longitud de contexto | 1 000 000 tokens (1M) segun model card del base |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj-F16.gguf para vision; drafter dspark |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Loom IR (runtime hrx-loom); GGUF en el companion de texto |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) de 26B parámetros totales y unos 3,4B activos por token, con un contexto declarado de 1 millón de tokens y soporte multimodal texto+visión. Incorpora compuertas de bucle (loop gates) y un drafter MTP (multi-token prediction) para decodificación especulativa. El fine-tune Caveling se describe como "attention-only": ajusta únicamente las capas de atención para reducir el razonamiento repetitivo, dejando intactos los expertos, las compuertas, el codificador visual y el drafter, todos byte-idénticos al base. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La ruta de imagen de este paquete usa el codificador inkling2v: un ViT con token CLS, alineación por padding, fusión externa de parches 2×2 compatible con `build_patch_merge_permute` de llama.cpp y un proyector GELU-ERF. El chat procesa bloques `<|content_image|>` por parte con inyección de esfuerzo de razonamiento (thinking-effort). El runtime objetivo es hrx-loom 0.3.0, con decodificación especulativa mediante el drafter dspark.

## Capacidades

- Generación de texto y razonamiento conciso (el fine-tune reduce el sobrepensamiento repetitivo).
- Procesamiento de imágenes: acepta `image_url` en peticiones estilo OpenAI; smoke test verificado con colores sólidos (rojo, verde, azul).
- Razonamiento multimodal texto+imagen en una sola conversación.
- Decodificación especulativa mediante drafter MTP/dspark para acelerar la generación.
- Inyección de esfuerzo de razonamiento (thinking-effort) por petición.
- Servido mediante API compatible con OpenAI (`POST /v1/chat/completions`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal local en hardware AMD Strix Halo: el paquete está optimizado para `hrx-loom` sobre GPU integrada AMD, permitiendo ejecutar un MoE de 26B con visión sin GPU dedicada de datacenter, gracias al formato UD-Q4_K_XL y al backend amdgpu.
- Asistente de razonamiento con contexto muy largo: la ventana de 1M tokens del modelo base permite procesar documentos extensos, historiales de conversación largos o bases de código completas en una sola pasada.
- Análisis de imágenes con descripción y razonamiento: clasificación y descripción de contenido visual (verificado con colores) integrable en flujos de inspección o etiquetado semiautomático.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks existentes sin cambios de código, útil para prototipos y entornos de desarrollo.
- Despliegue de bajo coste en estaciones de trabajo: al caber en hardware de consumo AMD con cuantización Q4, sirve para entornos de investigación donde no hay acceso a A100/H100.
- Evaluación comparativa de runtimes: útil como banco de pruebas para medir el rendimiento de Loom frente a llama.cpp en el mismo modelo y hardware (decodificación, prefill y agregación multi-stream).

## Benchmarks y rendimiento

Rendimiento medido en Strix Halo (llama.cpp con FA off, `-c 32768 -np 4 --kv-unified`, UD crudo frente a Loom):

| Metrica | llama.cpp | Loom |
|---|---:|---:|
| Decodificacion (tok/s, omp) | 25,0 | 48,5 |
| 4 streams agregado (tok/s) | 54,7 (omp×4) | 108,1 (c4_steady) / 99,5 (omp×4) |
| Prefill (tok/s, omp) | 228,8 | 2210,7 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (GPU integrada AMD); backend `amdgpu://` en hrx-loom.
- VRAM estimada: no disponible de forma explícita; con pesos UD-Q4_K_XL de un modelo de 26B, la huella ronda los 14-16 GB, pero es una estimación, no un dato publicado.
- GPU recomendadas: Strix Halo (objetivo declarado). Otras GPU AMD o NVIDIA: no disponible.
- Cabe en GPU de consumo: sí, según el diseño para Strix Halo; otras consumer GPU no confirmadas.
- Despliegue: `hrx-loom >= 0.3.0` (instalación vía `pipx install "hrx-loom[hf]>=0.3.0"`, carga con `loom-fetch`, servido con `loom-serve`). No usar `--parameter_mode=preload` en 0.3.x.
- Latencia/throughput: 48,5 tok/s en decodificación single-stream y 2210,7 tok/s en prefill (medidos en Strix Halo con Loom).
- Recomendación del autor: ejecutar un único servidor ligado a GPU en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Vision | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Caveling-2-Mini vision (este) | 26B | ~3,4B | 1M | Si | Apache-2.0 | Loom (Strix Halo) |
| Inkling-2-Mini (base) | 26B | ~3,4B | 1M | Si | Apache-2.0 | Multiples |
| Caveling-2-Mini (texto, GGUF) | 26B | ~3,4B | 1M | No | Apache-2.0 | llama.cpp y otros |

La comparación con modelos de otros fabricantes (por ejemplo, MoE de tamaño similar con visión) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Paquete específico de runtime: los cuantizados del Hub (NVFP4 / Q4_K_M / mmproj BF16 / dspark) del companion GGUF no son intercambiables con este IR de Loom.
- Dependencia de versión: construido para hrx-loom 0.3.0; en 0.3.x no debe añadirse `--parameter_mode=preload`.
- Solo un servidor ligado a GPU recomendado en Strix Halo; ejecutar varios puede degradar el rendimiento.
- El fine-tune es "attention-only": no mejora capacidades de conocimiento ni de visión respecto al base, solo el estilo de razonamiento.
- Idiomas soportados no declarados; riesgo de comportamiento inconsistente fuera del inglés.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones de fidelidad.
- Sesgos: no documentados en la información disponible.
- Uso comercial permitido por licencia Apache-2.0, pero conviene verificar las condiciones del modelo base y del fine-tune por separado.
- El repositorio tiene 0,0 GB de tamaño declarado y 268 descargas, lo que sugiere que los pesos se resuelven vía `loom-fetch` desde orígenes del companion; verificar disponibilidad de artefactos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-vision-loom
- Modelo base (fine-tune): https://huggingface.co/caveman-so/caveling-2-mini
- Companion GGUF de texto: https://huggingface.co/johnlockejrr/caveman-so-Caveling-2-Mini-GGUF
- GGUF upstream de Caveling: https://huggingface.co/caveman-so/caveling-2-mini-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Apoyo al autor: https://ko-fi.com/johnlockejrr
