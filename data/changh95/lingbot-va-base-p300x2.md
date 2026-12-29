# changh95/lingbot-va-base-p300x2

## Resumen

lingbot-va-base-p300x2 es un paquete de despliegue en formato megakernel tensor-parallel multi-chip para el modelo robótico LingBot-VA, publicado por el usuario changh95 sobre el modelo base robbyant/lingbot-va-base. No es un modelo nuevo, sino un port optimizado para el hardware Blackhole de Tenstorrent: empaqueta un megakernel persistente para topologías QuietBox 2 de 1x2 (p300c) y 1x4 (p300x2), con AllReduce sobre fabric L1-to-L1 sin tránsito por DRAM.

El modelo subyacente es un Video-Action DiT de aproximadamente 5 mil millones de parámetros basado en Wan2.2, acompañado de un VAE causal 3D paralelo por cámara ejecutado en dispositivo. El paquete reduce los tiempos de inferencia en el benchmark de long-horizon libero_10 y elimina la necesidad de hardware de entrenamiento tradicional, apuntando a despliegue robótico embebido con baja latencia.

Su relevancia actual es práctica: demuestra que es posible servir un transformer de vídeo-acción de 5B en chips Blackhole con paralelismo tensorial sobre fabric, alcanzando 15,59 ms por acción en una configuración de 4 chips, con licencia Apache 2.0 y pesos en el repositorio base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Video-Action DiT (Wan2.2) + VAE causal 3D paralelo por cámara, megakernel persistente tensor-parallel sobre Blackhole |
| Parámetros totales | ~5B (según la model card del paquete: "5B Wan2.2 Video-Action DiT") |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de atención mencionadas en benchmarks: kv=14 y kv=79) |
| Tipos de cuantización | paquetes bfp8 de 2 x 4.352 B para vídeo; VAE en f16; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo es un paquete de kernel; los pesos viven en robbyant/lingbot-va-base) |

## Arquitectura y entrenamiento

El componente principal es un Diffusion Transformer (DiT) de vídeo-acción derivado de Wan2.2 con unos 5B de parámetros, acoplado a un VAE causal 3D que se ejecuta en el dispositivo y de forma paralela por cámara. Sobre el modelo base LingBot-VA se ha escrito un megakernel persistente que ejecuta el transformer en varios chips Blackhole mediante tensor parallelism, con anillos ELF de 5 RISC que ocupan 109,5 / 84,9 KiB por debajo del límite de 128 KiB.

