# ahrazzle/SiliGoedel-V3.2

## Resumen

SiliGoedel-V3.2 es una compilación cuantizada en retícula del modelo Goedel-Prover-V3 de PrincetonPLI, orientada a la demostración automática de teoremas en Lean 4. El autor, ahrazzle, parte del teacher original (26.900 millones de parámetros de texto empaquetados, base Qwen3.8-27B) y aplica un esquema propio de cuantización de retícula denominado PC-WSC + DRQ, que combina las variantes D4_SHIFT256_H64, E8_H64 y MXFP8_G32 para reducir el peso de 8,6 GB a 7,92 GiB con 2,5299 bits por peso. Sobre esa base cuantizada se monta un sidecar LoRA de recuperación en BF16 de rango 16 con 192 adaptadores y un estabilizador de bucle de prueba calibrado.

La relevancia de esta versión radica en un experimento causal aislado: en V3.1 el sidecar LoRA se entrenaba sin máscara de pérdida y el modelo aprendía a reproducir el andamiaje de Lean (imports, namespaces, cabeceras de teorema) en lugar de centrarse en los tokens de prueba. V3.2 aplica una máscara estricta de pérdida (loss_mask = 0 en prompts y contexto, loss_mask = 1 solo en tokens de prueba del asistente) sobre el mismo archivo base bit a bit idéntico, lo que eleva el Pass@1 de 8/80 a 19/80 y el Pass@4 de 20/80 a 37/80 en el banco Pure-Init de 80 teoremas.

