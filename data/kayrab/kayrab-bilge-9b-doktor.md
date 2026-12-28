# kayrab/Kayrab-Bilge-9B-Doktor

## Resumen
Kayrab-Bilge-9B-Doktor es un modelo de lenguaje de 9.031.693.312 parametros derivado de la familia Bilge, desarrollada por TUBITAK BILGEM, y afinado a partir de Kervan-Bilge-9B-Instruct (de mesutfelat) por el usuario kayrab. Se trata de un ajuste fino especializado en generacion de respuestas en turco con estilo de medico ante consultas de salud, entrenado sobre el conjunto de datos kayrab/patient-doctor-qa-tr-297929 (preguntas y respuestas paciente-medico en turco). Es un modelo de tipo transformer causal orientado a text-generation, con arquitectura de pesos safetensors y soporte en la libreria transformers.

El modelo resuelve un caso de uso muy concreto: atender consultas medicas en turco de forma conversacional, con un tono cercano al de un profesional sanitario. Por su tamano (9B), encaja en despliegues con una sola GPU de 24 GB en cuantizacion de 8 bits o 4 bits, o en GPU de 40-80 GB en precision completa en bf16/fp16. Es relevante porque muestra la proliferacion de ajustes finos especializados sobre bases no anglosajonas (turco) y de dominio vertical (salud), aunque su uso debe restringirse a investigacion y educacion, nunca como sustituto de un profesional sanitario.

La model card del autor advierte explicitamente de que el modelo no constituye consejo medico, diagnostico ni tratamiento, y de que las respuestas pueden ser erroneas, incompletas o desactualizadas. El proyecto se presenta como un trabajo independiente no revisado ni aprobado por TUBITAK ni por TUBITAK BILGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (family Bilge; base Bilge-9B-base -> Kervan-Bilge-9B-Instruct -> este ajuste) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; el repo contiene pesos safetensors, apto para cuantizar a 8 y 4 bits con herramientas tipo bitsandbytes o llama.cpp si se convierte a GGUF |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (license: other; license_name: bilge-community-1.0) |
| Formato de pesos | safetensors (repo de 27,8 GB) |

## Arquitectura y entrenamiento
Arquitectura transformer de tipo decoder-only con 9B parametros, heredada de la familia Bilge (desarrollada por TUBITAK BILGEM) a traves del modelo base Bilge-9B-base y de su version afinada para seguir instrucciones, Kervan-Bilge-9B-Instruct. La model card no detalla el numero de capas, dimension de atencion ni el tipo de atencion (MHA/GQA/MLA), por lo que no se puede confirmar si usa decodificacion especulativa ni tecnicas de atencion estandar o lineal. El proceso de entrenamiento parte de Kervan-Bilge-9B-Instruct y aplica un ajuste fino supervisado con el dataset kayrab/patient-doctor-qa-tr-297929, compuesto por 297.929 pares de preguntas y respuestas paciente-medico en turco.

El ajuste se realizo con el flujo de Unsloth (segun los tags del modelo), lo que es coherente con un ajuste fino de bajo rango o LoRA fusionado posteriormente en los pesos safetensors publicados. No se indica el numero total de tokens de entrenamiento, la composicion del dataset mas alla de su fuente, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas de decodificacion o atencion; el autor recomienda un procesador de penalty de repeticion de 1,02 aplicado solo al texto generado (prompt_ignore_length) para evitar que el modelo no cierre las respuestas.

## Capacidades
- Generacion de texto en turco con tono de medico, orientada a responder preguntas de salud de pacientes.
- Generacion de respuestas multiturno conversacionales, con un chat template heredado del modelo base.
- Comprension de preguntas sobre sintomas, medicacion, embarazo, enfermedades frecuentes y recomendaciones generales de salud.
- Estilo de respuesta variable segun la pregunta: desde respuestas breves (un diagnostico orientativo y derivacion a especialista) hasta respuestas extensas (explicaciones sobre patologias o alternativas farmacologicas).
- No se documenta soporte explicito de tool calling ni function calling.
- No se documenta soporte explicito de agentes ni de razonamiento multietapa.
- Capacidades multilingues limitadas al turco; no hay evidencia de buen rendimiento en castellano, ingles u otros idiomas.
- No se documenta soporte de vision, audio ni modo de pensamiento (thinking).

