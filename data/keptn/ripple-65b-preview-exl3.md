# keptn/ripple-65b-preview-exl3

## Resumen

Ripple-65B-Preview KTQ-v1 es una cuantización del modelo denso `ricursiveAI/Ripple-65B-Preview` (clase `RicursiveForCausalLM`, 80 capas densas, atención híbrida deslizante/global NoPE en proporción 4:1 y contexto nativo de 2 millones de tokens) realizada por el usuario `keptn`. El formato empleado es KTQ-v1 (Knapsack Trellis Quant), un esquema de cuantización con asignación de bits por tensor basada en Fisher bidireccional, empaquetado en contenedores `.rad` para el runtime Radiance sobre GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) con ROCm.

El paquete incluye además el drafter especulativo oficial DFlash2 (modelo `ricursiveAI/Ripple-65B-Preview-DFlash2`, profundidad 15), que aporta una aceleración de decodificación de entre 2,8x y 3,7x. La relevancia de esta ficha radica en que demuestra la viabilidad de servir un modelo de 65B parámetros en hardware consumer de AMD mediante cuantización agresiva (hasta 2,875 bits por peso) con pérdida de fidelidad muy contenida: el escalón más alto conserva el 99,34% de Top-1 frente a BF16 con un KLD medio de 0,000330.

