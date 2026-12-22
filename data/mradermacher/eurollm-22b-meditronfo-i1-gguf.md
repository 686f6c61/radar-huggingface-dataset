# mradermacher/EuroLLM-22B-MeditronFO-i1-GGUF

## Resumen

EuroLLM-22B-MeditronFO-i1-GGUF es la version cuantizada en formato GGUF del modelo EPFLiGHT/EuroLLM-22B-MeditronFO, un modelo de lenguaje de 22.637 millones de parametros especializado en dominio medico y clinico. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos abiertos, en este caso con cuantizaciones ponderadas mediante fichero imatrix (sufijo i1).

El modelo base deriva de EuroLLM-22B, el modelo europeo de 22B desarrollado en el marco del proyecto EuroLLM, y ha sido ajustado sobre el dataset EPFLiGHT/fully-open-meditron, una coleccion de datos medicos completamente abierta. El resultado es un modelo orientado a tareas de salud, con licencia Apache 2.0 y pesos publicados en safetensors (modelo base) y GGUF (esta version cuantizada).

Su relevancia actual radica en que ofrece una alternativa de codigo abierto, con licencia permisiva y pesos descargables, para aplicaciones clinicas y de investigacion medica que requieren ejecucion local o en infraestructura propia sin depender de APIs propietarias. La disponibilidad de cuantizaciones desde 5,4 GB hasta 18,7 GB permite desplegarlo desde GPUs de consumo hasta servidores con aceleradores profesionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de EuroLLM-22B); detalles finos no disponibles |
| Parametros totales | 22.637.328.384 (22,6B) |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1 con imatrix) |
| Idiomas soportados | en (ingles, segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta version); safetensors en el modelo base EPFLiGHT/EuroLLM-22B-MeditronFO |

## Arquitectura y entrenamiento

El modelo base es EuroLLM-22B, un transformer decoder-only de 22.637 millones de parametros desarrollado en el proyecto EuroLLM. Sobre ese checkpoint se ha realizado un ajuste adicional (fine-tuning) con el dataset EPFLiGHT/fully-open-meditron, un corpus medico de acceso completamente abierto. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning especificas.

La version aqui descrita es una cuantizacion GGUF generada por mradermacher con el metodo i1 (imatrix), que emplea una matriz de importancia calculada sobre el modelo para mejorar la calidad de las cuantizaciones de baja precision. Se ofrecen variantes desde IQ1_S (5,4 GB) hasta Q6_K (18,7 GB), lo que permite ajustar el compromiso entre calidad y huella de memoria. El modelo base y el cuantizado comparten la misma arquitectura; la cuantizacion no altera el numero de parametros logicos, solo la precision de almacenamiento.

## Capacidades