## Casos de uso
- Simulacion de consultas medicas en turco para investigacion academica: util para probar la calidad de respuestas ante consultas tipicas de atencion primaria y comparar con evaluadores humanos.
- Formacion y simulacion para estudiantes de medicina: el modelo puede actuar como paciente o como medico novel en escenarios de ensayo, siempre bajo supervision docente.
- Generacion de datasets sinteticos de preguntas y respuestas medicas en turco: dado su ajuste sobre un dataset QA paciente-medico, sirve para augmentar corpus de investigacion en salud digital.
- Prototipos de triaje conversacional (no clinico): para clasificar la urgencia aparente de una consulta y derivar al usuario a un profesional o a un servicio de urgencias, en entornos controlados y con disclaimer explicito.
- Evaluacion de sesgos y calidad en turco: interesante para medir sesgos de genero, edad o tipo de patologia en respuestas de IA aplicada a la salud.
- Generacion de material educativo divulgativo en turco: puede usarse como borrador de contenidos sobre sintomas comunes, siempre con revision medica previa.
- Integracion en demos de chat con interfaz de transformers o text-generation-inference (el modelo aparece con el tag endpoints_compatible) para ensayar flujos de conversacion de salud.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 18-20 GB solo para pesos (9.031.693.312 parametros a 2 bytes), mas espacio para KV cache y activaciones; en la practica se recomienda GPU de 40-80 GB para evitar problemas de memoria en contextos largos.
- VRAM estimada en cuantizacion de 8 bits (int8): en torno a 9-11 GB de pesos, manejable en tarjetas de 24 GB.
- VRAM estimada en cuantizacion de 4 bits (NF4/GPTQ/AWQ): en torno a 5-6 GB de pesos, apta para tarjetas consumer de 8-12 GB como RTX 3060 Ti, RTX 4060 Ti 16 GB o RTX 4070.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 para despliegue en produccion; RTX 4090 o RTX 3090 (24 GB) para bf16 con margen; RTX 4080 o 4070 Ti Super (16 GB) en int8; RTX 3060 12 GB o 4060 Ti 16 GB en int4.
- Opciones de despliegue: transformers (flujo recomendado por el autor), text-generation-inference (el modelo lleva el tag text-generation-inference y endpoints_compatible), vLLM (compatible con safetensors Llama-like, aunque no esta verificado por el autor), y llama.cpp/Ollama si se convierte a GGUF con herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo de la model card usa generacion greedy con max_new_tokens=512 y un penalty de repeticion de 1,02 aplicado solo al texto generado; no se reportan tiempos.

## Comparativa con modelos similares
La model card solo nombra la cadena de modelos base (Bilge-9B-base y Kervan-Bilge-9B-Instruct) y no compara con alternativas de dominio. A continuacion se resumen datos disponibles para esos dos antecesores y se marca el resto como no disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Kayrab-Bilge-9B-Doktor | 9,03B | No disponible | Turco | bilge-community-1.0 | Ajuste medico sobre Kervan-Bilge-9B-Instruct; uso solo investigacion/educacion |
| Kervan-Bilge-9B-Instruct | no disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Base de instrucciones turca de la que deriva este ajuste |
| Bilge-9B-base | no disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Modelo base desarrollado por TUBITAK BILGEM |
| Otros modelos medicos en turco del mismo tamano | no disponible | no disponible | no disponible | no disponible | No se identifican alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias
- No es un producto sanitario: la model card indica explicitamente que no sustituye consejo medico, diagnostico ni tratamiento, y que las respuestas pueden ser erroneas, incompletas o desactualizadas.
- Solo uso investigacion y educacion: cualquier uso con pacientes reales debe realizarse bajo supervision de un profesional sanitario.
- Riesgo de alucinacion alto en un dominio clinico; algunas respuestas del ejemplo de la model card (por ejemplo, "Evet, diyabet" ante una glucemia de 140) son demasiado tajantes para ser clinicamente aceptables sin analisis posterior.
- Sesgos potenciales: el dataset se compilo a partir de plataformas online de salud, por lo que puede contener sesgos de genero, edad, nivel educativo o enfoque terapeutico.
- Posibles residuos de datos personales en el corpus de entrenamiento, segun advierte la propia model card.
- Contexto largo: no se indica la longitud de contexto soportada, por lo que no se recomienda asumir ventanas >8K.
- Idioma: solo turco. El rendimiento en castellano o ingles no esta documentado.
- Licencia: bilge-community-1.0 (license other). No es una licencia abierta permisiva estandar; antes de cualquier uso comercial hay que revisar el texto en LICENSE y en el enlace de bilge.gov.tr/license. No se indica aqui si permite uso comercial derivado.
- Independencia del proyecto: el autor declara que este ajuste no ha sido desarrollado, probado ni aprobado por TUBITAK ni por TUBITAK BILGEM.
- Caveat de inferencia: aplicado el penalty de repeticion sobre el prompt, el modelo puede no terminar las respuestas; el autor recomienda prompt_ignore_length o RepetitionPenaltyLogitsProcessor equivalente para evitarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/kayrab/Kayrab-Bilge-9B-Doktor
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Modelo base de instrucciones: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Modelo Bilge-9B-base (TUBITAK BILGEM): https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
