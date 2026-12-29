# kayrab/gemma-4-12b-it-Doktor-QAT

## Resumen

gemma-4-12b-it-Doktor-QAT es un ajuste fino (fine-tuning) del modelo Gemma 4 12B en su variante instruction-tuned, publicado por el usuario kayrab. El modelo se ha especializado en responder preguntas de salud en turco adoptando el registro de un doctor que orienta al paciente. El entrenamiento se ha realizado sobre el conjunto de datos Medical/Patient Doctor Q&A TR 297929 y la denominación QAT indica que se ha aplicado cuantización con entrenamiento (quantization-aware training). Con 11.959.730.224 parámetros según los metadatos del Hub, se enmarca en la categoría de modelos de 12B aptos para despliegue en una sola GPU de consumo o en memoria cuantizada.

La relevancia del modelo radica en que el dominio sanitario exige respuestas matizadas y prudentes, y este ajuste busca ese tono directamente en turco, un idioma con menos cobertura que el inglés en los modelos generalistas. El modelo base procede de la familia Gemma 4 de Google, y el ajuste se ha hecho con herramientas de Unsloth (según las etiquetas del repositorio). La ficha está dirigida a desarrolladores que evalúen un asistente sanitario de bajo coste para turco, con la advertencia de que el propio autor lo restringe a investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Gemma 4, según el tag `gemma4_unified`; detalles internos no disponibles) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | QAT (entrenamiento con cuantización); no se detallan los formatos numéricos concretos |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 37,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-12b-it`, la versión instruction-tuned de Gemma 4 12B, y mantiene la arquitectura transformer del base. Los metadatos del Hub etiquetan el modelo como `gemma4_unified` y el pipeline aparece como `text-generation`, aunque el tag `image-text-to-text` sugiere que la familia base admite entrada de imagen. El ajuste se ha realizado sobre el dataset `kayrab/patient-doctor-qa-tr-297929`, compuesto por pares pregunta-respuesta de pacientes y doctores en turco.

La model card detalla que se reutiliza la plantilla de chat del modelo base, sin mensaje de sistema: la pregunta va en el rol `user` y la respuesta del doctor en el rol `assistant`. La pérdida (loss) se calcula únicamente sobre la parte de respuesta. La plantilla de producción incluye un canal `thought` vacío antes de la respuesta, lo que indica que el modelo base dispone de etiquetas think para razonamiento interno. Las etiquetas del repositorio incluyen `qat`, lo que señala cuantización consciente durante el entrenamiento, aunque la model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de respuestas sanitarias en turco con registro de doctor y orientación al paciente.
- Conversación multi-turno mediante la plantilla de chat del modelo base.
- Generación de texto y respuesta a preguntas (`question-answering`) según las etiquetas del repositorio.
- Canal de razonamiento interno (etiquetas think) heredado del modelo base, visible en la plantilla de chat.
- Soporte de tokens para imagen, audio y herramienta en el vocabulario del modelo base (`image_token`, `audio_token`, `etc_token`, `etr_token`), aunque la model card no documenta funcionalidad multimodal ni tool calling entrenada en este ajuste.
- El ajuste está enfocado a turco; no se documentan capacidades en otros idiomas tras el fine-tuning.

## Casos de uso

- Triage sanitario no diagnóstico: el modelo genera orientaciones iniciales ante síntomas comunes (fiebre, dolor de garganta) y remite al médico, como muestran los ejemplos de la model card.
- Educación en salud para pacientes turcohablantes: respuestas explicativas sobre medicación, embarazo o pruebas de laboratorio (por ejemplo, valores de glucemia y HbA1c) en un lenguaje comprensible.
- Asistentes de preconsulta en clínicas: conversación multi-turno previa a la cita para recopilar síntomas y aconsejar qué especialista consultar.
- Farmacovigilancia básica y orientación sobre interacciones: el ejemplo sobre anticonceptivos sugiere que el modelo puede estructurar consultas sobre opciones hormonales, siempre con derivación al profesional.
- Investigación y educación sobre modelos médicos en turco: banco de pruebas para evaluar alineación cultural y calidad de respuestas sanitarias en un idioma poco representado.
- Generación de borradores para personal sanitario: redacción asistida de explicaciones al paciente que el médico revisa antes de entregar, aprovechando el tono formal entrenado.
- Atención al paciente en canales de mensajería: respuestas rápidas a preguntas frecuentes con la salvedad de que no sustituyen la consulta médica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye cinco ejemplos cualitativos de preguntas y respuestas generadas con decodificación greedy y `max_new_tokens=512`, pero no tabla comparativa de MMLU, HumanEval, GSM8K ni evaluaciones médicas estandarizadas.

## Requisitos de hardware

- VRAM en precisión completa (bf16): en torno a 24 GB de pesos más sobrecoste de activaciones y KV cache, lo que exige una GPU de 40 GB (A100 40 GB, A6000) o 80 GB (A100/H100) para inferencia cómoda.
- Cuantización de 8 bits: aproximadamente 12-14 GB, cabe en una RTX 4090 (24 GB) o en una RTX 3090.
- Cuantización de 4 bits: en torno a 7-8 GB, practicable en RTX 4070 (12 GB) o incluso en GPUs de 8 GB con margen reducido para contexto largo.
- Despliegue: `transformers` está confirmado por el código de la model card y la etiqueta `endpoints_compatible`; soporte de vLLM, llama.cpp u Ollama no está documentado para este modelo, y no se distribuyen pesos GGUF en el repositorio (solo safetensors).
- El repositorio ocupa 37,4 GB, superior al tamaño de los pesos en bf16 (unos 24 GB), por lo que probablemente incluye checkpoints intermedios o ficheros adicionales de cuantización; la model card no detalla su contenido.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| gemma-4-12b-it-Doktor-QAT | 11,96B | no disponible | ajuste médico en turco (QAT) | MIT | turco |
| unsloth/gemma-4-12b-it (base) | ~12B | no disponible | generalista instruccional | licencia de la familia Gemma (no detallada aquí) | multilingüe |
| Gemma 4 12B original de Google | ~12B | no disponible | generalista | licencia de la familia Gemma (no detallada aquí) | multilingüe |

No se dispone en la información proporcionada de modelos comparables específicos de salud en turco del mismo tamaño para una comparación cuantitativa. La ventaja diferencial del modelo frente a su base es el ajuste idiomático y de registro en turco; el coste es un vocabulario y una distribución de dominio más estrecha.

## Limitaciones y advertencias

- No ofrece consejo médico, diagnóstico ni tratamiento: la propia model card advierte que las respuestas pueden ser erróneas, incompletas o desactualizadas y que el uso debe ser supervisado por un profesional sanitario.
- Uso restringido por el autor a investigación y educación; cualquier aplicación a pacientes reales exige supervisión médica.
- Riesgo de alucinación alto en un dominio sensible: aunque los ejemplos muestran respuestas prudentes, no hay evaluación cuantitativa de precisión médica.
- El dataset se recopiló de plataformas sanitarias en línea, por lo que puede contener sesgos, restos de datos personales y errores médicos propagados.
- Solo se ha documentado turco; el rendimiento en castellano u otros idiomas tras el ajuste no está evaluado.
- El ejemplo de la model card sobre medicación conduce a respuestas vagas o incompletas ("Halkanızla birlikte kilonuzun %10'undan fazla vermeyin"), lo que indica que la calidad de las respuestas varía mucho según la consulta.
- La licencia MIT permite uso comercial, pero choca con la advertencia ética del autor; conviene revisar además las condiciones de la licencia de la familia Gemma heredadas del modelo base.
- No hay documentación sobre cuantización concreta más allá del tag `qat`, ni sobre latencias o pruebas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayrab/gemma-4-12b-it-Doktor-QAT
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
