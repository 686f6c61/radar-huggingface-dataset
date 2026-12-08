# ahrazzle/SiliGoedel-V3

## Resumen

SiliGoedel-V3 es una versión empaquetada y cuantizada del demostrador de teoremas Lean 4 PrincetonPLI/Goedel-Prover-V3, publicada por Moissanite Labs / Foundation-0 bajo el identificador ahrazzle/SiliGoedel-V3. El modelo original es un transformer denso de aproximadamente 27.360 millones de parámetros (arquitectura Qwen3_5ForConditionalGeneration) especializado en demostración automática de teoremas en Lean 4. SiliGoedel-V3 conserva únicamente el núcleo de texto (26.896 millones de parámetros tras eliminar 333 tensores del codificador visual no utilizados en la tarea de demostración) y lo comprime en un contenedor binario propietario de 7,92 GiB.

La propuesta del autor es permitir la ejecución local de un modelo de casi 27.000 millones de parámetros en una GPU de consumo de 8 GiB (RTX 3080 Laptop), algo inviable con los pesos BF16 originales (50,96 GiB). Para lograrlo combina tres técnicas: cuantización reticular estratificada (D4_SHIFT256, E8 y MXFP8), un equilibrio diagonal de gauge sin error analítico y un adaptador LoRA de recuperación (K=1) entrenado por destilación KL para compensar la degradación de la cuantización. El resultado reportado es una perplejidad de 2,8848 en Lean 4 retenido, frente a 2,8174 del profesor BF16.

Es relevante porque demuestra una vía práctica para desplegar demostradores de teoremas de gran tamaño en hardware de consumo, con un stack de inferencia CUDA personalizado (librería custom-cuda) en lugar de frameworks estándar. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration, text-only (48 capas Gated DeltaNet + 16 capas GQA full-attention) |
| Parámetros totales | 26.895.998.464 (texto empaquetado, 851 tensores); modelo base completo ~27.36B |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (no especificada en la información proporcionada) |
| Tipos de cuantización | D4_SHIFT256_H64 (2.125 bpw), E8_H64 (4.125 bpw), MXFP8_G32 (8.25 bpw), FP32_RAW para normas/conv/GDN; sidecar LoRA rank-16 BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | .slqw v4 (contenedor binario propietario) + lora_k1_recovery.safetensors |

Otras especificaciones: dimensiones H=5120, I=17408, V=248320; tamaño del repo 8,6 GB; archivo .slqw de 7,9215 GiB (6,7002 GiB de payload en GPU + 1,2211 GiB de embed_tokens en CPU-mmap); sidecar LoRA de 97,07 MiB.

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de Qwen3.5 con 64 capas: 48 capas de recurrencia Gated DeltaNet (estado constante) y 16 capas de atención completa GQA. Esta proporción de capas recurrentes es lo que permite que el estado de inferencia sea pequeño y, según el autor, que el modelo quepa en 8 GiB. El modelo original incluye un codificador visual (333 tensores, 460,7 M de parámetros, 878,77 MiB) que SiliGoedel-V3 elimina por completo, ya que no se usa en demostración de teoremas.

El pipeline de compresión tiene tres etapas. Primero, un equilibrio diagonal de gauge exacto sobre 64 capas y lm_head (1.774.592 grados de libertad, factores limitados a [0,25, 4,0]), con un delta de logits BF16 medio de 0,023541 antes de cuantizar. Segundo, cuantización reticular estratificada: 368 matrices grandes del backbone en D4_SHIFT256_H64 (2,125 bpw, SQNR 9,98–9,99 dB), 32 matrices compartidas k_proj/v_proj y lm_head en E8_H64 (4,125 bpw, SQNR 20,96–20,99 dB), 96 proyecciones GDN in_proj_a/in_proj_b y embed_tokens en MXFP8_G32 (8,25 bpw, SQNR 31,51–31,52 dB), y 353 parámetros de normas/conv/GDN en FP32_RAW. El error de ida y vuelta de Voronoi es 0,0 en los 851 tensores. Tercero, un adaptador LoRA de recuperación (192 adaptadores rank-16 BF16, 97,07 MiB) entrenado por destilación KL sobre 49.152 tokens de demostraciones completas de NuminaMath-LEAN (Apache-2.0, sin solapamiento con eval/val), que reduce la NLL retenida de +0,3165 a +0,0237 respecto al profesor.

## Capacidades

- Generación de demostraciones formales en Lean 4 (pure Init, versión 4.36.0 verificada).
- Razonamiento matemático y construcción de pruebas paso a paso.
- Generación de texto y modo conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso orientado a demostración de teoremas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés (language: en).
- Capacidades especiales: no incluye visión (codificador visual eliminado); no se menciona modo thinking, audio ni otras modalidades.
- Inferencia determinista bit-exacta en decodificación greedy (3 pasadas verificadas).

## Casos de uso

