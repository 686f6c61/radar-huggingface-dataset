# mradermacher/insight-2-35b-GGUF

## Resumen

insight-2-35b-GGUF es la distribucion cuantizada en formato GGUF del modelo kantesti/insight-2-35b, un modelo de lenguaje de 35.000 millones de parametros especializado en interpretacion de analisis de sangre e informes de laboratorio clinico. Lo publica mradermacher, un cuantizador conocido de la comunidad open source, a partir del modelo base de kantesti, que a su vez parece derivar de un ajuste fino con LoRA (mediante Unsloth) sobre un modelo de 35B no identificado en la informacion disponible.

El modelo esta orientado a un caso de uso muy concreto: recibir datos de analiticas clinicas (en texto o en formato estructurado) y generar explicaciones educativas, resumenes o salidas JSON en 40 idiomas. Su relevancia actual radica en que cubre una demanda creciente de herramientas de salud digital que necesitan modelos ligeros, desplegables en local por motivos de privacidad de datos clinicos, y con licencia permisiva Apache 2.0.

La ficha se centra en la version GGUF, que incluye cuantizaciones desde Q2_K (13,4 GB) hasta Q8_0 (37,9 GB), ademas de ficheros mmproj para un componente multimodal, lo que sugiere capacidad de procesar imagenes de informes de laboratorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles concretos no disponibles) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | 40 idiomas: ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, ms, nb, nl, pl, pt, ro, ru, sk, sl, sr, sv, th, tr, uk, ur, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un transformer de 35B. La model card del cuantizador indica que el modelo original kantesti/insight-2-35b fue entrenado con LoRA sobre un modelo base no especificado, usando Unsloth como framework de ajuste fino. El dataset de entrenamiento es kantesti/insight-2-lab-reports, orientado a informes de laboratorio clinico.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La presencia de ficheros mmproj (multi-modal supplement) en la distribucion GGUF indica que el modelo base incorpora un componente de vision, presumiblemente para procesar imagenes de analiticas o informes escaneados, aunque no se detalla que codificador visual utiliza. Tampoco se especifica si emplea tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en 40 idiomas, con enfasis en terminologia medica y clinica.
- Interpretacion y explicacion de analisis de sangre e informes de laboratorio.
- Salida estructurada en JSON, adecuada para integracion en pipelines de datos clinicos.
- Capacidad multimodal (procesamiento de imagenes) segun los ficheros mmproj incluidos, presumiblemente para leer informes escaneados.
- Enfoque educativo: el modelo esta etiquetado como "education", lo que sugiere que sus respuestas buscan ser comprensibles para pacientes no expertos.
- Soporte conversacional (etiqueta "conversational" y "endpoints_compatible").
- No se ha confirmado soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Explicacion de analiticas a pacientes: el modelo recibe los valores de un hemograma o perfil lipidico y genera una explicacion en lenguaje llano en el idioma del paciente, aprovechando su cobertura de 40 idiomas y su enfoque educativo.
- Generacion de resumenes clinicos estructurados: a partir de un informe de laboratorio en texto, el modelo produce un JSON con valores fuera de rango, posibles interpretaciones y recomendaciones de seguimiento, facilitando la integracion en historiales electronicos.
- Triaje preliminar en atencion primaria: el modelo puede clasificar resultados anormales y sugerir si requieren revision medica urgente, siempre como herramienta de apoyo y no como diagnostico.
- Digitalizacion de informes escaneados: gracias al componente multimodal (mmproj), el modelo puede procesar imagenes de analiticas impresas y extraer los valores relevantes en formato estructurado.
- Educacion sanitaria multilingue: hospitales y clinicas con poblacion migrante pueden usar el modelo para traducir y explicar resultados en arabe, urdu, hindi, chino, etc., reduciendo la dependencia de interpretes.
- Investigacion epidemiologica: procesamiento masivo de informes de laboratorio para extraer patrones agregados, con la ventaja de que el modelo puede desplegarse en local para cumplir con normativas de proteccion de datos clinicos.
- Chatbot de orientacion preconsulta: un asistente que recibe los sintomas y analiticas del usuario y genera preguntas orientativas para la consulta medica, con salida en JSON para integrarse en aplicaciones moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K (13,4 GB): ~14-16 GB de VRAM.
  - Q3_K_M (17,3 GB): ~18-20 GB de VRAM.
  - Q4_K_M (21,8 GB): ~23-25 GB de VRAM, cuantizacion recomendada por el autor.
  - Q5_K_M (25,5 GB): ~27-29 GB de VRAM.
  - Q6_K (29,3 GB): ~31-33 GB de VRAM.
  - Q8_0 (37,9 GB): ~40-42 GB de VRAM.
  - Componente multimodal mmproj: 0,7 GB (Q8_0) o 1,0 GB (f16) adicionales.