- Generacion de texto en ingles con enfasis en terminologia medica y clinica.
- Razonamiento sobre casos clinicos, descripcion de sintomas y explicacion de conceptos de salud.
- Conversacion multi-turno (el tag "conversational" aparece en los metadatos del Hub).
- Procesamiento de documentacion medica y resumen de informes clinicos.
- Capacidad de instrucciones y respuesta a preguntas (formato conversacional).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Asistente de documentacion clinica: el modelo puede resumir y estructurar informes medicos en ingles, generando borradores que un profesional revisa antes de incorporarlos a la historia clinica. Su ajuste sobre datos medicos abiertos lo hace adecuado para tareas de extraccion y sintesis de informacion clinica.
- Formacion y simulacion de casos: en entornos academicos de medicina, el modelo puede generar escenarios de caso clinico y preguntas de evaluacion a partir de descripciones de sintomas, gracias a su entrenamiento en corpus medico.
- Chatbot de orientacion sanitaria no diagnostica: desplegado con cuantizacion Q4_K_M (13,8 GB), puede gestionar conversaciones multi-turno en ingles sobre educacion sanitaria, con las advertencias legales oportunas y sin sustituir a un profesional.
- Investigacion en procesamiento de lenguaje clinico: como checkpoint abierto con licencia Apache 2.0, sirve de base para experimentos de fine-tuning en tareas especificas (NER clinico, clasificacion de notas, etc.) sin restricciones de licencia.
- Generacion aumentada por recuperacion (RAG) sobre guias clinicas: el modelo puede integrarse en pipelines RAG donde se le pasan fragmentos de guias y literatura medica para responder preguntas con citas; su tamano de 22B ofrece capacidad de razonamiento superior a modelos de 7-8B.
- Evaluacion comparativa de modelos medicos abiertos: al estar disponible en multiples cuantizaciones GGUF, permite medir el impacto de la precision de cuantizacion en tareas clinicas dentro de un mismo modelo, algo util para estudios de eficiencia en investigacion.
- Despliegue en infraestructura sanitaria con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos de pacientes no salen de la organizacion, lo que facilita el cumplimiento de normativas de proteccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (pesos + overhead de contexto, aproximado):
  - i1-IQ1_S (5,4 GB): ~6-7 GB de VRAM.
  - i1-IQ2_M (8,1 GB): ~9-10 GB de VRAM.
  - i1-Q3_K_M (11,2 GB): ~12-13 GB de VRAM.
  - i1-Q4_K_M (13,8 GB): ~15-16 GB de VRAM (recomendada por el autor como "fast, recommended").
  - i1-Q5_K_M (16,1 GB): ~17-18 GB de VRAM.
  - i1-Q6_K (18,7 GB): ~20-21 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones altas (Q5/Q6) con contexto largo; RTX 4090 (24 GB) puede ejecutar hasta Q6_K con contexto moderado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con cuantizaciones Q4_K_M o superiores; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) con Q3_K_M o IQ4_XS; en GPUs de 12 GB con IQ2_M o IQ3_S, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (llama-cpp-python, koboldcpp). vLLM y TGI no soportan GGUF de forma nativa; para ellos se usaria el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia general, un modelo de 22B en Q4_K_M en una RTX 4090 suele generar del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para esta version concreta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, se puede comparar con:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EuroLLM-22B-MeditronFO-i1-GGUF (este) | 22,6B | no disponible | Apache 2.0 | GGUF | Especializado en dominio medico, ingles |
| EPFLiGHT/EuroLLM-22B-MeditronFO (base) | 22,6B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Otros modelos medicos abiertos (p. ej. Meditron, BioMistral) | variable | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion proporcionada resultados de benchmarks que permitan una comparativa cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado sobre datos medicos abiertos, puede heredar sesgos de las fuentes (poblaciones, terminologia, practicas clinicas de determinados paises).
- Riesgo de alucinacion: presente, como en cualquier LLM; en dominio medico el riesgo es especialmente critico, ya que puede generar afirmaciones clinicas plausibles pero incorrectas. No debe usarse como fuente de decision clinica sin supervision profesional.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; no se garantiza calidad en castellano ni en otros idiomas. La longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en aplicaciones medicas puede estar sujeto a normativas sectoriales (MDR en la UE, FDA en EE. UU.) ajenas a la licencia del modelo.
- Caveats para produccion: las cuantizaciones por debajo de Q3_K_M degradan notablemente la calidad (el propio autor las etiqueta como "lower quality" o "very low quality"); para produccion se recomienda Q4_K_M o superior. La fecha de creacion del repositorio (2026-12-21) y la ausencia de benchmarks publicados aconsejan validar el modelo en la tarea concreta antes de desplegarlo. El repo ocupa 245,3 GB por incluir todas las variantes; descargar solo el fichero GGUF necesario.

## Enlaces

- Repositorio Hugging Face (esta version cuantizada): https://huggingface.co/mradermacher/EuroLLM-22B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/EuroLLM-22B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones estaticas (sin imatrix): https://huggingface.co/mradermacher/EuroLLM-22B-MeditronFO-GGUF
- Pagina de overview del autor: https://hf.tst.eu/model#EuroLLM-22B-MeditronFO-i1-GGUF
- FAQ y peticiones de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor de la cuantizacion: https://www.nethype.de/
