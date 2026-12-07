# Encevra/Athena-27B-Preview-Merged

## Resumen

Athena-27B-Preview-Merged es un modelo de lenguaje de 27.781 millones de parámetros desarrollado por Encevra, obtenido al fusionar el adaptador LoRA de Athena-27B-Preview v0.3 sobre el modelo base Qwen/Qwen3.8-27B. Su propósito es específico y acotado: responder preguntas sobre un documento proporcionado en el propio prompt, citando literalmente la línea exacta que sustenta cada respuesta y emitiendo `ABSTAIN` cuando el texto no contiene la información solicitada. No es un modelo de chat generalista, sino una herramienta de razonamiento documental orientada a la verificabilidad.

El modelo hereda la arquitectura del Qwen3.8-27B, un transformer de tipo vision-language, aunque el adaptador se entrenó exclusivamente para razonamiento textual con el modo de pensamiento desactivado. La fusión conserva los tensores originales del torre de visión sin modificar, pero no se entrenó ningún proyector multimodal para esta versión preliminar, por lo que las capacidades de imagen no están operativas en la práctica.

Su relevancia actual reside en el enfoque hacia la abstención calibrada y las respuestas fundamentadas (grounded QA), un área crítica para aplicaciones de revisión documental, análisis de contratos y verificación de políticas, donde una respuesta inventada resulta más costosa que una abstención explícita. El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su adopción comercial, y está disponible tanto en safetensors bfloat16 como en formato GGUF para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.8-27B (vision-language, con torre de visión sin modificar y sin proyector multimodal entrenado) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (ventana evaluada); el modelo base soporta hasta 120k tokens en pruebas de LongBench v2 |
| Tipos de cuantizacion | bfloat16 (safetensors); GGUF Q4_K_M y Q6_K en repositorio separado |
| Idiomas soportados | Inglés (evaluado exclusivamente en texto inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), GGUF (Q4_K_M, Q6_K) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar mediante `merge_and_unload` de PEFT un adaptador LoRA (v0.3) sobre el modelo base Qwen/Qwen3.8-27B. La arquitectura subyacente es un transformer denso de 27.781 millones de parámetros con capacidad vision-language en su diseño original, si bien el adaptador se entrenó únicamente para razonamiento documental textual con el modo de pensamiento desactivado. La fusión preserva la arquitectura completa del base, incluyendo los tensores del torre de visión sin modificar, aunque no se entrenó proyector multimodal alguno para esta versión preliminar.

El entrenamiento del adaptador se centró mayoritariamente en contratos, con el objetivo de que el modelo responda exclusivamente a partir del texto del pasaje proporcionado, cite la línea exacta que sustenta la respuesta y emita `ABSTAIN` cuando la información no está presente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La validación de la fusión incluyó la comprobación de que los 496 tensores objetivo del LoRA coincidían exactamente con los del adaptador original, así como la verificación de que las completaciones greedy en un conjunto fijo de prompts de prueba eran idénticas a las del modelo base más adaptador.

## Capacidades

- Respuesta fundamentada sobre documentos: responde preguntas utilizando exclusivamente el texto del pasaje proporcionado en el prompt, sin recurrir a conocimiento externo.
- Citación literal: cada respuesta incluye un campo `QUOTE:` con palabras copiadas textualmente del pasaje, lo que permite verificación humana en segundos.
- Abstención calibrada: emite `ANSWER: ABSTAIN` cuando el documento no contiene la información solicitada, en lugar de inventar una respuesta.
- Formato de respuesta fijo: `ANSWER:` seguido de `QUOTE:`, o `ANSWER: ABSTAIN`, lo que facilita el parseo automático en pipelines.
- Razonamiento documental sobre contratos, políticas, informes y documentos largos.
- Modo de pensamiento desactivado: genera respuestas cortas y directas, sin cadenas de razonamiento extensas.
- Capacidades multilingües: no disponibles; evaluado exclusivamente en inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible; el modelo está diseñado para QA de un solo turno sobre un pasaje.
- Visión: la arquitectura base la soporta, pero no se entrenó proyector multimodal para esta versión y no se ha probado con imágenes.

## Casos de uso

- Revisión de contratos: el modelo responde preguntas concretas sobre cláusulas (plazos de preaviso, condiciones de terminación, no reembolsabilidad) citando la línea exacta del contrato, lo que permite a un revisor legal verificar la respuesta contra el texto original en segundos.
- Verificación de políticas internas: un equipo de compliance puede consultar si una política cubre un supuesto concreto y obtener la cita literal que lo sustenta, o una abstención explícita si la política no lo contempla.
- Extracción de datos de informes largos: dado un informe financiero o técnico, el modelo localiza la cifra o afirmación solicitada y devuelve la frase exacta que la contiene, facilitando la trazabilidad.
- Automatización de QA documental en pipelines: gracias al formato fijo `ANSWER:`/`QUOTE:`/`ABSTAIN`, la salida puede parsearse programáticamente y validarse contra el documento fuente antes de su uso en producción.
- Investigación sobre abstención y grounded QA: investigadores que trabajan en calibración de abstención y respuestas verificables pueden utilizar el modelo como referencia o línea base en experimentos controlados.
- Filtrado de preguntas fuera de alcance: en un sistema de atención al cliente sobre documentación técnica, el modelo puede determinar si la respuesta está en el manual y abstenerse cuando no lo está, derivando al humano correspondiente.
- Auditoría de cláusulas de responsabilidad: ante preguntas sobre topes de responsabilidad, el modelo emite `ABSTAIN` si el contrato no los contempla, evitando afirmaciones no fundamentadas que podrían tener consecuencias legales.

