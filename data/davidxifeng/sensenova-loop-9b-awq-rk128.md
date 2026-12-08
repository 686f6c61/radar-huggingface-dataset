# davidxifeng/SenseNova-Loop-9B-AWQ-rk128

## Resumen

SenseNova-Loop-9B-AWQ-rk128 es una reempaquetación del checkpoint cuantizado AWQ de SenseNova-Loop-9B, un modelo multimodal de tipo image-text-to-text de 9.536.855.664 parámetros (aproximadamente 9,5 mil millones) desarrollado originalmente por SenseNova. Este repositorio, publicado por el usuario davidxifeng, no entrena ni modifica los pesos: reorganiza el layout de los tensores cuantizados para permitir una carga directa y sin transposición en tiempo de carga sobre Apple Silicon con Metal 4, mediante el runtime kikyo.

El interés técnico del artefacto reside en su formato propietario `kikyo_rk128`: los pesos AWQ se almacenan en disposición planar contigua a lo largo de la dimensión K, con los pares `(scale, -scale * zero)` preplegados en FP16, lo que elimina la transposición en CPU al arrancar y habilita kernels GEMV y MMA específicos para Metal. Además, fusiona horizontalmente las proyecciones `gate_proj` y `up_proj` del MLP en un único tensor y aísla la torre de visión en un shard independiente para permitir cargas solo de texto.

Es relevante para desarrolladores que despliegan modelos multimodales en hardware Apple: el autor reporta que los valores de peso son matemáticamente idénticos al checkpoint AWQ original y verifica equivalencia byte a byte en generación greedy, además de medir ganancias de rendimiento en un M3 de 10 núcleos GPU. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con 32 capas físicas desplegadas en 56 pasos de ejecución, enrutamiento de dos flujos mHC y torre de visión BF16 |
| Parametros totales | 9.536.855.664 |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ de 4 bits con grupos de 128 pesos, layout `kikyo_rk128`; torre de visión en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 995 tensores, 5,68 GB / 5,29 GiB) |

## Arquitectura y entrenamiento

El modelo subyacente es SenseNova-Loop-9B, un transformer multimodal que combina un cuerpo de lenguaje con una torre de visión. La particularidad estructural descrita en la model card es que 32 capas físicas se despliegan en 56 pasos de ejecución mediante un mecanismo de bucle con enrutamiento de dos flujos denominado mHC. El modelo incluye además un módulo MTP (multi-token prediction) y una compuerta `loop_gate` que en esta reempaquetación se omite porque `use_gate=false`. La torre de visión consta de 333 tensores BF16, empaquetados en un shard dedicado de 0,91 GB.

Este repositorio no aporta información sobre el entrenamiento original: no se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Lo que sí documenta es el proceso de reempaquetado: transposición sin pérdida de nibbles y grupos, preplegado de pares escala-cero en FP16, fusión horizontal de `gate_proj` y `up_proj` en `mlp.gate_up_proj` de forma `[2 * 12288, 4096/8]`, y almacenamiento de `qweight` como `U32 [N, K/8]` con 64 bytes por grupo de 128 pesos. El autor afirma que la generación greedy es idéntica byte a byte frente al checkpoint AWQ upstream, incluso con decodificación especulativa DFlash2.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a la torre de visión BF16.
- Razonamiento y matemáticas: el autor incluye pruebas de prefill y decodificación con prompts de explicación y matemáticas.
- Generación de código: se menciona un prompt de prueba en Zig entre los benchmarks de decodificación.
- Decodificación especulativa opcional mediante un drafter DFlash2 externo (`u8, T=7`).
- Carga solo de texto con empaquetado filtrado de slabs, omitiendo el shard de visión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Inferencia multimodal local en Mac: el formato `kikyo_rk128` está diseñado para cargar sin reempaquetado en Apple Silicon con Metal 4, lo que permite ejecutar un modelo de 9,5 mil millones de parámetros cuantizado a 4 bits en un portátil o equipo de sobremesa Apple sin GPU dedicada.
- Asistentes conversacionales en inglés y chino: el modelo cubre ambos idiomas y puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada y debe validarse antes de usarlo en conversaciones largas.
- Descripción y análisis de imágenes: al incluir una torre de visión, sirve para tareas de image-text-to-text como responder preguntas sobre capturas, diagramas o fotografías.
- Prototipado de pipelines de decodificación especulativa: la integración con el drafter DFlash2 permite experimentar con aceleración de decodificación y medir el impacto en tokens por segundo sobre hardware Apple.
- Evaluación de formatos de cuantización: útil para investigadores que comparan layouts AWQ (intercalado frente a planar contiguo) y su efecto en kernels GEMV y MMA sobre Metal.
- Generación de código asistida en entornos de desarrollo locales: los benchmarks incluyen un prompt de Zig, lo que sugiere uso para tareas de programación en un flujo de trabajo de escritorio.
- Despliegue de solo texto con huella de memoria reducida: al poder omitir el shard de visión, se puede cargar únicamente el cuerpo de lenguaje cuando no se necesitan capacidades multimodales.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de rendimiento de inferencia en un Apple M3 con GPU de 10 núcleos y compilación `-Doptimize=ReleaseFast`, comparando el layout upstream con el formato `rk128` y con decodificación especulativa DFlash2. No hay resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

