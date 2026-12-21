# Atlas3D/Inkling-2-Mini-atlas-10g-ingine

## Resumen

Inkling-2-Mini-atlas-10g-ingine es un checkpoint cuantizado de forma elástica del modelo base `thinkingmachines/Inkling-2-Mini` (26.07B parámetros, arquitectura MoE con bucle), publicado por Atlas3D bajo licencia Apache-2.0. El modelo está diseñado específicamente para ejecutarse con el motor de inferencia propietario `Atlas3DSS/atlas-ingine` sobre GPUs NVIDIA CUDA, incluyendo tarjetas antiguas como la Tesla P100 (sm_60) y la Tesla T4 (sm_75), con el objetivo de caber en 16 GB de VRAM manteniendo visión y decodificación especulativa DSpark.

La cuantización emplea un esquema personalizado denominado `atlas_elastic` con bloques `U8` + `F8_E4M3` que asigna `ATLAS2` (2.5 bits por peso) a las capas L00–L19 (incluyendo el núcleo con bucle 3x en L06–L17) y `ATLAS3` (3.5 bits por peso) a la cola de salida L20–L23. El repositorio completo pesa 12.67 GB (11.80 GiB) e incluye 25 shards de pesos principales, un codificador de visión de 0.64 GB y un drafter MTP de 0.64 GB.

Es relevante porque demuestra una estrategia de cuantización extrema (sub-4-bit) para hacer viable un modelo MoE de 26B en GPUs de 16 GB, aunque el propio autor advierte de que no se han publicado evaluaciones de calidad, perplejidad o KLD frente a BF16, y de que el checkpoint no es compatible con `transformers`, `vLLM`, `SGLang` ni `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con bucle (looped MoE), transformer con codificador de visión |
| Parámetros totales | 26.07B (modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 64K (medido en VRAM a 64K); 16K en configuraciones reducidas |
| Tipos de cuantización | `atlas_elastic` con bloques U8 + F8_E4M3; ATLAS2 (2.5 b/w) en L00–L19 y ATLAS3 (3.5 b/w) en L20–L23 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (25 shards principales + `mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `thinkingmachines/Inkling-2-Mini` es un MoE con bucle de 26.07B parámetros, con un núcleo de capas L06–L17 que se ejecuta tres veces (3x-looped). El checkpoint de Atlas3D no reentrena el modelo: aplica una cuantización elástica personalizada (`quant_method: "inkling2"`, `atlas_elastic`) que asigna precisión variable por capa, reservando mayor precisión (ATLAS3, 3.5 b/w) a la cola de salida L20–L23 y menor precisión (ATLAS2, 2.5 b/w) al resto, incluyendo el núcleo con bucle.

Incluye 422 tensores `model.visual.*` (636,512,256 bytes en el shard 1) para capacidades de visión, y un archivo `mtp.safetensors` (635,801,416 bytes) que actúa como drafter DSpark para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo base. El checkpoint excluye el parche opcional de abliteración del modelo original.

## Capacidades

- Generación de texto conversacional (pipeline `image-text-to-text`).
- Capacidades de visión: el checkpoint incluye codificador visual (`model.visual.*`), aunque puede desactivarse con `--no-vision`.
- Decodificación especulativa mediante drafter MTP DSpark (`mtp.safetensors`), activable con `--spec`.
- Soporte de contexto largo: hasta 64K tokens medido en VRAM.
- Modo de cuantización elástica con offloading parcial (`--atlas-6g`) para reducir huella de VRAM a 5.90 GB con 6.89 GB en RAM.
- Soporte para GPUs NVIDIA antiguas (Pascal sm_60, Volta sm_70, Turing sm_75) y modernas (Ampere sm_86, Ada sm_89, Blackwell sm_120a).
- Tool calling, function calling y capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en GPUs de 16 GB con contexto de 64K: el modelo permite ejecutar un MoE de 26B con visión y decodificación especulativa en una Tesla P100 o T4, con 14.34 GB de VRAM a 64K, útil para entornos con hardware heredado.
- Despliegue en estaciones de trabajo con RTX 3090: a 64K consume 14.33 GB de VRAM y alcanza 145.6 tok/s en chat y 196.1 tok/s en código, adecuado para asistentes locales de código y conversación.
- Escenarios con VRAM muy limitada mediante `--atlas-6g`: con 5.90 GB de VRAM y 6.89 GB de RAM en una RTX 3090 se obtienen 34.7 tok/s en chat, lo que permite desplegar el modelo en GPUs de gama media con offloading a RAM.
- Procesamiento de imágenes y texto combinados: al incluir codificador visual, sirve para tareas image-text-to-text como descripción de imágenes o preguntas visuales, siempre que el motor `atlas-ingine` esté compilado con soporte de visión.
- Evaluación de estrategias de cuantización sub-4-bit: el checkpoint es un caso de estudio para investigadores que analizan el impacto de ATLAS2/ATLAS3 en modelos MoE con bucle, aunque sin métricas de calidad publicadas.
- Inferencia de alto rendimiento en Blackwell: en una RTX PRO 6000 se miden 410.7 tok/s en chat y 554.3 tok/s en código a 64K, adecuado para servicios de generación con requisitos de latencia baja.
- Prefill rápido en servidores: los 3,012 tok/s de prefill en RTX 3090 y 11,806 tok/s en RTX PRO 6000 permiten manejar prompts largos de forma eficiente en pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se incluyen evaluaciones de calidad, perplejidad, KLD frente a BF16, coding, visión ni tasas de aceptación MTP.