## Benchmarks y rendimiento

Los resultados publicados se midieron sobre el adaptador v0.3, no sobre los archivos fusionados de este repositorio. La comparación con el modelo base se realizó con los mismos prompts, decodificación y puntuación.

| Benchmark | Qué mide | n | Qwen3.8-27B (base) | Athena-27B-Preview v0.3 |
|---|---|---:|---|---|
| LongBench v2, preguntas Short y Medium (ejecución interna, harness propio) | Preguntas de opción múltiple sobre documentos largos, hasta 120k tokens | 395 | 23,0% (91/395) [19,2; 27,4] | 53,9% (213/395) [49,0; 58,8] |

El modelo base a menudo no completaba su respuesta dentro del límite de 128 tokens (231 de 395 casos), lo que lastraba su puntuación en esta prueba. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los intervalos mostrados son intervalos de confianza del 95%; las comparaciones pareadas emplean bootstrap percentil con 10.000 remuestreos y semilla fija, y el resto son intervalos de Wilson sobre los recuentos indicados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55,6 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64 GB de VRAM para contexto moderado.
- VRAM estimada en GGUF Q4_K_M: aproximadamente 16-18 GB, apto para GPUs de consumo de gama alta.
- VRAM estimada en GGUF Q6_K: aproximadamente 22-24 GB.
- GPU recomendadas para bfloat16: A100 80 GB, H100 80 GB, o múltiples GPUs de 24-48 GB con tensor parallelism.
- GPU de consumo: el modelo completo en bfloat16 no cabe en una RTX 4090 (24 GB); las cuantizaciones Q4_K_M y Q6_K sí caben en RTX 4090, RTX 3090 y GPUs con 24 GB o más.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM (verificado por el autor con los pesos fusionados), llama.cpp y Ollama para los formatos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Athena-27B-Preview-Merged | 27,78B | 16.384 tokens (evaluado) | QA documental con citación y abstención | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3.8-27B (base) | 27B (aproximado) | Hasta 120k tokens | Modelo generalista vision-language | No disponible en la información | Hugging Face |
| Athena-27B-Preview (adaptador LoRA) | Adaptador sobre 27B | 16.384 tokens (evaluado) | QA documental con citación y abstención | Apache 2.0 | Hugging Face (requiere cargar base + adaptador) |

La comparación principal es con el propio modelo base: Athena mejora a Qwen3.8-27B en LongBench v2 (53,9% frente a 23,0%) gracias al entrenamiento específico para respuestas cortas y fundamentadas con abstención. No se dispone de comparaciones con otros modelos de la misma categoría (QA documental con abstención) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat generalista: está diseñado exclusivamente para responder sobre el pasaje proporcionado en el prompt; las preguntas abiertas o que requieran conocimiento externo no son su dominio.
- Riesgo de alucinación: aunque el entrenamiento busca la abstención, no hay garantía de que toda respuesta citada sea correcta; la verificación humana de la cita contra el documento fuente es imprescindible en cualquier flujo de producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de idioma: evaluado exclusivamente en inglés; su comportamiento en castellano u otros idiomas no está verificado.
- Limitaciones de contexto: la ventana evaluada es de 16.384 tokens, aunque el modelo base soporta hasta 120k tokens; no se ha validado el rendimiento con contextos superiores a 16k en esta versión.
- Sin capacidades multimodales operativas: aunque la arquitectura base incluye torre de visión, no se entrenó proyector multimodal y no se ha probado con imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no constituye asesoramiento legal, médico ni financiero, y no debe emplearse para tomar decisiones sobre personas sin supervisión humana.
- Los benchmarks publicados se midieron sobre el adaptador, no sobre los archivos fusionados; la fusión se validó mediante comprobación de consistencia (496 tensores LoRA coincidentes y completaciones greedy idénticas), pero no mediante re-ejecución de las evaluaciones.
- Formato de salida rígido: el modelo responde con `ANSWER:` y `QUOTE:` o `ANSWER: ABSTAIN`; no genera explicaciones largas ni conversación multi-turno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Encevra/Athena-27B-Preview-Merged
- Repositorio del adaptador LoRA: https://huggingface.co/Encevra/Athena-27B-Preview
- Repositorio GGUF: https://huggingface.co/Encevra/Athena-27B-Preview-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Demo alojada: https://huggingface.co/spaces/Encevra/Athena-27B-ZeroGPU-Test
- Sitio web de Encevra: https://encevra.com
- Perfil en X: https://x.com/Encevra
- Paper de referencia citado en los tags (arXiv:2110.01799): https://arxiv.org/abs/2110.01799