| Carga de trabajo | AWQ upstream | `rk128` + slab filtrado | `rk128` + DFlash2 (`u8, T=7`) |
|---|---:|---:|---:|
| Prefill de prompt (T=17..22) | 347,7–353,4 ms (48,1–63,1 tok/s) | 292,8–296,8 ms (57,7–74,1 tok/s) | no disponible |
| Prefill largo (T=554) | 6121,8 ms (90,5 tok/s) | 5669,5 ms (97,7 tok/s) | no disponible |
| Decodificación 96 tokens (explicación) | 10,8 tok/s | 10,7 tok/s (`span_gpu` 97,47 ms) | 15,5 tok/s |
| Decodificación 96 tokens (matemáticas) | 10,7 tok/s | 11,0 tok/s | 16,5 tok/s |
| Decodificación 96 tokens (Zig) | 10,5 tok/s | 10,9 tok/s | 11,9 tok/s |

## Requisitos de hardware

- VRAM o memoria unificada estimada: el payload total de tensores es de 5,68 GB (5,29 GiB); en la práctica se necesita algo más por el estado del runtime, las activaciones y el contexto, pero la cifra exacta no está documentada.
- Hardware validado: Apple M3 con GPU de 10 núcleos, con Metal 4 y el runtime kikyo. No se documentan pruebas en GPU NVIDIA o AMD.
- GPU de consumo: el tamaño de 5,29 GiB sugiere que cabe en equipos Apple con memoria unificada de 16 GB o más, aunque el autor no lo confirma explícitamente.
- Opciones de despliegue: el repositorio está pensado exclusivamente para kikyo (`kikyo models pull` o `kikyo run -m`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el layout propietario probablemente no sea cargable directamente por esas herramientas.
- Aceleración opcional: drafter DFlash2 para decodificación especulativa, con ganancias de hasta 16,5 tok/s frente a 10,7–11,0 tok/s sin drafter en los prompts medidos.
- Throughput medido: 57,7–74,1 tok/s en prefill corto, 97,7 tok/s en prefill largo y 10,7–11,0 tok/s en decodificación sin especulación sobre M3.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones detalladas de modelos alternativos en la información proporcionada, por lo que la comparación se limita a lo que se puede afirmar con certeza.

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| SenseNova-Loop-9B-AWQ-rk128 | 9,54 B | no disponible | Apache-2.0 | safetensors `kikyo_rk128`, solo kikyo en Apple Silicon |
| sensenova/SenseNova-Loop-9B-AWQ | no disponible | no disponible | Apache-2.0 | AWQ estándar para Hugging Face |
| sensenova/SenseNova-Loop-9B | no disponible | no disponible | Apache-2.0 | pesos completos en BF16 |

La comparación con modelos de otros fabricantes del mismo tamaño (por ejemplo, familias de 7-9 mil millones de parámetros) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El formato `kikyo_rk128` es propietario del runtime kikyo: no es un checkpoint AWQ estándar y no se puede cargar con las herramientas habituales de Hugging Face, vLLM o llama.cpp sin conversión.
- Solo se documenta compatibilidad con Apple Silicon y Metal 4; no hay evidencia de funcionamiento en GPU NVIDIA, AMD o CPU convencional.
- El rendimiento medido corresponde a un único dispositivo (M3, 10 núcleos GPU); no debe extrapolarse a otros chips Apple sin medir.
- La longitud de contexto no está documentada, lo que impide planificar cargas de trabajo con prompts largos o conversaciones extensas.
- Solo se declaran los idiomas inglés y chino; el rendimiento en castellano no está evaluado.
- No hay benchmarks de calidad (razonamiento, código, matemáticas, visión), por lo que no se puede comparar su precisión con alternativas.
- Riesgo de alucinación y sesgos: no se documenta ninguna evaluación al respecto en la información disponible.
- El repositorio tiene 51 descargas y 0 likes, y fue creado en noviembre de 2026; es un artefacto reciente y con poca validación comunitaria.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base SenseNova-Loop-9B antes de un uso comercial en producción.
- La omisión de `loop_gate.logits` y del módulo `mtp/` implica que ciertas funcionalidades del modelo original no están presentes en este empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidxifeng/SenseNova-Loop-9B-AWQ-rk128
- Checkpoint AWQ base: https://huggingface.co/sensenova/SenseNova-Loop-9B-AWQ
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Runtime kikyo: no disponible en la información proporcionada (el autor lo referencia como `qwen-image-zig`, sin URL)
- Paper, blog o demo adicionales: no disponible en la información proporcionada
