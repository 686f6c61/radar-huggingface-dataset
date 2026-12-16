# loom-fun-staging/jdopensource-JoyAI-LLM-Flash-loom

## Resumen

JoyAI-LLM-Flash es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por jdopensource y distribuido en formato GGUF con cuantización IQ4_XS. Este repositorio concreto, `loom-fun-staging/jdopensource-JoyAI-LLM-Flash-loom`, no contiene pesos nuevos: es un paquete de despliegue para el ecosistema Loom de AMD que empaqueta el checkpoint original junto con un `model.json` y programas `.loom` compatibles con las GPU Ryzen AI Max+ 395 ("Strix Halo", gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El interés del paquete es de rendimiento: el autor publica mediciones frente a llama.cpp ROCm (build b1386) con el mismo GGUF y las mismas GPU, mostrando mejoras del 23 % en decodificación de contexto corto (90,3 frente a 73,3 tok/s) y de hasta el 676 % en prefill de 32k tokens (1143,1 frente a 147,3 tok/s). El modelo se sirve mediante `loom-serve` con una API compatible con OpenAI (`/v1/chat/completions`), lo que facilita integrarlo en aplicaciones existentes.

La relevancia actual radica en que ofrece una alternativa de inferencia optimizada para hardware AMD de consumo y estaciones de trabajo, un nicho donde las pilas de inferencia suelen estar menos optimizadas que en NVIDIA. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), según se deduce de la metodología de roofline del paquete; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configurado en `-c 65536` en la comparativa con llama.cpp) |
| Tipos de cuantizacion | IQ4_XS (GGUF); el repositorio empaqueta únicamente `JoyAI-LLM-Flash-IQ4_XS.gguf` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF, empaquetado como programa `.loom` con tarjeta `model.json` |

## Arquitectura y entrenamiento

La model card del paquete no documenta la arquitectura interna del modelo base más allá de identificarlo como un modelo de mezcla de expertos: la sección de metodología de roofline indica explícitamente que "the 4-stream ceiling of this mixture-of-experts model assumes the four streams route to the same experts". No se proporcionan datos sobre número de capas, dimensión oculta, número de expertos, tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

Tampoco se menciona la existencia de una cabeza MTP (multi-token prediction): la metodología de benchmarks señala que no se aplicó decodificación especulativa en ninguna de las dos pilas porque "no MTP head in the GGUF and no drafter published for this exact model". El paquete Loom añade valor a nivel de runtime, no de arquitectura: incluye presets de memoria fija (`--pool_backing=fixed`), espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y una ruta de servicio con API compatible con OpenAI.

## Capacidades

- Generación de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Tool calling en formato OpenAI (`tools` y `tool_choice`), según la tabla de características del paquete (la fila aparece truncada en la información disponible).
- Ventana de contexto de 65.536 tokens, validada en las mediciones de prefill hasta 32k tokens.
- Servicio concurrente: la comparativa incluye una fila de 4 flujos paralelos con decodificación agregada de 151,8 tok/s en Strix Halo.
- Razonamiento, código, matemáticas, visión, audio y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo AMD: el modelo se sirve con `loom-serve` y expone `/v1/chat/completions`, por lo que puede conectarse directamente a clientes compatibles con OpenAI sin adaptadores adicionales, aprovechando los 65.536 tokens de contexto para conversaciones largas.
- Procesamiento de documentos extensos en local: con un prefill de 1143,1 tok/s a 32k tokens en Strix Halo, es viable ingerir contratos, informes o expedientes completos en una sola petición y hacer preguntas sobre ellos sin salir del equipo.
- Atención al cliente automatizada: el soporte de tool calling permite consultar sistemas de tickets o bases de conocimiento, y la ventana de 65k mantiene el historial de la conversación multi-turno sin truncar.
- Asistente de código integrado en IDE sobre hardware AMD: la decodificación de 90,3 tok/s en contexto corto da una experiencia interactiva aceptable para autocompletado y explicación de código en un equipo con GPU integrada.
- Despliegue en servidores con Radeon AI PRO R9700 (32 GB): el paquete incluye comandos específicos para gfx1201, pensados para inferencia de producción en GPU de estación de trabajo con memoria suficiente para el checkpoint IQ4_XS.
- Evaluación comparativa de motores de inferencia: al ser un paquete reproducible con metodología publicada (runners de DevLab Dispatch, medianas de 3 sesiones), sirve como banco de pruebas para medir el efecto de cambios de runtime en AMD.
- Prototipado de agentes multi-paso en local: la combinación de tool calling, contexto largo y servicio concurrente de 4 flujos permite probar flujos de agente sin coste de API externa.

## Benchmarks y rendimiento

Rendimiento de inferencia en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), GGUF IQ4_XS, comparativa Loom 0.3.0 frente a llama.cpp ROCm b1386 (mediana de 3 sesiones; 4 flujos: mediana de 2):

