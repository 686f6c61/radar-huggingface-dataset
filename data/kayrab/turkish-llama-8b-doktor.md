# kayrab/Turkish-Llama-8b-Doktor

## Resumen

Turkish-Llama-8b-Doktor es un ajuste fino (fine-tuning) del modelo base ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1, desarrollado por el usuario kayrab. El modelo está especializado en responder preguntas de pacientes en turco adoptando un estilo de respuesta propio de un médico. Se entrenó sobre un conjunto de datos de pares pregunta-respuesta paciente-doctor en turco (kayrab/patient-doctor-qa-tr-297929), compilado a partir de plataformas de salud en línea.

Con 8.030.261.248 parámetros, el modelo hereda la arquitectura Llama 3 del modelo base y una ventana de contexto propia de la familia Llama 3 (no confirmada de forma explícita en la información disponible). Su relevancia radica en ser uno de los pocos ajustes finos públicos orientados al dominio médico en turco, un idioma con escasa representación en modelos especializados.

El modelo se distribuye con licencia Llama 3 (etiquetada como "other" con license_name llama3) y está pensado exclusivamente para investigación y educación. El propio autor advierte de que no sustituye el consejo, diagnóstico o tratamiento médico profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3, heredada del modelo base) |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3 (license: other, license_name: llama3) |
| Formato de pesos | safetensors (tamaño del repo: 24.2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del modelo instruct turco ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1, que a su vez deriva de la arquitectura Llama 3 de 8 mil millones de parámetros. El entrenamiento se realizó con la librería Unsloth (según los tags del repositorio) sobre el dataset kayrab/patient-doctor-qa-tr-297929, compuesto por pares pregunta-respuesta paciente-doctor en turco. La pérdida se calculó únicamente sobre la parte de respuesta (el turno del asistente), lo que concentra el aprendizaje en la generación de la respuesta del "doctor".

El formato conversacional emplea la plantilla de chat del modelo base con los roles user y assistant, sin mensaje de sistema, y utiliza los tokens especiales de Llama 3 (begin_of_text, start_header_id, end_header_id y eot_id). No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto en turco con estilo de respuesta médica.
- Respuesta a preguntas de salud de pacientes (síntomas, medicación, embarazo, diabetes, oncología, entre otros).
- Conversación multi-turno mediante la plantilla de chat del modelo base.
- Comprensión y generación exclusivamente en turco.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada: el modelo está entrenado y orientado al turco.

## Casos de uso

- Investigación en NLP médico en turco: servir como punto de partida para estudiar el comportamiento de modelos especializados en dominio sanitario y comparar con modelos generalistas.
- Generación de respuestas de ejemplo para anotación: producir borradores de respuestas médico-paciente que investigadores o anotadores puedan revisar y corregir.
- Evaluación de sesgos y alucinaciones en dominios de alto riesgo: analizar cómo el modelo maneja preguntas sobre medicación, embarazo o diagnóstico, útil para estudiar riesgos antes de un despliegue real.
- Educación y simulación clínica: generar escenarios de consulta simulada para formación, siempre bajo supervisión de profesionales sanitarios.
- Aumento de datos sintéticos: crear pares pregunta-respuesta en turco para ampliar datasets de investigación, con revisión humana obligatoria.
- Prototipado de asistentes de triaje informativo: construir demos que orienten al paciente hacia un profesional, nunca como sustituto del mismo, validando previamente las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 16 GB solo para los pesos, más memoria para el contexto y el runtime (en torno a 18-20 GB en total).
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más en fp16, y en tarjetas de 8-12 GB si se cuantiza (siempre que se generen pesos GGUF, no publicados en el repo).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (el repo es endpoints_compatible), vLLM, llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkish-Llama-8b-Doktor | 8.030.261.248 | no disponible | Médica en turco | Llama 3 | Hugging Face |
| ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1 | ~8 mil millones | no disponible | Instrucción general en turco | no disponible | Hugging Face (modelo base) |
| Llama 3 8B Instruct | ~8 mil millones | 8.192 tokens (familia Llama 3) | Instrucción general multilingüe | Llama 3 | Hugging Face / Meta |

La comparación directa de rendimiento no es posible porque no se han publicado benchmarks para el modelo especializado.

## Limitaciones y advertencias

- El modelo no sustituye el consejo, diagnóstico ni tratamiento médico; el autor advierte explícitamente contra su uso sin supervisión.
- Riesgo elevado de alucinación y de proporcionar información médica incorrecta, incompleta o desactualizada. En los ejemplos de la model card se observan respuestas problemáticas, como recomendar antibióticos ante fiebre sin confirmar el origen de la infección.
- El dataset de entrenamiento se compiló de plataformas de salud en línea, por lo que puede contener sesgos, datos personales residuales y errores médicos.
- Uso restringido a investigación y educación; cualquier uso con pacientes reales debe realizarse bajo supervisión de un profesional sanitario.
- Licencia Llama 3: impone condiciones para uso comercial y requiere el cumplimiento de la política de uso aceptable de Meta.
- Soporte limitado al turco; el rendimiento en otros idiomas no está garantizado.
- Longitud de contexto no documentada explícitamente en la información disponible.
- No se han publicado benchmarks que permitan evaluar su calidad de forma objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kayrab/Turkish-Llama-8b-Doktor
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Llama-8b-Instruct-v0.1
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
