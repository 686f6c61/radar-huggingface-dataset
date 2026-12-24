# ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs

## Resumen

Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs es una build cuantizada y comprimida de PrincetonPLI/Goedel-Prover-V3, un demostrador de teoremas especializado en Lean 4 desarrollado por Moissanite Labs a partir del modelo base Qwen3.8-27B. Su tarea es recibir un enunciado de teorema formalizado en Lean 4 y generar la táctica o prueba correspondiente, que después se valida con el verificador de Lean (`lean 4.36.0` con `leanchecker --fresh`).

La build empaqueta 26,90B de parámetros de texto en 2,5299 bits por peso mediante cuantización en retículos (D4, E8 y bloques MXFP8) con rescalado PC-WSC y redondeo DRQ, reduciendo el contenedor a 7,9215 GiB (más un adaptador LoRA de 97,07 MiB). Sobre el archivo comprimido se añade un lado LoRA de recuperación con rango 16 y pérdida enmascarada solo sobre tokens de prueba, además de un estabilizador de bucles de tácticas denominado Schmitt.

El interés actual del checkpoint es su reproducibilidad como iteración de investigación: documenta una corrección causal aislada (enmascarado de la pérdida del adaptador) que eleva la tasa de demostración Pass@1 de 8/80 a 19/80 y Pass@4 de 20/80 a 37/80 frente al modelo padre en la suite Pure-Init de 80 teoremas. No es un modelo de chat general ni para matemáticas informales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen/Qwen3.8-27B, según los modelos base declarados) |
| Parámetros totales | 26,90B (parámetros de texto del base Goedel-Prover-V3) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 2,5299 bpw en formatos de retículo: D4_SHIFT256_H64, E8_H64 y MXFP8_G32; LoRA BF16 de rango 16 |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos `.slqw` (archivo SLQ con SHA-256 documentado) + adaptadores LoRA; librería `custom-cuda` |
| Parámetros del adaptador LoRA | 50.855.936 (rango 16, 192 adaptadores, 97,07 MiB) |
| Tamaño del contenedor | 7,9215 GiB (base) + 97,07 MiB (LoRA) |
| Pipeline declarado | text-generation |
| Tensor del modelo base | 333 tensores de visión eliminados (build text-only) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de investigación que no reentrena desde cero: parte de PrincetonPLI/Goedel-Prover-V3 (con Qwen/Qwen3.8-27B como base declarada, Apache-2.0), del que se derivó el archivo cuantizado V3 (`ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs`) y posteriormente V3.1 (`ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs`). La versión V3.2 mantiene un archivo base PC-WSC+DRQ bit a bit idéntico al de la ablación `Moissanite-Labs/quant#179`, con rescalado por estadísticas de entrada (PC-WSC, `a = 0.15`) y refinamiento del redondeo (DRQ), almacenando cada tensor en un retículo geométrico denso elegido individualmente (D4, E8 u MXFP8 en bloques de 32).

La innovación principal documentada es el **enmascarado de la pérdida** en el adaptador de recuperación LoRA: la corrección se entrena únicamente sobre los tokens de la prueba, no sobre el prompt, los imports, los espacios de nombres ni el enunciado del teorema. Esta modificación aislada (K=1, LoRA BF16 de rango 16, 192 adaptadores) corrige el mecanismo identificado en la ablación previa: con pérdida sin enmascarar, el sidecar aprendía a predecir boilerplate Lean (`\ndef`, `\nprivate` pasaron de 191/320 a 253/320 ocurrencias) y a alterar o duplicar declaraciones (`ERR_BANNED_SECONDARY_DECL` de 11 a 22, `ERR_STATEMENT_TAMPERED` de 154 a 186). Además, se incluye el estabilizador exacto de enteros **Schmitt Proof-Loop Stabiliser**, un monitor de dos umbrales que detecta bucles de tácticas repetitivas y los corta, reduciendo la tasa de bucles de 5 a 4 sin afectar a las pruebas verificadas. Los datos de entrenamiento citan el dataset `project-numina/NuminaMath-LEAN`; no se detallan el volumen total de tokens ni si se empleó RLHF o DPO.

## Capacidades

- Generación de pruebas formales en Lean 4 a partir de enunciados de teoremas.
- Generación de tácticas con razonamiento paso a paso verificable por Lean (`Lean 4.36.0` + `leanchecker --fresh`).
- Decodificación especulativa no documentada; inferencia mediante librería `custom-cuda` sobre GPU NVIDIA.
- Generación de texto en inglés con etiquetas de think aplicadas al razonamiento de demostración (la model card menciona un "scratchpad" en inglés previo a la táctica).
- No soporta visión (se eliminaron 333 tensores de visión) ni modalidades de audio.
- No está diseñada como modelo de chat conversacional general ni para matemáticas informales, pese a que la pipeline declarada sea `text-generation` y el tag incluyera `conversational` en la información de Hugging Face.

## Casos de uso

