# lvl12tensorboi/OLMo-2-1124-7B-Instruct-W8A16

## Resumen

OLMo-2-1124-7B-Instruct-W8A16 es una versión cuantizada a INT8 del modelo allenai/OLMo-2-1124-7B-Instruct, publicado por el usuario lvl12tensorboi. Se trata de una compresión de solo pesos (weight-only quantization) en la que las activaciones permanecen en BF16, de modo que el modelo sigue realizando los cálculos en 16 bits mientras los pesos ocupan la mitad de espacio. La cuantización se aplicó con GPTQ usando 512 conversaciones de HuggingFaceH4/ultrachat_200k como conjunto de calibración, con escalas por grupo de 128 pesos y dejando la capa `lm_head` sin comprimir.

El modelo base, OLMo-2-1124-7B-Instruct, es un transformer decoder-only de 7 mil millones de parámetros desarrollado por el Allen Institute for AI (AI2) dentro de la familia OLMo 2, publicada en noviembre de 2024. OLMo 2 se distingue por ser completamente abierto: pesos, datos de entrenamiento, código y recetas de entrenamiento están disponibles bajo licencia Apache 2.0.

La relevancia de esta ficha concreta es limitada: no es un modelo nuevo ni una mejora sobre el original, sino un artefacto de investigación creado para estudiar cómo la cuantización afecta al comportamiento de conformidad de los modelos (la tendencia a abandonar una respuesta propia cuando otros agentes discrepan). Forma parte de la colección "Conformity under quantization", donde todas las copias se generaron con el mismo procedimiento y solo difieren en el número de bits. No tiene descargas ni likes en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 2) |
| Parámetros totales | 7 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base OLMo 2 soporta 4096 tokens) |
| Tipos de cuantización | INT8 weight-only (W8A16), GPTQ, escalas por grupo de 128 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con formato compressed-tensors |
| Herramienta de cuantización | llm-compressor 0.15.0 |
| Calibración | 512 conversaciones de HuggingFaceH4/ultrachat_200k (train_sft), hasta 2048 tokens, en formato chat del modelo |
| Capas sin cuantizar | `lm_head` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del OLMo-2-1124-7B-Instruct de AI2: un transformer decoder-only denso de 7B parámetros entrenado desde cero con datos completamente abiertos (el dataset OLMoE-Mix y corpus adicionales publicados por AI2), seguido de un proceso de instrucción con SFT y preferencias (DPO). El modelo base incorpora innovaciones de la familia OLMo 2 como normalización en el bloque de atención y en el bloque feed-forward, y una receta de entrenamiento reproducible documentada públicamente.

Esta versión concreta no reentrena ni modifica el comportamiento del modelo: solo aplica cuantización GPTQ a los pesos lineales. GPTQ ajusta los pesos columna a columna minimizando el error de reconstrucción de la salida sobre un conjunto de calibración; aquí se usaron 512 conversaciones de ultrachat_200k en el formato chat nativo del modelo, con secuencias de hasta 2048 tokens, y una escala por cada grupo de 128 pesos. Las activaciones no se comprimen, por lo que el modelo ejecuta las multiplicaciones en BF16 y solo reduce el ancho de los pesos. La capa de salida (`lm_head`) se mantiene a tamaño completo, probablemente para preservar la fidelidad del vocabulario.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento, matemáticas y código a nivel del OLMo-2-1124-7B-Instruct original.
- Soporte de formato chat con roles system/user/assistant (usado en la calibración).
- Capacidades multilingües: no documentadas en esta ficha; el modelo base está entrenado mayoritariamente en inglés con presencia limitada de otros idiomas.
- Tool calling / function calling: no documentado en la información disponible para esta versión.
- Modo thinking o razonamiento extendido: no disponible.
- Visión o audio: no soportado (modelo solo texto).
- Inferencia eficiente en memoria gracias a pesos INT8, con matemáticas en BF16.

## Casos de uso

