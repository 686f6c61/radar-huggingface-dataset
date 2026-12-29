# changh95/pi05-base-p150

## Resumen

pi05-base-p150 es un paquete de inferencia optimizado para el modelo de robótica Pi-0.5 (π0.5), un modelo de acción vision-lenguaje (VLA) basado en flow matching desarrollado originalmente por Physical Intelligence y disponible en Hugging Face como `lerobot/pi05_base`. Este repositorio, publicado por changh95, no contiene pesos nuevos: empaqueta el modelo base en un contenedor OCI con un megakernel persistente para los aceleradores Tenstorrent Blackhole (tarjetas p150 y QuietBox 2 p300c), de modo que el modelo puede ejecutarse íntegramente en un chip Blackhole con latencias de decenas de milisegundos.

El paquete resuelve un problema de despliegue: llevar un VLA de ~3.000 millones de parámetros a hardware de inferencia de bajo consumo y sin GPU, con un grafo compilado de tres etapas persistentes (visión SigLIP-SO400M, prefijo PaliGemma-2B de 18 capas y experto de acción Gemma-300M de 18 capas con flow matching) que se reproduce desde una traza sellada de tt-metal. El modelo base se descarga en tiempo de ejecución desde `lerobot/pi05_base`, por lo que el contenedor incluye únicamente el runtime, los kernels compilados y las configuraciones de dispatch.