La innovación clave del paquete es un AllReduce Zero-DRAM L1-to-L1 sobre el fabric de Blackhole, con 330,46 GB/s agregados en topología FABRIC_2D_TORUS_X sobre 1x4, y paquetes de vídeo bfp8 de 2 x 4.352 B. El VAE causal 3D paralelo por cámara logra 19,61 ms frente a los 35,40 ms de un solo chip, con PCC = 1,0000. Los detalles de entrenamiento del modelo base (tokens, dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Modelo robótico de vídeo-acción (pipeline_tag: robotics): genera acciones a partir de observaciones visuales en tareas de manipulación.
- Rollouts en bucle cerrado en MuJoCo sobre los entornos libero_10 (long-horizon), con 19/20 (95,0 %) de tasa de éxito tanto en 1x2 como en 1x4.
- Ejecución multi-chip con tensor parallelism (hasta 4 chips Blackhole) mediante megakernel persistente.
- Codificación y decodificación de vídeo con VAE causal 3D paralelo por cámara, ejecutado en dispositivo.
- No se documentan capacidades de lenguaje, tool calling, agentes o multilingüismo: el artefacto no es un modelo de texto general, sino un paquete de inferencia robótica.

## Casos de uso

- Evaluación de políticas robóticas en libero_10: ejecutar rollouts cerrados en MuJoCo con evaluaciones por tarea (episodes-per-task 2 en el quickstart) para medir tasa de éxito de la política.
- Despliegue robótico de baja latencia en hardware Blackhole: servir un DiT de vídeo-acción de 5B con 15,59 ms por acción y 238 ms por chunk de 16 acciones en un QuietBox 2 de 4 chips.
- Investigación en paralelismo tensorial sobre fabric: reutilizar el AllReduce L1-to-L1 Zero-DRAM (330,46 GB/s en 1x4) como referencia para portar otros transformers a Tenstorrent.
- Prototipado de políticas de manipulación de horizonte largo: usar el modelo base LingBot-VA con el paquete optimizado para tareas que requieren cientos de pasos consecutivos con memoria de contexto.
- Benchmarking comparativo 1-chip, 2-chip y 4-chip: medir ganancias de escalado (1,67x a 1,81x) y reducción de DRAM por chip (hasta 2,80x) sin reescribir el modelo.
- Integración en pipelines de datos robóticos: construir conjuntos de demostraciones sintéticas en bucle cerrado generando rollouts en el dispositivo para posterior entrenamiento o validación de políticas.

## Benchmarks y rendimiento

| Benchmark (11x10 tensix) | 1-chip | 2-chip (1x2 p300c) | 4-chip (1x4 p300x2) | Mejora vs 1-chip |
|---|---|---|---|---|
| v5_a10_denoise (kv=14) | 299,65 ms | 205,57 ms | 177,61 ms | 1,69x |
| v5_a10_full_chunk (kv=14) | 339,93 ms | 234,61 ms | 203,96 ms | 1,67x |
| v5_a10_full_chunk (kv=79) | 388,45 ms | 263,09 ms | 228,50 ms | 1,70x |
| v20_a50_full_chunk (kv=14) | 1.322,55 ms | 889,62 ms | 758,08 ms | 1,74x |
| VAE causal 3D en dispositivo (f16) | 35,40 ms | 19,61 ms | 19,61 ms (PCC=1,0) | 1,81x |
| DRAM por chip | ~6,7 GB | 3,55 GiB | 2,23 GiB | 2,80x menos |

| Demostración cerrada libero_10 | Tasa de éxito | Latencia dispositivo / extremo a extremo (chunk de 16 act.) | ms/act amortizado | DRAM por chip |
|---|---|---|---|---|
| 4-chip (1x4 p300x2) | 19/20 (95,0 %) | 238,27 ms / 249,45 ms | 15,59 ms/act | 2,23 GiB (2,39 GB) |
| 2-chip (1x2 p300c) | 19/20 (95,0 %) | 273,55 ms / 281,81 ms | 17,61 ms/act | 3,55 GiB (3,81 GB) |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el perfil de rendimiento es de inferencia sobre Tenstorrent, no de capacidades lingüísticas.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole en configuraciones QuietBox 2 (1x2 p300c con 11x10 tensix o 1x4 p300x2).
- VRAM/DRAM: aproximadamente 2,23 GiB por chip en 1x4, 3,55 GiB en 1x2 y ~6,7 GB en 1-chip.
- No cabe en GPU consumer: el paquete depende de tt-metal, tt-ttnn y del fabric de Blackhole; no es un formato GGUF o safetensors ejecutable con llama.cpp u Ollama.
- Despliegue: tt-metal y tt-lerobot (tt_lerobot.megakernel.lingbot_va_tp.eval_libero), con variables TT_VISIBLE_DEVICES y TT_MESH_GRAPH_DESC_PATH seleccionando el grafo de malla bh_1_4_line_ring.textproto.
- Latencia conocida: 177,61 ms en v5_a10_denoise con kv=14 en 4 chips; 238,27 ms por chunk de 16 acciones (15,59 ms action) en libero_10.
- Throughput: 330,46 GB/s agregados en el fabric en 1x4; no se publica throughput numérico en tokens o frames.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lingbot-va-base-p300x2 | ~5B (DiT vídeo-acción) | no disponible (kv hasta 79 en pruebas) | 19/20 en libero_10; 15,59 ms action en 1x4 | Apache 2.0 | Hugging Face (paquete de kernel) |
| robbyant/lingbot-va-base | ~5B | no disponible | no disponible en esta ficha | no disponible | Hugging Face (base) |
| changh95/lingbot-va-base-p150 | ~5B | no disponible | no disponible en esta ficha (variante de 1 chip) | Apache 2.0 (según tag) | Hugging Face |
| lerobot/lingbot_va_libero_long | no disponible | no disponible | demo libero_10 (utilizada por el paquete) | no disponible | Hugging Face (demo) |

No se dispone de comparativas con otras políticas robóticas nemas en la información proporcionada; los únicos pares cercanos son las variantes del mismo modelo base.

## Limitaciones y advertencias

- El artefacto es un paquete de kernel y configuración, no un checkpoint de pesos: requiere descargar por separado robbyant/lingbot-va-base para funcionar.
- Dependencia estricta de hardware Tenstorrent Blackhole y de la pila tt-metal: no es portable a GPU NVIDIA/AMD sin reescritura.
- Las capacidades lingüísticas y multilingües no existen o no se documentan; no debe usarse como modelo de texto.
- Los benchmarks se limitan al entorno libero_10; la generalización a otras tareas de manipulación o a robots físicos no está demostrada en la información disponible.
- El repositorio tiene 0 descargas y 0 likes a la fecha de creación (26 de diciembre de 2026): el soporte comunitario y la evolución del proyecto son inciertos.
- Riesgo de alucinación en políticas robóticas: la tasa de éxito es del 95 %, con un 5 % de fallos en entornos de evaluación simulados; no se garantiza comportamiento seguro en entornos reales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias del modelo base y del megakernel deben verificarse por separado al estar referenciadas desde repositorios distintos.
- Requiere variables de entorno específicas (TT_VISIBLE_DEVICES, TT_MESH_GRAPH_DESC_PATH) y una topología física concreta; errores de configuración de malla impiden la ejecución.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/changh95/lingbot-va-base-p300x2
- Modelo base: https://huggingface.co/robbyant/lingbot-va-base
- Demo libero_10: https://huggingface.co/lerobot/lingbot_va_libero_long
- Variante de un chip: https://huggingface.co/changh95/lingbot-va-base-p150
- Repositorio del port: https://github.com/changh95/tt-lerobot
- Documentación de rendimiento: PERF_MULTICHIP.md y SERVING.md en el repositorio del paquete
