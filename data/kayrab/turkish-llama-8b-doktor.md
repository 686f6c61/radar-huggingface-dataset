# kayrab/Turkish-Llama-8b-Doktor

## Resumen

Turkish-Llama-8b-Doktor es un ajuste fino (fine-tuning) del modelo YTU COSMOS Turkish-Llama-8b-Instruct-v0.1, desarrollado por el usuario kayrab. El modelo está especializado en responder preguntas de salud en turco adoptando el estilo de un médico, y se ha entrenado sobre el conjunto de datos `kayrab/patient-doctor-qa-tr-297929`, compuesto por 297.929 pares de preguntas y respuestas entre pacientes y médicos.

El modelo cuenta con 8.030.261.248 parámetros (aproximadamente 8.000 millones) y está orientado a la generación de texto conversacional y a la respuesta de preguntas de tipo médico en turco. Su relevancia radica en ser uno de los pocos modelos ajustados específicamente para el dominio sanitario en turco, un idioma con menor representación en modelos abiertos.

El modelo está pensado exclusivamente para investigación y educación. El propio autor advierte de que no sustituye el diagnóstico, tratamiento o consejo médico profesional, y que sus respuestas pueden ser incorrectas, incompletas o desactualizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, heredada del modelo base) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; compatible con cuantización estándar de Llama en herramientas como llama.cpp, aunque no se indica) |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3 (etiquetada como "other" con license_name: llama3) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de 8.000 millones de parámetros, heredada directamente de YTU COSMOS Turkish-Llama-8b-Instruct-v0.1, que a su vez parte de la familia Llama 3 (etiqueta `llama` y token chat estilo Llama 3 con `start_header_id`, `end_header_id` y `eot_id`). El modelo ha sido ajustado con la librería Unsloth, según las etiquetas del repositorio (`unsloth`).

El entrenamiento se realizó mediante fine-tuning supervisado sobre el dataset `kayrab/patient-doctor-qa-tr-297929`, con 297.929 pares pregunta-respuesta en turco. Según la model card, no se utilizó mensaje de sistema y la pérdida se calculó únicamente sobre la parte de la respuesta del asistente (rol `assistant`), lo que indica un entrenamiento instructivo estándar sobre el formato de chat del modelo base. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre procesos de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en turco, orientada a preguntas de salud.
- Respuesta a preguntas de tipo médico con estilo propio de un profesional sanitario.
- Capacidad de mantener conversaciones multi-turno en formato chat (usuario/assistente) mediante la plantilla de chat heredada del modelo base.
- Soporte en turco exclusivamente; no se documenta multilingüismo.
- Razonamiento y generación de recomendaciones generales en el dominio sanitario (por ejemplo, orientación sobre síntomas, medicación y pruebas médicas).
- No se documenta soporte de tool calling, function calling, capacidades de visión, audio, agentes ni modo de razonamiento explícito.

## Casos de uso

- Sistemas de orientación sanitaria preliminar en turco: el modelo puede gestionar preguntas de pacientes sobre síntomas frecuentes y ofrecer observaciones generales orientadas a derivar a un profesional sanitario.
- Asistentes conversacionales de triaje informativo en centros de atención primaria: puede responder en formato de consulta paciente-médico con múltiples turnos usando la plantilla de chat, siempre con supervisión humana.
- Generación de material educativo sanitario en turco: el modelo puede producir textos explicativos sobre enfermedades frecuentes (diabetes, infecciones respiratorias, anticoncepción) a partir de preguntas de ejemplo.
- Investigación en NLP sanitario en turco: sirve como base para estudios sobre modelos especializados en dominios médicos en idiomas menos representados.
- Generación de FAQ sanitarias para portales informativos: a partir de preguntas de usuarios, el modelo puede producir respuestas redactadas en estilo profesional.
- Evaluación comparativa de modelos médicos en turco: el modelo actúa como referencia ajustada para benchmarking de respuestas sanitarias en ese idioma.
- Prototipado de chatbots informativos con `text-generation-inference` y endpoints compatibles (los tags del Hub indican `text-generation-inference` y `endpoints_compatible`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB (8.000 millones de parámetros a 2 bytes por parámetro) más la caché de contexto.
- VRAM estimada en cuantización 8 bits: en torno a 9-10 GB.
- VRAM estimada en cuantización 4 bits (aunque el repositorio no proporciona versiones cuantizadas): en torno a 5-6 GB.
- GPU recomendadas para fp16: A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) o L4 (24 GB).
- Compatible con GPU de consumo: sí, en cuantizaciones de 8 y 4 bits puede ejecutarse en tarjetas con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 3080 10 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: transformers (librería principal), text-generation-inference (tags oficiales del Hub), endpoints compatibles; para cuantización local se recomienda llama.cpp u Ollama, aunque el autor no incluye versiones GGUF publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kayrab/Turkish-Llama-8b-Doktor | 8.030.261.248 | No disponible | Médico en turco (fine-tune) | Llama 3 | Hugging Face (1.121 descargas) |
| ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1 | 8.000 millones (aprox.) | No disponible | Instrucción general en turco | No disponible | Hugging Face |
| Llama 3 8B Instruct | 8.030.261.248 | 8.192 tokens (original de Llama 3) | Instrucción general | Llama 3 | Hugging Face |

La comparativa más directa es frente al modelo base YTU COSMOS Turkish-Llama-8b-Instruct-v0.1, del que este modelo hereda arquitectura, tamaño y licencia, pero con especialización en dominio sanitario turco. No se dispone de información sobre modelos comparables específicos para salud en turco.

## Limitaciones y advertencias

- El modelo no sustituye diagnóstico, tratamiento ni consejo médico profesional. El autor advierte explícitamente de que no debe usarse sin supervisión.
- Riesgo elevado de alucinación y de proporcionar información médica incorrecta, incompleta o desactualizada.
- Los datos de entrenamiento proceden de plataformas sanitarias en línea y pueden contener sesgos, restos de datos personales y errores médicos.
- Limitación de idioma: entrenado y orientado exclusivamente al turco.
- Los ejemplos de la model card muestran respuestas problemáticas (por ejemplo, recomendar antibióticos sin valoración clínica o aconsejar anticonceptivos sin evaluación adecuada), lo que subraya la necesidad de validación humana.
- Licencia Llama 3: las condiciones de uso comercial están sujetas a la política de licencia de Meta para la familia Llama 3, incluyendo restricciones y obligaciones de atribución. Debe revisarse antes de cualquier uso en producción.
- Longitud de contexto no documentada en la model card; las respuestas cortas mostradas sugieren un uso centrado en preguntas y respuestas de longitud moderada.
- En caso de emergencia, el autor indica llamar al 112 (servicio de emergencias turco) o acudir a un centro sanitario, no confiar en el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayrab/Turkish-Llama-8b-Doktor
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
