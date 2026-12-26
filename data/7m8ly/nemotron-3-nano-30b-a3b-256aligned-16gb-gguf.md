# 7m8ly/Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF

## Resumen

Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF es una cuantización GGUF comunitaria del modelo NVIDIA Nemotron-3-Nano-30B-A3B, publicada por el usuario 7m8ly. El modelo base es un híbrido Mamba-2 con Mixture-of-Experts de 128 expertos y 3,5B parámetros activos, diseñado para inferencia de texto con razonamiento y código. El autor redistribuye una versión Q8_0 de unsloth y la transforma mediante un "zero-padding" dimensional a múltiplos de 256 para que las cuantizaciones de 2 bits de llama.cpp no caigan en el fallback IQ4_NL.

El resultado es un GGUF IQ2_XS de 10,68 GiB (11,47 GB) con 2,53 BPW medios, frente a los ~16,85 GiB de las cuantizaciones estándar IQ2_XXS/Q2_K sin alinear. Esto permite ejecutarlo en portátiles con 16 GB de RAM usando llama.cpp, LM Studio u Ollama sin forks personalizados. El modelo está etiquetado para inglés y árabe, y se distribuye con un imatrix multilingüe (árabe, inglés, código y matemáticas) calibrado sobre la arquitectura alineada.

Es relevante porque demuestra una técnica práctica de cirugía de pesos sobre bloques Q8_0 que evita el fallback silencioso a IQ4_NL en arquitecturas MoE con dimensiones no múltiplos de 256, un problema común en modelos híbridos como los de la familia Nemotron.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrido Mamba-2 + transformer con MoE de 128 expertos |
| Parámetros totales | 29,55B (en metadatos del Hub: 29.551.671; 30,306B según el desglose de tensores del autor) |
| Parámetros activos | 3,5B |
| Longitud de contexto | no disponible (el autor sugiere usar 4096–16384 en portátiles) |
| Tipos de cuantización | IQ2_XS (principal), Q2_K (capas iniciales ffn_down_exps), Q4_K (embeddings, SSM Mamba-2, expertos compartidos), Q6_K (proyecciones Q/K/V/O y output.weight), F32 (normas, biases, routers, conv1d) |
| Idiomas soportados | inglés (en) y árabe (ar) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Ollama) |

## Arquitectura y entrenamiento

El modelo base Nemotron-3-Nano-30B-A3B emplea una arquitectura híbrida que combina capas Mamba-2 (SSM) con capas de atención y un bloque MoE de 128 expertos. Según los metadatos de la model card, las dimensiones originales son embedding_length = 2688, expert_feed_forward_length = 1856 y expert_shared_feed_forward_length = 3712, ninguna de las cuales es múltiplo de 256. Esta condición provoca que los K-quants e IQ-quants de 2 y 3 bits de llama.cpp (que exigen ne0 % 256 == 0) realicen un fallback silencioso a IQ4_NL sobre 30,306B parámetros, aproximadamente el 96% del modelo (todos los expertos MoE).

La cuantización comunitaria aplica un padding de dimensiones directamente sobre bloques Q8_0 sin de-cuantización: 2688→2816, 1856→2048 y 3712→3840. Para preservar la equivalencia matemática del forward pass, reescala los pesos RMSNorm por sqrt(2688/2816) ≈ 0,9770084209, de modo que los canales rellenados con 0.0 mantienen las activaciones. Después calibra el imatrix sobre el modelo alineado en Q8_0 (PPL = 6,5474 ± 0,2629) con un dataset balanceado en árabe, inglés, código Python/C++ y matemáticas. El autor no detalles el entrenamiento del modelo base original (tokens, composición del dataset, RLHF/DPO), por lo que esa información se considera no disponible en la ficha.

## Capacidades

- Generación de texto en inglés y árabe, con razonamiento y explicaciones estructuradas.
- Generación de código Python: el autor verifica funciones tipadas con docstrings y gestión de casos límite (p. ej. `is_prime(n: int) -> bool`).
- Razonamiento matemático paso a paso (por ejemplo, resolución de sistemas cuadráticos).
- Arquitectura MoE con 3,5B parámetros activos, lo que reduce el coste de cómputo por token frente a un denso de 30B.
- Arquitectura híbrida Mamba-2 + atención: el autor indica que el uso de KV cache es bajo, lo que permite contextos moderados (4096–16384) en máquinas con poca memoria.
- No se documentan tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Inferencia en portátiles de 16 GB de RAM: el GGUF IQ2_XS de 10,68 GiB cabe con ~5,3 GB de margen y se ejecuta en llama.cpp stock, LM Studio (Vulkan/CPU) u Ollama, lo que permite tener un MoE de 30B en equipos de consumo.
- Asistente de razonamiento en árabe: el imatrix y las pruebas verificadas muestran respuestas estructuradas en árabe sobre conceptos técnicos (por ejemplo, por qué los MoE son más rápidos que los densos), útil para entornos multilingües with árabe e inglés.
- Generación y revisión de código en editors locales: los tests del autor demuestran utilidad en funciones Python con tipado; puede integrarse en flujos de autocompletado o refactorización sin depender de una GPU dedicada.
- Resolución paso a paso de problemas matemáticos: el ejemplo verificado de sistema cuadrático ($x+y=12$, $xy=35$) muestra capacidad de descomposición algebraica, aplicable a tutores educativos o validación de ejercicios.
- Prototipado de pipelines de texto en CI sin acelerador: al correr en CPU con 4 hilos a ~5,2 t/s, permite tareas de generación ligera en runners sin GPU (informes, resúmenes, etiquetado auxiliar).
- Evaluación comparativa de cuantizaciones comunitarias: el repositorio incluye el imatrix (`nemotron_256aligned_ar_en_code_imatrix.gguf`, 118 MB), lo que facilita al equipo construir IQ2_XXS, Q2_K_S o IQ3_XXS alternativos sobre la arquitectura alineada.
- Despliegue en iGPU o Apple Silicon: el autor recomienda usar offload Metal/Vulkan y contextos 4096–16384, escenario donde el menor consumo de KV cache de la arquitectura híbrida aporta ventajas de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni comparativas numéricas). Los únicos datos medidos por el autor son:

