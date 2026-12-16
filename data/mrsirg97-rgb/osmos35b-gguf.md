# mrsirg97-rgb/osmos35b-GGUF

## Resumen

`osmos35b-GGUF` es una colección de cuantizaciones GGUF del modelo `osmos35b`, un modelo de lenguaje de arquitectura MoE (Mixture of Experts) de aproximadamente 35.896 millones de parámetros totales, derivado de la familia `Qwen4-35B-A3B`. Lo publica el usuario `mrsirg97-rgb` bajo licencia Apache 2.0 y está pensado para su uso con el runtime `libosmos` (v0.26.1 o superior). Su rasgo más distintivo es una cuantización híbrida `Q2_0` obtenida mediante Quantization-Aware Training (QAT) con destilación KL del profesor FP8 original, que reduce el peso en disco a 15,45 GiB (variante `Q8_0` densa) o 17,96 GiB (variante `BF16` densa) frente a los 39,8 GB del modelo FP8 de referencia.

El modelo está orientado a tareas de agente y programación, con soporte para tool calling, razonamiento multi-paso y modo de pensamiento. Los idiomas declarados son inglés y chino. La cuantización no es uniforme: 34 capas del backbone se entrenan dentro de la rejilla `Q2_0` de ggml, mientras que 6 capas sensibles (`[0, 1, 3, 4, 14, 39]`) más la capa MTP 40 se conservan en `FP8_128` sin pérdida, y las 250 proyecciones densas BF16 se adaptan conjuntamente.

La relevancia de esta versión radica en que permite ejecutar un modelo de 35.896 millones de parámetros en GPU de 16 a 24 GB de VRAM con una degradación de perplejidad medida inferior al 2 % frente al modelo FP8 completo en texto general no visto durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) derivada de Qwen4-35B-A3B; 40 capas de backbone + 1 capa MTP inline; 256 expertos enrutados por capa |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (QAT) en 34 capas de backbone; FP8_128 en 6 capas sensibles y MTP; Q8_0 o BF16 en proyecciones densas; F32 en normas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: `osmos35b-Q2_0-QAT-Q8_0.gguf` de 15,45 GiB y `osmos35b-Q2_0-QAT-BF16.gguf` de 17,96 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas de backbone y una capa MTP (multi-token prediction) inline en la posición 40. Cada capa contiene 256 expertos enrutados, lo que suma 10.240 expertos en total. La cuantización se aplica de forma selectiva: 34 capas se entrenan dentro de la rejilla exacta `Q2_0` de ggml mediante Straight-Through Estimator (STE) con un kernel Triton de plegado (`_fold_q2_kernel`), de modo que los pesos de entrenamiento y los exportados son bit a bit idénticos. Las 6 capas con mayor sensibilidad a la cuantización (`[0, 1, 3, 4, 14, 39]`) y la capa MTP 40 se mantienen en `FP8_128` sin pérdida. Las 250 proyecciones densas BF16 se adaptan conjuntamente con LoRA de rango 16 y alpha 32.