- Verificación formal de lemmas en Lean 4 en estación de trabajo local: el modelo genera pruebas que se compilan con Lean 4.36.0 en una RTX 3080 Laptop de 8 GiB, lo que permite iterar sin acceso a clúster.
- Asistencia a matemáticos en entornos con hardware limitado: dado que el modelo ocupa 7,92 GiB en disco y 7,23 GiB de VRAM pico, se puede ejecutar en portátiles con GPU de consumo para explorar demostraciones interactivamente.
- Integración en pipelines de CI para verificación de pruebas: el contenedor .slqw y el script verify_siligoedel_v3.py permiten validar integridad (CRC-32, SHA-256, IRIS) antes de desplegar.
- Investigación en cuantización extrema: sirve como caso de estudio reproducible de cuantización reticular (D4/E8/MXFP8) con recuperación LoRA y métricas de perplejidad y KL publicadas.
- Docencia de demostración automática de teoremas: el bajo requisito de VRAM facilita desplegar un demostrador de 27B en aulas o laboratorios con GPUs modestas.
- Evaluación comparativa de destilación KL: el sidecar LoRA y los receipts de auditoría permiten reproducir la recuperación de NLL (+0,3165 a +0,0237) y comparar estrategias de recuperación.
- Prototipado de asistentes de prueba formal en inglés: el modelo solo soporta inglés, adecuado para entornos de investigación donde el idioma de trabajo sea ese.

## Benchmarks y rendimiento

| Métrica | SiliGoedel-V3 (cuantizado) | Profesor BF16 (Goedel-Prover-V3) |
|---|---|---|
| Perplejidad Lean 4 retenida | 2,8848 | 2,8174 |
| NLL retenida | +0,0237 vs. profesor | referencia |
| top64_KL | 0,1549 | — |
| Compilación Lean 4.36.0 pure Init | 3/6 | 4/6 |
| SQNR D4_SHIFT256_H64 | 9,98–9,99 dB | — |
| SQNR E8_H64 | 20,96–20,99 dB | — |
| SQNR MXFP8_G32 | 31,51–31,52 dB | — |
| Error de ida y vuelta Voronoi | 0,0 (851/851 tensores) | — |
| Delta de logits BF16 medio (pre-cuantización) | 0,023541 (máx. 0,9375) | — |

Rendimiento de inferencia medido en RTX 3080 Laptop (8 GiB, 7,7087 GiB CUDA usable): carga en frío 2,78 s, VRAM pico asignada 7,2335 GiB, RAM host pico 1,7420 GiB (VmHWM), decodificación 5,11–5,45 tok/s en pasadas fría, caliente y térmicamente saturada, con determinismo greedy bit-exacto 3x.

## Requisitos de hardware

- VRAM estimada: 7,2335 GiB pico asignada en RTX 3080 Laptop; payload GPU de 6,7002 GiB más 1,2211 GiB de embed_tokens en CPU-mmap.
- GPU recomendadas: RTX 3080 Laptop (8 GiB) verificada; se requiere al menos 8 GiB de VRAM CUDA utilizable (7,7087 GiB en el caso medido). GPUs de mayor VRAM (A100, H100) no se mencionan como probadas, pero el autor cita verificación en Blackwell de 96 GiB para el entrenamiento del LoRA y la compilación Lean.
- Cabe en GPU de consumo: sí, en RTX 3080 Laptop de 8 GiB; no se confirma compatibilidad con GPUs de 6 GiB o menos.
- Opciones de despliegue: stack custom-cuda propio (librería custom-cuda), con verify_siligoedel_v3.py y compatibilidad con hf download --local-dir. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,11–5,45 tok/s de decodificación en RTX 3080 Laptop; carga en frío 2,78 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SiliGoedel-V3 | 26,90B (texto) | no disponible | Apache-2.0 | Hugging Face (.slqw) | Cuantizado a 8 GiB, 5,11–5,45 tok/s en RTX 3080 Laptop |
| PrincetonPLI/Goedel-Prover-V3 (BF16) | ~27,36B | no disponible | Apache-2.0 | Hugging Face | Profesor de referencia, 50,96 GiB BF16, requiere hardware de mayor VRAM |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | no disponible | Hugging Face | Modelo base del que deriva Goedel-Prover-V3; no especializado en Lean |

No se dispone de datos de benchmarks comparativos con otros demostradores de teoremas en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta castellano ni otros idiomas según la model card.
- Riesgo de alucinación: como demostrador de teoremas, puede generar pruebas no válidas; la compilación con Lean 4.36.0 es imprescindible para validar la salida. La tasa de compilación pure Init baja de 4/6 a 3/6 respecto al profesor BF16.
- Degradación por cuantización: la perplejidad retenida sube un 2,39% frente al profesor; el LoRA de recuperación no alcanza paridad total.
- Formato propietario: el contenedor .slqw v4 y la librería custom-cuda no son estándar; no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Dependencia de hardware: verificado solo en RTX 3080 Laptop de 8 GiB y en Blackwell de 96 GiB para entrenamiento; el comportamiento en otras GPUs no está documentado.
- Eliminación de visión: el codificador visual se ha eliminado, por lo que no hay capacidades multimodales.
- Licencia Apache-2.0 heredada: permite uso comercial, pero conviene revisar la licencia del modelo base y del dataset NuminaMath-LEAN (CC BY-SA 4.0) por posibles obligaciones de atribución.
- Estado de auditoría: la model card indica [BLINDED PASS] con 49/49 autotests de CPU; no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Best in Class (Custom Stack): https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia Apache-2.0 de Goedel-Prover-V3: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Dataset NuminaMath-LEAN: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