Se dispone únicamente de mediciones de rendimiento de inferencia (tok/s y VRAM) reportadas por el autor:

| GPU | Contexto | VRAM | Chat (tok/s) | Código (tok/s) | Prefill (tok/s) |
|---|---|---|---|---|---|
| Tesla P100 16 GB (sm_60) | 16K `--spec` | 13.33 GB | 20.2 | 22.9 | no disponible |
| Tesla P100 16 GB (sm_60) | 64K | 14.34 GB | 11.9 | 10.2 | no disponible |
| Tesla T4 16 GB (sm_75) | 16K `--spec` | 13.33 GB | 23.5 | 25.2 | no disponible |
| Tesla T4 16 GB (sm_75) | 64K | 14.34 GB | 22.1 | 23.9 | no disponible |
| RTX 3090 24 GB (sm_86) | 64K | 14.33 GB | 145.6 | 196.1 | 3,012 |
| RTX 3090 24 GB `--atlas-6g` | no disponible | 5.90 GB + 6.89 GB RAM | 34.7 | 31.5 | no disponible |
| RTX PRO 6000 Blackwell (sm_120a) | 64K | 14.18 GB | 410.7 | 554.3 | 11,806 |

## Requisitos de hardware

- VRAM estimada: 13.33 GB a 16K con `--spec`; 14.34 GB a 64K; 5.90 GB de VRAM + 6.89 GB de RAM con `--atlas-6g`; menos de 12 GiB a 16K con `--no-vision` sin `--spec` (12,984 MiB con `--spec --no-vision`).
- GPUs recomendadas: Tesla P100 16 GB (sm_60), Tesla T4 16 GB (sm_75), RTX 3090 24 GB (sm_86), RTX PRO 6000 Blackwell (sm_120a). El build moderno cubre sm_86, sm_89 y sm_120a.
- Cabe en GPU consumer: sí, en RTX 3090 24 GB (14.33 GB a 64K); en GPUs de 16 GB (P100, T4) con 14.34 GB a 64K. No verificado en tarjetas físicas de 6 GB o 12 GB (las mediciones de menos de 12 GiB y 5.90 GB se hicieron en una RTX 3090).
- Opciones de despliegue: exclusivamente `Atlas3DSS/atlas-ingine` (rama `main` o `feat/atlas-6g-homology` para `--atlas-6g`), con Linux, NVIDIA CUDA (CUDA 12.9 para el preset `legacy-fp16`) y CMake/Ninja. Incompatible con `transformers`, `vLLM`, `SGLang` y `llama.cpp`.
- Latencia y throughput: ver tabla de benchmarks; el autor advierte de que la tabla multi-motor mezcla GPUs y configuraciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Cero evaluaciones de calidad: no hay perplejidad, KLD frente a BF16, benchmarks de texto, código o visión, ni tasas de aceptación MTP. La cuantización ATLAS2 a 2.5 b/w en 20 de 24 capas (incluido el núcleo con bucle 3x L06–L17) provoca una degradación de precisión no medida.
- Incompatibilidad total con `transformers`, `vLLM`, `SGLang` y `llama.cpp`; requiere el motor `atlas-ingine` y compilación específica por arquitectura CUDA.
- No se han probado tarjetas físicas de 6 GB ni de 12 GB: las mediciones de menos de 12 GiB y 5.90 GB se realizaron en una RTX 3090, por lo que el ajuste real en esas GPUs está sin verificar.
- No se incluyen artefactos de benchmark en bruto, conjuntos de prompts, estimaciones de varianza, versiones de driver/CUDA ni SHAs de commit fijados del motor.
- Rarezas de metadatos heredadas: `NOTICE` copiado literalmente de `satellitedown/ingine`, `hf_quant_config.json` con una ruta no portable del host de compilación en `atlas_elastic.source`, y `SHA256SUMS` con el hash del `README.md` previo a la edición.
- La tabla multi-motor mezcla GPUs y configuraciones; el emparejamiento Omni Plato's Keys no está evaluado en `atlas-10g`.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base es de Thinking Machines y el checkpoint excluye el parche de abliteración; verificar obligaciones de atribución.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Inkling-2-Mini-atlas-10g-ingine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Colección Atlas 3D Inkling-2-Mini (6 GB a 96 GB): https://huggingface.co/collections/Atlas3D/inkling-2-mini-atlas-3d-6-gb-to-96-gb-6b054702b9c8001bb2b06675
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
