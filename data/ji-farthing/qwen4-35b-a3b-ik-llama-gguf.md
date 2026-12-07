# ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF

## Resumen

Qwen4-35B-A3B-ik-llama-GGUF es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado originalmente por el equipo Qwen. El repositorio lo mantiene el usuario ji-farthing y está pensado específicamente para el motor de inferencia ik_llama.cpp, una bifurcación de llama.cpp orientada a optimizar el rendimiento de modelos de mezcla de expertos (MoE) en hardware de consumo y estaciones de trabajo. El paquete incluye cuantizaciones desde FP8 hasta IQ1_KT, además de una matriz de importancia (imatrix) específica para cargas agénticas y un modelo borrador de decodificación especulativa DFlash2.

El modelo base es un transformer MoE con 35 mil millones de parámetros totales y aproximadamente 3 mil millones de parámetros activos por token, lo que explica el sufijo A3B. El repositorio de cuantización ocupa 213,7 GB e incluye tanto los pesos cuantizados como los artefactos auxiliares necesarios para el despliegue con ik_llama.cpp. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que documenta una vía práctica para ejecutar un modelo de 35B con activación dispersa en GPUs de consumo, gracias a la combinación de cuantizaciones agresivas, la opción de mantener los expertos en RAM y la decodificación especulativa con el borrador DFlash2. El modelo es exclusivamente de texto: la torre de visión no está incluida en estos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con bloque MTP para decodificación especulativa |
| Parametros totales | 395.158.784 (dato real de safetensors del repo) |
| Parametros activos | Aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 65.536 tokens en el ejemplo de despliegue documentado (configurable con `-c`) |
| Tipos de cuantizacion | FP8 (sin recuantizar), IQ4_KS, IQ3_KS, IQ2_KS, IQ1_KT; matriz de importancia imatrix; borrador DFlash2 en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con ik_llama.cpp; no carga en llama.cpp estándar) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35B parámetros totales y unos 3B activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamaño. El repositorio de cuantización no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica principal de esta colección es la integración con ik_llama.cpp y el uso de varias técnicas de optimización: cuantizaciones IQ con matriz de importancia específica para cargas agénticas, la opción `-ot exps=CPU` para mantener los expertos enrutados en RAM mientras el resto de pesos permanece en VRAM, la tabla PLE en Q8_0 o F8_E4M3_KS gestionada con `-dple`, y el bloque MTP incluido en cada archivo para decodificación especulativa. Además, se incluye un borrador DFlash2 de difusión por bloques entrenado por RadixArk, que acelera la decodificación verificando tokens con el modelo objetivo.

## Capacidades

- Generación de texto conversacional y de propósito general, con soporte para plantillas Jinja (`--jinja`).
- Razonamiento multi-paso y cargas agénticas, reforzado por la imatrix `qwen4-35b-a3b-agentic.imatrix` incluida en el repositorio.
- Decodificación especulativa mediante el bloque MTP integrado y el borrador DFlash2 opcional.
- Soporte de contexto largo configurable hasta 65.536 tokens en el ejemplo documentado.
- Ejecución eficiente en GPUs de consumo gracias a cuantizaciones de 4,9 a 8,9 bits por peso.
- Capacidades multilingües: no disponible (no se documentan idiomas en la información proporcionada).
- Vision: no incluida (el repositorio es text-only; la torre de visión no está en estos GGUF).
- Tool calling / function calling: no documentado explícitamente en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 35B en una GPU de consumo: con la cuantización IQ4_KS (43,0 GB) y `-ot exps=CPU`, solo 2,5 GB de pesos permanecen en VRAM y 17,2 GB de expertos enrutados van a RAM, lo que permite ejecutar el modelo en equipos con VRAM limitada.
- Asistentes conversacionales multi-turno: el soporte de contexto de hasta 65.536 tokens y la plantilla Jinja permiten gestionar conversaciones largas con historial extenso.
- Pipelines agénticos: la imatrix específica para cargas agénticas y el soporte de razonamiento multi-paso lo hacen adecuado para agentes que encadenan herramientas y pasos intermedios.
- Generación de código en producción: la cuantización FP8 mantiene una KLD de 0,0265 sobre código, lo que la hace adecuada para tareas de generación y extracción de código donde la fidelidad al modelo original es crítica.
- Extracción de información estructurada: el borrador DFlash2 alcanza 74,3 t/s en tareas de extracción con el objetivo FP8, lo que acelera cargas de procesamiento por lotes.
- Servicio de inferencia con decodificación especulativa: combinando el objetivo FP8 con el borrador DFlash2 Q8_0 se obtienen 92,0 t/s en código frente a 39,3 t/s sin borrador, lo que mejora el throughput en servidores.
- Investigación y evaluación de cuantizaciones: la tabla de KLD, same top y PPL permite comparar el impacto de cada nivel de cuantización frente al GGUF BF16 de referencia.

