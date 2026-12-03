# mradermacher/Turkish-Gemma-9b-Doktor-i1-GGUF

## Resumen

Turkish-Gemma-9b-Doktor-i1-GGUF es una coleccion de cuantizaciones GGUF del modelo kayrab/Turkish-Gemma-9b-Doktor, un ajuste fino de Gemma de 9.241.705.984 parametros orientado a preguntas y respuestas medicas en turco. El modelo original parte de la familia Gemma de Google y ha sido especializado mediante fine-tuning supervisado (con Unsloth, segun las etiquetas) sobre el dataset kayrab/patient-doctor-qa-tr-297929, un corpus de pares pregunta-respuesta entre paciente y medico en turco. El encargado de las cuantizaciones es mradermacher, un autor habitual de conversiones GGUF en Hugging Face.

El interes de esta publicacion es doble: por un lado, ofrece el modelo medico turco en formatos ligeros (desde 2,5 GB en IQ1_S hasta 7,7 GB en Q6_K) que permiten su ejecucion en hardware de consumo mediante llama.cpp y derivados; por otro, emplea cuantizaciones con imatrix (importancia matricial) calculadas especificamente para este modelo, lo que en teoria preserva mejor la calidad en tasas de compresion agresivas que las cuantizaciones estaticas.

La relevancia actual radica en la escasez de modelos medicos especializados en turco y en la posibilidad de desplegarlos localmente en entornos con requisitos de privacidad (datos de salud), sin depender de APIs externas. No obstante, se trata de un modelo de 9B con licencia Gemma y capacidades limitadas al dominio y al idioma para el que fue ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, mas fichero imatrix |
| Idiomas soportados | turco (tr) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma de Google (transformer decoder-only), con 9.241.705.984 parametros totales segun los safetensors del modelo base. El ajuste fino se realizo sobre kayrab/Turkish-Gemma-9b-Doktor, que a su vez deriva de un Gemma de 9B adaptado al turco y posteriormente especializado en dominio medico mediante el dataset kayrab/patient-doctor-qa-tr-297929 (pares pregunta-respuesta paciente-medico en turco). Las etiquetas indican el uso de Unsloth para el entrenamiento, una herramienta habitual para fine-tuning eficiente en memoria.

La publicacion que nos ocupa no entrena el modelo, sino que genera cuantizaciones GGUF con pesos de importancia (imatrix) calculados sobre el propio modelo, lo que permite obtener versiones de menor precision con perdida de calidad controlada. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuesta a preguntas en turco, con especializacion en el dominio medico (sintomas, consultas de pacientes, orientacion sanitaria basica).
- Formato conversacional (etiqueta conversational), adecuado para dialogos multi-turno.
- Respuesta a preguntas de tipo question-answering segun el pipeline declarado.
- Capacidades multilingues limitadas: el modelo esta ajustado y etiquetado exclusivamente para turco.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo thinking.
- Capacidades de codigo y matematicas: no disponibles de forma especifica (heredadas del Gemma base, sin garantia tras el ajuste medico).

## Casos de uso

- Triaje y orientacion sanitaria preliminar en turco: el modelo puede mantener conversaciones multi-turno con un paciente para recoger sintomas y ofrecer orientacion general, aprovechando su ajuste sobre pares paciente-medico.
- Asistente de consulta para profesionales sanitarios turcoparlantes: como apoyo a la redaccion de historiales o resumen de sintomas, siempre con supervision humana y sin sustituir el criterio clinico.
- Despliegue local con privacidad de datos de salud: las cuantizaciones Q4_K_M (5,9 GB) o Q5_K_M (6,7 GB) permiten ejecutar el modelo en una GPU de consumo o incluso en CPU, evitando enviar datos de pacientes a servicios en la nube.
- Educacion y formacion medica en turco: generacion de preguntas de simulacion paciente-medico o explicaciones de conceptos basicos para estudiantes, usando las variantes IQ3/IQ4 para entornos con recursos limitados.
- Investigacion en NLP medico turco: como linea base cuantizada para experimentos de evaluacion de calidad en QA clinico, comparando el efecto de distintas cuantizaciones sobre la fidelidad de las respuestas.
- Chatbot de informacion sanitaria para portales o apps: integracion en aplicaciones moviles o de escritorio mediante llama.cpp u Ollama, con la variante Q4_K_S (5,6 GB) como compromiso tamano/velocidad/calidad.
- Prototipado rapido en hardware modesto: la variante IQ2_M (3,5 GB) permite pruebas iniciales en equipos con poca VRAM antes de escalar a cuantizaciones mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, incluyendo overhead de contexto): IQ1_S ~2,5-3 GB; IQ2_M ~3,5-4 GB; IQ3_M ~4,6-5,5 GB; Q4_K_M ~5,9-7 GB; Q5_K_M ~6,7-8 GB; Q6_K ~7,7-9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para las cuantizaciones mayores con contexto amplio; A100/H100 no son necesarias para un modelo de 9B.
- Cabe en GPU de consumo: si. Las variantes Q4_K_M y Q5_K_M caben en GPUs de 8-12 GB; las variantes IQ2/IQ3 caben incluso en 4-6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Turkish-Gemma-9b-Doktor-i1-GGUF | 9,24 B | no disponible | turco | Gemma | GGUF (i1) |
| Turkish-Gemma-9b-Doktor-GGUF (quants estaticos de mradermacher) | 9,24 B | no disponible | turco | Gemma | GGUF (estatico) |
| kayrab/Turkish-Gemma-9b-Doktor (modelo base) | 9,24 B | no disponible | turco | Gemma | safetensors |
| Gemma 9B base (sin ajuste medico) | ~9 B | no disponible | multilingue | Gemma | safetensors, GGUF |

La comparativa con otros modelos medicos en turco no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en dominio medico: no debe usarse como sustituto de diagnostico o consejo medico profesional; las respuestas pueden ser inexactas o peligrosas si se toman como indicacion clinica.
- Riesgo de alucinacion inherente a los modelos de lenguaje, potencialmente agravado en un dominio de alta responsabilidad como la salud.
- Idioma limitado al turco: el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Longitud de contexto no documentada: no se puede planificar un uso con documentos largos sin verificacion previa.
- Licencia Gemma: existen restricciones de uso comercial y condiciones de la licencia de Google; es necesario revisar los terminos antes de un despliegue en produccion.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la calidad; el propio autor las etiqueta como "for the desperate" o "mostly desperate".
- No se documentan sesgos especificos, pero el dataset de entrenamiento (pares paciente-medico en turco) puede introducir sesgos de dominio, demograficos o de estilo.
- No hay garantia de soporte de tool calling ni de comportamiento agentico; no debe asumirse en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mradermacher/Turkish-Gemma-9b-Doktor-i1-GGUF
- Modelo base: https://huggingface.co/kayrab/Turkish-Gemma-9b-Doktor
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Turkish-Gemma-9b-Doktor-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Turkish-Gemma-9b-Doktor-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