- **Investigación en verificación formal**: generar pruebas Lean 4 automáticas y validarlas con `leanchecker` para medir tasas de éxito Pass@1/Pass@k en suites como Pure-Init; el checkpoint documenta 19/80 (23,75%) en Pass@1 y 37/80 (46,25%) en Pass@4 con la suite de 80 teoremas.
- **Reproducibilidad de experimentos de cuantización**: su base PC-WSC+DRQ de 7,9215 GiB con SHA-256 documentada permite replicar exactamente la ablación causal sobre pérdida enmascarada del adaptador LoRA.
- **Asistencia a desarrolladores de pruebas formales**: proponer tácticas o esqueletos de prueba para teoremas intermedios que un matemático revisa y ajusta antes de compilar con Lean.
- **Integración en pipelines de CI para verificación**: ejecutar el modelo sobre enunciados generados o modificados en un repositorio Lean 4 y ejecutar `leanchecker` como paso automático de validación.
- **Investigación sobre eficiencia de memoria**: probar el runtime `custom-cuda` con una build diseñada para caber en GPU de 8 GiB (aunque los resultados publicados se midieron en una A100-SXM4-80GB).
- **Estudio de estabilización de bucles**: evaluar el Schmitt Proof-Loop Stabiliser como monitor de tácticas repetitivas, con una reducción medida de 5 a 4 bucles por intento y 73/320 intentos verificados con 22,81% de éxito.
- **Generación de curriculum de Lean 4**: usar el modelo para expandir el conjunto de pruebas candidatas derivadas de `NuminaMath-LEAN`, aceptando solo las que compilan y verifican.

## Benchmarks y rendimiento

| Benchmark | V3.2 (este checkpoint) | Padre (V3.1) |
|---|---|---|
| Pure-Init Pass@1 | 19/80 (23,75%) | 8/80 |
| Pure-Init Pass@4 | 37/80 (46,25%) | 20/80 |
| Intentos verificados (de 320) | 73/320 (22,81%) | 30/320 |
| Bucles de tácticas por intento | 4 | 15 |
| Divergencia KL Numina top-64 (zero-shot) | 0,076899 (sobre base PC-WSC+DRQ) | 0,387614 (base V3 sin calibrar), reducción de 5,04× |
| Sonda rápida de 128 tokens | 2/6 (pasa) | 3/6 (pasa) |

Además, la ablación previa (`quant#179`) con sidecar LoRA sin enmascarar registró regresión a 3/80 en Pass@1 y 15/80 en Pass@4, con `ERR_STATEMENT_TAMPERED` = 186 frente a 154 en V3 y `ERR_BANNED_SECONDARY_DECL` = 22 frente a 11.

## Requisitos de hardware

- VRAM de inferencia: contenedor de 7,9215 GiB más 97,07 MiB de LoRA; el runtime está diseñado para caber en una GPU de 8 GiB.
- GPU recomendadas: los resultados publicados se midieron en una A100-SXM4-80GB; el runtime soporta GPU de 8 GiB (por ejemplo, RTX 4070/3070 Ti/4060 Ti 8 GB, RTX 3060 Ti, etc., dentro de las disponibles con 8 GiB).
- No cabe en GPUs consumer con menos de 8 GiB (por ejemplo, RTX 3050 6 GB, GTX 1650 4 GB).
- Opciones de despliegue: exclusivamente la librería `custom-cuda` que acompaña al repo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (los pesos `.slqw` son un formato propietario de retículos).
- Latencia y throughput: no disponibles en la información publicada más allá de la referencia a la A100-SXM4-80GB y de la sonda de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V3.2 (este checkpoint) | 26,90B (2,5299 bpw) | no disponible | 19/80 (23,75%) | Apache 2.0 | Hugging Face, 163 descargas |
| PrincetonPLI/Goedel-Prover-V3 (base) | 26,90B | no disponible | no disponible en la ficha | Apache 2.0 | Hugging Face |
| ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs | 26,90B comprimido | no disponible | 8/80 | Apache 2.0 | Hugging Face |
| Ahrazzle V3 sin calibrar | 26,90B comprimido (D4) | no disponible | no disponible en la ficha | Apache 2.0 | Hugging Face |

No hay más comparables documentados en la información disponible; en particular no constan otros demostradores de Lean 4 de tamaño comparable con datos verificables.

## Limitaciones y advertencias

- **Tasa de éxito limitada**: solo demuestra el 23,75% de la suite Pure-Init en Pass@1 y el 46,25% en Pass@4; la mayoría de teoremas siguen sin probarse.
- **Regresión con contexto corto**: en una sonda de 128 tokens pasa 2/6 frente a 3/6 del padre porque consume tokens en un "scratchpad" en inglés antes de emitir la táctica; conviene dar ventana suficiente para la traza de razonamiento.
- **Riesgo de alucinación**: el modelo puede emitir declaraciones Lean duplicadas o alterar el enunciado; los errores `ERR_BANNED_SECONDARY_DECL` y `ERR_STATEMENT_TAMPERED` están presentes en la evaluación, por lo que el filtrado con `leanchecker` es obligatorio.
- **Especialización cerrada**: no está pensado para chat general ni matemáticas informales; se debe reutilizar únicamente en pipelines de verificación formal.
- **Idioma**: solo inglés declarado; el razonamiento intermedio se emite en inglés aunque el enunciado esté formalizado.
- **Licencia**: Apache 2.0 heredada del base, sin restricciones de uso comercial adicionales documentadas; las condiciones del runtime `custom-cuda` pueden diferir y no están detalladas.
- **Runtime propietario**: los pesos `.slqw` no son estándar (safetensors, GGUF, etc.); el despliegue depende del código `custom-cuda` del repo.
- **Estado de investigación**: la propia model card la marca como "research iteration", usable pero no la flagship del proyecto; las mediciones de rendimiento se tomaron en una A100-SXM4-80GB, no en la GPU de 8 GiB a la que apunta el contenedor.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Goedel-Prover-V3-PCWSC-DRQ-LoRA-SchmittTrigger-v3.2-mlabs
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Base declarada (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Padre directo V3.1: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs
- Ancestro V3: https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs
- Dataset de entrenamiento: https://huggingface.co/datasets/project-numina/NuminaMath-LEAN
- Ablación causal `quant#179`: citada como referencia interna del repo; no se proporciona URL en la información disponible.
