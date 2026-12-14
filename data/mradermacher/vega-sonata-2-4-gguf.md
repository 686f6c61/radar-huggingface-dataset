# mradermacher/vega-sonata-2.4-GGUF

## Resumen

Vega Sonata 2.4 es un modelo de lenguaje de aproximadamente 8.950 millones de parametros desarrollado por aiqlick-ab, disenado especificamente para tareas de recursos humanos y reclutamiento. Esta ficha cubre la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo esta afinado para uso como agente conversacional con capacidad de tool calling y razonamiento multi-paso, orientado a flujos de seleccion de personal.

El modelo base fue entrenado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo que optimiza directamente sobre recompensas, lo que sugiere un enfasis en comportamientos de agente y seguimiento de instrucciones. Soporta dos idiomas: sueco (sv) e ingles (en), lo que lo hace particularmente util para el mercado laboral nordico. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

La relevancia de esta publicacion radica en su especializacion vertical: frente a modelos generalistas, Vega Sonata 2.4 incorpora en sus etiquetas capacidades de agente, tool-use y razonamiento aplicadas al dominio de reclutamiento, un nicho donde la precision en la extraccion de datos de candidatos y la coherencia conversacional son criticas. El repositorio GGUF incluye 13 cuantizaciones estaticas mas dos ficheros mmproj para funcionalidad multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado por mradermacher); pesos originales en transformers/safetensors en el repo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (aiqlick-ab/vega-sonata-2.4) mas alla de que es un transformer de ~8,95 mil millones de parametros. Los metadatos de la model card indican que el modelo fue entrenado con GRPO, un algoritmo de aprendizaje por refuerzo que, a diferencia de RLHF clasico con modelos de recompensa separados, calcula ventajas relativas dentro de grupos de respuestas generadas para la misma prompt. Esto es coherente con las etiquetas de "agent", "tool-use" y "reasoning", que sugieren un entrenamiento orientado a comportamiento agentico y uso de herramientas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de SFT previas al GRPO. La presencia de ficheros mmproj en las cuantizaciones indica que el modelo base tiene capacidad multimodal (probablemente vision), aunque la model card no detalla la arquitectura del encoder visual. El proceso de cuantizacion fue realizado por mradermacher con quantize_version 2 y output_tensor_quantised 1, generando cuantizaciones estaticas (sin imatrix), lo que significa que no hay versiones ponderadas disponibles por el momento.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento multi-paso orientado a tareas de agente.
- Tool calling / function calling para integracion con sistemas externos.
- Capacidad multimodal: los ficheros mmproj permiten procesar entradas visuales (imagenes) junto con texto.
- Capacidades de agente para flujos de reclutamiento: extraccion de datos de candidatos, evaluacion de CVs y gestion de conversaciones de seleccion.
- Entrenamiento con GRPO que favorece el seguimiento de instrucciones complejas y la coherencia en tareas de razonamiento.
- Soporte de decodificacion y generacion en contexto conversacional multi-turno (segun la etiqueta "conversational").

## Casos de uso

