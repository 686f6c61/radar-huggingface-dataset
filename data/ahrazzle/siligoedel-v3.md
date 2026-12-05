# ahrazzle/SiliGoedel-V3

## Resumen

SiliGoedel-V3 es una compresión y empaquetado del modelo de demostración de teoremas en Lean 4 PrincetonPLI/Goedel-Prover-V3 (basado a su vez en Qwen3.5-27B), publicada por ahrazzle (Moissanite Labs / Foundation-0). Su objetivo es hacer viable la inferencia local de un modelo denso de 26.900 millones de parámetros en una única GPU de consumo de 8 GiB, mediante cuantización en retícula y eliminación del codificador visual no utilizado. El resultado es un archivo binario propietario `.slqw v4` de 7,9215 GiB más un adaptador LoRA de recuperación de 97,07 MiB.

La arquitectura subyacente es `Qwen3_5ForConditionalGeneration` en modo solo texto: 48 capas Gated DeltaNet (recurrencia de estado constante) y 16 capas de atención completa GQA, con dimensión oculta 5120, dimensión intermedia 17408 y vocabulario de 248.320 tokens. El autor reporta 26.895.998.464 parámetros de texto tras eliminar 333 tensores del codificador visual (460.730.096 parámetros, 878,77 MiB) que no se usan en demostración de teoremas.