El repositorio ocupa 368,8 GB e incluye seis escalones de cuantización (m287, m312, m412, m450, m500 y m600), cada uno con su receta y configuración de servicio. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 80 capas, atención híbrida deslizante/global NoPE 4:1 (clase `RicursiveForCausalLM`) |
| Parametros totales | 65B (según el nombre del modelo base; no se detalla el desglose exacto) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2M tokens nativos en el modelo base; en la práctica limitado por la KV cache disponible (105.984 tok en m312 con 1x 32 GB; hasta ~715k en m450 con 2x 32 GB) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en escalones de 2,875 a 6,000 bits por peso; KV cache en `i8` o `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (runtime Radiance), con drafter DFlash2 empaquetado |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 80 capas con un esquema de atención híbrido que alterna capas de atención deslizante y global en proporción 4:1, sin positional encoding explícito (NoPE). Esta combinación permite alcanzar un contexto nativo de 2 millones de tokens sin los costes cuadráticos típicos de la atención completa en todas las capas. La clase de implementación es `RicursiveForCausalLM` y el vocabulario completo empleado en las mediciones de fidelidad es de 100.352 tokens.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La contribución de esta ficha es exclusivamente la cuantización: KTQ-v1 aplica una asignación de bits de 7 tallos basada en Fisher bidireccional (`H_out`), con base `K2.5–K6.0`, `post.swj` y `post.c9`, que distribuye el presupuesto de bits de forma no uniforme entre tensores según su sensibilidad. El drafter DFlash2 (profundidad 15) se empaqueta en cada contenedor y se activa con `num-speculative-tokens: auto` y `draft-window: adaptive`, lo que reduce el coste por token generado en decodificación.

## Capacidades

- Generación de texto autoregresiva con contexto largo (hasta 2M tokens nativos en el modelo base).
- Razonamiento multi-paso y conversación multi-turno gracias a la ventana de contexto extendida.
- Decodificación especulativa integrada mediante DFlash2, con aceleración de 2,8x a 3,7x en decodificación.
- Cuantización selectiva por tensor que preserva la fidelidad del modelo original (hasta 99,34% de Top-1 frente a BF16).
- Soporte de KV cache en `i8` y `bf16` para ajustar el consumo de VRAM al contexto deseado.
- Capacidades de tool calling, agentes, matemáticas o código: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de inferencia en GPUs consumer AMD: el escalón m312 (26,94 GiB) cabe en una única Radeon AI PRO R9700 de 32 GB y permite servir un modelo de 65B con 105.984 tokens de KV cache en `i8`, adecuado para prototipos y entornos de desarrollo con hardware asequible.
- Despliegue en clústeres de 2x R9700 con tensor parallelism: el escalón m450 (37,14 GiB, 18,30 GiB estáticos por tarjeta) ofrece 78,1 t/s en `c1` y ~715k tokens de KV cache, apropiado para aplicaciones de chat con historiales largos.
- Procesamiento de documentos extensos: con contexto nativo de 2M tokens y KV cache de hasta ~800k tokens en m412 sobre 2x 32 GB, el modelo puede ingerir informes, expedientes o bases de código completas en una sola pasada.
- Evaluación de cuantizaciones en investigación: la escalera de KLD publicada (seis escalones con métricas de Top-1, KLD medio, mediana, p99 y p99.9 sobre 40.638 posiciones de MT-Bench) sirve como referencia para estudiar el compromiso entre tamaño y fidelidad en modelos de 65B.
- Entornos con restricciones de memoria extrema: el escalón m287 (25,08 GiB) permite ejecutar el modelo en 2x RX 9070 de 16 GB con TP2 o en una sola R9700 con contexto largo, útil para laboratorios con presupuesto limitado.
- Investigación sobre decodificación especulativa: el paquete incluye el drafter DFlash2 con ventana adaptativa, lo que facilita experimentar con técnicas de speculative decoding sobre modelos densos grandes en ROCm.
- Fine-tuning o destilación sobre representaciones cuantizadas: las recetas publicadas (`recipes/*.recipe`) documentan la asignación de bits por tensor, lo que permite reproducir o adaptar el esquema a otros modelos.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 (`PPL = 1,8793`), medidos sobre MT-Bench con 160 documentos y 40.638 posiciones:

| Modelo | Tamano `.rad` | KV | TP | KL medio | Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|
| BF16 (referencia) | 121,00 GiB | bf16 | 1 | 0,000000 | 100,00% | 1,8793 |
| ktq-v1-m600 | 48,28 GiB | bf16 | 2 | 0,000317 | 99,35% | 1,8778 |
| ktq-v1-m600 | 48,28 GiB | i8 | 2 | 0,000330 | 99,34% | 1,8780 |
| ktq-v1-m500 | 40,86 GiB | bf16 | 2 | 0,000645 | 99,08% | 1,8785 |

Rendimiento de decodificación y memoria (Radiance 2.7.0 + ktq-2.7.0-r0.6.3, DFlash2 activado, KV `i8`):

| Escalon | Tamano | TP | VRAM estatica/tarjeta | KV cache | Decodificacion |
|---|---:|---:|---:|---:|---:|
| m600 | 48,28 GiB | 2 | 23,87 GiB | ~380k tok (2x 32 GB) | 78,3 t/s (230 W) |
| m500 | 40,86 GiB | 2 | 20,16 GiB | ~600k tok (2x 32 GB) | 83,2 t/s (230 W) |
| m450 | 37,14 GiB | 2 | 18,30 GiB | ~715k tok (2x 32 GB) | 78,1 t/s (c1) |
| m412 | 34,36 GiB | 2 | 16,91 GiB | ~800k tok (2x 32 GB) | No disponible |
| m312 | 26,94 GiB | 1 | 25,97 GiB | 105.984 tok (1x 32 GB) | 50,1 t/s (c1, 300 W) |
| m287 | 25,08 GiB | 1 | 24,12 GiB | 165.840 tok (1x 32 GB) | No disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 24,12 GiB (m287, TP1) hasta 25,97 GiB (m312, TP1) para una sola tarjeta; entre 16,91 y 23,87 GiB por tarjeta en configuraciones TP2.
- GPUs objetivo: AMD RDNA 4, concretamente RX 9070 (16 GiB) y Radeon AI PRO R9700 (32 GiB), sobre ROCm.
- Configuraciones validadas: 1x 32 GB (m287, m312), 2x 32 GB en TP2 (m412 a m600), 2x 16 GB en TP2 (m287) y 4x 16 GB o 4x 32 GB para los escalones altos.
- No cabe en GPUs consumer de NVIDIA ni en tarjetas de menos de 16 GiB; el runtime Radiance está orientado a RDNA 4.
- Despliegue: runtime Radiance 2.7.0 o superior con el plugin `radiance-ktq` (versión `ktq-2.7.0-r0.6.3` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI como opciones compatibles.
- Throughput medido: 50,1 t/s en m312 con una tarjeta a 300 W; 78,1 t/s en m450, 83,2 t/s en m500 y 78,3 t/s en m600 con TP2, todos con DFlash2 activo.
- El peso `token_embd.weight` se fija en RAM del host (980 MiB totales, 490 MiB por rango en TP2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano desplegado | Licencia | Hardware |
|---|---|---:|---:|---|---|
| Ripple-65B-Preview KTQ-v1 (m600) | 65B denso | 2M nativo | 48,28 GiB | Apache 2.0 | AMD RDNA 4, Radiance |
| Ripple-65B-Preview BF16 (base) | 65B denso | 2M nativo | 121,00 GiB | Apache 2.0 | Multi-GPU de alta gama |
| Otras cuantizaciones del mismo modelo base (GGUF, EXL3) | 65B denso | 2M nativo | No disponible | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores de tamaño similar; la comparación disponible se limita a la fidelidad frente al propio modelo base en BF16.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: incluso el escalón más alto (m600) pierde un 0,66% de Top-1 frente a BF16, y el m312 no publica su KLD en el fragmento disponible.
- El contexto efectivo está limitado por la KV cache, no por el modelo: con 1x 32 GB y DFlash2 activo, el m312 solo soporta 105.984 tokens, muy lejos de los 2M nativos.
- Dependencia fuerte de hardware AMD RDNA 4 y del runtime Radiance; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama, lo que reduce la portabilidad.
- El repositorio ocupa 368,8 GB, lo que exige espacio de almacenamiento considerable aunque solo se descargue un escalón.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `ricursiveAI/Ripple-65B-Preview` por si añade restricciones adicionales.
- El número de descargas (13) y de likes (0) es muy bajo, por lo que el soporte de la comunidad y la validación independiente son limitados.
- El drafter DFlash2 consume VRAM adicional y su activación reduce el espacio disponible para KV cache (por ejemplo, 131k tokens con DFlash2 desactivado frente a 105.984 con él activado en m312).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-exl3
- Repositorio de cuantizaciones KTQ: https://huggingface.co/keptn/ripple-65b-preview-ktq
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración de servicio TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml
