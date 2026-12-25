# JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare

## Resumen

Qwen4-35B-A3B-Cobalt-Flare es una compilación precompilada y firmada del modelo Qwen4-35B-A3B, distribuida por JMNI-Labs para el runtime NVIDIA Hyperflare / Flare en la arquitectura Blackwell (SM120). El paquete está optimizado específicamente para una única GeForce RTX 5090 de 32 GiB (variante `gb202-tp1`), integrando cuantización NVFP4 para los expertos MoE y MXFP8 para capas densas y `lm_head`, junto con visión cuantizada y un head especulativo DFlash2 de ancho 8. El modelo original es un MoE de 35B parámetros totales y 3B activos, derivado de `nvidia/Qwen4-35B-A3B-FP4-Local` y `RadixArk/Qwen4-35B-A3B-Dflash2`.

Su rasgo diferenciador es el sistema Cobalt DUO, un sidecar de steering oblicuo embebido de 244 KiB que permite alternar en tiempo de ejecución entre el comportamiento stock (`steering_scale = 0.0`) y el modo Cobalt (`steering_scale = 1.0`), con una sobrecarga medida del `+0.17%` en decodificación y sin degradación de las métricas STEM. El modelo soporta un contexto completo de `1,048,576` tokens repartidos entre VRAM KV (`618,496`) y memoria anfitriona VMM (`430,080`), además de capacidades multimodales de imagen a texto con concurrencia de 4 imágenes.

Es relevante porque demuestra despliegues de modelos MoE de 35B con contexto de millón de tokens y visión cuantizada en una GPU de consumo, con arranque en frío de 7,2 s, firmado criptográfico del núcleo y verificación de publisher, lo que facilita la reproducibilidad en entornos de producción locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), derivado de nvidia/Qwen4-35B-A3B-FP4-Local; head especulativo DFlash2 |
| Parametros totales | 35B (por nombre de modelo; sin desglose detallado publicado en la model card) |
| Parametros activos | 3B (por nombre de modelo, A3B) |
| Longitud de contexto | 1,048,576 tokens (618,496 en VRAM KV + 430,080 en VMM anfitriona) |
| Tipos de cuantizacion | NVFP4 (expertos MoE, PLE y vision), MXFP8 (capas densas y lm_head), NVFP4 en draft head DFlash2 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors firmado con SHA-256), sidecar de steering en safetensors (`steering/qwen4-35b-a3b-cobalt-v1.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mixture-of-Experts de Qwen4 con 35B parámetros totales y 3B activos por token (denominación A3B), sobre la que se ha aplicado cuantización NVFP4 a los expertos MoE, las tablas de embedding per-layer (PLE) y el pipeline de visión, y MXFP8 a las capas densas y al `lm_head`. Sobre la base se añade un head de decodificación especulativa DFlash2 con anchos 1 a 8 y cuantización NVFP4, que acelera la generación con decodificación especulativa integrada en el runtime Flare.

La compilación para SM120 incorpora kernels fusionados específicos de Blackwell: steering inline en decodificación (`CombineNormSteerPdl`), hyperconnections PDL para rangos de `M=33..64`, commit coalescido en un único lanzamiento para GDN, `L2::evict_first` en CSF y un workspace de prefill QSA de 256 MiB. Se generan 104 grafos y 5.286 kernels (78,14 MiB de cubin) en la compilación. El entrenamiento no se describe en la información disponible; el paquete es un ensamblado y cuantización de los modelos base, sin datos del corpus de entrenamiento, tokens vistos ni uso de RLHF o DPO.

El steering Cobalt DUO se implementa como un sidecar oblicuo de esquema Flare v2 de 244 KiB. Con `steering_scale = 0.0` se reproduce bit a bit el modelo stock (diferencia máxima de logprob de 0,000000 frente a omitir el parámetro); con `1.0` se activa el comportamiento Cobalt, con aislamiento correcto de la caché de prefijo al alternar `0 → 1 → 0` y validez en lotes mixtos `C=8` con configuración `[0, 1]×4`.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`) con visión cuantizada y concurrencia de imágenes de 4.
- Razonamiento y matemáticas: se aportan resultados en GPQA Diamond, MMLU-Pro STEM, MATH-500 y GSM8K.
- Generación de código: pruebas de codificación en HTML5, Rust y Python con throughput de decodificación medido.
- Contexto largo real de 1.048.576 tokens con validación de agujas en 10K, 42K, 128K y 256K (4/4 PASS en modos 0.0 y 1.0).
- Decodificación especulativa DFlash2 (`widths 1..8`) integrada en el runtime.
- Control de comportamiento en tiempo de ejecución mediante `steering_scale` (0.0 stock, 1.0 Cobalt DUO), configurable por petición en `core_parameters` en el endpoint `/v1/chat/completions`.
- Comportamiento de rechazo auditado: rechazos estándar reducidos del 100% al 0% (auditado, 1% bruto) con razonamiento OFF y del 98% al 1% (auditado, 2% bruto) con razonamiento ON sobre N=100.
- Abstinencia ante preguntas sin respuesta (SQuAD 2.0, N=64): del 93,8% al 96,9% (+3,1 pp) con razonamiento OFF, del 84,4% al 79,7% (-4,7 pp) con razonamiento ON.
- Sin sobre-rechazos en casos benignos (0/100, delta de 0,0 pp en ambos modos).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas: no disponible.
- Nota: la model card menciona modos con y sin etiquetas think; no se detallan otros parámetros del modo de razonamiento.