La relevancia del proyecto es doble: por un lado demuestra una técnica de cuantización estratificada por familias (D4, E8, MXFP8) con error de redondeo nulo declarado; por otro, su estado es explícitamente "pre-audit / live-preview", con una auditoría independiente ciega multiarquitectura aún pendiente. La licencia es Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration, solo texto (48 capas Gated DeltaNet + 16 capas GQA de atención completa) |
| Parametros totales | 26.895.998.464 (texto, tras eliminar 460.730.096 del ViT) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | Retícula D4_SHIFT256_H64 (2,125 bpw), E8_H64 (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW para normas; bitrate efectivo 2,5299 bpw |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | `.slqw v4` (contenedor binario propio) + `lora_k1_recovery.safetensors` (LoRA rango 16, BF16) |

## Arquitectura y entrenamiento

El modelo base combina capas Gated DeltaNet, una recurrencia lineal de estado constante, con capas de atención completa GQA. El autor señala que tres cuartas partes de las capas son recurrencias GDN y que todas las dimensiones de matriz lineal del backbone de texto son divisibles por 1024, lo que facilita el empaquetado en retícula. La dimensión oculta es 5120, la intermedia 17408 y el vocabulario 248.320 tokens. El proceso de compresión aplica primero un equilibrado diagonal de gauge "de error cero" sobre las 64 capas y `lm_head` (1.774.592 grados de libertad, clamp a [0,25; 4,0]), con una desviación media de logits en BF16 de 0,023541 (máximo 0,9375) antes de cuantizar.

La cuantización se estratifica por familia de tensores: 368 matrices densas grandes del backbone en D4_SHIFT256_H64 (2,125 bpw, 9,98–9,99 dB SQNR); 32 matrices compartidas `k_proj`/`v_proj` y `lm_head` en E8_H64 (4,125 bpw, 20,96–20,99 dB SQNR); 96 proyecciones GDN `in_proj_a`/`in_proj_b` y `embed_tokens` en MXFP8_G32 (8,25 bpw, 31,51–31,52 dB SQNR); y 353 parámetros de normas/convoluciones/GDN en FP32 exacto (10,09 MiB). El autor declara error de redondeo Voronoi de 0,0 en las 851/851 tensores. La recuperación de calidad se logra con 192 adaptadores LoRA de rango 16 en BF16 (97,07 MiB), entrenados por destilación KL sobre 49.152 tokens de demostraciones completas del dataset Apache-2.0 project-numina/NuminaMath-LEAN, sin solapamiento con los conjuntos de evaluación.

## Capacidades

- Demostración automática de teoremas en Lean 4: generación de pruebas que compilan en Lean 4.36.0 con `Init` puro.
- Generación de texto y conversación (pipeline `text-generation`, `conversational`).
- Razonamiento formal y matemático orientado a entornos interactivos de verificación.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la propia construcción de pruebas.
- Capacidades multilingües limitadas al inglés (`en`).
- No se documenta modo thinking, visión ni audio; de hecho, el codificador visual se elimina del paquete.
- Inferencia local en GPU de 8 GiB mediante el runtime CUDA propio del autor.

## Casos de uso

- Asistencia a la formalización matemática: el modelo propone pruebas en Lean 4 que el usuario verifica con el compilador, adecuado por su entrenamiento específico en el prover base y por la recuperación de calidad medida en compilación (3/6 en pruebas puras `Init`).
- Investigación en verificación formal: generación de borradores de demostraciones para su revisión manual en proyectos de matemáticas formalizadas, con la ventaja de ejecutarse en un portátil con RTX 3080 en lugar de requerir un nodo H100.
- Docencia de Lean 4: despliegue local en aulas o equipos de estudiantes con GPU de 8 GiB para practicar demostración asistida, dado el bajo requisito de VRAM declarado.
- Evaluación de técnicas de cuantización: el paquete sirve como caso de estudio reproducible de cuantización en retícula D4/E8/MXFP8 con métricas de perplejidad y KL publicadas.
- Prototipado de pipelines de prueba automática: integración en scripts que generan candidatos de prueba y los validan con Lean 4.36.0, aprovechando la determinismo greedy bit-exacto declarado en 3 pasadas.
- Experimentación con destilación KL y LoRA de recuperación: el sidecar de 97,07 MiB permite estudiar cómo recuperar calidad tras cuantización agresiva sin reentrenar el modelo completo.
- Inferencia en entornos con restricciones de memoria: escenarios de investigación donde no hay acceso a GPUs de datacenter y se acepta un throughput de 5,11–5,45 tok/s.

## Benchmarks y rendimiento

Los datos publicados por el autor son métricas de compresión y calidad de la cuantización, no benchmarks estándar de razonamiento o código.

| Metrica | SiliGoedel-V3 | Profesor BF16 (Goedel-Prover-V3) |
|---|---|---|
| Perplejidad Lean 4 en held-out | 2,8848 | 2,8174 |
| NLL en held-out | +0,0237 | referencia |
| KL top-64 | 0,1549 | referencia |
| Compilación Lean 4.36.0 pura `Init` | 3/6 | 4/6 |
| Compresión de texto | 6,32x | 1x |
| Bitrate efectivo | 2,5299 bpw | 16 bpw |
| SQNR D4_SHIFT256_H64 | 9,98–9,99 dB | no aplica |
| SQNR E8_H64 | 20,96–20,99 dB | no aplica |
| SQNR MXFP8_G32 | 31,51–31,52 dB | no aplica |
| Error de redondeo Voronoi | 0,0 | no aplica |
| Carga en frío (RTX 3080 Laptop 8 GiB) | 2,78 s | no disponible |
| VRAM pico asignada | 7,2335 GiB | no disponible |
| RAM de host pico (VmHWM) | 1,7420 GiB | no disponible |
| Throughput de decodificación | 5,11–5,45 tok/s | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7,2335 GiB de VRAM pico asignada en el perfil de referencia; el payload GPU-residente es de 6,7002 GiB y `embed_tokens` (1,2211 GiB) reside en CPU vía mmap de copia cero.
- GPU validadas por el autor: NVIDIA GeForce RTX 3080 Laptop GPU (8 GiB, 7,7087 GiB usables en CUDA). El entrenamiento del sidecar LoRA se realizó en una GPU Blackwell de 96 GiB.
- Cabe en GPU de consumo: sí, en el perfil de 8 GiB validado; no se documentan otros perfiles.
- Opciones de despliegue: runtime CUDA propio del autor (librería `custom-cuda`, contenedor `.slqw v4` y script `verify_siligoedel_v3.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frío de 2,78 s; decodificación de 5,11–5,45 tok/s en pasadas fría, caliente y térmicamente saturada; determinismo greedy bit-exacto en 3 pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3 | 26,90B (texto) | no disponible | `.slqw v4` + LoRA | Apache-2.0 | Hugging Face (0 descargas) |
| PrincetonPLI/Goedel-Prover-V3 | 27,36B (con ViT) | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-27B (base) | 27B aprox. | no disponible | safetensors | no disponible | Hugging Face |

La comparación de rendimiento entre SiliGoedel-V3 y su profesor se recoge en la sección de benchmarks: perplejidad Lean 4 de 2,8848 frente a 2,8174 y compilación pura `Init` de 3/6 frente a 4/6. No se dispone de datos de benchmarks frente a otros provers formales en la información proporcionada.

## Limitaciones y advertencias

- Estado "pre-audit / live-preview": la auditoría independiente ciega multiarquitectura está pendiente según el propio autor; las métricas son autodeclaradas.
- Formato propietario: el contenedor `.slqw v4` y el runtime `custom-cuda` no son estándar; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Solo inglés: el modelo declara únicamente `en`, sin capacidades multilingües.
- Dominio estrecho: está especializado en demostración de teoremas Lean 4; su utilidad para generación general de texto, código o matemáticas no formalizadas no está documentada.
- Pérdida de calidad medible: +0,0237 NLL y +2,39% de perplejidad frente al profesor BF16, y una prueba menos compilada (3/6 frente a 4/6) en el conjunto de validación.
- Riesgo de alucinación: como generador de pruebas, puede producir demostraciones sintácticamente plausibles que no compilan; la verificación con Lean es imprescindible.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: Apache-2.0 heredada, permite uso comercial, pero el autor enlaza la licencia del repositorio de Goedel-Prover-V3; conviene verificar los términos del modelo base y del dataset NuminaMath-LEAN (CC BY-SA 4.0 en el dataset citado).
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.
- Throughput bajo (5,11–5,45 tok/s) para aplicaciones interactivas en el perfil de 8 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Licencia del modelo base: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Dataset de recuperación: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
