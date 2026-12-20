# 1bit-MONSTER/Inkling-2-Mini-GGUF-quants

## Resumen

Inkling-2-Mini-GGUF-quants es un repositorio de cuantizaciones GGUF del modelo Inkling-2-Mini, desarrollado originalmente por Thinking Machines (licencia Apache-2.0) y empaquetado por el usuario 1bit-MONSTER para su uso con llama.cpp y motores compatibles. El modelo base tiene 26.070.385.152 parámetros (unos 26 B) y emplea una arquitectura MoE con bucles (looped MoE), según indica la propia model card del repositorio.

El repositorio ofrece varios ficheros GGUF (Q8_0, Q5_K, Q4_K_M y una asignación mixta denominada alloc24) con métricas de calidad medidas (KLD y coincidencia top-1) frente a los pesos originales en BF16. Está pensado para usuarios que necesitan ejecutar el modelo en local con llama.cpp, priorizando la reproducibilidad de las mediciones de calidad sobre el tamaño del fichero.

El interés actual radica en que permite desplegar un modelo MoE de 26 B en GPUs de consumo (por ejemplo, una tarjeta de 24 GB con el fichero Q5_K de 17,84 GiB), con datos públicos de degradación por cuantización que facilitan la elección del fichero según el presupuesto de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), según la model card del repositorio |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K, Q4_K_M y asignación mixta alloc24 (la model card indica que se está añadiendo la escalera completa) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