- Estudio de conformidad y sesgo social: el propósito declarado del autor es medir con qué frecuencia el modelo abandona su respuesta cuando otros agentes discrepan. Se usaría en experimentos controlados comparando esta versión con las de otros anchos de bits de la misma colección.
- Investigación sobre cuantización: sirve como punto de comparación para medir la degradación de calidad entre FP16, INT8 e INT4 sobre el mismo modelo base, al haberse generado todas las variantes con el mismo procedimiento.
- Despliegue con vLLM en entornos con VRAM limitada: al reducir los pesos a la mitad, permite servir el modelo en GPUs donde la versión BF16 no cabría, manteniendo la precisión de activaciones.
- Generación de texto conversacional en inglés: chat multi-turno, resumen y redacción, aprovechando el ajuste Instruct del modelo base.
- Asistencia a la programación y explicación de código: el modelo base rinde razonablemente en tareas de código; esta versión permite integrarlo en entornos con menos memoria.
- Prototipado de pipelines de agentes conversacionales: útil para validar flujos de diálogo antes de pasar a un modelo mayor, con un coste de memoria reducido.
- Docencia y experimentación: al ser Apache 2.0 y de tamaño medio, es adecuado para prácticas sobre cuantización y evaluación de modelos en laboratorios con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones con el modelo base. Tampoco se documenta la pérdida de calidad introducida por la cuantización GPTQ en esta copia concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7-8 GB para los pesos INT8 (7B parámetros a 1 byte por peso) más overhead de activaciones en BF16 y caché KV; en la práctica, entre 10 y 14 GB según longitud de contexto y batch.
- GPU recomendadas: A100 40GB, H100, L40S para producción con lotes grandes; RTX 4090 (24 GB) o RTX 3090 para uso individual.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más (RTX 4080, 4090, A4000 16GB) para contextos moderados; en 12 GB puede requerir batch pequeño y contexto corto.
- Opciones de despliegue: vLLM es la vía documentada por el autor (`vllm serve lvl12tensorboi/OLMo-2-1124-7B-Instruct-W8A16`), gracias al soporte de compressed-tensors. Otros runners (llama.cpp, Ollama, TGI) no están documentados para este formato W8A16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMo-2-1124-7B-Instruct (original) | 7B | 4096 tokens | BF16 | Apache 2.0 | Hugging Face, ampliamente descargado |
| OLMo-2-1124-7B-Instruct-W8A16 (esta ficha) | 7B | no disponible | INT8 W8A16 GPTQ | Apache 2.0 | Hugging Face, 0 descargas |
| Otras variantes de la colección "Conformity under quantization" | 7B | no disponible | otros anchos de bits | Apache 2.0 | Hugging Face |

La comparación relevante es contra el modelo base sin cuantizar: esta versión ocupa aproximadamente la mitad de memoria a costa de una posible pérdida de precisión no cuantificada en la documentación. Frente a alternativas de la misma categoría (Llama 3.1 8B Instruct, Mistral 7B Instruct, Qwen2.5 7B Instruct), el OLMo 2 destaca por su apertura total de datos y receta, aunque su ecosistema de herramientas y su rendimiento en benchmarks suelen situarse por debajo de los modelos citados. No se dispone de datos comparativos de rendimiento para esta copia cuantizada.

## Limitaciones y advertencias

- No se han publicado evaluaciones de la degradación de calidad causada por la cuantización GPTQ en esta copia; el comportamiento puede diferir del modelo base.
- El conjunto de calibración son conversaciones de ultrachat_200k en inglés; el rendimiento en otros idiomas o dominios (código, matemáticas) puede degradarse más de lo habitual.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Idiomas soportados no documentados; el modelo base está centrado en inglés.
- El autor no documenta sesgos conocidos ni evaluaciones de seguridad para esta variante.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor de la cuantización; conviene validar en el dominio de aplicación antes de producción.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Formato compressed-tensors W8A16: requiere runners compatibles (vLLM); no es directamente utilizable en llama.cpp u Ollama sin conversión adicional.
- Fecha de creación en el repositorio (diciembre de 2026) posterior a la del modelo base; verificar la integridad de los artefactos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/OLMo-2-1124-7B-Instruct-W8A16
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Colección "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización llm-compressor: https://github.com/vllm-project/llm-compressor
