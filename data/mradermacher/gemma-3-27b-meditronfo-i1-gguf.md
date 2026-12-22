# mradermacher/Gemma-3-27B-MeditronFO-i1-GGUF

## Resumen

Gemma-3-27B-MeditronFO-i1-GGUF es la version cuantizada en formato GGUF del modelo Gemma-3-27B-MeditronFO, un ajuste fino de Gemma 3 (27B parametros) especializado en dominio medico y clinico, desarrollado por el grupo EPFLiGHT sobre el dataset abierto "fully-open-meditron". La cuantizacion la realiza mradermacher, un conocido creador de versiones GGUF de modelos open source, empleando cuantizacion con imatrix (importance matrix) para preservar mejor la calidad en rangos bajos de bits.

El modelo base tiene 28.418.976.512 parametros (aproximadamente 28,4B) y esta orientado a tareas de salud: preguntas clinicas, razonamiento medico, comprension de literatura cientifica y asistencia sanitaria. Al ser un derivado de Gemma 3, hereda la arquitectura transformer de Google, su ventana de contexto larga y sus capacidades multimodales (la model card indica que es un modelo de vision, con ficheros mmproj en el repositorio estatico).

Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable localmente (via llama.cpp, Ollama u otros motores GGUF) para aplicaciones medicas, con un amplio abanico de cuantizaciones desde 6,8 GB (IQ1_S) hasta 23,4 GB (Q6_K), lo que permite desplegarlo desde GPUs de consumo hasta servidores. La licencia es la licencia Gemma de Google, que impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3); multimodal con vision segun la model card |
| Parametros totales | 28.418.976.512 (~28,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 3) |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (licencia de Google) |
| Formato de pesos | GGUF (cuantizado con imatrix); el modelo base en safetensors/transformers |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Gemma 3 de 27B parametros, una arquitectura transformer densa con atencion multi-cabeza y capacidades multimodales (vision). El ajuste fino se realizo por EPFLiGHT sobre el dataset "EPFLiGHT/fully-open-meditron", un corpus abierto orientado a contenido medico y clinico. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion i1-GGUF utiliza una importance matrix (imatrix) generada por mradermacher para mejorar la fidelidad de los pesos cuantizados en rangos bajos de bits (IQ1 a IQ4). El repositorio incluye el fichero imatrix (0,1 GB) para que otros usuarios puedan crear sus propias cuantizaciones. La model card senala que, al tratarse de un modelo de vision, los ficheros mmproj (si existen) se encuentran en el repositorio estatico Gemma-3-27B-MeditronFO-GGUF.

## Capacidades

- Generacion de texto en dominio medico y clinico: respuestas a preguntas de salud, explicacion de conceptos medicos, resumen de casos.
- Razonamiento medico y comprension de literatura cientifica (el dataset de entrenamiento esta orientado a contenido clinico).
- Capacidades multimodales (vision): la model card indica que es un modelo de vision; los ficheros mmproj estan en el repositorio estatico.
- Conversacion multi-turno (etiqueta "conversational" en los metadatos).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia clinica de apoyo a profesionales sanitarios: el modelo puede responder consultas sobre guias clinicas, interacciones farmacologicas y terminologia medica gracias a su ajuste fino sobre un corpus medico abierto, ejecutandose en local para cumplir requisitos de privacidad de datos de pacientes.
- Triage y clasificacion de sintomas en aplicaciones de salud digital: integrado en un backend via llama.cpp o vLLM, el modelo procesa descripciones de sintomas en ingles y genera orientaciones preliminares; su condicion de modelo local evita enviar datos sensibles a la nube.
- Resumen de historiales clinicos e informes medicos: con una ventana de contexto heredada de Gemma 3, puede condensar notas de evolucion, informes de alta o resultados de laboratorio en resumenes estructurados.
- Educacion medica y generacion de material formativo: el modelo puede explicar fisiopatologia, farmacologia y procedimientos a estudiantes, con la ventaja de poder desplegarse en infraestructura universitaria sin coste por token.
- Investigacion biomedica asistida: extraccion de entidades y relaciones desde articulos cientificos en ingles, aprovechando el entrenamiento en dominio medico para tareas de NLP clinico.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_XS (15,6 GB) o Q4_K_M (17,4 GB) permiten ejecutar el modelo en una GPU de 24 GB (RTX 4090) o en configuraciones con offload a CPU, habilitando prototipos de aplicaciones medicas en estaciones de trabajo.
- Analisis de imagenes medicas asistido (si se usa con los ficheros mmproj del repositorio estatico): la naturaleza multimodal permite incorporar imagenes en el prompt para tareas de descripcion o apoyo diagnostico preliminar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, con overhead de contexto): IQ1_S ~6,8 GB; IQ2_M ~10,2 GB; IQ3_M ~13,3 GB; IQ4_XS ~15,6 GB; Q4_K_M ~17,4 GB; Q5_K_M ~20,3 GB; Q6_K ~23,4 GB. A estas cifras hay que sumar la memoria del contexto KV cache, que crece con la longitud de contexto.
- GPU recomendadas: para Q4_K_M o superiores, GPU de 24 GB (RTX 4090, A10G, L4) o superiores (A100 40/80 GB, H100) para mayor throughput y contextos largos. Para cuantizaciones IQ2/IQ3 (9-14 GB), GPU de 16 GB (RTX 4080, RTX 4060 Ti 16GB) o 12 GB con offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M; en GPUs de 12-16 GB con cuantizaciones IQ2/IQ3 y offload parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui, y servidores compatibles con endpoints GGUF. Para el modelo base en transformers: vLLM, TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-3-27B-MeditronFO-i1-GGUF (este) | ~28,4B | no disponible | Medico/clinico | Gemma | GGUF (imatrix) |
| Gemma-3-27B (base) | ~27B | no disponible | Generalista | Gemma | safetensors, GGUF |
| Meditron (versiones previas de EPFL) | 7B / 70B | no disponible | Medico | Llama / otros | safetensors, GGUF |
| BioMistral | 7B | no disponible | Biomedico | Apache 2.0 | safetensors, GGUF |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada; la comparativa se limita a parametros, dominio y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado principalmente con literatura medica en ingles, puede reflejar sesgos de la literatura cientifica y de los datos clinicos disponibles; no se han documentado evaluaciones de sesgo en la informacion proporcionada.
- Riesgo de alucinacion: como todo LLM, puede generar informacion medica incorrecta o inventada; en un dominio clinico esto es especialmente critico y requiere supervision humana y validacion con fuentes.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles; su uso en castellano no esta garantizado y puede degradar la calidad. La longitud de contexto no se detalla en la informacion disponible.
- Restricciones de licencia: la licencia Gemma de Google impone condiciones de uso (incluidas restricciones de uso prohibido y obligaciones de atribucion); es necesario revisar los terminos antes de uso comercial.
- Caveats para produccion: las cuantizaciones IQ1/IQ2 tienen calidad degradada (la propia model card las etiqueta como "for the desperate" o "mostly desperate"); para produccion se recomienda Q4_K_M o superior. El modelo es un ajuste fino de terceros sobre Gemma 3, no un modelo oficial de Google, por lo que no cuenta con las garantias de soporte del modelo original.
- Al ser un modelo de vision, el uso multimodal requiere los ficheros mmproj del repositorio estatico; sin ellos, solo funciona la parte de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-3-27B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Gemma-3-27B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-3-27B-MeditronFO-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gemma-3-27B-MeditronFO-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
