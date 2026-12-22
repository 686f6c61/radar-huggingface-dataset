# mradermacher/Gemma-3-27B-MeditronFO-GGUF

## Resumen

Gemma-3-27B-MeditronFO-GGUF es la coleccion de cuantizaciones GGUF realizadas por mradermacher sobre el modelo EPFLiGHT/Gemma-3-27B-MeditronFO, un modelo afinado para el dominio medico y clinico a partir de la base Gemma 3 de 27B de Google. El modelo original ha sido desarrollado por EPFLiGHT y entrenado sobre el dataset EPFLiGHT/fully-open-meditron, orientado a tareas sanitarias de acceso abierto. Esta version GGUF esta pensada para su despliegue en local con llama.cpp, Ollama y herramientas compatibles, sin necesidad de GPUs de datacenter.

El modelo cuenta con 28.418.976.512 parametros en pesos completos (aproximadamente 28,4B) y esta etiquetado como conversacional, compatible con endpoints y con soporte multimodal implicito, dado que el repositorio incluye ficheros mmproj. Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable en hardware de consumo para asistencia clinica, extraccion de informacion medica y razonamiento sobre literatura cientifica, con cuantizaciones que van desde 11,1 GB (Q2_K) hasta 30,3 GB (Q8_0).

La ficha se centra en la version cuantizada GGUF; los detalles de entrenamiento y arquitectura del modelo base no estan documentados en la informacion disponible y se indican como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Gemma 3) |
| Parametros totales | 28.418.976.512 (~28,4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EPFLiGHT/Gemma-3-27B-MeditronFO. Por el nombre y los metadatos se infiere que deriva de Gemma 3 de 27B, pero no se especifican numero de capas, dimensiones de atencion, tipo de atencion ni mecanismos de decodificacion especulativa. Tampoco se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF, DPO o instruccion supervisada.

El dataset declarado es EPFLiGHT/fully-open-meditron, orientado a contenido medico y clinico de acceso abierto, lo que sugiere un ajuste especifico para terminologia sanitaria, razonamiento clinico y preguntas de dominio medico. El proceso de cuantizacion realizado por mradermacher emplea cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y ofrece tambien variantes con imatrix en el repositorio hermano Gemma-3-27B-MeditronFO-i1-GGUF, que suelen preservar mejor la perplejidad a igualdad de tamano. La presencia de ficheros mmproj indica que el modelo conserva capacidad multimodal (vision) en el formato GGUF.

## Capacidades

- Generacion de texto en ingles con orientacion al dominio medico y clinico.
- Razonamiento clinico y respuesta a preguntas de salud, segun el ajuste sobre el dataset fully-open-meditron.
- Capacidad multimodal (vision) mediante los ficheros mmproj-Q8_0 y mmproj-f16 incluidos en el repositorio.
- Uso conversacional multi-turno, etiquetado como conversational en los metadatos.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a profesionales sanitarios en consulta: el modelo puede responder preguntas sobre terminologia clinica, interacciones farmacologicas y guias de practica en ingles, ejecutandose en local con cuantizaciones Q4_K_M o Q5_K_M para preservar confidencialidad de datos de pacientes.
- Triage y clasificacion de sintomas en aplicaciones de salud digital: integrado via llama.cpp u Ollama, permite generar respuestas estructuradas a partir de descripciones de sintomas en ingles, con la ventaja de no enviar datos a servicios en la nube.
- Extraccion de informacion de literatura medica: con cuantizaciones Q6_K o Q8_0 se puede procesar articulos y resumenes para extraer entidades clinicas, dosis y resultados, siempre con revision humana.
- Educacion medica y simulacion de casos: el modelo puede generar escenarios clinicos y explicaciones didacticas en ingles para estudiantes, aprovechando su ajuste sobre datos medicos abiertos.
- Analisis de imagenes medicas asistido: gracias a los ficheros mmproj, puede combinarse con llama.cpp multimodal para describir o interpretar imagenes acompanadas de texto, como apoyo preliminar y nunca como diagnostico autonomo.
- Generacion de codigo para pipelines de datos clinicos: aunque no esta confirmado el soporte de tool calling, el modelo base Gemma 3 tiene capacidad de codigo; en este ajuste medico conviene validar su rendimiento en tareas de programacion antes de usarlo en produccion.
- Chatbot de informacion sanitaria para pacientes: desplegado con Ollama en estaciones de trabajo con GPU consumer, puede ofrecer respuestas informativas en ingles con avisos de no sustituir consejo medico profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~11,1 GB; Q3_K_S ~12,9 GB; Q3_K_M ~14,1 GB; Q3_K_L ~15,2 GB; IQ4_XS ~15,7 GB; Q4_K_S ~16,6 GB; Q4_K_M ~17,4 GB; Q5_K_S ~19,8 GB; Q5_K_M ~20,3 GB; Q6_K ~23,4 GB; Q8_0 ~30,3 GB. A estas cifras hay que sumar el overhead de contexto KV y, si se usa vision, los ~0,1 GB de los ficheros mmproj.
- GPU recomendadas: para Q8_0 o Q6_K se recomienda A100 40GB, H100 o RTX 4090 24GB (Q6_K cabe ajustado); para Q4_K_M y Q5_K_M, RTX 4090 24GB o RTX 3090 24GB; para cuantizaciones Q3 y Q2, GPUs de 16GB como RTX 4080 o 4060 Ti 16GB.
- Cabe en GPU consumer: si, en RTX 4090/3090 con Q4_K_M, Q5_K_M y hasta Q6_K; en GPUs de 16GB con Q3_K_M o IQ4_XS; en GPUs de 12GB solo con Q2_K o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; para el modelo base en safetensors, vLLM o TGI si se dispone de hardware adecuado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-3-27B-MeditronFO-GGUF (este) | ~28,4B | no disponible | Medico/clinico en ingles | gemma | GGUF |
| Gemma-3-27B-it (base oficial) | ~27B | no disponible en esta ficha | Generalista multilingue | gemma | safetensors, GGUF |
| Meditron original (EPFL) | 7B/70B segun version | no disponible | Medico en ingles | no disponible | safetensors, GGUF |
| BioMistral-7B | ~7B | no disponible | Biomedico | Apache 2.0 (segun version) | safetensors, GGUF |

La comparativa se limita a modelos de dominio medico o derivados de Gemma 3; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en contenido clinico: cualquier salida debe ser revisada por profesionales sanitarios antes de usarse en decisiones medicas.
- No debe emplearse como herramienta de diagnostico autonomo ni como sustituto de juicio clinico.
- La licencia gemma impone condiciones de uso especificas de Google que deben revisarse antes de un despliegue comercial; no es una licencia permisiva tipo Apache o MIT.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) degradan notablemente la calidad; para uso clinico se recomienda Q5_K_M o superior, o las variantes imatrix del repositorio i1-GGUF.
- No se documentan sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad en la informacion disponible.
- El modelo base y el proceso de ajuste no estan documentados en detalle, lo que dificulta auditar su comportamiento en casos limite.
- La longitud de contexto no esta especificada; conviene verificar la configuracion de llama.cpp antes de asumir ventanas largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gemma-3-27B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Gemma-3-27B-MeditronFO
- Dataset: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Gemma-3-27B-MeditronFO-i1-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Gemma-3-27B-MeditronFO-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
