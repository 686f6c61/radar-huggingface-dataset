# ahrazzle/siliqwen4-v2-b2pro

## Resumen

SiliQwen-4 v2 es una copia comprimida de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, publicado por el usuario ahrazzle en Hugging Face. El modelo se distribuye como un único archivo binario propietario `.slqw v5` de 14,6105 GiB, con el objetivo de ejecutar un MoE grande (256 expertos, top-8) dentro de un presupuesto de 8 GiB de VRAM y 31 GiB de RAM de host.

La propuesta es relevante para desarrolladores que quieren probar modelos MoE de gran tamaño en GPUs de gama media o consumer, pero con una advertencia importante: los kernels de runtime (indexación dispersa QSA, paginación PLE y caché KV NVFP4) están planificados y no verificados en hardware, y las métricas de calidad, velocidad y comportamiento real en 8 GiB de VRAM no se han medido. La compresión se basa en cuantización por retículos D4 y E8, y la dequantización zero-shot reporta un SQNR mínimo de 9,9335 dB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (basada en Qwen4-35B-A3B) |
| Parámetros totales | 35B (heredados del modelo base) |
| Parámetros activos | 3B (top-8 de 256 expertos) |
| Longitud de contexto | 32768 tokens (no verificado) |
| Tipos de cuantización | D4_SHIFT256_H64, E8_H64, MXFP8_G32, FP32_RAW, INT64_RAW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.slqw v5` (archivo binario propietario, 14,6105 GiB) |
| Capas / Hidden / Vocab | 40 / 2048 / 248320 |
| Tensores empaquetados / eliminados | 21502 / 364 (visión y mtp) |
| Tasa de bits por bloque | D4_4D4STAR_H64: 1,5625 bpw; D4_SHIFT256_H64: 2,125 bpw; E8_H64: 4,125 bpw; MXFP8_G32: 8,25 bpw |
| Librería | custom-cuda |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 40 capas, dimensión oculta de 2048 y vocabulario de 248320 tokens, con 256 expertos de los que se activan 8 por token. Los pesos se han recomprimido mediante códecs de retículo: `D4_SHIFT256_H64` (20808 tensores, 2,125 bpw), `E8_H64` (445 tensores, 4,125 bpw), `MXFP8_G32` para la tabla de embeddings (8,25 bpw), y un pequeño conjunto de tensores en `FP32_RAW` (245) e `INT64_RAW` (3). Los 364 tensores de visión y mtp del modelo original se descartaron, por lo que el modelo es exclusivamente de texto.

El runtime planificado incluye tres innovaciones no verificadas en hardware: permutación de páginas PLE por niveles (con una puerta estadística de R² ajustado ≥ 0,30), indexación dispersa QSA en bloques de 4 para atención sobre contexto largo, y caché KV en NVFP4. No se dispone de datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO) ni sobre el proceso de compresión más allá del SQNR de dequantización zero-shot (mínimo 9,9335 dB, media 17,3383 dB en modo solo cuantizado).

## Capacidades

- Generación de texto: continuación de prompts y conversación multi-turno.
- Razonamiento y matemáticas: heredados del modelo base Qwen4-35B-A3B (no verificados tras la compresión).
- Generación de código: capacidades del modelo base, no verificadas en el archivo comprimido.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales: no incluye visión, audio ni vídeo (tensores eliminados). El modo de pensamiento (etiquetas think) del modelo base no se menciona.
- Ejecución en 8 GiB de VRAM: objetivo declarado, no verificado.

## Casos de uso

- Prototipado de MoE en GPU consumer: permite experimentar con un modelo de 35B parámetros totales en GPUs de 8 GiB, útil para investigar técnicas de compresión y offloading de expertos.
- Investigación en cuantización por retículos: el archivo sirve como caso de estudio para evaluar códecs D4/E8 y medir la pérdida de calidad frente al modelo original.
- Evaluación de kernels de runtime: los desarrolladores pueden probar la implementación de indexación dispersa QSA, paginación PLE y caché KV NVFP4 en sus propias GPUs.
- Generación de texto offline en equipos con RAM abundante: con 31 GiB de RAM de host y 8 GiB de VRAM, puede ejecutarse en estaciones de trabajo sin GPU de gama alta, siempre que el runtime `.slqw` esté disponible.
- Benchmarking comparativo de compresión: permite comparar el SQNR y el rendimiento real frente a alternativas como GGUF o AWQ del mismo modelo base.
- Educación y demostraciones: útil para explicar cómo funciona un MoE con 256 expertos y top-8 en un entorno de recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la perplejidad, la precisión, la velocidad y el comportamiento real en 8 GiB de VRAM "remain unverified". El único dato de calidad es el SQNR de dequantización zero-shot: mínimo 9,9335 dB y media de 17,3383 dB en modo solo cuantizado. No hay datos de energía ni de throughput (telemetría NVML ausente).

## Requisitos de hardware

- VRAM estimada: 8 GiB (objetivo declarado, no verificado en hardware).
- RAM de host: 31 GiB.
- GPU recomendadas: no especificadas; el objetivo es hardware Ampere de 8 GiB (mencionado en la model card como "8 GiB Ampere hardware").
- Cabe en GPU consumer: sí, según el objetivo declarado (8 GiB), pero sin verificación.
- Opciones de despliegue: requiere un runtime CUDA personalizado que entienda el formato `.slqw v5`; no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar.
- Latencia y throughput: no disponibles (no registrados).
- Perfil energético: no registrado (telemetría NVML ausente, estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-4 v2 | 35B totales / 3B activos | 32768 (no verificado) | Apache 2.0 | `.slqw v5` | Hugging Face, runtime propio |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | depende de la cuantización | Apache 2.0 | GGUF | Hugging Face, llama.cpp |

La comparativa se limita al modelo base y a cuantizaciones GGUF genéricas, ya que no se dispone de datos de otros modelos comprimidos con el mismo esquema. La ventaja de SiliQwen-4 v2 es el objetivo de 8 GiB de VRAM; la desventaja es la falta de verificación y la dependencia de un runtime propietario.

## Limitaciones y advertencias

- Calidad no verificada: la perplejidad, la precisión y el comportamiento end-to-end no se han medido; el SQNR mínimo de 9,9335 dB indica una pérdida de precisión significativa.
- Kernels no verificados: la indexación dispersa QSA, la paginación PLE y la caché KV NVFP4 están planificadas y no probadas en hardware.
- Runtime propietario: requiere un runtime CUDA personalizado; no hay soporte estándar en vLLM, llama.cpp, Ollama ni TGI.
- Sin visión ni audio: los 364 tensores de visión y mtp se eliminaron.
- Idiomas no especificados: no se puede garantizar soporte multilingüe.
- Riesgo de alucinación: heredado del modelo base y potencialmente agravado por la compresión; no cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero el runtime propietario puede imponer restricciones adicionales no detalladas.
- Contexto de 32768 tokens no verificado: el comportamiento real con contextos largos depende de kernels no probados.
- Telemetría energética ausente: no hay datos de consumo ni de eficiencia.
- Repositorio de 15,7 GB: requiere descarga completa y verificación de SHA-256 antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/siliqwen4-v2-b2pro
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
