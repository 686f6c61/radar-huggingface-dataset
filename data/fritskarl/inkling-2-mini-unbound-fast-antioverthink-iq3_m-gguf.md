# fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF

## Resumen

Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF es una cuantización GGUF de tipo IQ3_M (12,0 GiB) del modelo de 26.070.385.152 parámetros publicado por el usuario fritskarl, derivada de una reconstrucción de precisión de release del finetune de thiagovelsa sobre la base thinkingmachines/Inkling-2-Mini. El autor la describe como la mejor variante para tarjetas NVIDIA de 16 GB, ya que permite cargar el modelo completo en VRAM con 64K de contexto sin spill en una RTX 5060 Ti. Se distribuye en el layout `inkling2_loop`, compatible con llama.cpp, LM Studio y Splash, y es de solo texto.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización con métricas de fidelidad explícitas (divergencia KL frente a la fuente de precisión completa); por otro, la propia model card marca el modelo como obsoleto ("superseded") tras fallar en pruebas de agente: en una de dos ejecuciones entró en un bucle de 286 llamadas idénticas a herramientas, y en la otra se detuvo a mitad de tarea. El autor redirige a builds posteriores (v3 + Fast + pi) que resolvieron esos fallos.

Aunque la arquitectura subyacente es MoE (según los tags) y el modelo es "uncensored" (el merge Unbound elimina la mayoría de rechazos), no se dispone de datos publicados sobre tamaño activo, número de expertos ni composición del dataset. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), según tags; detalles no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | 64K recomendado para 16 GB VRAM (hasta 128K en Splash) |
| Tipos de cuantizacion | IQ3_M (este repo); IQ4_NL e IQ4_NL-16GB en la familia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout `inkling2_loop`); incluye `mtp.safetensors` (drafter DSpark) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un MoE de aproximadamente 26.000 millones de parámetros. Sobre él se han aplicado varias capas de modificación encadenadas: el merge "Unbound" (v2.1 en esta build), el componente "Fast" de Lucebox y la modificación "Anti-Overthinking", que busca reducir la verbosidad del razonamiento. Los datos de entrenamiento, el número de tokens, la composición del dataset y el uso de RLHF/DPO no están disponibles en la información proporcionada.

La innovación técnica documentada es la cuantización con matriz de importancia (imatrix) calculada sobre la fuente de precisión completa. El autor reporta métricas de fidelidad medidas con `llama.cpp --kl-divergence` sobre 60 muestras de 512 tokens de código y documentación reservados: divergencia KL media de 0,0223, percentil 99 de 0,293, 96,5 % de coincidencia en top-1 y un incremento de perplejidad del 0,39 % frente a la referencia. El repo incluye además un drafter oficial DSpark (`mtp.safetensors`, 607 MiB), aunque llama.cpp no lo utiliza para este modelo; Splash sí permite decodificación especulativa con `--draft-model`.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de esfuerzo configurable (bajo, alto).
- Generación de código: la prueba HumanEval (subconjunto fijo de 40 problemas, código ejecutado contra tests) reporta 38/40 en una RTX 5060 Ti.
- Tool calling y uso de agentes: la prueba "pi" completó 3/3 tareas, pero con fallos de bucle documentados en ejecuciones adicionales.
- Capacidades multilingües: no disponibles.
- Modelo "uncensored": el merge Unbound elimina la mayoría de rechazos.
- Solo texto (no visión, no audio).

## Casos de uso

- Asistente de código local en GPU de 16 GB: con IQ3_M cabe completo en una RTX 5060 Ti con 64K de contexto, lo que permite autocompletado y refactorización en un entorno sin conexión.
- Agente de codificación en pipelines de CI/CD: soporta tool calling y el layout es compatible con llama.cpp y LM Studio; conviene monitorizar bucles de llamadas repetidas.
- Chat conversacional multiusuario: la ventana de 64K admite conversaciones largas con historial extenso en un solo servidor `llama-server`.
- Prototipado en Apple Silicon: con Splash y decodificación especulativa alcanza 65,2 tok/s en un M3 Max, útil para desarrollo local.
- Generación de documentación técnica y código auxiliar: el perfil de cuantización preserva el 96,5 % de coincidencia top-1, adecuado para tareas no críticas de fidelidad.
- Investigación sobre alineación y rechazos: al ser "uncensored", sirve para estudiar comportamiento de modelos sin filtros, con la responsabilidad de aplicar filtrado propio.
- Evaluación comparativa de cuantizaciones: el repo incluye imatrix y métricas KL, útil para reproducir estudios de compresión.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| HumanEval (subconjunto 40) | 38/40 | RTX 5060 Ti, greedy, effort high, máx. 8.192 tokens |
| Tarea de agente pi | 3/3 | RTX 5060 Ti |
| Throughput (llama.cpp) | ~58–60 tok/s | RTX 5060 Ti, prompt corto |
| Throughput (Splash) | 65,2 tok/s | M3 Max, decodificación especulativa |
| KL media vs. referencia | 0,0223 | 60 × 512 tokens, código y docs |
| KL percentil 99 | 0,293 | ídem |
| Coincidencia top-1 | 96,5 % | ídem |
| PPL vs. referencia | +0,39 % | ídem |

## Requisitos de hardware

- VRAM: 12,0 GiB de pesos; con KV cache q8_0 (~40 KB por token) caben 64K de contexto sin spill en 16 GB con `-ub 128`.
- GPU recomendadas: RTX 5060 Ti (16 GB) probada; cualquier NVIDIA de 16 GB o más.
- Consumer GPU: sí, en tarjetas de 16 GB; la variante IQ4_NL-16GB (14 GiB) solo admite ~24K de contexto.
- Despliegue: llama.cpp (`llama-server`), LM Studio, Splash (Mac).
- Latencia/throughput: ~58–60 tok/s en RTX 5060 Ti; 65,2 tok/s en M3 Max con Splash.

## Comparativa con modelos similares

| Variante | Tamano | Contexto (16 GB) | KL media | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| IQ3_M (esta) | 12,0 GiB | 64K | 0,0223 | 96,5 % | Apache 2.0 |
| IQ4_NL-16GB | 14,0 GiB | ~24K | 0,0145 | 97,1 % | Apache 2.0 |
| thiagovelsa IQ4_NL | 16,4 GiB | menor | 0,0082 | 97,9 % | Apache 2.0 |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el propio autor: falló con bucles de tool calling (286 llamadas idénticas) y paradas a mitad de tarea en pruebas de agente.
- Modelo "uncensored": elimina la mayoría de rechazos; el usuario es responsable del filtrado en producción.
- Pruebas limitadas: una M3 Max, una RTX 5060 Ti, 40 problemas de HumanEval y una tarea de agente pequeña.
- Contexto efectivo de 64K en 16 GB; el KV cache es de ~40 KB/token, mayor de lo esperado.
- Riesgo de alucinación y de instrucciones literales no cuantificado.
- Idiomas soportados no documentados.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías del autor.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-Fast-AntiOverthink-IQ3_M-GGUF
- Modelo base (GGUF): https://huggingface.co/thiagovelsa/Inkling-2-Mini-Unbound-Fast-AntiOverthink-GGUF
- Base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Reemplazo recomendado (GGUF IQ3_M): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-IQ3_M-GGUF
- Reemplazo recomendado (16 GB, 128K): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-16GB-128K-GGUF
- Reemplazo recomendado (Apple Silicon): https://huggingface.co/fritskarl/Inkling-2-Mini-Unbound-v3-Fast-pi-final-oQ4e
- Drafter DSpark: incoai/Inkling-2-Mini-DFlash2
