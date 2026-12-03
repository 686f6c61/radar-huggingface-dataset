# bartowski/kayrab_Turkish-Llama-8b-Doktor-GGUF

## Resumen

Turkish-Llama-8b-Doktor es un ajuste fino (fine-tune) del modelo Turkish-Llama-8b-Instruct, derivado a su vez de la familia Llama 3 de Meta, especializado en responder preguntas de salud en turco con el estilo de un medico. Lo desarrolla kayrab y esta entrenado sobre el dataset `kayrab/patient-doctor-qa-tr-297929`, un corpus de pares pregunta-respuesta entre paciente y medico en turco. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por bartowski, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp.

El modelo resuelve un nicho concreto: la generacion de respuestas medicas conversacionales en turco, un idioma con menor representacion en los grandes modelos generalistas. Con 8.030.261.248 parametros (aproximadamente 8B) y una arquitectura transformer densa heredada de Llama 3, ofrece una ventana de contexto de 8.192 tokens (el estandar de Llama 3 8B) y pesos en BF16 y multiples cuantizaciones GGUF (Q8_0 hasta Q3_K_L, ademas de variantes IQ).

Su relevancia actual radica en la disponibilidad de cuantizaciones con imatrix generadas con llama.cpp b12951, que reducen el peso desde los 16,07 GB del BF16 hasta los 4,15 GB de Q3_K_L, permitiendo desplegar un asistente medico en turco en GPU de consumo y en CPU. La licencia es la Llama 3 de Meta, con las restricciones habituales para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3, fine-tune de Turkish-Llama-8b-Instruct) |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (estandar de Llama 3 8B; no confirmado en la model card) |
| Tipos de cuantizacion | bf16, Q8_0, Q6_K_L, Q6_K, Q6_K_S, Q5_K_M, Q5_K_S, Q4_K_L, Q4_1, Q4_K_M, IQ4_NL, Q4_K_S, Q4_0, IQ4_XS, IQ3_M, Q3_K_L |
| Idiomas soportados | Turco (tr) |
| Licencia | Llama 3 (license_name: llama3) |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo decoder-only, heredada de Llama 3 8B a traves de Turkish-Llama-8b-Instruct. No emplea mezcla de expertos ni atencion lineal: mantiene la atencion multi-cabeza estandar de Llama 3 con RoPE y las capas de normalizacion RMSNorm propias de la familia. El modelo base fue ajustado por kayrab sobre el dataset `patient-doctor-qa-tr-297929`, compuesto por pares de pregunta-respuesta medico-paciente en turco. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla del ajuste supervisado.

La innovacion tecnica relevante de esta publicacion es la cuantizacion con imatrix (importance matrix) realizada por bartowski con llama.cpp b12951, que preserva mejor la calidad en cuantizaciones bajas al ponderar los pesos segun su importancia. El modelo no soporta decodificacion especulativa segun la model card. El formato de prompt es el de Llama 3, con etiquetas `begin_of_text`, `start_header_id` y `end_header_id`, y turnos de sistema, usuario y asistente delimitados por `eot_id`.

## Capacidades

