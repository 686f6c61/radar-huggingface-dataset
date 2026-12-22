# goldnode/gemma-4-12B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-12B-it-gnde-GGUF` es una recopilación de cuantizaciones GGUF del modelo instructivo `google/gemma-4-12B-it`, publicada por el usuario goldnode. No es un fine-tune ni un modelo nuevo: se trata de conversiones cuantizadas del modelo base de Google, optimizadas mediante una matriz de importancia (imatrix) y una selección de formatos por medición en lugar de reglas fijas, con el objetivo de acercarse lo más posible al modelo original en cada tamaño de fichero.

El modelo base cuenta con 11.907.350.576 parámetros (aproximadamente 12B) y está orientado a generación de texto conversacional. La relevancia de esta publicación radica en que ofrece ficheros que caben íntegramente en GPU de consumo (8 GB y 10 GB) manteniendo una fidelidad superior a la de las cuantizaciones estándar del mismo nombre, según las mediciones del autor (divergencia KL media de 0,410 para Q3_K_M frente a 0,533 del estándar, y 0,224 para Q4_K_M frente a 0,283).

La licencia declarada es Apache 2.0, con enlace a los términos de Gemma 4 de Google. El repositorio ocupa 13,4 GB y contiene dos ficheros principales: `Q3_K_M` (6,03 GB) y `Q4_K_M` (7,38 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona mediciones a 8k de contexto) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M (GGUF con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos de Gemma 4) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo base `google/gemma-4-12B-it` en la información disponible. Por el nombre y la familia (Gemma 4), se trata de un modelo de la familia Gemma de Google, pero no se detallan en la documentación disponible si es un transformer denso, MoE u otra variante, ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO).

La innovación técnica destacable de esta publicación concreta es el método de cuantización "gnde": los formatos de cada fichero se eligen por medición específica para ese modelo y tamaño, en lugar de aplicar reglas fijas estándar. La matriz de importancia (`gemma-4-12B-it-gnde.imatrix.gguf`) se generó a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). Las mediciones de fidelidad se realizaron contra el modelo en precisión completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Modelo instructivo (`-it`), orientado a seguir instrucciones.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Asistente conversacional local en GPU de consumo: con el fichero `Q3_K_M` (6,03 GB) el modelo cabe en tarjetas de 8 GB con unos 6,5 GB de VRAM en uso a 8k de contexto, dejando alrededor de 1 GB para el escritorio; adecuado para chatbots personales sin conexión.
- Despliegue en estaciones de trabajo con GPU de 10 GB: el fichero `Q4_K_M` (7,38 GB) usa unos 7,7 GB de VRAM a 8k de contexto, lo que permite ejecutar el modelo completo en tarjetas como la RTX 3080 de 10 GB.
- Generación de texto en pipelines de CI/CD o servicios internos: al ser GGUF, se integra con llama.cpp, Ollama y LM Studio, y puede servirse mediante `llama-server -hf goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M` como API compatible con endpoints.
- Prototipado e investigación de cuantizaciones: los datos de divergencia KL y coincidencia de siguiente token (83,3% en Q3_K_M, 88,8% en Q4_K_M) permiten evaluar el compromiso entre tamaño y fidelidad frente a cuantizaciones estándar.
- Ejecución en CPU sin GPU: el autor indica que la familia Gemma 4 gnde puede ejecutarse en procesador (para el modelo E2B, unos 14 tokens por segundo en un procesador de 8 núcleos), lo que sirve como referencia para entornos sin acelerador.
- Evaluación comparativa de cuantizaciones: útil para investigadores que necesitan un punto de referencia de cuantización con imatrix medida contra el modelo original en precisión completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al modelo original:

| Fichero | Tamano | Divergencia KL media | Mismo siguiente token | Fichero estandar | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|---|---|---|---|
| gnde Q3_K_M | 6,03 GB | 0,410 | 83,3% | Q3_K_M | 6,09 GB | 0,533 | 81,6% |
| gnde Q4_K_M | 7,38 GB | 0,224 | 88,8% | Q4_K_M | 7,38 GB | 0,283 | 87,8% |

Mediciones realizadas contra el modelo en precisión completa sobre 120 conversaciones propias, con ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia a 8k de contexto: 6,5 GB con `Q3_K_M` (6,7 GB en tensrun) y 7,7 GB con `Q4_K_M` (7,9 GB en tensrun).
- GPU recomendadas según el autor: 8 GB para `Q3_K_M`; 10 GB para `Q4_K_M`; 12 GB puede alojar `Q4_K_M` o el modelo 26B-A4B en `IQ3_XXS`.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB y 10 GB (por ejemplo, RTX 3060 Ti/3070 de 8 GB o RTX 3080 de 10 GB).
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (`ollama run hf.co/goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M`), LM Studio y tensrun (`tensrun chat -m goldnode/gemma-4-12B-it-gnde-GGUF:Q4_K_M --download`).
- Latencia y throughput: no disponibles para este modelo concreto; el autor solo cita unos 14 tokens por segundo en CPU de 8 núcleos para el modelo E2B, no para el 12B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-12B-it-gnde-GGUF (este) | ~12B | no disponible | Fidelidad medida: 83,3% / 88,8% de mismo siguiente token | Apache 2.0 | GGUF, 2 ficheros |
| gemma-4-12B-it (cuantizacion estandar Q3_K_M) | ~12B | no disponible | 81,6% de mismo siguiente token, KL 0,533 | Apache 2.0 | GGUF estandar |
| gemma-4-12B-it (cuantizacion estandar Q4_K_M) | ~12B | no disponible | 87,8% de mismo siguiente token, KL 0,283 | Apache 2.0 | GGUF estandar |
| gemma-4-26B-A4B-it-gnde-GGUF | 26B (MoE, A4B activos) | no disponible | no disponible | Apache 2.0 | GGUF, requiere 12-24 GB según cuantizacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser una cuantización del modelo original, hereda el comportamiento y los guardrails de `google/gemma-4-12B-it`.
- Riesgo de alucinación: no cuantificado en la documentación disponible; las cuantizaciones Q3_K_M y Q4_K_M introducen divergencia respecto al modelo original (KL 0,410 y 0,224 respectivamente), lo que puede degradar ligeramente la fidelidad.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; las mediciones del autor se hicieron a 8k de contexto.
- Restricciones de licencia: Apache 2.0 con enlace a los términos de Gemma 4 de Google; conviene revisar dichos términos antes de uso comercial.
- Caveats para producción: los ficheros no son fine-tunes y conservan el comportamiento de seguridad del modelo original; el autor advierte de que los programas eligen `Q4_K_M` por defecto si no se especifica etiqueta, por lo que en tarjetas de 8 GB hay que solicitar explícitamente `:Q3_K_M`. No se publican benchmarks de tareas (MMLU, HumanEval, etc.) que permitan validar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Modelo relacionado E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Modelo relacionado E4B: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Modelo relacionado 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Herramienta tensrun: https://github.com/goldnode/tensrun