La model card del repositorio describe el modelo base como un MoE con bucles (looped MoE) de 26 B parámetros. Los pesos están mayoritariamente en los expertos: 16,31 B en expertos gate/up y 8,15 B en expertos down, lo que supone el 94 % de todos los pesos. La model card menciona que el checkpoint original almacena los expertos en NVFP4 y las capas 20-23 en MXFP8, aunque no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Las cuantizaciones de este repositorio derivan todas de una única base: una conversión q8_0 del checkpoint BF16 (27,8 GB, 704 tensores), de modo que la única variable entre ficheros es la asignación de precisión. La medición de calidad se realizó con `llama-perplexity --kl-divergence` sobre CPU frente a los logits de los pesos originales de Thinking Machines (16 ventanas de 512 tokens de wikitext-2, 4.080 posiciones), con un umbral de recomendación de KLD media ≤ 0,03 y coincidencia top-1 ≥ 95 %.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational`).
- Razonamiento y generación de código: no se detallan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo pensamiento, visión, audio): no disponible. La model card menciona un «DSpark drafter» asociado a las tarjetas Loom del mismo autor, pero no se describe su función en detalle.

## Casos de uso

- Inferencia local en GPU de consumo: con el fichero Q5_K (17,84 GiB) el modelo cabe en una tarjeta de 24 GB con margen para contexto, lo que permite ejecutar un MoE de 26 B en estaciones de trabajo sin GPU de datacenter.
- Experimentación con llama.cpp: los ficheros GGUF son directamente cargables en llama.cpp y motores compatibles, adecuados para prototipos y pruebas de integración.
- Evaluación de calidad de cuantizaciones: las métricas KLD y top-1 publicadas permiten comparar asignaciones de precisión y elegir el compromiso calidad/tamaño adecuado para un despliegue concreto.
- Servicio conversacional de bajo coste: la etiqueta `conversational` y la compatibilidad con endpoints sugieren su uso en asistentes de chat autoalojados, aunque no hay datos de contexto ni de idiomas para dimensionar conversaciones multi-turno largas.
- Investigación sobre arquitecturas MoE con bucles: el modelo base es un caso práctico de looped MoE con expertos cuantizados en NVFP4/MXFP8, útil para estudiar el impacto de la cuantización en este tipo de arquitecturas.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 del modelo base facilita su uso comercial, sujeto a la política de uso aceptable de Thinking Machines.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de fidelidad de cuantización frente a los pesos originales:

| Fichero | Tamano (GiB) | KLD media vs original | Coincidencia top-1 |
|---|---|---|---|
| Inkling-2-Mini-Q8_0.gguf | 25,91 | 0,00467 | 97,47 % |
| Inkling-2-Mini-Q5_K.gguf (recomendado) | 17,84 | 0,00651 | 97,13 % |
| Inkling-2-Mini-alloc24.gguf | 17,21 | 0,00823 | 96,45 % |
| Inkling-2-Mini-Q4_K_M.gguf | 16,28 | no disponible | 94,90 % (no alcanza el umbral del 95 %) |

La model card indica además que el UD-Q4_K_XL de Unsloth (16,42 GiB) es la mejor opción de 4 bits, motivo por el que las tarjetas Loom lo utilizan en lugar del Q4_K_M de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 16,28 GiB (Q4_K_M) y 25,91 GiB (Q8_0); el fichero recomendado Q5_K ocupa 17,84 GiB, más el espacio adicional para contexto y caché KV.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, una GPU de 24 GB (por ejemplo, RTX 4090 o RTX 3090) puede alojar Q5_K o alloc24 con margen para contexto, mientras que Q8_0 requiere más de 26 GB.
- Cabe en GPU de consumo: sí, con Q5_K o alloc24 en tarjetas de 24 GB; Q4_K_M (16,28 GiB) cabe con más holgura pero queda por debajo del umbral de calidad del 95 % top-1.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF; el repositorio está etiquetado como `endpoints_compatible`. La model card del autor menciona que el motor propio (1bit engine, ruta llama.cpp) aún no tiene la colocación HRX completa para esta arquitectura, por lo que buena parte del grafo se ejecuta en CPU.
- Latencia y throughput: no disponible para este repositorio. La model card cita cifras de las tarjetas Loom del mismo autor en Strix Halo (52-60 tok/s de decodificación con drafter, 2.085-2.094 tok/s de prefill a 16k tokens), pero corresponden a otro formato de empaquetado, no a estos GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GGUF-quants (este repo) | 26,07 B (MoE) | no disponible | KLD 0,00467-0,00823 en los ficheros medidos | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Inkling-2-Mini (UD-Q4_K_XL) | 26,07 B (MoE) | no disponible | mejor opción de 4 bits según la model card (16,42 GiB) | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | 26,07 B (MoE) | no disponible | referencia BF16 | Apache-2.0 | safetensors en Hugging Face |
| 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom | 26,07 B (MoE) | no disponible | KLD 0,004583, top-1 97,99 % (referencia) | Apache-2.0 | tarjeta Loom (motor propio) |

No se dispone de datos para comparar con modelos de otras familias de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la información proporcionada.
- Riesgo de alucinación: no disponible; no hay evaluaciones publicadas en la información disponible.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: el modelo base es Apache-2.0, pero la model card indica que el uso está sujeto a la Model Acceptable Use Policy de Thinking Machines, que puede imponer condiciones adicionales al uso comercial.
- El fichero Q4_K_M no alcanza el umbral de calidad del autor (94,90 % top-1 frente al 95 % exigido); para 4 bits se recomienda el UD-Q4_K_XL de Unsloth.
- En el motor propio del autor (ruta llama.cpp con HRX), la colocación para esta arquitectura está incompleta y parte del grafo se ejecuta en CPU, lo que afecta al rendimiento.
- Las métricas de calidad se midieron en CPU con una configuración concreta (16 ventanas de 512 tokens de wikitext-2); pueden no reflejar el comportamiento en otras tareas o dominios.
- El repositorio ocupa 82,9 GB en total por incluir varios ficheros; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini
- Colección Inkling 2 de Thinking Machines: https://huggingface.co/collections/thinkingmachines/inkling-2
- Colección de variantes de 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Tarjeta Loom NVFP4-MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Tarjeta Loom: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- Variante NVFP4 attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Variante MXFP8 experts: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Issue del motor sobre colocación HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue del motor con métricas de calidad: https://github.com/1bit-MONSTER/engine/issues/3158
- Issue del motor sobre NVFP4 en atención: https://github.com/1bit-MONSTER/engine/issues/3333
