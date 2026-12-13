# freesilicon/PocketCoder-13B-A3B

## Resumen

PocketCoder-13B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) asimétrico desarrollado por FreeSilicon, derivado del modelo base thinkingmachines/Inkling-2-Mini. Está diseñado específicamente para ejecutarse en dispositivos de gama alta con recursos limitados, como smartphones de 16 GB (Google Pixel 10/11 con Tensor G5), portátiles Apple Silicon y GPUs de escritorio, manteniendo un tamaño de archivo GGUF por debajo de los 7,95 GB.

El modelo combina 13.836 mil millones de parámetros totales con aproximadamente 3 mil millones de parámetros activos por token, gracias a una arquitectura MoE asimétrica con 1.536 expertos distribuidos en tres bloques (preludio, núcleo y postludio) con presupuestos de expertos diferenciados (56/76/48). Está orientado a tareas de operación de teléfono, programación, computación GLSL y tool calling con salida JSON estricta.

Su relevancia actual radica en su licencia Apache-2.0 limpia (clean-room), su enfoque en inferencia en el borde (edge) y su integración con el runtime FreeTPU para el acelerador EdgeTPU del Tensor G5, lo que lo posiciona como una opción poco habitual para despliegue en dispositivos móviles sin depender de APIs cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE asimétrico (Pre=56 / Core=76 / Post=48 expertos por capa, top-8) |
| Parametros totales | 13.836.254.208 (13,84B) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0, Q8_0, IQ4_NL, IQ4_XS, F32 (normas/routers/loop) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE asimétrica con 24 capas organizadas en tres bloques: capas de preludio (0..5) con 56 expertos, capas de núcleo (6..17) con 76 expertos y bucle 3x, y capas de postludio (18..23) con 48 expertos. En total suma 1.536 expertos con enrutamiento top-8. Esta asimetría requiere un parche de 12 líneas en llama.cpp (incluido en el repositorio) para que el runtime soporte presupuestos de expertos distintos por capa, ya que la implementación estándar asume un valor uniforme de `n_expert`.

El post-entrenamiento de la versión v5.2 (stage3a_rft) se realizó exclusivamente con datos públicos Apache-2.0 mediante self-play y rollouts on-policy (429 muestras del modelo v5.1 clean-room y 135 del Inkling-2-Mini base). El filtrado se hizo con verificadores deterministas locales: glslangValidator 16.7.0, spirv-val v2026.4, clang/clang++, python3 -I, validación estricta de JSON Schema y PhoneOperatorRewardVerifier. No se utilizaron trazas de APIs cerradas; las 564 muestras fueron re-verificadas de forma independiente según el manifiesto de procedencia incluido.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Generación y ejecución de código (code_exec), con énfasis en C/C++ y Python.
- Computación GLSL y validación de shaders (glslangValidator, spirv-val).
- Tool calling estricto con salida JSON Schema validada.
- Operación de teléfono (Phone Operator): control de interfaz en Linux/Arch ARM con Hyprland.
- Razonamiento multi-paso y agentes (twin_eval_hard reportado al 100% en la variante Q4_0).
- Capacidades multilingües limitadas al inglés.
- Modo de bucle (loop) en capas de núcleo para reutilización de cómputo.

## Casos de uso

- Operación de teléfono automatizada: el modelo puede ejecutar comandos y controlar la interfaz de un Pixel 10 con Arch ARM y Hyprland, integrándose vía FreeTPU y freesched para orquestar tareas multi-paso en el dispositivo.
- Asistente de programación en el borde: genera y valida código C/C++ y Python directamente en el móvil o portátil, usando los verificadores locales (clang, python3 -I) para filtrar salidas antes de ejecutarlas.
- Desarrollo de shaders GLSL: produce y valida shaders con glslangValidator y spirv-val, útil en pipelines de gráficos que necesitan iteración rápida sin conexión a la nube.
- Tool calling en agentes ligeros: su salida JSON estricta y validada por esquema lo hace adecuado para integrarse en pipelines de automatización que requieren llamadas a funciones fiables en dispositivos con poca memoria.
- Automatización de escritorio Linux: control de ventanas y flujos en Hyprland mediante comandos generados y verificados, con despliegue en portátiles Apple Silicon o GPUs de escritorio.
- Inferencia offline en smartphones de 16 GB: al caber en 7,95 GB en Q4_0, permite asistentes locales sin conexión en Pixel 10/11 con Tensor G5 vía FreeTPU.
- Prototipado de agentes en Apple Silicon: la variante POCKET_Q8LOOP_IQ4XS está pensada para GPU/Metal/CPU, permitiendo desarrollar y evaluar agentes en un Mac antes de desplegarlos en el móvil.

