# freesilicon/PocketCoder-13B-A3B

## Resumen
PocketCoder-13B-A3B v5.3 es un modelo de lenguaje de tipo Mixture-of-Experts asimétrico desarrollado por FreeSilicon, orientado a ejecución local en dispositivos con recursos limitados (smartphones de 16 GB, portátiles y GPUs de escritorio). Deriva del modelo base thinkingmachines/Inkling-2-Mini mediante un proceso de poda y entrenamiento de ajuste documentado como clean-room bajo licencia Apache 2.0, y se distribuye principalmente en formato GGUF con una cuantización mixta M8 (Q8_0 en tensores de atención y Q4_0 en expertos y embeddings).

El modelo combina 13.836 millones de parámetros totales con aproximadamente 3B activos por token (top-8 sobre 1.536 expertos enrutados), lo que permite un artefacto de 7,95 GB que cabe en un Pixel 10/11 con 16 GB de RAM. Su enfoque declarado es actuar como operador de teléfono en Linux/Arch ARM/Hyprland, generador de código (incluido GLSL) y modelo de tool calling con salida JSON estricta.

Su relevancia actual radica en la combinación de licencia permisiva (Apache 2.0), tamaño apto para edge y un entrenamiento Stage 4 con GRPO y STE fake-quant sobre prompts públicos y verificadores locales (glslangValidator, spirv-val, clang, validación de JSON Schema), lo que lo posiciona como una alternativa auditable para despliegue on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE asimétrico con bucle (inkling2_loop); expertos por capa Pre=56 / Core=76 / Post=48, 1.536 expertos enrutados, top-8 |
| Parametros totales | 13.836.254.208 (13,84B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF M8 mixto: Q8_0 (71 tensores de atención sensibles), Q4_0 (155 tensores de expertos/embeddings), F32 (478 tensores de normas, routers y controladores de bucle); 0 tensores IQ4_XS |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (artefacto principal de 7,95 GB); adaptadores LoRA/ExpertLoRA en safetensors (r=16, alpha=32, 438,96 MB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Mixture-of-Experts asimétrica con mecanismo de bucle (inkling2_loop), derivada de thinkingmachines/Inkling-2-Mini (commit c9d028302cd0f035fdf8e7e91f089a4ce94d2195). La asimetría se manifiesta en el número de expertos enrutados según la sección de la red: 56 en Pre, 76 en Core y 48 en Post, con 1.536 expertos totales y enrutamiento top-8, lo que da lugar a ~3B parámetros activos sobre 13,84B totales. El artefacto GGUF requiere un parche de 12 líneas en llama.cpp (src/models/inkling2.cpp) para soportar la inferencia con expertos asimétricos.

El entrenamiento Stage 4 consistió en GRPO con STE fake-quant en línea, 96 pasos con G=4 (384 rollouts) y kl_beta=0,08 anclado al modelo BF16 clean-room v5.2. Los prompts utilizados son estrictamente públicos Apache 2.0 y la verificación es local y determinista mediante glslangValidator 16.7.0, spirv-val v2026.4, clang/clang++, python3 -I, validación de JSON Schema estricta y PhoneOperatorRewardVerifier. Según la model card, no se emplearon trazas de APIs cerradas y la procedencia se documenta en provenance_manifest.json. El proceso incluye poda respecto al modelo base.

## Capacidades
- Generación de texto conversacional en inglés.
- Generación de código, con énfasis declarado en GLSL y cómputo de shaders.
- Tool calling y function calling con salida JSON estricta validada contra JSON Schema.
- Operación de teléfono y agentes multi-paso en Linux/Arch ARM/Hyprland (etiqueta phone-operator).
- Capacidades de razonamiento multi-paso implícitas en el diseño de agente; no se documenta un modo thinking explícito.
- Ejecución on-device en ARM64 CPU, Apple Silicon Metal, GPUs y acelerador FreeTPU (Tensor G5 EdgeTPU).
- Soporte multilingüe limitado al inglés (language: en).

## Casos de uso
- Automatización de teléfono Android/Linux: el modelo actúa como phone-operator lanzando comandos en Hyprland/Arch ARM con salida JSON estricta, aprovechando su tamaño de 7,95 GB para caber en 16 GB de RAM junto al sistema operativo.
- Asistente de código para shaders GLSL: genera y valida shaders en pipelines locales donde el verificador glslangValidator/spirv-val se ejecuta en el mismo dispositivo, cerrando el bucle sin llamadas a API externas.
- Tool calling en agentes de borde: integración en asistentes que necesitan emitir llamadas a funciones con esquema JSON estricto, con latencia baja al ejecutarse en CPU ARM64 o en la EdgeTPU del Pixel 10/11.
- Automatización de escritorio Linux: scripting asistido en entornos Arch ARM/Hyprland para tareas de configuración y gestión de ventanas, donde el modelo interpreta instrucciones y produce comandos estructurados.
- Copiloto de código en portátiles Apple Silicon: uso con llama.cpp/Metal como asistente de autocompletado y generación de fragmentos en C/C++ y Python, aprovechando que el artefacto GGUF es universal para Metal.
- Evaluación y prototipado de modelos MoE en edge: base para experimentos de cuantización mixta y enrutamiento asimétrico en hardware de consumo, con adaptadores LoRA publicados para reproducir el ajuste Stage 4.
- Despliegue en entornos con requisitos de auditoría: al ser clean-room Apache 2.0 con manifiesto de procedencia y verificadores deterministas, encaja en organizaciones que exigen trazabilidad del entrenamiento y de los datos.

## Benchmarks y rendimiento
Los únicos resultados publicados en la información disponible son evaluaciones internas del autor (no benchmarks estándar como MMLU o HumanEval):

| Evaluación | v5.3 M8 | v5.2 Q4_0 | v5.2 IQ4_XS | BF16 |
|---|---:|---:|---:|---:|
| Composite retenido | 335/360 (93,06%) | 333/360 | 334/360 | 336/360 |
| phone_eval | 99,0% (198/200; 0/16 unsafe) | no disponible | no disponible | no disponible |
| twin_eval_hard | 100,0% (30/30) | no disponible | no disponible | no disponible |

Rendimiento en dispositivo (Pixel 10 Pro Fold y Pixel 11 Pro XL, ARM64 CPU): +16,3% en prefill y +16,5% en decode frente a v5.2-Q4_0; +44% a +112% frente a v5.2-IQ4XS en ejecuciones ABBA con el dispositivo refrigerado, con perplejidad on-device equivalente (+0,44%).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM/RAM estimada: el artefacto GGUF M8 ocupa 7,95 GB (7.949.807.552 bytes); se necesita margen adicional para el contexto KV y el runtime, por lo que el objetivo declarado es un dispositivo de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; se mencionan Apple Silicon (Metal) y GPUs de escritorio como destinos compatibles.
- Cabe en GPU de consumo: sí, en GPUs con al menos ~8-10 GB de VRAM efectiva para el artefacto completo; el autor no detalla modelos concretos como RTX 4090.
- Aceleradores específicos: Tensor G5 EdgeTPU en Pixel 10/11 mediante FreeTPU (libfreetpu) y el backend ggml-freetpu (PR ggml-org/llama.cpp#33715); también ARM64 CPU.
- Opciones de despliegue: llama.cpp (con el parche obligatorio para expertos asimétricos), runtime FreeTPU, freesched como planificador heterogéneo Android/Linux, y mesa/FreePVR Volcanic Vulkan ICD para GPUs de Pixel 10/11.
- Latencia y throughput: no se publican valores absolutos de tokens/s; solo mejoras relativas (+16,3% prefill, +16,5% decode frente a v5.2-Q4_0 en Pixel 10 Pro Fold y Pixel 11 Pro XL).

## Comparativa con modelos similares

| Modelo | Expertos enrutados | Params totales / activos | GGUF flagship | phone_eval | Hardware objetivo | Licencia |
|---|---|---:|---:|---:|---|---|
| PocketCoder-13B-A3B v5.3 | 56/76/48 (top-8) | 13,84B / ~3B | 7,95 GB | 99,0% (198/200) | Móviles 16 GB (Pixel 10/11), portátiles | Apache 2.0 |
| PocketCoder-17B-A3B | 80 (top-8) | 16,89B / ~3,4B | 9,61 GB | 96,0% (192/200) | Portátiles 16-24 GB, Apple Silicon, edge | no disponible en la información |
| DesktopCoder-26B-A3B | 128 (top-8, sin podar) | 26,07B / ~3,4B | 14,59 GB | 92,0% (184/200) | Workstations 24+ GB, Apple Silicon, GPUs | no disponible en la información |

Los tres pertenecen a la misma familia FreeSilicon Looped-MoE Coder. Frente a ellos, PocketCoder-13B-A3B es el más pequeño en total de parámetros y en tamaño de artefacto, con la mayor puntuación declarada en phone_eval, a costa de una poda más agresiva de expertos.

## Limitaciones y advertencias
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Longitud de contexto: no disponible en la información proporcionada, lo que impide planificar cargas con ventanas largas.
- Sesgos: no se documentan análisis de sesgo; al derivar de un modelo base y entrenarse con prompts públicos específicos, el comportamiento fuera de las tareas de código, tool calling y operación de teléfono no está caracterizado.
- Alucinación: las evaluaciones publicadas (phone_eval, twin_eval_hard, composite) son internas y centradas en tareas estructuradas; no hay mediciones de alucinación en texto libre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el parche de llama.cpp y los componentes FreeTPU/freesched/mesa tienen sus propias condiciones que deben revisarse.
- Dependencia de parche: la inferencia correcta requiere aplicar el parche de 12 líneas en llama.cpp para expertos asimétricos; sin él, el modelo no funciona como se espera.
- Verificación limitada: los benchmarks son del propio autor, sin comparación con modelos externos de referencia; la reproducibilidad depende de los verificadores locales y del manifiesto de procedencia.
- Hardware específico: parte de las mejoras anunciadas (FreeTPU, EdgeTPU) solo aplican a Pixel 10/11; en otras plataformas el rendimiento puede diferir.
- Tamaño de repo: 57,5 GB en el Hub, lo que implica múltiples revisiones y artefactos; hay que seleccionar el fichero GGUF concreto y verificar su SHA-256.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio FreeTPU: https://github.com/freesilicon/freetpu
- Repositorio FreeSched: https://github.com/freesilicon/freesched
- Repositorio Mesa/FreePVR: https://github.com/freesilicon/mesa
- PR de llama.cpp para backend FreeTPU: https://github.com/ggml-org/llama.cpp/pull/33715
- Organización FreeSilicon en GitHub: https://github.com/freesilicon
- Artefacto Maven de freesched-android: https://central.sonatype.com/artifact/io.github.freesilicon/freesched-android/0.2.0
- Modelos relacionados: https://huggingface.co/freesilicon/PocketCoder-17B-A3B y https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- Revisiones anteriores: https://huggingface.co/freesilicon/PocketCoder-13B-A3B/tree/v5.2 y https://huggingface.co/freesilicon/PocketCoder-13B-A3B/tree/v4
