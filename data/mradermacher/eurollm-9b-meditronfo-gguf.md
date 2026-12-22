# mradermacher/EuroLLM-9B-MeditronFO-GGUF

## Resumen

EuroLLM-9B-MeditronFO-GGUF es la version cuantizada en formato GGUF del modelo EPFLiGHT/EuroLLM-9B-MeditronFO, un modelo de lenguaje de 9.152.319.488 parametros (aproximadamente 9,15 mil millones) especializado en dominio medico y clinico. Lo desarrolla el equipo EPFLiGHT, y esta distribucion en GGUF la mantiene mradermacher, un autor conocido por publicar cuantizaciones estaticas de modelos abiertos para su uso con llama.cpp y herramientas compatibles.

El modelo parte de EuroLLM-9B y ha sido ajustado sobre el dataset EPFLiGHT/fully-open-meditron, lo que lo orienta a tareas de salud, documentacion clinica y asistencia medica en ingles. Su relevancia actual radica en que combina una licencia permisiva Apache 2.0 con un tamano de 9B que puede ejecutarse en GPUs de consumo mediante cuantizacion, algo poco comun en modelos medicos de calidad.

Esta ficha se centra en la distribucion GGUF, que ofrece 12 variantes de cuantizacion desde Q2_K (3,7 GB) hasta f16 (18,4 GB), facilitando el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 9.152.319.488 (aproximadamente 9,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado desde safetensors del modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EuroLLM-9B-MeditronFO mas alla de que es un transformer de aproximadamente 9,15 mil millones de parametros. El modelo deriva de EuroLLM-9B, un modelo de lenguaje desarrollado en el ecosistema europeo, y ha sido ajustado (fine-tuning) sobre el dataset EPFLiGHT/fully-open-meditron, un conjunto de datos orientado al dominio medico y clinico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La cuantizacion GGUF realizada por mradermacher es de tipo estatico (quantize_version 2, output_tensor_quantised 1), con conversion desde formato Hugging Face (convert_type: hf). Existe ademas una version con cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto en dominio medico y clinico en ingles.
- Razonamiento y respuesta a preguntas sobre temas de salud, segun el ajuste sobre el dataset fully-open-meditron.
- Conversacion multi-turno (el modelo esta etiquetado como "conversational").
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistencia en documentacion clinica: el modelo puede ayudar a redactar resumenes de historiales medicos o notas clinicas en ingles, aprovechando su ajuste sobre datos del dominio sanitario.
- Apoyo a la formacion medica: puede responder preguntas sobre conceptos clinicos y medicos en entornos educativos, siempre con supervision humana.
- Clasificacion y extraccion de informacion de textos medicos: util para procesar informes y extraer entidades relevantes en pipelines de datos sanitarios.
- Chatbot de orientacion sanitaria no diagnostica: puede gestionar conversaciones multi-turno para resolver dudas generales de salud en ingles, con las advertencias legales oportunas.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_S (5,4 GB) o Q4_K_M (5,7 GB) permiten ejecutar el modelo en GPUs de consumo para prototipos y pruebas.
- Investigacion en NLP clinico: como modelo base abierto (Apache 2.0) para experimentos academicos sobre procesamiento de lenguaje medico en ingles.
- Integracion en pipelines de inferencia local: mediante llama.cpp u Ollama para aplicaciones que requieran privacidad de datos medicos sin salida a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 3,7 GB; Q4_K_S aproximadamente 5,4 GB; Q4_K_M aproximadamente 5,7 GB; Q8_0 aproximadamente 9,8 GB; f16 aproximadamente 18,4 GB (mas overhead de contexto y KV cache).
- GPU recomendadas: para cuantizaciones Q4, una RTX 3060 de 12 GB o superior es suficiente; para Q8_0, una RTX 4090 o A100; para f16, una A100 40 GB o H100.
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q5_K_M en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (endpoints_compatible segun los tags).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| EuroLLM-9B-MeditronFO-GGUF (este) | ~9,15B | No disponible | Apache 2.0 | GGUF | Especializado en dominio medico, solo ingles |
| Modelos medicos de 7-9B (p. ej. variantes Meditron) | ~7-9B | No disponible | Variable | Variable | No se dispone de datos comparativos en la informacion proporcionada |
| Modelos generalistas de 9B | ~9B | No disponible | Variable | Variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para realizar una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado principalmente en ingles, puede presentar sesgos culturales y linguisticos propios de ese idioma.
- Riesgo de alucinacion: como cualquier LLM de 9B, puede generar informacion medica incorrecta; en dominio clinico esto es especialmente critico y requiere supervision humana.
- Limitaciones de contexto o idioma: solo soporta ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso en aplicaciones medicas reales puede estar sujeto a regulaciones sanitarias adicionales (por ejemplo, normativa de dispositivos medicos).
- Caveats para produccion: no usar como sustituto de diagnostico o consejo medico profesional; las cuantizaciones Q2_K y Q3_K_M tienen calidad reducida segun la propia model card; el modelo no esta validado clinicamente segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/EuroLLM-9B-MeditronFO-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/EuroLLM-9B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/EuroLLM-9B-MeditronFO-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#EuroLLM-9B-MeditronFO-GGUF
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
