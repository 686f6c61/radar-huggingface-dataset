# kayrab/gemma-4-12b-it-Doktor-QAT

## Resumen

gemma-4-12b-it-Doktor-QAT es un ajuste fino del modelo instructivo Gemma 4 12B de Google, publicado por el usuario kayrab en Hugging Face. El modelo ha sido adaptado al dominio médico en turco mediante un conjunto de datos de preguntas y respuestas entre pacientes y doctores (kayrab/patient-doctor-qa-tr-297929, con 297.929 ejemplos), y emplea cuantización consciente del entrenamiento (QAT) según indica su nombre. Su propósito es generar respuestas con estilo de médico en turco ante consultas sanitarias planteadas por pacientes.

El modelo parte de la arquitectura Gemma 4, un transformer multimodal con capacidad image-text-to-text, según los tags del repositorio, y cuenta con 11.959.730.224 parámetros totales según los pesos en safetensors. El repositorio ocupa 37,4 GB, lo que sugiere pesos en precisión completa o varias variantes de cuantización. La licencia es MIT, lo que facilita su reutilización, aunque el autor restringe explícitamente el uso a investigación y educación.

Su relevancia actual radica en la escasez de modelos médicos abiertos especializados en turco y en la incorporación de QAT para reducir el coste de despliegue. No obstante, el propio autor advierte que no sustituye el consejo médico profesional y que las respuestas pueden contener errores, omisiones o información desactualizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, pipeline image-text-to-text) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT (cuantizacion consciente del entrenamiento); variantes concretas no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en unsloth/gemma-4-12b-it, la versión instructiva de Gemma 4 con 12B de parámetros, y conserva la arquitectura transformer de la familia, con soporte multimodal declarado en los tags (image-text-to-text) y tokens especiales para imagen, audio y tool calling en el tokenizador. El ajuste fino se realizó sobre el dataset kayrab/patient-doctor-qa-tr-297929, compuesto por 297.929 pares de pregunta-respuesta médicas en turco recopilados de plataformas sanitarias en línea. Según la model card, no se empleó mensaje de sistema: la pregunta ocupa el rol `user` y la respuesta del doctor el rol `assistant`, y la pérdida se calculó únicamente sobre la parte de respuesta.

El nombre del modelo indica QAT (quantization-aware training), una técnica que simula la cuantización durante el entrenamiento para preservar la calidad al desplegar en precisiones reducidas. La model card no detalla el esquema de cuantización empleado, el número de tokens de entrenamiento, ni si hubo fases de RLHF o DPO adicionales. La plantilla de prompt incluye una etiqueta de canal de pensamiento vacía (etiquetas think) antes de la respuesta, heredada del modelo base.

## Capacidades

- Generación de texto conversacional en turco con estilo de médico.
- Respuesta a preguntas de salud de pacientes: síntomas, medicación, embarazo, diabetes, oncología, entre otras.
- Razonamiento clínico básico y recomendación de consultar a un profesional.
- Soporte de tool calling y function calling (tokens `<tool_call|>`, `<tool|>`, `<tool_response|>` presentes en el tokenizador).
- Capacidades multimodales declaradas en los tags (image-text-to-text), con tokens de imagen y audio definidos.
- Plantilla de chat con rol `user`/`assistant` y canal de pensamiento (etiquetas think).
- Capacidad multilingüe limitada: el modelo está ajustado y etiquetado únicamente para turco.

## Casos de uso

- Triaje conversacional en turco: el modelo puede clasificar la urgencia de una consulta y orientar al paciente hacia atención primaria o urgencias, usando su estilo de respuesta médica entrenado.
- Educación sanitaria para pacientes: explicar conceptos como valores de glucemia, HbA1c o anticoncepción en lenguaje accesible, como muestran los ejemplos de la model card.
- Asistente de formación para estudiantes de medicina: generar respuestas modelo en turco para practicar anamnesis y comunicación clínica.
- Preprocesamiento de consultas médicas: normalizar y estructurar preguntas de pacientes antes de derivarlas a un profesional, aprovechando el soporte de tool calling.
- Investigación en NLP médico turco: servir como línea base para experimentos de ajuste fino, evaluación de sesgos o comparación de técnicas QAT.
- Generación de material divulgativo: redactar borradores de FAQ sanitarias en turco que un profesional revise y valide antes de publicar.
- Prototipos de chatbots sanitarios con supervisión humana: integrar el modelo en un flujo donde cada respuesta pase por revisión de un sanitario antes de mostrarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 24 GB solo para pesos (12B parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 12-14 GB; en 4 bits: en torno a 7-8 GB, aunque el esquema QAT concreto no está documentado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en precisión completa; RTX 4090 (24 GB) para fp16 ajustado o 8 bits.
- GPU de consumo: posible en RTX 4090 en fp16 con contexto corto, y en GPUs de 12-16 GB con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (según la model card), vLLM, TGI y llama.cpp/Ollama si se generan pesos GGUF (no confirmado en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| gemma-4-12b-it-Doktor-QAT | 11,96B | no disponible | tr | MIT | Ajuste médico en turco con QAT |
| unsloth/gemma-4-12b-it (base) | 12B (aprox.) | no disponible | multilingüe | licencia Gemma | Modelo generalista sin especialización médica |
| Modelos médicos abiertos en otros idiomas (p. ej. Meditron, BioMistral) | variable | variable | en principalmente | variable | No especializados en turco |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No sustituye el consejo, diagnóstico ni tratamiento médico; el autor prohíbe su uso sin supervisión.
- Riesgo elevado de alucinación y de respuestas incompletas o desactualizadas en un dominio crítico como la salud.
- El dataset se recopiló de plataformas sanitarias en línea, por lo que puede contener sesgos, datos personales residuales y errores médicos.
- Soporte limitado al turco; el rendimiento en castellano u otros idiomas no está garantizado.
- No se documentan la longitud de contexto, el esquema exacto de cuantización ni los datos de entrenamiento (número de tokens, composición).
- Uso previsto únicamente para investigación y educación; cualquier aplicación real debe contar con supervisión de un profesional sanitario.
- En urgencias, el autor indica contactar con el 112 (Turquía) o el centro sanitario más cercano en lugar de usar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayrab/gemma-4-12b-it-Doktor-QAT
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