## Benchmarks y rendimiento

Evaluación held-out de 360 prompts (200 phone_eval, 30 glsl_compute, 50 json_tool_hard, 30 twin_eval_hard, 50 code_exec) sobre Apple M5 Max en Metal:

| Metrica | Q4_0 | POCKET_Q8LOOP_IQ4XS |
|---|---|---|
| Phone-Operator Eval (BF16) | 99,0% (198/200, 0/16 unsafe) | no disponible |
| code_exec | 92% | no disponible |
| twin_eval_hard | 100% | no disponible |
| glsl_compute | no disponible | 83,3% |
| json_tool_hard | no disponible | 84,0% |

Comparativa de familia (Phone-Operator Eval en BF16):

| Modelo | Expertos | Total/Activos | GGUF | Phone-Operator Eval |
|---|---|---|---|---|
| PocketCoder-13B-A3B (v5.2) | 56/76/48 (top-8) | 13,84B / ~3B | 7,91–7,95 GB | 99,0% (198/200) |
| PocketCoder-17B-A3B | 80 (top-8) | 16,89B / ~3,4B | 9,61 GB | 96,0% (192/200) |
| DesktopCoder-26B-A3B | 128 (top-8) | 26,07B / ~3,4B | 14,59 GB | 92,0% (184/200) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 7,91 GB (Q4_0) o 7,95 GB (POCKET_Q8LOOP_IQ4XS) para los pesos; añadir overhead de contexto y runtime.
- Smartphones: Google Pixel 10/11 (Tensor G5, 16 GB) mediante FreeTPU y el backend ggml-freetpu (PR llama.cpp #33715).
- Apple Silicon: Macs con Metal (evaluado en Apple M5 Max).
- GPUs de escritorio: apto para GPUs consumer con al menos 8 GB de VRAM (RTX 3060/4060 y superiores); no se especifican modelos concretos en la información.
- Opciones de despliegue: llama.cpp (>= b12611) con el parche de expertos asimétricos aplicado, backend FreeTPU/EdgeTPU, Metal, CPU. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PocketCoder-13B-A3B | 13,84B | ~3B | no disponible | Apache-2.0 | GGUF en HF |
| PocketCoder-17B-A3B | 16,89B | ~3,4B | no disponible | Apache-2.0 (misma familia) | GGUF en HF |
| DesktopCoder-26B-A3B | 26,07B | ~3,4B | no disponible | Apache-2.0 (misma familia) | GGUF en HF |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | HF |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Soporte exclusivamente en inglés; no se declaran otros idiomas.
- Requiere aplicar un parche a llama.cpp para cargar los GGUF; la versión estándar falla por la asimetría de expertos.
- Longitud de contexto no documentada, lo que limita su uso en conversaciones o documentos largos sin validación previa.
- Riesgo de alucinación inherente a modelos de ~3B activos; el filtrado por verificadores deterministas mitiga pero no elimina el problema.
- Los benchmarks reportados son internos (suite held-out propia) y no comparables directamente con MMLU, HumanEval u otros estándares.
- El modelo está optimizado para dominios concretos (operación de teléfono, GLSL, tool calling); su rendimiento en tareas generales puede ser inferior al de modelos de mayor tamaño.
- La licencia Apache-2.0 permite uso comercial, pero el despliegue en Tensor G5 depende de FreeTPU y del parche de llama.cpp, cuyo mantenimiento no está garantizado.
- El modelo base Inkling-2-Mini y sus condiciones de procedencia deben verificarse para usos que exijan trazabilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/freesilicon/PocketCoder-13B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio FreeTPU: https://github.com/freesilicon/freetpu
- PR llama.cpp ggml-freetpu: https://github.com/ggml-org/llama.cpp/pull/33715
- Repositorio FreeSched: https://github.com/freesilicon/freesched
- FreeSched en Maven Central: https://central.sonatype.com/artifact/io.github.freesilicon/freesched-android/0.2.0
- Repositorio Mesa FreePVR: https://github.com/freesilicon/mesa
- Organización FreeSilicon: https://github.com/freesilicon
- Modelo hermano PocketCoder-17B-A3B: https://huggingface.co/freesilicon/PocketCoder-17B-A3B
- Modelo hermano DesktopCoder-26B-A3B: https://huggingface.co/freesilicon/DesktopCoder-26B-A3B
- Revisión v4 preservada: https://huggingface.co/freesilicon/PocketCoder-13B-A3B/tree/v4