- Triaje automatizado de candidaturas: el modelo puede procesar descripciones de puesto y CVs en sueco o ingles, extraer requisitos y puntuar candidatos mediante tool calling a una base de datos de applicant tracking system (ATS), aprovechando su entrenamiento especifico en reclutamiento.
- Entrevistas preliminares conversacionales: gracias a su capacidad de mantener dialogos multi-turno y su especializacion en RRHH, puede conducir cribados iniciales por chat, formulando preguntas de seguimiento y registrando respuestas estructuradas.
- Extraccion estructurada de datos de CVs: el modelo puede convertir texto libre de curriculos en JSON estructurado (experiencia, formacion, habilidades) mediante function calling, facilitando la ingestion en pipelines de RRHH.
- Asistente de redaccion de ofertas de empleo: generacion y adaptacion de descripciones de puesto en sueco e ingles, con tono consistente y cumplimiento de plantillas corporativas.
- Analisis de transcripciones de entrevistas: procesamiento de texto de entrevistas para identificar competencias, senales de alerta y resumen ejecutivo del candidato, usando razonamiento multi-paso.
- Chatbot de atencion a candidatos: respuesta a preguntas frecuentes sobre procesos de seleccion, estados de candidatura y politicas de la empresa, con contexto conversacional persistente.
- Evaluacion comparativa de candidatos: el modelo puede razonar sobre multiples perfiles y generar informes comparativos justificados, apoyandose en su capacidad de agente para consultar datos externos via herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,0 GB; Q4_K_M ~5,8 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB (mas overhead de contexto KV cache, tipicamente 1-4 GB adicionales segun longitud de contexto).
- GPU recomendadas: para cuantizaciones Q4-Q5, una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB es suficiente; para Q8_0, una RTX 4070 Ti Super o RTX 4080 de 16 GB; para f16, una RTX 4090 de 24 GB o A100/H100.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas usando Q4_K_M o inferiores. Las cuantizaciones Q2_K y Q3_K_S caben en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI (endpoints_compatible segun los tags). Para los pesos originales, vLLM o TGI con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa para un modelo de ~9B en Q4_K_M sobre una RTX 4090, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|---|
| Vega Sonata 2.4 (esta ficha) | ~8,95B | no disponible | sv, en | Apache 2.0 | GGUF, safetensors | RRHH / reclutamiento, agente |
| Llama 3.1 8B | 8,03B | 128K | multilingue | Llama 3.1 Community | GGUF, safetensors | Generalista |
| Qwen 2.5 7B | 7,62B | 128K | multilingue (incl. sv limitado) | Apache 2.0 | GGUF, safetensors | Generalista, codigo, matematicas |
| Mistral 7B v0.3 | 7,24B | 32K | en, fr, de, es, it | Apache 2.0 | GGUF, safetensors | Generalista |

La ventaja diferencial de Vega Sonata 2.4 es su especializacion en reclutamiento y su soporte nativo de sueco, un idioma con cobertura limitada en modelos generalistas. Frente a Llama 3.1 8B y Qwen 2.5 7B, ofrece menor contexto documentado (no disponible) pero mayor alineacion con tareas de RRHH y tool-use agentico. La licencia Apache 2.0 es mas permisiva que la de Llama 3.1.

## Limitaciones y advertencias

- Sesgos conocidos: al estar especializado en reclutamiento, puede heredar sesgos de los datos de seleccion de personal (genero, edad, origen etnico) si el dataset de entrenamiento no fue cuidadosamente curado. No se documenta mitigacion de sesgos en la informacion disponible.
- Riesgo de alucinacion: como todo LLM de ~9B, puede inventar datos de candidatos, experiencias o requisitos legales. En un dominio regulado como RRHH, requiere validacion humana y verificacion contra fuentes.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar el procesamiento de CVs o transcripciones largas. Se recomienda probar empiricamente antes de desplegar en produccion.
- Limitaciones de idioma: solo sueco e ingles. No soporta castellano de forma nativa, por lo que su uso en Espana requeriria evaluacion previa o fine-tuning.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion sin royalties, pero se debe conservar el aviso de licencia y atribucion.
- Caveat de cuantizacion: las cuantizaciones son estaticas (sin imatrix); las versiones Q2_K y Q3_K_M pueden degradar notablemente la calidad. Se recomienda Q4_K_M o superior para produccion.
- Capacidad multimodal no documentada en detalle: los ficheros mmproj existen, pero no se especifica el tipo de encoder visual ni su rendimiento.
- Fecha de creacion futura (2026-12-11) en los metadatos del Hub, lo que puede indicar un error de timestamp o una publicacion programada; verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vega-sonata-2.4-GGUF
- Modelo base: https://huggingface.co/aiqlick-ab/vega-sonata-2.4
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#vega-sonata-2.4-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH (empresa del cuantizador): https://www.nethype.de/