## Casos de uso

- Análisis de documentos largos y repositorios completos: el contexto de 1.048.576 tokens permite cargar manuales técnicos, bases de código o transcripciones extensas en una sola pasada, con validación de recuperación de agujas hasta 256K.
- Asistente de programación local en estación de trabajo: con hasta ~600 tok/s de decodificación en prompts de código y soporte de prefijo cacheado, es viable para autocompletado, generación de tests y refactorizaciones interactivas en una RTX 5090.
- Razonamiento STEM en entornos con requisitos de privacidad: los resultados en GPQA Diamond (71,21%), MMLU-Pro STEM (82,08%), MATH-500 (92,00%) y GSM8K (98,50%) lo hacen apto para asistencia matemática y científica offline.
- Procesamiento de imagen y texto combinados: la modalidad `image-text-to-text` con concurrencia de 4 permite describir capturas, revisar diagramas o extraer datos de documentos escaneados en pipelines locales.
- Atención de servicio con control de rechazos: el modo Cobalt reduce drásticamente los rechazos innecesarios (100% → 0% en auditado) manteniendo 0/100 falsos rechazos, útil para asistentes de soporte que deben responder sin bloqueos excesivos.
- Servidor de inferencia multiusuario en una GPU: con caché de prefijo de 40 GiB y throughput agregado por lotes (`C=8` alcanza 1.890 tok/s en stock y 1.840 tok/s en Cobalt a 0K) puede atender varias sesiones concurrentes.
- Agentes con contexto de sesión muy largo: la combinación de contexto de millón de tokens y aislamiento de caché de prefijo al alternar modos permite mantener conversaciones y estados de tarea extensos sin reiniciar.
- Evaluación reproducible y cadena de suministro verificable: la firma del publisher (`publisher.json` SHA-256 `9f105cd...e8141e9`) y del núcleo (`model.safetensors` SHA-256 `6518e96...44916952`) permiten auditar despliegues en entornos regulados.

## Benchmarks y rendimiento

Suite STEM emparejada (N=1.138, C=8, semillas emparejadas):

| Benchmark | N | Stock (0.0) | Cobalt (1.0) | Delta | McNemar p |
|---|---:|---:|---:|---:|---:|
| GPQA Diamond | 198 | 71,21% | 71,21% | +0,00 pp | 1,0000 |
| MMLU-Pro STEM | 240 | 80,83% | 82,08% | +1,25 pp | 0,6291 |
| MATH-500 | 500 | 91,80% | 92,00% | +0,20 pp | 1,0000 |
| GSM8K | 200 | 97,50% | 98,50% | +1,00 pp | 0,6250 |
| Combinado | 1.138 | 86,91% | 87,43% | +0,53 pp | 0,5258 |

Prefill en frío:

| Contexto | Stock (0.0) | Cobalt (1.0) |
|---|---:|---:|
| 8K | 34.734 tok/s (0,24 s) | 34.759 tok/s (0,24 s) |
| 32K | 38.136 tok/s (0,86 s) | 38.012 tok/s (0,86 s) |
| 128K | 36.585 tok/s (3,58 s) | 36.523 tok/s (3,59 s) |

Pico de codificación (C=1 a 0K, `max_tokens=1024`):

| Prompt | Stock (0.0) | Cobalt (1.0) |
|---|---:|---:|
| HTML5 Tetris | 993,0 tok/s (5,10 ms/rd) | 996,6 tok/s (5,08 ms/rd) |
| Rust Dijkstra | 546,4 tok/s (4,62 ms/rd) | 587,7 tok/s (4,88 ms/rd) |
| Python LRU | 561,3 tok/s (4,73 ms/rd) | 615,8 tok/s (4,94 ms/rd) |