Es relevante ahora porque demuestra inferencia VLA en tiempo real (hasta ~40 Hz en Meta-World y ~32 Hz en LIBERO-Spatial con una sola tarjeta Blackhole) con paridad numérica alta frente a FP32 (PCC ≥ 0,998 en los tres benchmarks cerrados publicados), lo que abre la puerta a despliegues robóticos fuera de ecosistemas CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA con flow matching: visión SigLIP-SO400M + proyector multimodal, prefijo PaliGemma-2B (18 capas) y experto de acción Gemma-300M (18 capas) |
| Parámetros totales | no disponible (el modelo base combina SigLIP-SO400M, PaliGemma-2B y un experto de ~300M; el repositorio no declara el total exacto) |
| Parámetros activos | no disponible (no es MoE; el experto de acción se ejecuta en cada paso Euler) |
| Longitud de contexto | no disponible (buckets de prompt de 32, 64, 128 y 224 tokens; horizontes de acción de 32 o 64 pasos) |
| Tipos de cuantización | Inferencia en precisión de Tenstorrent Blackhole con `bfloat8_b` en el experto (8 bancos); no se listan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible (modelo orientado a instrucciones robóticas en inglés; no se declaran idiomas) |
| Licencia | Gemma (enlace a los términos de Google: https://ai.google.dev/gemma/terms) |
| Formato de pesos | Pesos del modelo base en `lerobot/pi05_base` (descarga en runtime); el paquete distribuye runtime compilado, kernels ELF de 5-RISC y trazas de tt-metal, no safetensors propios |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de flow matching: un codificador visual SigLIP-SO400M procesa hasta cuatro cámaras RGB de 224×224, un proyector multimodal alinea las características visuales con el prefijo de lenguaje PaliGemma-2B (18 capas, con KV cache residente en memoria L1 en el megakernel), y un experto de acción Gemma-300M de 18 capas genera una trayectoria de acciones mediante integración de Euler con flow matching (entre 1 y 16 pasos, por defecto 10). El experto usa adaRMS empaquetado en 4 capas `wc` (ahorro de −1,27 GB de DRAM) y 8 bancos `bfloat8_b`.

En cuanto al entrenamiento, no se aportan detalles en la información disponible (número de tokens, composición del dataset, RLHF/DPO). El repositorio es un port de inferencia sobre `lerobot/pi05_base`, con checkpoints finetuneados en LIBERO, RoboCasa y Meta-World usados en las demos. La innovación técnica destacable es el megakernel persistente: tres etapas `ttnn.generic_op` (VISION, PREFIX, EXPERT) reproducidas desde una única traza sellada de Metal por bucket de prompt, con 32 presets compilados (1–4 cámaras × buckets de prompt 32/64/128/224 × buckets de acción 32/64), dos perfiles de dispatch (`eth` 12×10 no escalable y `tensix` 11×10 escalable) y digest de código de kernel `f92adcc094d034c6` (tag `pi05-megakernel-opt-v2`, commit `77e7a37`).

## Capacidades

- Predicción de acciones robóticas (policy) en bucle cerrado a partir de observaciones visuales e instrucciones de lenguaje, con hasta 4 cámaras RGB de 224×224.
- Inferencia de flow matching con 1 a 16 pasos Euler (10 por defecto) y horizontes de acción configurables de 1 a 64 pasos (buckets 32 o 64).
- Condicionamiento por prompt de lenguaje en buckets de 32, 64, 128 y 224 tokens.
- Ejecución en un único chip Tenstorrent Blackhole con perfil de dispatch seleccionable (`eth` 12×10 o `tensix` 11×10).
- Compatibilidad con checkpoints finetuneados de LeRobot: `lerobot/pi05_libero_finetuned`, `lerobot/pi05_robocasa`, `tiantianx/pi05_metaworld`.
- Despliegue encapsulado en contenedor OCI con caché de modelo (`tt-model-cache`, `tt-model-catalog`, `tt-dit-server`).
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- **Manipulación de laboratorio en simulación**: ejecutar políticas LIBERO-Spatial en bucle cerrado con 20/20 de éxito y ~29,5 ms por paso en una sola tarjeta Blackhole, útil para validar policy antes de pasar a hardware físico.
- **Robótica doméstica en cocina fotorrealista**: usar el checkpoint RoboCasa365 con tres cámaras (izquierda, muñeca y derecha) para tareas como abrir nevera, cajón o quemador a ~25 Hz, un régimen adecuado para control de manipulación de precisión media.
- **Evaluación multi-tarea de manipulación**: Meta-World MT50 con 15/20 y 9/10 tareas icónicas a ~39,6 Hz permite barridos de hiperparámetros y comparativas reproducibles sin GPU.
- **Edge robotics sin CUDA**: integrar el contenedor en un robot con QuietBox 2 (p300c) o p150 para inferencia local sin dependencia de NVIDIA, con el modelo base descargado y cacheado en el dispositivo.
- **Prototipado de políticas VLA finetuneadas**: sustituir el checkpoint en `PI05_NUM_IMAGES`, `PI05_ACTION_HORIZON` o `PI05_NUM_STEPS` y reutilizar los 32 presets compilados para iterar sobre datos propios.
- **Interfaz de servicio `tt-dit-server`**: exponer la política como servicio de inferencia a través de `tt-dit-server` con un modelo residente en memoria y latencia determinista (p10–p90 dentro de ±0,2 ms en la mayoría de presets).
- **Investigación en flow matching robótico**: estudiar efectos de pasos Euler (1–16) y buckets de prompt/acción sobre tasa de éxito usando el harness y la paridad numérica publicados.

## Benchmarks y rendimiento

Demos en bucle cerrado con un chip Blackhole (grid `tensix` 11×10):

| Benchmark | Modo | Checkpoint | Tasa de éxito | Latencia en dispositivo | Paridad PCC vs FP32 |
|---|---|---|---|---|---|
| RoboCasa365 (cocina fotorrealista, 3 cámaras) | Simulación bucle cerrado | `lerobot/pi05_robocasa` | 9/20 (45,0 %) en 6 tareas de cocina | 39,81 ms (25,1 Hz) | 0,998599 |
| Meta-World MT50 (10 tareas) | Simulación bucle cerrado | `tiantianx/pi05_metaworld` | 15/20 (75,0 %), 9/10 tareas | 25,28 ms (39,6 Hz) | 0,997965 |
| LIBERO-Spatial (10 tareas × 2 episodios) | Simulación bucle cerrado | `lerobot/pi05_libero_finetuned` | 20/20 (100,0 %), IC Wilson 95 % [83,9 %, 100,0 %] | 29,47 ms mediana; 31,25 ms E2E (32 Hz) | 0,999401 |

Latencia por etapa aislada (preset `c2_l32_s32`): VISION 6,34 ms, PREFIX 12,27 ms, EXPERT 9,82 ms (338,1 GB/s de ancho de banda efectivo de DRAM), overhead de host 0,35 ms.

Replay mediano por preset (grid `tensix` 11×10):

| Preset | Mediana | p10 | p90 |
|---|---|---|---|
| `c1_l32_s32` | 23,83 ms | 23,76 ms | 23,91 ms |
| `c2_l32_s32` | 28,43 ms | 28,33 ms | 28,51 ms |
| `c2_l64_s32` | 28,48 ms | 28,41 ms | 28,55 ms |
| `c2_l128_s32` | 28,83 ms | 28,79 ms | 28,90 ms |
| `c2_l224_s32` | 29,31 ms | 29,22 ms | 29,39 ms |
| `c2_l32_s64` | 29,28 ms | 29,19 ms | 29,38 ms |
| `c2_l64_s64` | 29,30 ms | 29,23 ms | 29,40 ms |
| `c2_l128_s64` | 29,79 ms | 29,74 ms | 29,87 ms |
| `c2_l224_s64` | 30,34 ms | 30,25 ms | 30,46 ms |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **Acelerador objetivo**: un chip Tenstorrent Blackhole, en tarjeta p150 o QuietBox 2 p300c; no se contempla ejecución en GPU.
- **VRAM**: no aplica; el paquete apunta a la memoria del Blackhole con KV cache residente en L1 (18 cachés L1) y `bfloat8_b` del experto ahorrando 1,27 GB de DRAM.
- **GPU recomendadas**: ninguna; no es compatible con A100, H100, RTX 4090 ni otras GPU NVIDIA/AMD.
- **Consumer GPU**: no cabe ni se soporta.
- **Despliegue**: contenedor OCI con `tt-dit-server`, `tt-model-cache`, `tt-model-catalog` y runtime `tt-metal`/`ttnn`; no hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- **Variables de configuración**: `PI05_DISPATCH` (`eth` 12×10 o `tensix` 11×10; por defecto `eth`, perfil `scalable` cambia a `tensix`), `PI05_NUM_IMAGES` (1–4, por defecto 2), `PI05_ACTION_HORIZON` (1–64, por defecto 50), `PI05_NUM_STEPS` (1–16, por defecto 10) y el bucket de prompt.
- **Latencia y throughput**: 23,8–30,3 ms por paso de replay según preset (es decir, ~33–42 Hz de bucle de acción), con p10–p90 dentro de ~0,2 ms; el overhead de host es de 0,35 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05-base-p150 (este paquete) | VLA flow matching en Blackhole | ~2.3B + experto 300M (total exacto no disponible) | buckets de prompt 32–224; horizonte 1–64 | LIBERO 100 %, Meta-World 75 %, RoboCasa 45 % (simulación cerrada) | Gemma | Hugging Face y GitHub (`changh95/tt-pi-0.5`) |
| `lerobot/pi05_base` (modelo base) | VLA flow matching | no disponible | no disponible | no disponible en la información proporcionada | Gemma | Hugging Face |
| Alternativas de otra familia VLA (p. ej. RT-2, OpenVLA) | VLA | no disponible | no disponible | no disponible | no disponible | no evaluadas en esta ficha |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas numéricas fiables; la fila del modelo base es referencia directa y las demás alternativas quedan como no disponibles.

## Limitaciones y advertencias

- Los resultados (45 %, 75 %, 100 %) provienen de simulaciones en bucle cerrado (MuJoCo, RoboCasa, Meta-World), no de robots físicos; la transferencia a hardware real no está garantizada.
- La tarea RoboCasa365, con 9/20 de éxito en 6 tareas, es la más débil y sugiere fragilidad en tareas de cocina fotorrealistas con múltiples cámaras.
- El modelo base se descarga en tiempo de ejecución; sin conexión o con el checkpoint correcto fallará la inferencia. El contenedor no incluye los pesos.
- Solo es ejecutable en Tenstorrent Blackhole (p150 o p300c); no hay backend CUDA ni CPU.
- La licencia Gemma impone restricciones de uso comercial y de redistribución según los términos de Google; revisar antes de desplegar en producción.
- Al ser un modelo de política robótica, no debe usarse para generación de texto general ni se documentan capacidades de tool calling, agentes o multilingüismo.
- Los horizontes de acción (hasta 64) y los buckets de prompt (32–224) son límites duros del grafo compilado; entradas fuera de rango requieren otro preset o recompilación.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras: los benchmarks no cubren seguridad física; el control debe incluir límites de fuerza, parada de emergencia y validación de trayectorias.
- El repositorio tiene 0 descargas y 1 like; es un proyecto reciente (creado 2026-09-11) sin validación comunitaria amplia, por lo que conviene auditar el código fuente antes de uso en producción.
- No se declaran sesgos de idioma ni de dominio; los idiomas soportados figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/changh95/pi05-base-p150
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Paper: https://arxiv.org/abs/2504.16054
- Código fuente: https://github.com/changh95/tt-pi-0.5
- Port a LeRobot: https://github.com/changh95/tt-lerobot
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Demo LIBERO-Spatial: https://huggingface.co/changh95/pi05-base-p150/resolve/main/demo/pi05_libero_spatial.mp4
- Detalles LIBERO: demo/README.md y demo/manifest.json en el repositorio de Hugging Face
- Detalles RoboCasa: demo/robocasa/README.md y demo/robocasa/manifest.json
- Detalles Meta-World: demo/metaworld/README.md y demo/metaworld/manifest.json