## Benchmarks y rendimiento

| Metrica | FP8 | IQ4_KS | IQ3_KS | IQ2_KS | IQ1_KT |
|---|---:|---:|---:|---:|---:|
| Tamano | 62,9 GB | 43,0 GB | 38,7 GB | 34,8 GB | 32,9 GB |
| BPW | 8,925 | 6,101 | 5,485 | 4,937 | 4,673 |
| En GPU con `-ot exps=CPU` | 4,7 GB | 2,5 GB | 2,5 GB | 2,5 GB | 2,5 GB |
| Expertos enrutados en RAM/VRAM | 33,2 GB | 17,2 GB | 12,9 GB | 9,0 GB | 7,2 GB |
| Wiki KLD | 0,0309 | 0,0561 | 0,1374 | 0,3836 | 0,5222 |
| Code KLD | 0,0265 | 0,0468 | 0,1128 | 0,2919 | 0,3993 |
| Same top | 92,9 % | 90,2 % | 85,3 % | 75,8 % | 71,0 % |
| PPL | 7,815 | 7,934 | 8,186 | 9,189 | 9,766 |

El PPL del GGUF BF16 de referencia es 7,856. Un Q8_0 plano de todos los tensores mide 0,025 de Wiki KLD frente al BF16, lo que sirve de suelo de comparación.

Rendimiento de decodificación especulativa con objetivo FP8 (tokens por segundo):

| Tarea | Sin borrador | DFlash2 BF16 | DFlash2 Q8_0 | Tokens por ronda (Q8_0) |
|---|---:|---:|---:|---:|
| Código | 39,3 | 84,4 | 92,0 | 6,05 |
| Extracción | 39,1 | 67,7 | 74,3 | 4,77 |

## Requisitos de hardware

- VRAM estimada: desde 2,5 GB de pesos en GPU con `-ot exps=CPU` (más caché KV y buffers de cómputo que crecen con `-c`), hasta 33,2 GB de expertos en VRAM en FP8 sin descarga a RAM.
- GPU recomendadas: NVIDIA GB10 (usada para las mediciones), A100 y H100 para despliegues completos en VRAM; RTX 4090 para configuraciones con expertos en RAM.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ y `-ot exps=CPU`, manteniendo los expertos enrutados en RAM del sistema.
- Opciones de despliegue: ik_llama.cpp con `llama-server` (los archivos no cargan en llama.cpp estándar); se requiere una versión reciente de `main` con el soporte de Qwen4 fusionado en los PR #3083 y #3101.
- Decodificación especulativa: requiere ik_llama.cpp con soporte DFlash2, disponible en la rama `filament/qwen4-dflash2` (commit `3a2c782`, PR #3103, no fusionado).
- Latencia y throughput: 39,3 t/s sin borrador y hasta 92,0 t/s con DFlash2 Q8_0 en código, medidos en una NVIDIA GB10 con objetivo FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors/BF16 | Modelo original de Qwen; referencia de calidad |
| Qwen4-35B-A3B-ik-llama-GGUF (esta ficha) | 35B totales, ~3B activos | hasta 65.536 tokens en ejemplo | Apache 2.0 | GGUF (ik_llama) | Cuantizaciones IQ, imatrix agéntica, borrador DFlash2 |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los archivos no cargan en llama.cpp estándar; requieren ik_llama.cpp con soporte de Qwen4 fusionado.
- El soporte de decodificación especulativa DFlash2 no está fusionado en `main`; depende de una rama específica del repositorio.
- El modelo es text-only: la torre de visión no está incluida en estos GGUF.
- Las cuantizaciones agresivas (IQ2_KS, IQ1_KT) degradan notablemente la fidelidad: same top cae al 75,8 % y 71,0 %, y la Wiki KLD sube a 0,3836 y 0,5222 respectivamente.
- El borrador DFlash2 es obra de RadixArk y su repositorio no declara licencia; el autor de esta cuantización se compromete a retirar los archivos si se lo solicitan.
- En conversaciones multi-turno, las rondas posteriores aceptan menos tokens borrador porque el servidor solo conserva características del objetivo para los tokens decodificados en la petición actual; `"cache_prompt": false` evita esto a costa de decodificar de nuevo la conversación.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones del borrador DFlash2 deben verificarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base usada como referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- PR de soporte Qwen4 en ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- Segundo PR de soporte Qwen4: https://github.com/ikawrakow/ik_llama.cpp/pull/3101
- PR de soporte DFlash2: https://github.com/ikawrakow/ik_llama.cpp/pull/3103
- Rama con soporte DFlash2: https://github.com/joelfarthing/ik_llama.cpp/tree/filament/qwen4-dflash2
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
