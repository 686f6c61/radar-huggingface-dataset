# hermitdave/Qwen3.8-27B-hermes-MLX-RCO-4.5bpw

## Resumen

Qwen3.8-27B-hermes-MLX-RCO-4.5bpw es una cuantización de precisión mixta del modelo Qwen/Qwen3.8-27B, publicada por el desarrollador hermitdave. El artefacto combina tres elementos: el modelo base Qwen3.8-27B en BF16, un adaptador LoRA entrenado con GRPO por harness-hub (denominado Qwen3.8-27B-hermes-adapted) que se fusiona en los pesos antes de cuantizar, y un pipeline de cuantización propio llamado RCO (rate-constrained allocation) que asigna anchos de bit distintos a cada tensor según su importancia. El resultado es un checkpoint de 27.781.427.952 parámetros totales (24.351 millones cuantizados) que ocupa 20,5 GB en disco y está pensado para ejecutarse en Apple Silicon mediante MLX y oMLX.

El modelo resuelve un problema concreto: desplegar un VLM de 27B con capacidades de agente en hardware de consumo Apple sin renunciar a la torre de visión ni a la cabeza MTP (multi-token prediction). Para ello preserva en BF16 los embeddings, el lm_head, las normas, las convoluciones 1D, los parámetros A_log/dt_bias, la torre de visión (333 tensores) y la cabeza MTP (15 tensores), y solo cuantiza el tronco principal con un promedio medido de 4,488 bits por peso.

