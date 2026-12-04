# mradermacher/HuatuoGPT-Vision-2-27B-i1-GGUF

## Resumen

HuatuoGPT-Vision-2-27B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal HuatuoGPT-Vision-2-27B, desarrollado originalmente por FreedomIntelligence. Se trata de un modelo vision-lenguaje de 27.320.697.856 parametros (aproximadamente 27,3 mil millones) especializado en el dominio medico, capaz de procesar imagenes junto con texto para tareas de razonamiento clinico, interpretacion de imagenes medicas y dialogo conversacional en contexto sanitario.

Esta publicacion concreta la firma mradermacher, un conocido creador de cuantizaciones GGUF de la comunidad, que ofrece los pesos en multiples niveles de compresion (desde i1-Q2_K de 11,3 GB hasta i1-Q6_K de 22,5 GB) generados con metodo imatrix para preservar la calidad en rangos bajos de bits. El objetivo es permitir el despliegue del modelo en hardware de consumo mediante llama.cpp y herramientas compatibles, algo inviable con los pesos completos originales en safetensors.

El modelo base parte de una licencia Apache 2.0, lo que facilita su uso comercial, y esta etiquetado como medical, multimodal, vision-language y reasoning. Su relevancia actual radica en la combinacion de tamano moderado (27B), capacidad multimodal y especializacion medica, un nicho donde los modelos generalistas suelen fallar por falta de terminologia y criterio clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo vision-lenguaje multimodal, base transformers) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (segun model card; no se detallan otros) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); pesos originales en safetensors en el repo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Por el nombre y las etiquetas (multimodal, vision-language), se trata de un modelo que combina un codificador visual con un modelo de lenguaje de aproximadamente 27B parametros, siguiendo el patron habitual de los modelos vision-lenguaje basados en transformers. El modelo base es FreedomIntelligence/HuatuoGPT-Vision-2-27B, del que no se han incluido en esta ficha detalles sobre composicion del dataset, numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta publicacion es la cuantizacion: mradermacher ha generado cuantizaciones ponderadas con fichero imatrix (importancia matrix), una tecnica que calcula la relevancia de cada tensor durante la calibracion para minimizar la perdida de calidad en niveles bajos de bits. El autor indica que las cuantizaciones IQ suelen superar a las no-IQ de tamano similar, y ofrece tambien cuantizaciones estaticas en un repositorio paralelo. Los ficheros mmproj, necesarios para el procesamiento de imagenes, se alojan en el repositorio de cuantizaciones estaticas, no en este.

## Capacidades

- Generacion de texto conversacional en dominio medico.
- Procesamiento de imagenes (vision-lenguaje): interpretacion de imagenes medicas y contenido visual combinado con texto.
- Razonamiento clinico y respuesta a preguntas de caracter sanitario.
- Capacidad multimodal: entrada de imagen mas texto para consultas diagnosticas o descriptivas.
- Etiquetado como modelo de razonamiento (reasoning) en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles (en); no se documentan otros idiomas.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en interpretacion de imagenes medicas: el modelo puede recibir una radiografia o imagen de laboratorio junto con una consulta textual y generar una descripcion o analisis preliminar, aprovechando su naturaleza vision-lenguaje y su especializacion clinica.
- Formacion medica y simulacion de casos: permite generar dialogos de practica con contexto visual (por ejemplo, presentar una imagen y pedir al modelo que razone sobre hallazgos), util en entornos docentes donde se necesita un interlocutor especializado.
- Triaje conversacional con soporte visual: integrado en un chatbot de atencion sanitaria, puede recibir capturas o fotos enviadas por el paciente y orientar la consulta, derivando a profesionales cuando proceda.
- Documentacion clinica asistida: a partir de una imagen (por ejemplo, un informe escaneado o una captura de resultados) y texto, el modelo puede ayudar a estructurar resumenes o descripciones para historiales, siempre con supervision humana.
- Investigacion en NLP medico: sirve como base para experimentos de razonamiento multimodal en dominio sanitario, al estar disponible en cuantizaciones que caben en GPUs de consumo y facilitar la reproducibilidad.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones i1-Q4_K_M (17,1 GB) o i1-Q3_M (13,1 GB), puede ejecutarse en estaciones de trabajo con una sola GPU de 24 GB o en configuraciones con offload a CPU, algo imposible con los pesos originales.
- Prototipado de aplicaciones de salud digital: equipos que necesiten validar una idea de producto con un modelo medico multimodal antes de invertir en infraestructura pueden usar estas cuantizaciones con llama.cpp u Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, solo pesos, sin overhead de contexto ni cache KV):
  - i1-Q2_K (11,3 GB): ~12-13 GB.
  - i1-IQ3_M / i1-Q3_K_M (13,1-13,8 GB): ~14-15 GB.
  - i1-Q4_K_M (17,1 GB): ~18-19 GB.
  - i1-Q5_K_M (19,7 GB): ~21 GB.
  - i1-Q6_K (22,5 GB): ~23-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para cuantizaciones altas con contexto largo; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo para Q2_K o IQ3 con offload parcial.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_M o inferiores; en GPUs de 16 GB con cuantizaciones de 11-13 GB y contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. Para vision se requiere el fichero mmproj del repositorio estatico. vLLM y TGI no consumen GGUF de forma nativa; para esos runtimes habria que usar los pesos originales en safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HuatuoGPT-Vision-2-27B (este, cuantizado) | ~27,3B | no disponible | Si | Apache 2.0 | GGUF (este repo) y safetensors (repo base) |
| Modelos medicos multimodales comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos comparables, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de dominio medico: no sustituye el juicio clinico profesional; cualquier uso en contexto sanitario real requiere supervision de personal cualificado y validacion regulatoria segun jurisdiccion.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas con aparente seguridad; la cuantizacion agresiva (Q2, Q3) puede incrementar este riesgo.
- Idiomas: la model card solo declara ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar casos de uso con documentos o historiales largos.
- Cuantizacion: las versiones de baja calidad (Q2_K, Q3_K_S) degradan la fidelidad; el autor recomienda IQ3_XXS o superiores frente a sus equivalentes no-IQ.
- Vision: los ficheros mmproj necesarios para el procesamiento de imagenes estan en el repositorio estatico, no en este; un despliegue solo con estos GGUF no habilitara la entrada visual.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y las obligaciones regulatorias del sector sanitario.
- Datos de entrenamiento y sesgos: no disponibles en la informacion proporcionada; no es posible evaluar sesgos demograficos o de otro tipo.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-27B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-27B-GGUF
- Modelo base original: https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-27B
- Pagina de resumen del autor: https://hf.tst.eu/model#HuatuoGPT-Vision-2-27B-i1-GGUF
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