- Generacion de texto conversacional en turco, orientada a preguntas y respuestas sobre salud.
- Respuesta con estilo de medico: el modelo imita el registro de un profesional sanitario al contestar dudas de pacientes.
- Preguntas y respuestas de un solo turno y multi-turno (el formato de prompt soporta historial de conversacion).
- Capacidad de razonamiento y conocimiento general heredada de Llama 3 8B, aunque no verificada en benchmarks para esta version.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al turco segun la metadata; el modelo base soporta otros idiomas pero el ajuste fino esta orientado a turco.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de triaje sanitario en turco: el modelo puede gestionar conversaciones multi-turno con pacientes que describen sintomas, ofreciendo orientacion inicial en turco y derivando a un profesional cuando sea necesario, gracias a su entrenamiento especifico en pares paciente-medico.
- Chatbot de educacion para la salud: responder dudas frecuentes sobre medicacion, prevencion o habitos saludables en turco, aprovechando el estilo medico del ajuste fino y su bajo coste de despliegue en cuantizacion Q4_K_M (5,10 GB).
- Soporte a clinicas y farmacias turcas: automatizar respuestas a preguntas administrativas y de seguimiento de tratamientos en horario no presencial, desplegando el GGUF en un servidor modesto con llama.cpp u Ollama.
- Generacion de material divulgativo: redactar borradores de respuestas a preguntas frecuentes de pacientes para webs de salud en turco, que un profesional revisa antes de publicar.
- Investigacion en NLP medico para turco: usar el modelo como linea base en experimentos de question answering clinico en un idioma de bajos recursos, comparando cuantizaciones y tecnicas de ajuste.
- Despliegue en dispositivos con recursos limitados: ejecutar la variante IQ3_M (4,36 GB) o Q3_K_L (4,15 GB) en portatiles o mini-PC para prototipos de asistencia sanitaria offline en turco.
- Filtrado y clasificacion de consultas: preprocesar y reformular preguntas de pacientes antes de pasarlas a un sistema mayor, usando el modelo como componente de un pipeline RAG sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto): aproximadamente 5,5-6,5 GB con Q4_K_M (5,10 GB de pesos); 6,5-7,5 GB con Q5_K_M (6,10 GB); 8-9 GB con Q6_K (7,01 GB); 9-10 GB con Q8_0 (8,54 GB); 17-18 GB con bf16 (16,07 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones medias y altas; A100 o H100 para bf16 y despliegues de alta concurrencia.
- Cabe en GPU de consumo: si, desde una RTX 3060 12 GB con Q4_K_M o Q5_K_M; las variantes Q3_K_L e IQ3_M (4,15-4,36 GB) caben incluso en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; vLLM y TGI requeririan los pesos safetensors del modelo base, no incluidos en este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Turkish-Llama-8b-Doktor (este) | 8B | 8.192 (estandar Llama 3) | Turco | Llama 3 | GGUF (este repo), safetensors (base) |
| Turkish-Llama-8b-Instruct (modelo base) | 8B | 8.192 | Turco | Llama 3 | safetensors, GGUF (via terceros) |
| Llama 3 8B Instruct (original) | 8B | 8.192 | Multilingue | Llama 3 | safetensors, GGUF |
| Modelos medicos en turco de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Riesgo sanitario grave: el modelo no es un dispositivo medico ni sustituye el criterio de un profesional; sus respuestas pueden contener errores, omisiones o consejos inadecuados y no deben usarse para diagnostico o tratamiento sin supervision humana.
- Alucinacion: como todo modelo generativo, puede inventar sintomas, tratamientos, dosis o referencias medicas con aparente seguridad.
- Sesgos: el ajuste fino sobre un unico dataset de pares paciente-medico en turco puede introducir sesgos de estilo, demografia o casuistica limitada a la distribucion de ese corpus.
- Limitacion de idioma: el modelo esta orientado al turco; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea degradado.
- Limitacion de contexto: la ventana de 8.192 tokens es modesta para historiales clinicos largos o documentos extensos; conviene trocear la informacion.
- Licencia Llama 3: el uso comercial esta permitido bajo las condiciones de la licencia de Meta (incluida la politica de uso aceptable y la obligacion de atribucion); revisar los terminos antes de desplegar en produccion.
- Cuantizaciones bajas (Q3, IQ3): pueden degradar la calidad de las respuestas medicas; para uso sensible se recomienda Q5_K_M o superior.
- Sin datos de evaluacion: no hay benchmarks publicados que validen la calidad clinica ni la robustez del ajuste fino.
- Repo de gran tamano (122,4 GB) por la multiplicidad de cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/bartowski/kayrab_Turkish-Llama-8b-Doktor-GGUF
- Modelo base: https://huggingface.co/kayrab/Turkish-Llama-8b-Doktor
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- llama.cpp (release b12951): https://github.com/ggml-org/llama.cpp/releases/tag/b12951
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Cuantizacion recomendada Q4_K_M: https://huggingface.co/bartowski/kayrab_Turkish-Llama-8b-Doktor-GGUF/blob/main/kayrab_Turkish-Llama-8b-Doktor-Q4_K_M.gguf
