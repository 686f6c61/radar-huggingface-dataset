# mradermacher/Turkish-Gemma-9b-Doktor-GGUF

## Resumen

Turkish-Gemma-9b-Doktor-GGUF es la version cuantizada en formato GGUF del modelo kayrab/Turkish-Gemma-9b-Doktor, un ajuste fino de Gemma 9B orientado a dominios medicos y en turco. Lo publica mradermacher, un conocido generador de cuantizaciones de la comunidad, y su proposito es facilitar el despliegue local del modelo original en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo resuelve el problema de ejecutar un asistente medico conversacional en turco sin depender de infraestructura de GPU de gran escala.

El modelo base parte de la familia Gemma (9.241.705.984 parametros segun los pesos en safetensors) y fue ajustado por kayrab sobre el dataset kayrab/patient-doctor-qa-tr-297929, un corpus de pares pregunta-respuesta entre paciente y medico en turco. La tarea declarada en el pipeline es question-answering y el unico idioma soportado es el turco (tr). Esta version GGUF incluye un abanico de cuantizaciones desde Q2_K (3,9 GB) hasta f16 (18,6 GB), lo que permite elegir el equilibrio entre calidad y requisitos de memoria.

Su relevancia practica es doble: por un lado, demuestra el flujo tipico de adaptacion de un modelo abierto a un dominio especializado (medicina) y un idioma concreto (turco); por otro, al estar disponible en GGUF, baja la barrera de entrada para probar y desplegar el modelo en portatiles y estaciones de trabajo sin GPU dedicada de gama alta. El repo ocupa 83,5 GB porque agrupa todas las variantes de cuantizacion, no porque el modelo en si sea de ese tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma), ajustado con Unsloth |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Turco (tr) |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | GGUF (transformers como libreria declarada; cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma con aproximadamente 9.240 millones de parametros, ajustado por kayrab mediante Unsloth (segun las etiquetas de la model card) sobre el dataset kayrab/patient-doctor-qa-tr-297929. Este dataset contiene pares de pregunta-respuesta en formato paciente-medico en turco, lo que orienta el ajuste hacia un comportamiento conversacional de consulta medica. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La contribucion de mradermacher es exclusivamente de cuantizacion: convierte los pesos del modelo original a formato GGUF con cuantizaciones estaticas (no imatrix en este repo; las versiones ponderadas estan en un repo separado, Turkish-Gemma-9b-Doktor-i1-GGUF). Las etiquetas internas de la model card indican quantize_version 2, output_tensor_quantised 1 y convert_type hf, es decir, una conversion desde pesos Hugging Face con cuantizacion de tensores de salida. No se documentan innovaciones arquitectonicas adicionales ni tecnicas de decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en turco, orientada a interacciones de tipo paciente-medico.
- Respuesta a preguntas (question-answering) sobre tematica medica en turco.
- Formato conversacional (etiqueta conversational en los metadatos), apto para dialogos multi-turno.
- Especializacion de dominio: el ajuste fino se centra en vocabulario y patrones de consulta medica, no en conocimiento general amplio.
- Capacidades multilingues: limitadas al turco segun los metadatos (idiomas: tr).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de triaje preliminar en turco: el modelo puede gestionar dialogos de pregunta-respuesta con pacientes para recoger sintomas y orientar hacia un especialista, aprovechando su ajuste sobre pares paciente-medico. Requiere supervision profesional y no debe sustituir el diagnostico clinico.
- Chatbot de informacion sanitaria para portales turcos: integrado en una web o app, responde dudas frecuentes sobre sintomas, medicacion o cuidados basicos en turco, con la ventaja de ejecutarse en local mediante GGUF y evitar enviar datos de salud a terceros.
- Generacion de material educativo medico: a partir de preguntas de estudiantes, el modelo produce explicaciones en turco sobre conceptos clinicos, util para academias o facultades de medicina que quieran un asistente interno.
- Prototipado rapido en investigacion: al disponer de cuantizaciones desde 3,9 GB, un investigador puede desplegar el modelo en un portatil con llama.cpp u Ollama para evaluar su comportamiento en tareas de QA medica sin infraestructura cloud.
- Soporte a personal de enfermeria: como herramienta de consulta interna que responde dudas sobre protocolos o terminologia en turco, reduciendo el tiempo de busqueda en manuales.
- Filtrado y clasificacion de consultas medicas: el modelo puede reformular o resumir preguntas de pacientes antes de pasarlas a un sistema de tickets, aprovechando su familiaridad con el formato pregunta-respuesta del dominio.
- Despliegue en entornos con requisitos de privacidad: al ser GGUF y ejecutable offline, encaja en clinicas u organizaciones que no pueden enviar datos de pacientes a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (3,9 GB): en torno a 5-6 GB de VRAM o ejecutable en CPU con 8 GB de RAM.
  - Q4_K_M (5,9 GB): en torno a 7-8 GB de VRAM, comodo en GPUs de 8 GB.
  - Q6_K (7,7 GB): en torno a 9-10 GB de VRAM.
  - Q8_0 (9,9 GB): en torno a 11-12 GB de VRAM.
  - f16 (18,6 GB): requiere 20 GB o mas de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para f16 y contextos largos. Las cuantizaciones Q4 caben en GPUs consumer de 8 GB.
- Cabe en GPU consumer: si, con las cuantizaciones Q2_K a Q5_K_M en tarjetas de 8-12 GB; Q6_K y Q8_0 en tarjetas de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo original en transformers, vLLM o TGI con los pesos safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio / idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Turkish-Gemma-9b-Doktor-GGUF | 9,24 B | no disponible | Medico, turco | Gemma | GGUF |
| kayrab/Turkish-Gemma-9b-Doktor | 9,24 B | no disponible | Medico, turco | Gemma | safetensors |
| mradermacher/Turkish-Gemma-9b-Doktor-i1-GGUF | 9,24 B | no disponible | Medico, turco | Gemma | GGUF (imatrix) |
| Gemma 9B base | ~9 B | no disponible | General, multilingue | Gemma | safetensors / GGUF |

La comparativa se limita a variantes del mismo modelo porque la informacion proporcionada no incluye datos de rendimiento frente a otros modelos medicos en turco. Frente al modelo original, la version GGUF ofrece menor huella de memoria a costa de perdida de precision en las cuantizaciones bajas; frente a las versiones i1 (imatrix), las estaticas de este repo suelen tener peor perplejidad a igual tamano, segun las notas del propio autor.

## Limitaciones y advertencias

- Uso medico: es un modelo ajustado sobre pares pregunta-respuesta, no un sistema clinico validado. No debe usarse para diagnostico, prescripcion ni decisiones terapeuticas sin supervision de profesionales sanitarios.
- Riesgo de alucinacion: alto en un dominio donde las respuestas incorrectas pueden causar dano; los datos de entrenamiento no garantizan precision factual.
- Idioma: solo turco segun los metadatos; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto: la longitud de contexto no se especifica en la informacion disponible, lo que impide planificar conversaciones largas con garantias.
- Cuantizaciones bajas: Q2_K y Q3_K_S degradan notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para uso general y Q6_K o Q8_0 cuando la precision importa.
- Licencia: licencia Gemma, con terminos de uso que incluyen restricciones de uso aceptable; conviene revisar el texto completo antes de un despliegue comercial.
- Sesgos: no documentados en la informacion disponible; al derivar de Gemma y de un dataset medico concreto, puede heredar sesgos de ambos.
- Repo de gran tamano: 83,5 GB en total; descargar solo el archivo de cuantizacion necesario, no el repo completo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la evaluacion debe hacerse con pruebas propias en el caso de uso concreto.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Turkish-Gemma-9b-Doktor-GGUF
- Modelo base: https://huggingface.co/kayrab/Turkish-Gemma-9b-Doktor
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Turkish-Gemma-9b-Doktor-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/kayrab/patient-doctor-qa-tr-297929
- Pagina de descargas del autor: https://hf.tst.eu/model#Turkish-Gemma-9b-Doktor-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