| Datos de rendimiento autor | Valor |
|---|---:|
| Perplejidad del modelo alineado (Q8_0, pre-cuantización) | 6,5474 ± 0,2629 |
| Velocidad verificada en llama.cpp CPU (4 hilos) | 5,2 t/s |
| BPW medio del IQ2_XS publicado | 2,53 |
| Tamaño del GGUF IQ2_XS | 10,68 GiB (11,47 GB) |
| Fallback IQ4_NL en parámetros | 0 (frente a ~30,3B en cuants estándar) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~11,47 GB para el GGUF IQ2_XS (10,68 GiB) más overhead de contexto y runtime. En portátil con 16 GB de RAM el autor indica ~5,3 GB de margen.
- GPU recomendadas: no se especifican modelos concretos; el autor cita Apple Silicon, Intel Arc iGPU (Vulkan) y GPU discretas.
- Compatibilidad con GPU de consumo: sí, en equipos de 16 GB de RAM; el autor confirma funcionamiento en LM Studio con offload Vulkan/CPU y llama.cpp stock. No se detalla si cabe en GPUs de 12 GB o 8 GB con cuantizaciones más agresivas.
- Opciones de despliegue: llama.cpp (`llama-cli -ngl 99 -c 8192 --temp 0.6 --top-p 0.95`), LM Studio y Ollama; el autor no menciona vLLM ni TGI para este formato GGUF.
- Latencia y throughput: 5,2 t/s en CPU con 4 hilos; el autor indica que será significativamente mayor en Apple Silicon, iGPU con Vulkan o GPU discreta, sin cifras concretas.

## Comparativa con modelos similares

| Modelo / cuantización | Parámetros | Contexto | Tamaño | Licencia | Notas |
|---|---:|---:|---:|---|---|
| 7m8ly Nemotron-3-Nano-30B-A3B-256Aligned IQ2_XS | 29,55B (3,5B activos) | no disponible | 10,68 GiB (11,47 GB) | no disponible | Alignment exacto, 0 fallback IQ4_NL, imatrix incluido |
| Cuantizaciones estándar IQ2_XXS / IQ2_XS / Q2_K de Nemotron-3-Nano-30B-A3B | 29,55B (3,5B activos) | no disponible | 16,77–16,87 GiB (18,1 GB) | no disponible | Fallback a IQ4_NL sobre ~30,3B parámetros; no cabe en 16 GB |
| NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (modelo base) | 29,55B (3,5B activos) | no disponible | no disponible | no disponible | Pesos BF16 originales; fuera del alcance de portátiles de 16 GB |

## Limitaciones y advertencias

- Licencia no disponible en el Hub ni en la model card: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base NVIDIA antes de desplegarlo en producción.
- Arquitectura modificada (padding 256): aunque el autor demuestra equivalencia matemática antes de la cuantización, el modelo resultante no es bit-exacto respecto al base BF16 ni está validado formalmente en benchmarks estándar.
- Riesgo de alucinación: como LLM generativo de 2 bits, sin benchmarks publicados, el riesgo de errores factuales no está cuantificado.
- Idiomas soportados limitados a inglés y árabe; no hay evidencia de buen comportamiento en castellano ni en otros idiomas.
- Longitud de contexto no documentada: el autor recomienda 4096–16384 en equipos de 16 GB; rendimientos por encima no están verificados.
- Inferencia lenta en CPU: 5,2 t/s con 4 hilos es limitado para producción interactiva; se necesita GPU/iGPU para usos en tiempo real.
- Modelo comunitario con 0 descargas y 0 likes en el momento de crear la ficha: no existe validación externa de la comunidad.
- Las pruebas del autor se basan en unos pocos ejemplos cualitativos (árabe, Python, matemáticas); no hay evaluación sistemática de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/7m8ly/Nemotron-3-Nano-30B-A3B-256Aligned-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- GGUF Q8_0 origen (unsloth): https://huggingface.co/unsloth/Nemotron-3-Nano-30B-A3B-GGUF
- Motor de inferencia/quantización (referencia truncada en la model card): https://github.com/ggml-org/llama.cpp