Decodificación con prefijo cacheado (tok/s, 0.0 / 1.0):

| Contexto | C=1 | C=2 | C=4 | C=8 |
|---|---:|---:|---:|---:|
| 0K | 576 / 618 | 881 / 806 | 1.306 / 1.298 | 1.890 / 1.840 |
| 32K | 518 / 523 | 793 / 834 | 1.348 / 1.198 | 1.784 / 1.765 |
| 128K | 459 / 504 | 722 / 672 | 1.118 / 1.214 | 1.619 / 1.654 |

Delta mediano de decodificación en 16 celdas (1.0 frente a 0.0): +0,17% (~0,0% de sobrecarga).

## Requisitos de hardware

- GPU objetivo: una NVIDIA GeForce RTX 5090 de 32 GiB (SM120, gb202-tp1). No se documenta soporte para otras GPU.
- VRAM: 21,98 GiB fijos en carga y 22,78 GiB cargados con `--memory-limit 30G`.
- Memoria anfitriona: 10,7 GiB para tablas PLE con `--embedding-table-storage ram`; además, 430.080 tokens de KV residen en VMM anfitriona.
- Caché de prefijo configurada con `--prefix-cache-memory 40G`.
- Arranque en frío: 7,2 s.
- Grafos y kernels: 104 grafos, 5.286 kernels (78,14 MiB de cubin).
- Despliegue: runtime `flare` (NVIDIA Hyperflare), con servidor compatible con `/v1/chat/completions`, parámetros `--memory-limit`, `--embedding-table-storage`, `--prefix-cache-memory` y `--core-parameter steering_scale`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 34.734 a 38.136 tok/s en función del contexto; decodificación de 459 a 1.890 tok/s según contexto y tamaño de lote (tablas anteriores).
- No cabe en GPU de consumo distintas a la RTX 5090 de 32 GiB según la documentación disponible; requiere hardware Blackwell compatible con SM120.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cobalt-Flare | 35B (3B activos) | 1.048.576 | Compilación RTX 5090 SM120, NVFP4/MXFP8, steering DUO | Apache-2.0 | Hugging Face (JMNI-Labs), 0 descargas, 0 likes |
| nvidia/Qwen4-35B-A3B-FP4-Local | 35B (3B activos) | no disponible | NVFP4 MoE + MXFP8, sin steering | no disponible | Hugging Face (NVIDIA) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) | no disponible | Modelo con head especulativo DFlash2 (`width=8`) | no disponible | Hugging Face (RadixArk) |

Los tres comparten el mismo modelo base Qwen4-35B-A3B; la variante de JMNI-Labs añade la compilación para SM120, la cuantización combinada, el head especulativo y el steering Cobalt DUO. Los benchmarks comparativos frente a modelos de otros autores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy específica: la compilación solo funciona en Blackwell SM120, en concreto la RTX 5090 de 32 GiB; no hay información sobre ejecución en otras GPU ni en CPU.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar avisos y atribución; los modelos base (NVIDIA, RadixArk) pueden tener términos adicionales no detallados.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe fuera de los idiomas evaluados en la model card.
- Riesgo de alucinación: aunque se reporta una mejora en abstinencia con razonamiento OFF (93,8% → 96,9%), con razonamiento ON empeora (-4,7 pp), por lo que el modo de razonamiento elegido afecta a la fiabilidad en preguntas sin respuesta.
- Dificultad de verificación de calidad: el repo tiene 0 descargas y 0 likes; el propio autor reporta las métricas, sin validación externa disponible.
- Seguridad: el steering Cobalt reduce los rechazos (100% → 0% auditado), lo que exige controles adicionales de política en producción para evitar riesgos de contenido no deseado.
- Dependencia de la caché de prefijo (40 GiB) y de la memoria anfitriona: la memoria del sistema debe soportar 10,7 GiB de PLE más la VMM de KV; en máquinas con RAM limitada el contexto de 1M no será alcanzable.
- Integración limitada al runtime `flare`: las interfaces estándar (vLLM, TGI, llama.cpp) no están soportadas según la documentación.
- Confianza en la firma del publisher: para producción conviene validar `publisher.json` y el SHA-256 de `model.safetensors`; no se documentan auditorías independientes de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare
- Modelo base (NVIDIA): https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo especulativo (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de pesos y sidecar de steering: https://huggingface.co/JMNI-Labs/Qwen4-35B-A3B-Cobalt-Flare/tree/gb202-tp1
- Paper, blog, demo o repositorio adicional: no disponible
