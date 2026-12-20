# Nadhari/Sara-1.5-4B-it

## Resumen

Sara-1.5-4B-it es un ajuste fino (fine-tuning) de MedGemma-1.5-4B-it, el modelo multimodal medico de Google basado en la arquitectura Gemma 3. Lo desarrolla el usuario Nadhari y esta especializado en tool calling medico y tareas agenticas sobre flujos de trabajo clinicos con sistemas EHR compatibles con FHIR R4. El modelo genera llamadas estructuradas GET, POST y FINISH para consultar y crear registros clinicos (pacientes, observaciones, peticiones de medicacion y derivaciones).

Con 4.300.079.472 parametros y un tamano de repositorio de 8,6 GB en safetensors, Sara se posiciona como un modelo compacto de 4B orientado a entornos sanitarios donde la precision en la generacion de llamadas API es critica. Su relevancia actual radica en la creciente demanda de agentes clinicos que interactuen de forma fiable con infraestructura FHIR, un estandar ampliamente adoptado en sistemas de salud.

El modelo se entreno sobre el dataset MedToolCalling, compuesto por 284 conversaciones multi-turno verificadas, e incluye referencias a dos articulos en arXiv (2507.05201 y 2501.14654). Su licencia es mitnc-1.0-with-upstream-terms, lo que implica restricciones heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 3 (modelo base: google/medgemma-1.5-4b-it) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base soporta cuantizacion estandar de Gemma 3, pero no se detalla en la informacion proporcionada) |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0-with-upstream-terms (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sara-1.5-4B-it hereda la arquitectura de Gemma 3 multimodal de Google, con capacidad image-text-to-text segun las etiquetas del Hub, aunque su ajuste fino se ha centrado en la generacion de texto estructurado para tool calling. El modelo base MedGemma-1.5-4B-it aporta el conocimiento medico y las capacidades multimodales, sobre las que se ha realizado un fine-tuning especifico para interaccion con APIs FHIR R4.

El entrenamiento se realizo sobre el dataset MedToolCalling, que contiene 284 conversaciones multi-turno verificadas con una media de 2 turnos por muestra. El dataset incluye 225 llamadas GET y 78 llamadas POST, cubriendo tipos de accion GET, POST y FINISH. Las tareas entrenadas incluyen busqueda de pacientes (por nombre, fecha de nacimiento o MRN), calculo de edad, registro de constantes vitales, consulta de laboratorios (magnesio, potasio, CBG, HbA1C), pedidos de medicacion condicionales con dosificacion correcta, derivaciones a cirugia ortopedica y programacion de laboratorios de seguimiento. Los recursos FHIR utilizados son Patient, Observation, MedicationRequest y ServiceRequest. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento clinico en ingles.
- Tool calling estructurado con tres tipos de accion: GET (consultas), POST (creacion de registros) y FINISH (cierre con respuesta estructurada).
- Interaccion multi-turno con APIs FHIR R4, incluyendo busqueda de pacientes, consulta de observaciones, creacion de ordenes de medicacion y derivaciones.
- Capacidad multimodal image-text-to-text heredada del modelo base (segun etiquetas del Hub).
- Soporte de agentes y razonamiento multi-paso para completar tareas clinicas que requieren varias llamadas encadenadas.
- Generacion de respuestas estructuradas en formato consistente (listas de respuestas en FINISH).
- Capacidades de calculo derivado, como el calculo de edad a partir de la fecha de nacimiento.
- No se documenta soporte de modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Agentes clinicos sobre EHR/FHIR: el modelo genera llamadas GET y POST correctamente formateadas contra endpoints FHIR R4 (Patient, Observation, MedicationRequest, ServiceRequest), lo que permite construir agentes que consulten y creen registros sin intervencion manual en la capa de API.
- Busqueda y recuperacion de pacientes: dado un nombre, fecha de nacimiento o MRN, el modelo emite la consulta GET adecuada contra el endpoint Patient, facilitando tareas de admision o localizacion de historiales.
- Registro de constantes vitales: el modelo puede generar peticiones POST a Observation para registrar presion arterial u otras observaciones, util en flujos de triaje o enfermeria.
- Consulta de resultados de laboratorio: genera llamadas GET a Observation para recuperar niveles de magnesio, potasio, CBG o HbA1C, integrable en paneles de seguimiento clinico.
- Pedidos de medicacion condicionales: el modelo emite POST a MedicationRequest con dosificacion correcta cuando se cumplen condiciones clinicas, util en protocolos de reposicion intravenosa.
- Derivaciones y programacion de pruebas: genera POST a ServiceRequest para derivaciones a cirugia ortopedica o laboratorios de seguimiento, agilizando flujos administrativos clinicos.
- Investigacion en agentes LLM sanitarios: sirve como modelo de referencia para estudiar tool calling en dominios medicos y evaluar la fiabilidad de agentes sobre FHIR.
- Prototipado de aplicaciones de IA medica: al ser un modelo de 4B, permite iterar rapidamente en entornos de desarrollo con GPU de gama media antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 4.300.079.472 parametros ocupan aproximadamente 8,6 GB de pesos, por lo que se necesitan alrededor de 10-12 GB de VRAM incluyendo activaciones y cache KV para contextos moderados. En cuantizacion de 8 bits, aproximadamente 4,3 GB de pesos; en 4 bits, aproximadamente 2,2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con mayor throughput; RTX 4090, RTX 3090 o RTX A6000 para desarrollo e inferencia de un solo usuario.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bfloat16 sin problemas; en GPUs de 8-12 GB requiere cuantizacion (8 o 4 bits).
- Opciones de despliegue: transformers con accelerate (documentado en la model card), text-generation-inference (etiqueta text-generation-inference), endpoints compatibles; llama.cpp, Ollama o vLLM no estan documentados explicitamente en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sara-1.5-4B-it | 4,3B | no disponible | Tool calling medico FHIR | mitnc-1.0-with-upstream-terms | Hugging Face (66 descargas) |
| google/medgemma-1.5-4b-it | ~4B | no disponible | Modelo medico multimodal base | licencia de Google (terminos upstream) | Hugging Face |
| Modelos medicos de 7-8B (p. ej. variantes de Llama o Mistral ajustadas) | 7-8B | no disponible | Generacion clinica general | variable | Hugging Face |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada. Sara se diferencia del modelo base MedGemma por su especializacion en tool calling FHIR, mientras que el modelo base ofrece capacidades medicas generales sin el ajuste especifico para APIs estructuradas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al derivar de un modelo medico entrenado principalmente en ingles, puede presentar sesgos propios de datos clinicos en ingles.
- Riesgo de alucinacion: el modelo puede generar llamadas FHIR con parametros o endpoints incorrectos, especialmente fuera de los tipos de tarea cubiertos en el entrenamiento (284 muestras es un dataset pequeno).
- Limitaciones de contexto o idioma: solo soporta ingles; la longitud de contexto no esta documentada. El entrenamiento se limita a un conjunto reducido de tareas FHIR (busqueda de pacientes, constantes, laboratorios, medicacion, derivaciones).
- Restricciones de licencia: la licencia mitnc-1.0-with-upstream-terms hereda terminos del modelo base de Google, por lo que el uso comercial puede estar sujeto a condiciones adicionales no detalladas en la informacion disponible.
- Caveats para produccion: la propia model card declara explicitamente que el modelo no debe usarse para toma de decisiones clinicas directas sin supervision humana, ni desplegarse en entornos sanitarios de produccion sin validacion adecuada, ni en casos que requieran decisiones de seguridad del paciente en tiempo real.
- El dataset de entrenamiento es muy pequeno (284 conversaciones), lo que limita la generalizacion a tareas FHIR no representadas.
- El ejemplo de codigo de la model card referencia el identificador "Alfaxad/Sara-1.5-4B-it", distinto del ID del repositorio "Nadhari/Sara-1.5-4B-it", lo que puede causar confusion en la carga del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Nadhari/Sara-1.5-4B-it
- Modelo base: https://huggingface.co/google/medgemma-1.5-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/Nadhari/MedToolCalling
- Articulo arXiv 2507.05201: https://arxiv.org/abs/2507.05201
- Articulo arXiv 2501.14654: https://arxiv.org/abs/2501.14654