El modelo es de propósito específico: no es un asistente general, sino un generador de tácticas y pruebas formales para Lean 4.36.0, con licencia Apache 2.0 y solo idioma inglés en su model card. Su interés para desarrolladores e investigadores está en la metodología de cuantización agresiva con recuperación LoRA enmascarada y en los datos de ablación publicados, que documentan con precisión qué falla y qué funciona al comprimir un modelo de razonamiento formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B), cuantización de retícula PC-WSC + DRQ |
| Parametros totales | 26.900 millones de parámetros de texto empaquetados (333 tensores de visión eliminados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Retícula propia: D4_SHIFT256_H64, E8_H64, MXFP8_G32 (2,5299 bpw); sidecar LoRA en BF16 |
| Idiomas soportados | Inglés (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de cuantización de retícula (.slqw), librería custom-cuda |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso derivado de Qwen3.8-27B, adaptado por PrincetonPLI como Goedel-Prover-V3 para demostración de teoremas en Lean 4. La compilación de ahrazzle sustituye los pesos BF16 por una cuantización de retícula de 2,5299 bits por peso organizada en tres esquemas combinados (D4_SHIFT256_H64, E8_H64 y MXFP8_G32), lo que reduce el artefacto a 7,9215 GiB. Sobre ese archivo base, bit a bit idéntico entre V3.1 y V3.2, se entrena un sidecar LoRA de rango 16 con 192 adaptadores en BF16 (97,07 MiB) para recuperar calidad tras la cuantización.

La innovación técnica central de V3.2 es la máscara de pérdida durante la recuperación LoRA: se anula la contribución al gradiente de todos los tokens de prompt, envoltorio de sistema y usuario, contexto Lean y prefijo de enunciado del teorema, dejando loss_mask = 1 exclusivamente en los tokens de prueba del asistente (fracción enmascarada de 0,495209 sobre 128 ventanas de calibración, con verificación unitaria en CPU de cero fugas de tokens de prompt antes del lanzamiento en GPU). Sobre esa recuperación se aplica el Schmitt Proof-Loop Stabiliser, un mecanismo de enteros exactos calibrado que interrumpe bucles de táctica repetitivos. El dataset de referencia es project-numina/NuminaMath-LEAN.

## Capacidades

- Generación de pruebas formales en Lean 4: produce tácticas y demostraciones completas verificables con leanchecker --fresh sin axiomas adicionales.
- Razonamiento matemático formal: orientado a teoremas del banco Pure-Init y a problemas de NuminaMath-LEAN.
- Estabilización de bucles de prueba: el Schmitt Proof-Loop Stabiliser detecta y corta repeticiones de táctica (reducción de 15 a 4 bucles frente a V3.1, con 0/73 falsos positivos sobre pruebas verificadas).
- Recuperación de calidad tras cuantización agresiva: el sidecar LoRA enmascarado corrige la degradación introducida por la cuantización de retícula a 2,5299 bpw.
- Generación de texto y conversación: pipeline declarado text-generation con uso conversacional.
- Sin soporte de tool calling, function calling ni agentes multi-paso documentado en la información disponible.
- Sin capacidades de visión: los 333 tensores de visión del modelo base fueron eliminados explícitamente.
- Sin modo thinking ni capacidades de audio documentadas.

## Casos de uso

- Demostración automática de teoremas en Lean 4: el modelo genera pruebas completas que se verifican con leanchecker --fresh; su Pass@4 de 46,25% en el banco Pure-Init lo hace útil como generador de candidatos en un pipeline de verificación con reintentos.
- Asistente de formalización en investigación matemática: dado un enunciado de teorema en Lean, propone tácticas y estructuras de prueba que el investigador revisa e integra, reduciendo el trabajo de escritura de boilerplate formal.
- Generación de candidatos con filtrado por verificador: al producir hasta cuatro intentos por teorema con temperatura 0,6 y top_p 0,95, encaja en arquitecturas de best-of-n donde un verificador Lean descarta las pruebas inválidas.
- Ajuste fino sobre dominios formales específicos: al ser un LoRA sobre una base cuantizada con licencia Apache 2.0, sirve como punto de partida para adaptar el modelo a librerías matemáticas propias mediante recuperación LoRA enmascarada.
- Investigación sobre cuantización de modelos de razonamiento: los datos de ablación publicados (V3, V3.1, LoRA sin máscara, LoRA enmascarado) permiten reproducir el estudio del efecto de la máscara de pérdida en tareas de verificación formal.
- Evaluación comparativa de estabilizadores de bucle: el Schmitt Proof-Loop Stabiliser puede estudiarse de forma aislada, ya que la model card reporta su efecto incremental (-20,0% de bucles) sobre el mismo checkpoint.
- Despliegue en entornos con VRAM limitada: el artefacto de 7,9215 GiB permite ejecutar un modelo de 26.900 millones de parámetros en hardware donde la versión BF16 no cabría, a costa de requerir la librería custom-cuda.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el banco test_eval_80 (80 teoremas Pure-Init, Lean 4.36.0 + leanchecker --fresh, k=4 intentos por teorema, temperatura 0,6 y top_p 0,95 para k=1..3, semilla 20261213, max_new_tokens 384):

| Arm | Pass@1 | Pass@4 | Verif/320 | Bucles | Trunc | ERR_BANNED_SECONDARY_DECL | ERR_STATEMENT_TAMPERED | ERR_LEAN_TYPECHECK | ERR_LEAN_SYNTAX | ERR_BANNED_SORRY |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SiliGoedel-V3 baseline | 8/80 (10,00%) | 20/80 (25,00%) | 30/320 (9,38%) | 21 | 189 | 11 | 154 | 93 | 28 | 4 |
| SiliGoedel-V3.1 (V3 + Schmitt) | 8/80 (10,00%) | 20/80 (25,00%) | 30/320 (9,38%) | 15 | 185 | 11 | 154 | 97 | 24 | 4 |
| LoRA PC-WSC+DRQ sin máscara (#179, NO_GO) | 3/80 (3,75%) | 15/80 (18,75%) | 23/320 (7,19%) | 14 | 216 | 22 | 186 | 68 | 19 | 2 |
| LoRA sin máscara + Schmitt (#179) | 3/80 (3,75%) | 15/80 (18,75%) | 23/320 (7,19%) | 8 | 210 | 23 | 186 | 73 | 13 | 2 |
| SiliGoedel-V3.2 LoRA enmascarado | 19/80 (23,75%) | 37/80 (46,25%) | 73/320 (22,81%) | 5 | 204 | 3 | 145 | 77 | 16 | 5 |

La comparación estadística reportada para V3.2 frente a V3.1 es un McNemar exacto bilateral con p = 0,00738525 para Pass@1 (+13 ganados, -2 perdidos) y p = 7,629e-5 para Pass@4 (+18 ganados, -1 perdido). La divergencia KL zero-shot top-64 en Numina bajó de 0,387614 a 0,076899 (factor 5,04) al pasar de empaquetado D4 sin calibrar a PC-WSC (a = 0,15) + DRQ. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 7,9215 GiB, por lo que se necesita al menos ese espacio más overhead de activaciones y contexto; no se especifica el consumo total en la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 7,9215 GiB sugiere que podría caber en tarjetas con 12-16 GB de VRAM, pero la librería custom-cuda y el formato .slqw condicionan el despliegue.
- Opciones de despliegue: la model card declara library_name custom-cuda, lo que implica que no se ejecuta con vLLM, llama.cpp, Ollama ni TGI de forma estándar; requiere el stack propio del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 (Pure-Init 80) | Pass@4 (Pure-Init 80) | Licencia | Formato |
|---|---|---|---|---|---|---|
| SiliGoedel-V3.2 | 26,900 M (2,5299 bpw) | No disponible | 19/80 (23,75%) | 37/80 (46,25%) | Apache 2.0 | .slqw + LoRA BF16 |
| PrincetonPLI/Goedel-Prover-V3 (teacher) | 26,900 M (BF16) | No disponible | No disponible | No disponible | Apache 2.0 | safetensors |
| SiliGoedel-V3.1 | 26,900 M (2,5299 bpw) | No disponible | 8/80 (10,00%) | 20/80 (25,00%) | Apache 2.0 | .slqw + LoRA BF16 |
| SiliGoedel-V3 | 26,900 M (cuantización D4) | No disponible | 8/80 (10,00%) | 20/80 (25,00%) | Apache 2.0 | .slqw |

La comparativa con el teacher BF16 no está publicada en la model card: no se reportan sus resultados en el mismo banco, por lo que no puede cuantificarse la pérdida residual de la cuantización frente al original. Tampoco se dispone de comparación con otros demostradores formales (DeepSeek-Prover, Kimina-Prover u otros) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de propósito específico: genera pruebas en Lean 4 y no está pensado como asistente general; su uso fuera de demostración formal no está validado.
- Solo inglés según la model card, aunque el contenido generado es principalmente sintaxis Lean.
- Riesgo de alucinación formal: aunque el verificador Lean descarta pruebas inválidas, el modelo puede emitir declaraciones duplicadas o alteradas (ERR_STATEMENT_TAMPERED = 145 en V3.2) y errores de tipo (ERR_LEAN_TYPECHECK = 77).
- Tasa de truncamiento alta: 204 de 320 intentos truncados en el banco de evaluación, lo que sugiere que max_new_tokens = 384 es insuficiente para muchas pruebas.
- Dependencia de una librería custom-cuda y de un formato de pesos propietario (.slqw): no hay soporte estándar en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el despliegue en producción.
- Requiere el Schmitt Proof-Loop Stabiliser para el mejor rendimiento en bucles; sin él, los bucles de táctica aumentan.
- Sin datos publicados sobre sesgos, longitud de contexto, latencia o throughput; la evaluación se limita a un banco de 80 teoremas Pure-Init, lo que limita la generalización de los resultados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento (NuminaMath-LEAN) deben verificarse por separado para cumplir sus condiciones.
- Cero descargas y cero likes en el momento de la ficha: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.2
- Modelo base teacher: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Release ancestro V3: https://huggingface.co/ahrazzle/SiliGoedel-V3
- Release padre V3.1: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Dataset de entrenamiento: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
- Repositorio de cuantización siliquant (referencia de ablación): https://github.com/Moissanite-Labs/siliquant
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
