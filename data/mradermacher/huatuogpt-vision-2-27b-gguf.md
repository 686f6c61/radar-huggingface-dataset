# mradermacher/HuatuoGPT-Vision-2-27B-GGUF

## Resumen

HuatuoGPT-Vision-2-27B es un modelo multimodal (vision-lenguaje) especializado en el dominio medico, desarrollado por FreedomIntelligence. Esta ficha documenta la version cuantizada en formato GGUF publicada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo parte de una base de 27.320.697.856 parametros (aproximadamente 27,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano con capacidades de razonamiento clinico y comprension de imagenes medicas.

El modelo aborda el problema de la interpretacion automatizada de informacion clinica multimodal: combina el procesamiento de texto medico con la capacidad de analizar imagenes (radiografias, fotografias clinicas, documentos escaneados) y razonar sobre ellas. Su relevancia actual radica en la creciente demanda de asistentes clinicos que puedan procesar tanto historiales textuales como estudios de imagen, y en la disponibilidad de cuantizaciones GGUF que reducen la barrera de hardware para investigacion y prototipado.

La publicacion de mradermacher incluye un conjunto amplio de cuantizaciones estaticas (desde Q2_K hasta Q8_0) y el proyector multimodal (mmproj) en f16 y Q8_0, lo que facilita el despliegue local con llama.cpp. La licencia Apache 2.0 del modelo base permite uso comercial, si bien las implicaciones regulatorias del ambito medico requieren consideraciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-lenguaje; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en f16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base FreedomIntelligence/HuatuoGPT-Vision-2-27B. Por el nombre y las etiquetas (multimodal, vision-language, medical, reasoning) se trata de un modelo que combina un codificador visual con un modelo de lenguaje para procesar entradas de imagen y texto, pero no se especifican en la documentacion disponible el tipo de transformer, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

Respecto a la publicacion cuantizada, mradermacher indica que se trata de cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf) generadas a partir del modelo base en formato Hugging Face. Se ofrece ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio HuatuoGPT-Vision-2-27B-i1-GGUF, que suele ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes. El proyector multimodal se distribuye por separado (mmproj) y es imprescindible para el procesamiento de imagenes.

## Capacidades

- Generacion de texto y razonamiento en el dominio medico.
- Procesamiento de imagenes (vision-lenguaje): analisis de entradas visuales combinadas con texto.
- Razonamiento multimodal orientado a interpretacion clinica.
- Conversacion multi-turno (etiqueta conversational).
- Compatibilidad con endpoints (endpoints_compatible) para despliegue como servicio.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Analisis de imagenes medicas en investigacion: el modelo puede recibir una radiografia o fotografia clinica junto con una consulta textual y generar una descripcion o interpretacion preliminar, util para prototipos de asistencia diagnostica en entornos controlados.
- Asistente de documentacion clinica: procesar documentos escaneados (informes, recetas) y extraer o resumir informacion textual, aprovechando la componente multimodal para digitalizar y comprender el contenido.
- Formacion medica simulada: generar explicaciones y dialogos multi-turno sobre casos clinicos con soporte de imagenes, adecuado para plataformas de aprendizaje interactivo.
- Triaje asistido por texto e imagen: en prototipos de atencion al paciente, combinar sintomas descritos en texto con fotografias de lesiones para orientar la derivacion, siempre con supervision profesional.
- Investigacion en vision-lenguaje medico: servir como modelo de referencia para experimentos de evaluacion y comparacion de tecnicas multimodales en el dominio sanitario.
- Despliegue local para privacidad de datos: gracias a las cuantizaciones GGUF (desde 11,3 GB en Q2_K), es posible ejecutar el modelo en infraestructura propia sin enviar datos clinicos a servicios externos, lo que facilita el cumplimiento de requisitos de confidencialidad.
- Generacion de resumenes de historiales con imagenes adjuntas: integrar el modelo en pipelines que reciben texto e imagenes y producen resumenes estructurados para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (solo pesos del modelo de lenguaje, sin contar el proyector ni el contexto):
  - Q2_K: aproximadamente 11,3 GB.
  - Q3_K_S: aproximadamente 12,4 GB.
  - Q3_K_M: aproximadamente 13,8 GB.
  - Q3_K_L: aproximadamente 15,0 GB.
  - IQ4_XS: aproximadamente 15,8 GB.
  - Q4_K_S: aproximadamente 15,9 GB.
  - Q4_K_M: aproximadamente 17,1 GB.
  - Q5_K_S: aproximadamente 19,1 GB.
  - Q5_K_M: aproximadamente 19,7 GB.
  - Q6_K: aproximadamente 22,5 GB.
  - Q8_0: aproximadamente 29,1 GB.
- Proyector multimodal adicional: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16).
- GPU recomendadas: para cuantizaciones Q4 y superiores se recomienda al menos 24 GB de VRAM (RTX 3090, RTX 4090, A100 40 GB, H100); para Q2_K y Q3 puede ser viable en GPUs de 16 GB con contexto reducido.
- Cabida en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores y contexto moderado; en GPUs de 16 GB solo con cuantizaciones Q2_K/Q3 y contexto limitado, o mediante offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con vLLM o TGI en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoria (vision-lenguaje medico de aproximadamente 27 B).

## Limitaciones y advertencias

- Uso clinico: el modelo es una herramienta de investigacion y prototipado; no debe utilizarse como sustituto del juicio medico profesional ni para diagnostico autonomo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas o inventar hallazgos en imagenes; requiere validacion humana.
- Idioma: la model card declara unicamente soporte de ingles; el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan en la informacion disponible los sesgos de los datos de entrenamiento; es previsible que refleje sesgos de las fuentes clinicas utilizadas.
- Contexto: la longitud de contexto no esta especificada, lo que limita la planificacion de casos con historiales extensos.
- Licencia: Apache 2.0 permite uso comercial, pero el ambito medico esta sujeto a regulacion especifica (por ejemplo, normativa de dispositivos medicos) que el usuario debe evaluar.
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso serio, y valorar las variantes imatrix del repositorio i1-GGUF.
- Dependencia del proyector multimodal: sin el archivo mmproj el modelo no procesa imagenes; debe descargarse junto con los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-27B-GGUF
- Repositorio de cuantizaciones imatrix: https://huggingface.co/mradermacher/HuatuoGPT-Vision-2-27B-i1-GGUF
- Modelo base: https://huggingface.co/FreedomIntelligence/HuatuoGPT-Vision-2-27B
- Pagina de descargas del autor: https://hf.tst.eu/model#HuatuoGPT-Vision-2-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