| Metrica | llama.cpp (tok/s) | Loom (tok/s) | Margen vs mejor llama.cpp | Roofline | Loom % del roofline |
|---|---|---|---|---|---|
| Decode, prompt corto | 73,3 | 90,3 | +23 % | 128,3 | 70 % |
| Decode, contexto 2k | 66,8 | 82,0 | +23 % | 122,0 | 67 % |
| Decode, contexto 32k | 35,2 | 51,2 | +45 % | 70,1 | 73 % |
| Prefill, documento 1k | 841,8 | 2415,8 | +187 % | 6958,8 | 35 % |
| Prefill, documento 2k | 758,0 | 2647,2 | +249 % | 6533,6 | 41 % |
| Prefill, documento 8k | 432,0 | 2254,9 | +422 % | 4780,9 | 47 % |
| Prefill, documento 16k | 265,1 | 1683,3 | +535 % | 3521,4 | 48 % |
| Prefill, documento 32k | 147,3 | 1143,1 | +676 % | 2306,3 | 50 % |
| 4 flujos, decode agregado | 137,8 | 151,8 | +10 % | 501,3 | 30 % |
| Decodificación especulativa | n/a | n/a | n/a | n/a | n/a |

Notas metodológicas relevantes: el roofline se calcula para Strix Halo a 228 GB/s y 44 TFLOP/s sostenidos a 85 W; Loom se sirve con el preset del paquete y espera activa, llama.cpp con `-ngl 99 -cram 0 --skip-chat-parsing -c 65536 -np 1` (y `-kvu -np 4` en la fila de 4 flujos); no se hizo barrido de ajuste en ninguno de los dos motores; las mediciones de llama.cpp son del 2026-11-24 y las de Loom del 2026-12-01, en runners del mismo tipo pero jobs distintos. No hay decodificación especulativa porque el GGUF no incluye cabeza MTP.

Para Radeon AI PRO R9700 (gfx1201, 32 GB): "the results for this package are not yet re-measured", es decir, no hay datos de rendimiento publicados.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint es IQ4_XS y el paquete está dirigido a GPU con al menos 32 GB (Radeon AI PRO R9700) y a Strix Halo con memoria unificada.
- GPU soportadas según el paquete: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete Loom; el GGUF subyacente podría usarse con otras pilas, pero no está documentado aquí.
- Despliegue: `pipx install "hrx-loom[hf]==0.3.0"`, `loom-fetch huggingface:loom-fun-staging/jdopensource-JoyAI-LLM-Flash-loom:chat --output=JoyAI-LLM-Flash-loom` y `loom-serve --model=JoyAI-LLM-Flash-loom '--device=amdgpu://?completion_spin_ns=4294967295' --pool_backing=fixed`.
- Throughput medido en Strix Halo: 90,3 tok/s de decode en contexto corto, 51,2 tok/s a 32k de contexto, 2415,8 tok/s de prefill a 1k y 1143,1 tok/s a 32k; 151,8 tok/s agregados con 4 flujos.
- Latencia: no disponible de forma directa; puede inferirse de los valores de throughput anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JoyAI-LLM-Flash (este paquete, IQ4_XS en Loom) | no disponible (MoE) | 65.536 | 90,3 tok/s decode corto en Strix Halo | MIT | Hugging Face, paquete Loom para AMD |
| JoyAI-LLM-Flash-GGUF (checkpoint base) | no disponible (MoE) | 65.536 (configurado en la comparativa) | Medido con llama.cpp ROCm: 73,3 tok/s decode corto en Strix Halo | MIT (según el paquete derivado) | Hugging Face: jdopensource/JoyAI-LLM-Flash-GGUF |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación cuantitativa disponible es la del propio paquete frente a llama.cpp ejecutando el mismo GGUF; no se han proporcionado datos de modelos alternativos de parámetros o tarea comparables.

## Limitaciones y advertencias

- El repositorio es un paquete de despliegue para AMD Loom, no un modelo nuevo; no aporta mejoras de calidad respecto al checkpoint `jdopensource/JoyAI-LLM-Flash-GGUF`.
- Compatibilidad restringida a GPU AMD concretas (Strix Halo gfx1151 y Radeon AI PRO R9700 gfx1201) y al runtime `hrx-loom` 0.3.0; no hay instrucciones para otras plataformas.
- Los benchmarks de rendimiento comparan jobs ejecutados en fechas distintas (llama.cpp el 2026-11-24, Loom el 2026-12-01) en runners del mismo tipo pero no idénticos, y sin barrido de ajuste en ninguno de los dos motores; el margen de ruido declarado es de ±3 %.
- Las mediciones de la Radeon AI PRO R9700 no se han repetido todavía.
- No hay datos de parámetros, idiomas soportados ni evaluación de calidad (benchmarks académicos), lo que impide valorar el rendimiento del modelo en tareas de razonamiento, código o matemáticas.
- La cuantización IQ4_XS introduce pérdida de precisión frente a pesos de mayor bit depth; no se documenta su impacto en calidad.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La fila de tool calling en la tabla de características aparece truncada en la información proporcionada; conviene verificar la model card original antes de depender de esa capacidad en producción.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no impone restricciones de uso adicionales conocidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun-staging/jdopensource-JoyAI-LLM-Flash-loom
- Checkpoint base GGUF: https://huggingface.co/jdopensource/JoyAI-LLM-Flash-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo de generación loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Ejecución de benchmark llama.cpp (DevLab Dispatch 45330254276): https://github.com/loom-fun/loom-skills/actions/runs/45330254276
- Ejecución de benchmark Loom (DevLab Dispatch 46573918381): https://github.com/loom-fun/loom-skills/actions/runs/46573918381