- GPU recomendadas:
  - Consumer: RTX 4090 (24 GB) puede ejecutar Q4_K_S (20,5 GB) con contexto moderado; RTX 3090 (24 GB) similar. Para Q5 o superiores se requiere mas VRAM o descarga parcial a CPU.
  - Profesional: A100 40 GB o H100 80 GB ejecutan Q6_K y Q8_0 con holgura; A6000 (48 GB) permite Q8_0.
  - Multi-GPU: configuraciones de 2x RTX 4090 (48 GB) permiten Q8_0.
- Cabe en consumer GPU: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con Q2_K o descarga parcial.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF como llama-cpp-python. El modelo base (no cuantizado) puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput: no disponibles. Como referencia orientativa, un modelo de 35B en Q4_K_M sobre RTX 4090 suele generar entre 10 y 20 tokens por segundo, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| insight-2-35b-GGUF | 35B | no disponible | Analisis clinicos, 40 idiomas | Apache 2.0 | GGUF |
| Meditron-70B | 70B | 4K (tipico) | Medicina general | Llama 2 (uso restringido) | safetensors, GGUF |
| BioMistral-7B | 7B | 4K | Biomedicina | Apache 2.0 | safetensors, GGUF |
| Med42-70B | 70B | 8K | Medicina general | Llama 2 (uso restringido) | safetensors |

La comparativa es aproximada: no se dispone de datos de rendimiento de insight-2-35b frente a estos modelos. La principal diferencia es su especializacion en informes de laboratorio y su soporte de 40 idiomas, frente al enfoque mas generalista de Meditron o Med42. BioMistral-7B es mucho mas ligero (7B) pero tambien menos capaz en tareas complejas. La licencia Apache 2.0 de insight-2-35b es mas permisiva que las licencias Llama 2 de Meditron y Med42.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar valores de referencia o interpretaciones clinicas incorrectas. No debe usarse como sustituto de un diagnostico medico profesional.
- Sesgos conocidos: no se han documentado, pero al entrenarse sobre un dataset clinico concreto (kantesti/insight-2-lab-reports) puede reflejar sesgos de ese dataset en cuanto a poblaciones, unidades de medida o rangos de referencia.
- Limitaciones de contexto: no se dispone de la longitud de contexto, lo que impide garantizar el manejo de informes muy extensos o conversaciones multi-turno largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y el autor no ofrece garantias. Para uso clinico real es imprescindible validacion regulatoria adicional (MDR en la UE, FDA en EE. UU.).
- Caveat para produccion: el modelo base no ha sido verificado en cuanto a parametros reales (el recuento de 35B proviene del nombre y no esta confirmado). Ademas, las cuantizaciones Q2_K y Q3_K pueden degradar significativamente la calidad en tareas clinicas donde la precision numerica es critica; se recomienda Q4_K_M o superior.
- El componente multimodal (mmproj) sugiere capacidad de vision, pero no se documenta su calidad ni que tipo de imagenes soporta.
- No hay informacion sobre el modelo base subyacente, lo que dificulta evaluar su genealogia y posibles restricciones heredadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/insight-2-35b-GGUF
- Modelo base: https://huggingface.co/kantesti/insight-2-35b
- Dataset de entrenamiento: https://huggingface.co/datasets/kantesti/insight-2-lab-reports
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#insight-2-35b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