Es relevante ahora porque el adaptador Hermes está diseñado para tareas de ingeniería de software y terminal dentro del harness Hermes Agent, y sus autores reportan paridad con el modo thinking del modelo base usando aproximadamente cuatro veces menos tokens. La model card advierte de un defecto en el asignador de bits original (corregido el 2026-11-23 en rco-mlx, commit 5a94bec) que hace que la distribución de anchos sea subóptima, aunque las mediciones de fidelidad y rendimiento del artefacto publicado siguen siendo válidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5` híbrida de atención lineal (GatedDeltaNet) con atención con puerta, VLM y cabeza MTP |
| Parametros totales | 27.781.427.952 (27,78 B); 24,351 B cuantizados |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | RCO (rate-constrained allocation) affine, group_size=64, escalas bfloat16, precisión mixta 3/4/6/8 bits; 4,488 bpw medidos en el tronco |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), librería mlx-lm |

## Arquitectura y entrenamiento

La arquitectura es `qwen3_5`, un transformer híbrido de 64 capas organizado en 16 bloques de la forma 3 × GatedDeltaNet → FFN + 1 × atención con puerta → FFN, con tamaño oculto de 5120. Incluye torre de visión (pipeline image-text-to-text) y una cabeza MTP para decodificación especulativa. Sobre el modelo base se fusionó un adaptador LoRA de rango 32 y alfa 64 (256 matrices) entrenado con GRPO por harness-hub, que convierte el modelo en un agente más competente en tareas de ingeniería de software y terminal dentro de Hermes Agent. El adaptador reporta paridad con el máximo esfuerzo de thinking del modelo base usando aproximadamente 4 veces menos tokens (43,1 % frente a 45,1 % en SWE-bench Pro hard-51; 58,8 % frente a 58,8 % en Terminal-Bench 2.1), si bien esas cifras proceden de la model card del adaptador, medidas en BF16 bajo el harness Hermes, y no se han re-medido en esta cuantización.

La cuantización RCO usa una base de datos de error construida con anchos candidatos {2,3,4,6,8} y una matriz de importancia (`imatrix_unsloth.gguf` de unsloth/Qwen3.8-27B-GGUF, capturada sobre el modelo base con cobertura del 100 % de las proyecciones del tronco). Sobre los 496 tensores cuantizados se aplica un refinamiento LSQ ponderado por imatrix de escalas y sesgos. La distribución en disco es: 96 tensores a 8 bits, 33 a 6 bits, 357 a 4 bits y 10 a 3 bits. La model card documenta dos defectos del asignador: el objetivo DP acumulaba una métrica no ponderada mientras gastaba un presupuesto ponderado por parámetros (lo que hacía que una QK-norm de 256 parámetros pesara más que un embedding de 1,27 B), y `effective_bits()` contabilizaba 16 bits por grupo para los canales laterales afines cuando MLX almacena escala y sesgo (32 bits por grupo). El primero se corrigió en rco-mlx `5a94bec` con una mejora medida de ~31 % en error de reconstrucción; el segundo no afecta a la cifra de 4,488 bpw de esta tarjeta, que se midió por recuento de bytes.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen.
- Razonamiento y resolución de tareas de ingeniería de software: el adaptador Hermes está entrenado específicamente para SWE-bench Pro y Terminal-Bench 2.1.
- Ejecución de tareas de terminal y agente dentro del harness Hermes Agent.
- Procesamiento de imagen y vídeo a texto mediante la torre de visión preservada en BF16 (pipeline image-text-to-text).
- Decodificación especulativa mediante la cabeza MTP preservada, soportada en oMLX.
- Modo thinking configurable; los autores del adaptador recomiendan servirlo con thinking desactivado (`enable_thinking=False`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Reparación automática de tests en un repositorio: el modelo recibe el fallo y el contexto del código y propone el parche, aprovechando el entrenamiento GRPO del adaptador sobre SWE-bench Pro y su integración con Hermes Agent.
- Automatización de tareas de terminal: ejecución de secuencias de comandos, diagnóstico de errores de shell y corrección iterativa dentro de un agente, respaldado por el 58,8 % reportado en Terminal-Bench 2.1.
- Asistente de desarrollo en local sobre Mac: despliegue con mlx-lm u oMLX en Apple Silicon, sin GPU dedicada, gracias a los 20,5 GB del checkpoint y a la cuantización de 4,488 bpw.
- Análisis de capturas de pantalla e imágenes en flujos de soporte técnico: la torre de visión en BF16 permite describir interfaces, leer errores en pantalla y extraer texto de imágenes.
- Agente de investigación multi-paso: la cabeza MTP y la decodificación especulativa en oMLX reducen la latencia en cadenas largas de razonamiento y llamadas a herramientas.
- Generación de documentación técnica a partir de código y diagramas: combinación de entrada image-text-to-text con generación de texto en un único modelo.
- Prototipado de pipelines agénticos sin depender de APIs externas: licencia Apache 2.0 y pesos abiertos permiten iterar en local con control total sobre los datos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del adaptador Hermes, medidos en BF16 bajo el harness Hermes y no re-medidos en esta cuantización:

| Benchmark | Hermes (thinking off) | Base (máximo thinking) |
|---|---|---|
| SWE-bench Pro hard-51 | 43,1 % | 45,1 % |
| Terminal-Bench 2.1 | 58,8 % | 58,8 % |

No se han publicado resultados de benchmarks del checkpoint cuantizado en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 20,5 GB de pesos en disco; se recomienda al menos 24 GB de memoria unificada para dejar margen a KV cache y contexto.
- Hardware objetivo: Apple Silicon (MLX / oMLX). No está pensado para CUDA.
- GPU consumer: cabe en Mac con 24 GB o más de memoria unificada (por ejemplo, M2 Pro de 32 GB en adelante); en 16 GB no es viable por el tamaño del checkpoint.
- Despliegue: mlx-lm (carga estándar) y oMLX (ruta VLM para imagen/vídeo y decodificación especulativa MTP). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-MLX-RCO-4.5bpw | 27,78 B (24,35 B cuantizados) | no disponible | RCO mixta 4,488 bpw | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3.8-27B (base) | 27 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27 B | no disponible | LoRA r=32 sobre base | no disponible | Hugging Face |
| Qwen3.8-27B-Coder390 (nerkyor) | 27 B | no disponible | variantes RCO | no disponible | Hugging Face |

La model card subraya que este checkpoint y los Coder390 no son intercambiables: aquí el LoRA Hermes está fusionado en los pesos, mientras que Coder390 es un checkpoint entrenado por separado, y sus cifras no son comparables.

## Limitaciones y advertencias

- El asignador de bits utilizado (2026-11-19) precede a la corrección del objetivo DP del 2026-11-23; la distribución 3:10 / 4:357 / 6:33 / 8:96 es subóptima y una reconstrucción con el asignador corregido debería ser estrictamente mejor con el mismo presupuesto (~31 % menos error de reconstrucción medido).
- La cifra de 4,488 bpw debe compararse solo con otras cifras de bpw efectivo medidas por recuento de bytes, nunca con objetivos nominales de otras herramientas.
- El adaptador Hermes está pensado para servirse con thinking desactivado; activarlo puede degradar el comportamiento esperado.
- Los benchmarks del adaptador no se han re-medido sobre esta cuantización, por lo que la fidelidad real del checkpoint cuantizado en SWE-bench Pro y Terminal-Bench 2.1 no está verificada.
- Riesgo de alucinación: no documentado en la información proporcionada, pero inherente a modelos generativos de este tamaño.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del adaptador harness-hub y del modelo base por separado.
- Dependencia de Apple Silicon: el formato MLX no es directamente portable a CUDA sin conversión.
- Solo 156 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hermitdave/Qwen3.8-27B-hermes-MLX-RCO-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador Hermes: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Matriz de importancia: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Repositorio del asignador RCO: https://github.com/hermitdave/rco-mlx (commit `5a94bec`)
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- oMLX: https://github.com/raullenchai/oMLX