El entrenamiento consiste en destilación KL de secuencia completa (`KL(teacher || student)`) desde el profesor `osmos35b` en FP8, con top-32 de expertos. Se usaron 1.152 secuencias balanceadas (2,62 millones de tokens) procedentes de WikiText-103, Alpaca, código multilingüe, sesiones de código y pensamiento on-policy de `osmos35b`, y respuestas de OR-Bench del propio `osmos35b`. El proceso constó de 288 pasos de optimizador con learning rate 2e-4 y decaimiento coseno, sin NaN. La tabla de Engram PLE de la capa 1 es byte a byte idéntica a la de `Qwen4-35B-A3B` upstream, por lo que se puede reutilizar el fichero de Engram existente con `--stream-ngram`.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y sesiones on-policy de pensamiento.
- Programación y tareas de agente: Terminal-Bench 2.1 (80,90 %), DeepSWE v1.1 (62,83 %) y GPQA-Diamond (87,98 % avg@5) según la model card.
- Soporte de tool calling y function calling orientado a agentes.
- Capacidad de código en múltiples lenguajes, incluyendo Go (evaluado sobre `etcd`).
- Predicción multi-token (MTP) inline en la capa 40.
- Capacidad de voz mencionada en el conjunto de entrenamiento (sesiones de voz de `osmos35b`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se declara visión en esta versión: el paquete es solo texto (`model.visual.*` omitido).

## Casos de uso

- Agente de terminal automatizado: el modelo alcanza 80,90 % en Terminal-Bench 2.1 y soporta tool calling, por lo que puede integrarse en un bucle de agente que ejecute comandos de shell, interprete la salida y corrija errores en pasos sucesivos.
- Asistente de programación en producción: con 62,83 % en DeepSWE v1.1 y capacidad de código multilingüe, puede usarse en pipelines de CI/CD para generar parches, revisar diffs o escribir pruebas, ejecutándose en una GPU de 16 a 24 GB.
- Razonamiento científico y técnico: el 87,98 % avg@5 en GPQA-Diamond lo hace adecuado para responder preguntas de nivel posgrado en dominios STEM dentro de un flujo con modo de pensamiento.
- Despliegue en hardware de consumo o Strix Halo: la variante `Q8_0` de 15,45 GiB cabe en GPU de 16 a 24 GB y en memoria unificada, lo que permite servir el modelo en estaciones de trabajo sin GPU de datacenter.
- Servicio multilingüe inglés-chino: con soporte declarado de `en` y `zh`, puede atender atención al cliente o generación de documentación bilingüe en esos dos idiomas.
- Evaluación y experimentación con cuantización QAT: los ficheros incluyen verificación bit a bit de los 102 tensores de expertos `Q2_0` y del tokenizador (248.320 tokens), lo que facilita reproducir experimentos de compresión en investigación.
- Streaming de Engram desde SSD: al reutilizar la tabla Engram de `Qwen4-35B-A3B` con `--stream-ngram`, permite ampliar el contexto efectivo sin descargar un fichero nuevo.

## Benchmarks y rendimiento

Resultados declarados en la model card:

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 80,90 % |
| DeepSWE v1.1 | 62,83 % |
| GPQA-Diamond (avg@5) | 87,98 % |

Perplejidad en conjuntos no vistos durante el QAT (comparativa frente al profesor FP8 y al PTQ):

| Suite | Qwen4-35B-A3B-FP8 (39,8 GB) | osmos35b FP8 (39,8 GB) | Step-0 PTQ | osmos35b-Q2_0-QAT | Δ vs PTQ | Δ vs FP8 bruto |
|---|---:|---:|---:|---:|---:|---:|
| general (40×512) | 5,3396 | 5,1164 | 5,5503 | 5,2497 | -5,4 % | -1,7 % |
| evt (16×1024) | 2,6720 | 2,5637 | 2,8079 | 2,6887 | -4,2 % | +0,6 % |
| nginx (12×1024) | 1,6887 | 1,6277 | 1,7942 | 1,7388 | -3,1 % | +3,0 % |
| libuv (12×1024) | 2,4767 | 2,3431 | 2,6284 | 2,5239 | -4,0 % | no disponible |

Recuperación de KL frente al profesor:

| Etapa | kl_text PPL | kl_text KL vs FP8 | held PPL | held KL vs FP8 |
|---|---:|---:|---:|---:|
| Profesor FP8 (39,8 GB) | 5,1159 | 0,00000 | 4,3323 | 0,00000 |
| Step-0 PTQ | 5,5503 | 0,14932 | 4,6064 | 0,30289 |
| ckpt.72 | 5,2640 | 0,09539 | 4,4731 | 0,18782 |
| ckpt.144 | 5,2408 | 0,09112 | 4,4185 | 0,17951 |
| ckpt.288 (publicado) | 5,2497 | 0,08907 (-40,3 %) | 4,3918 | 0,17431 (-42,5 %) |

## Requisitos de hardware

- VRAM estimada: 15,45 GiB para `osmos35b-Q2_0-QAT-Q8_0.gguf` y 17,96 GiB para `osmos35b-Q2_0-QAT-BF16.gguf`, más el espacio de caché KV y la tabla Engram si se usa streaming.
- GPU recomendadas: 16 a 24 GB (RTX 4080/4090, A5000, L4, Strix Halo con memoria unificada) para la variante `Q8_0`; 24 a 32 GB o más (RTX 5090, A6000, A100) para la variante `BF16`.
- Cabe en GPU de consumo: sí, la variante `Q8_0` en tarjetas de 16 GB o más.
- Opciones de despliegue: runtime `libosmos` v0.26.1+ (soporte `QUANT_BF16R` WMMA para prefill en la variante BF16 y `--stream-ngram` para Engram); al ser GGUF, es compatible con el ecosistema ggml.
- Latencia y throughput: no disponibles. La model card indica que la variante `Q8_0` usa aproximadamente la mitad de ancho de banda de decodificación densa que BF16.
- Requiere el fichero de tabla Engram de `Qwen4-35B-A3B` (por ejemplo, `engram/Qwen4-35B-A3B-engram-BF16.gguf_file` de `unsloth/Qwen4-35B-A3B-GGUF`) si se usa `--stream-ngram`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| osmos35b-GGUF (Q2_0-QAT) | 35.896 M totales | no disponible | Terminal-Bench 80,90 %; DeepSWE 62,83 %; GPQA-Diamond 87,98 % | Apache 2.0 | GGUF, 15,45 / 17,96 GiB |
| osmos35b FP8 (profesor) | 35.896 M totales | no disponible | Perplejidad general 5,1164 | Apache 2.0 | FP8, 39,8 GB |
| Qwen4-35B-A3B-FP8 | 35.896 M totales | no disponible | Perplejidad general 5,3396 | no disponible | FP8, 39,8 GB |
| Qwen4-35B-A3B-GGUF (unsloth) | 35.896 M totales | no disponible | no disponible | no disponible | GGUF (incluye tabla Engram) |

## Limitaciones y advertencias

- La cuantización `Q2_0` introduce degradación medible: la perplejidad en `nginx` empeora un 3,0 % y en `evt` un 0,6 % frente al FP8 bruto, aunque mejora en texto general (-1,7 %).
- El modelo solo declara inglés y chino; el rendimiento en otros idiomas no está evaluado.
- La model card no documenta sesgos conocidos ni tasas de alucinación; el riesgo de alucinación es el habitual en modelos de este tamaño en tareas abiertas.
- El paquete es solo texto: se omite `model.visual.*`, por lo que no hay capacidades de visión.
- Requiere `libosmos` v0.26.1 o superior para aprovechar las optimizaciones específicas (WMMA `QUANT_BF16R`, streaming de Engram); otros runtimes GGUF pueden no soportar todas las peculiaridades de la arquitectura (permutación de cabezas DeltaNet, normas centradas en cero, split QK del indexador, `eh_proj` MTP inline).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos de los que deriva deben verificarse por separado.
- La fecha de creación del repositorio (2026-12-12) y la referencia a `Qwen4` indican un modelo muy reciente; conviene validar los resultados de benchmarks de forma independiente antes de usarlo en producción.
- El repositorio ocupa 71,7 GB en total, aunque cada fichero GGUF individual es de 15,45 o 17,96 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos35b-GGUF
- Modelo base: https://huggingface.co/mrsirg97-rgb/osmos35b
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
- Tabla Engram de Qwen4-35B-A3B: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
