# kayrab/Turkish-Gemma-9b-Doktor

## Resumen

Turkish-Gemma-9b-Doktor es un ajuste fino (fine-tuning) del modelo base ytu-ce-cosmos/Turkish-Gemma-9b-v0.1, desarrollado por el usuario kayrab. El modelo está especializado en generar respuestas en turco con estilo de médico a preguntas de salud planteadas por pacientes. Se entrenó sobre el dataset kayrab/patient-doctor-qa-tr-297929, un conjunto de pares pregunta-respuesta médico en turco. Su propósito es servir como asistente conversacional de orientación sanitaria en turco, no como sustituto del criterio clínico.

El modelo cuenta con 9.241.705.984 parámetros (aproximadamente 9,2 mil millones) y emplea la arquitectura Gemma 2, un transformer decoder-only. Está disponible únicamente en turco y se distribuye bajo la licencia Gemma de Google, con las restricciones que esta implica. El repositorio ocupa 29,6 GB en formato safetensors y es compatible con transformers y text-generation-inference.

Su relevancia radica en ser uno de los pocos ajustes finos médicos en turco construidos sobre un modelo base ya adaptado al idioma (Turkish-Gemma-9b), lo que reduce la barrera de entrada para investigación en PLN clínico en turco. No obstante, la model card advierte explícitamente de que no debe usarse sin supervisión profesional ni como sustituto del diagnóstico médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 2 (transformer decoder-only) |
| Parámetros totales | 9.241.705.984 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 2, un transformer decoder-only con atención multi-cabeza y mecanismos de atención local/global alternados propios de la familia Gemma 2. El ajuste fino se realizó partiendo de ytu-ce-cosmos/Turkish-Gemma-9b-v0.1, un modelo previamente adaptado al turco, y se especializó sobre el dataset kayrab/patient-doctor-qa-tr-297929, compuesto por pares de pregunta-respuesta entre pacientes y médicos en turco. La model card menciona el uso de la librería unsloth para el entrenamiento, aunque no se detallan hiperparámetros, número de tokens de entrenamiento ni la composición exacta del dataset.

No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado, ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. La model card indica que las respuestas de ejemplo se generaron con decodificación greedy y max_new_tokens=512.

## Capacidades

- Generación de texto conversacional en turco orientada a preguntas de salud.
- Respuestas con estilo de médico (tono clínico, recomendaciones de consulta profesional).
- Preguntas y respuestas de dominio médico: síntomas, medicación, embarazo, diabetes, entre otros.
- Capacidad multilingüe limitada: solo se declara soporte de turco.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión ni audio.
- No se documenta capacidad de código ni matemáticas.

## Casos de uso

- Orientación sanitaria conversacional en turco: el modelo puede gestionar diálogos multi-turno respondiendo a dudas de pacientes con un registro clínico, útil en portales de salud turcos para triaje informativo previo a la consulta.
- Investigación en PLN clínico en turco: sirve como punto de partida para estudiar la generación de respuestas médicas en turco y comparar con otros ajustes finos.
- Generación de material educativo sanitario: puede producir explicaciones divulgativas sobre enfermedades y tratamientos en turco, siempre con revisión profesional.
- Simulación de consulta médica para formación: útil en entornos docentes para generar diálogos paciente-médico de práctica, con supervisión.
- Prototipado de asistentes de salud en turco: integrable vía transformers o text-generation-inference para validar flujos conversacionales antes de desplegar sistemas más robustos.
- Análisis de preguntas frecuentes de pacientes: puede clasificar y responder consultas recurrentes en plataformas de salud, con filtros y advertencias legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16): aproximadamente 18-20 GB para los pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 10-12 GB.
- VRAM estimada en cuantización de 4 bits: alrededor de 6-8 GB.
- GPU recomendadas: A100 40GB, H100, L40S para fp16; RTX 4090 (24 GB) para fp16 con margen ajustado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con fp16 y en GPUs de 8-12 GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (endpoints_compatible), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no se documenta su disponibilidad).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Especialización |
|---|---|---|---|---|---|
| kayrab/Turkish-Gemma-9b-Doktor | 9,2 B | no disponible | tr | Gemma | Médico en turco |
| ytu-ce-cosmos/Turkish-Gemma-9b-v0.1 | ~9 B | no disponible | tr | Gemma | Base en turco |
| Gemma 2 9B (Google) | 9 B | no disponible | multilingüe | Gemma | Generalista |

No se dispone de datos de rendimiento comparativo en benchmarks para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No sustituye el consejo, diagnóstico ni tratamiento médico; no debe usarse sin supervisión profesional.
- Las respuestas pueden contener información errónea, incompleta o desactualizada.
- El modelo solo está entrenado y declarado para turco; su uso en otros idiomas no está soportado.
- El dataset de entrenamiento se recopiló de plataformas de salud en línea, por lo que puede contener sesgos, restos de datos personales y errores médicos.
- Riesgo de alucinación en recomendaciones clínicas, dosis y diagnósticos.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue productivo.
- Uso previsto únicamente para investigación y educación.
- En emergencias, la model card indica contactar con el 112 (Turquía) o el centro sanitario más cercano, no con el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/kayrab/Turkish-Gemma-9b-Doktor
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-9b-v0.1
- Dataset: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
