# mradermacher/Huatuo-Ostrich-27B-GGUF

## Resumen

Huatuo-Ostrich-27B-GGUF es la version cuantizada en formato GGUF del modelo DanMurdoch/Huatuo-Ostrich-27B, un merge de modelos de la familia Qwen (los tags mencionan qwen3_5 y qwen3.8) realizado con mergekit mediante el metodo SLERP. El modelo combina capacidades medicas, de salud, nutricion y ciencia con razonamiento, vision y ventana de contexto larga, y ha sido sometido a un proceso de abliteracion que elimina las capas de rechazo, por lo que se distribuye como modelo "uncensored". El autor de la cuantizacion es mradermacher, que publica cuantizaciones estaticas en GGUF para su uso con llama.cpp y derivados.

Con 27.320.697.856 parametros totales (aproximadamente 27,3 B), el modelo esta pensado para despliegue local en GPUs de gama alta o configuraciones multi-GPU, y ofrece un abanico de cuantizaciones desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB). Su licencia Apache 2.0 permite uso comercial sin restricciones significativas, lo que lo hace relevante para proyectos que necesitan un modelo de razonamiento de gran tamano con capacidades medicas y multimodalidad ejecutandose en infraestructura propia.

La ficha se centra en la version GGUF; los datos de arquitectura interna, contexto exacto y entrenamiento del modelo base no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen (tags qwen3_5 / qwen3.8), fusionado con mergekit (SLERP); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (aproximadamente 27,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el tag "long-context" sugiere ventana extendida, sin cifra) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); variantes i1/imatrix en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un merge de tipo SLERP generado con mergekit a partir de dos modelos de la familia Qwen (los tags del repo base apuntan a qwen3_5 y qwen3.8). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base DanMurdoch/Huatuo-Ostrich-27B incorpora un proceso de abliteracion, es decir, la eliminacion de direcciones de rechazo en los pesos, lo que produce un modelo sin las capas de censura habituales.

Los tags del modelo indican soporte multimodal (vision), "mtp" (probablemente multi-token prediction), razonamiento y contexto largo, ademas de especializacion en dominios medico, salud, nutricion y ciencia. La cuantizacion GGUF la realiza mradermacher con su pipeline estandar (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se documentan innovaciones tecnicas adicionales ni detalles de la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Razonamiento cientifico y medico orientado a salud, nutricion y ciencias.
- Capacidades multimodales de vision (segun los tags multimodal y vision).
- Soporte de contexto largo (tag long-context; longitud exacta no disponible).
- Posible soporte de multi-token prediction (tag mtp).
- Modelo abliterado: no aplica filtros de rechazo, por lo que responde a practicamente cualquier peticion.
- Idiomas: ingles unicamente.
- No se confirma soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistencia medica informativa en ingles: el modelo puede responder consultas sobre sintomas, nutricion y salud general gracias a su especializacion tematica, aunque no debe usarse como sustituto de diagnostico profesional.
- Generacion de contenido cientifico y divulgativo: redaccion de articulos, resumenes de papers o explicaciones tecnicas en dominios de ciencias y nutricion.
- Analisis de imagenes medicas o documentos con vision: el tag multimodal permite procesar imagenes junto con texto, util en triaje visual o extraccion de informacion de capturas.
- Chatbot conversacional sin restricciones: al estar abliterado, es adecuado para escenarios donde se requiere una politica de contenido permisiva, como investigacion sobre seguridad de modelos o simulacion de personajes.
- Razonamiento con contexto largo: analisis de documentos extensos, historiales clinicos o informes tecnicos que superen ventanas tipicas, aprovechando el tag long-context.
- Despliegue local en hardware propio: al estar disponible en GGUF desde Q2_K (11,4 GB) hasta Q8_0 (29,2 GB), puede ejecutarse con llama.cpp u Ollama en estaciones de trabajo con GPU de 16-24 GB o superiores.
- Investigacion sobre fusion de modelos: el merge SLERP documentado sirve como referencia para estudiar tecnicas de model merging y abliteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K aproximadamente 11,4 GB; Q3_K_S 12,4 GB; Q3_K_M 13,8 GB; Q3_K_L 15,1 GB; IQ4_XS 15,8 GB; Q4_K_S 16,0 GB; Q4_K_M 17,1 GB; Q5_K_S 19,1 GB; Q5_K_M 19,8 GB; Q6_K 22,6 GB; Q8_0 29,2 GB.
- GPU recomendadas: para Q4_K_M (17,1 GB) se necesita al menos una RTX 4090 (24 GB) o A6000; para Q8_0 se recomienda A100 40 GB, H100 o configuracion multi-GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente (aproximadamente 55 GB en fp16).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Huatuo-Ostrich-27B-GGUF | 27,3 B | No disponible (long-context) | Apache 2.0 | GGUF en HF (1488 descargas) | Merge SLERP de Qwen, abliterado, medico y multimodal |
| DanMurdoch/Huatuo-Ostrich-27B | 27,3 B | No disponible | Apache 2.0 | safetensors en HF | Modelo base sin cuantizar |
| Qwen3 32B (referencia de familia) | aproximadamente 32 B | No disponible en esta ficha | Apache 2.0 | HF | Familia origen del merge; datos no verificados aqui |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la tabla anterior es orientativa y se basa solo en la informacion del repo.

## Limitaciones y advertencias

- Modelo abliterado: no aplica filtros de rechazo, lo que incrementa el riesgo de generar contenido danino, ofensivo o inseguro; requiere moderacion adicional en produccion.
- Riesgo de alucinacion elevado en dominios medicos y cientificos: no debe usarse como fuente de verdad clinica ni para decisiones sanitarias.
- Solo soporta ingles; no hay evidencia de rendimiento en castellano.
- Es un merge SLERP de dos modelos Qwen; la calidad puede degradarse respecto a los modelos originales en tareas no cubiertas por el merge.
- La longitud exacta de contexto no esta documentada, por lo que el tag long-context debe validarse empiricamente antes de confiar en ventanas extensas.
- No se confirma soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El repo GGUF pesa 191,1 GB en total por incluir todas las cuantizaciones; descargar solo el archivo necesario.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los modelos Qwen subyacentes pueden tener condiciones adicionales no detalladas aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Huatuo-Ostrich-27B-GGUF
- Modelo base: https://huggingface.co/DanMurdoch/Huatuo-Ostrich-27B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Huatuo-Ostrich-27B-i1-GGUF
- Pagina de resumen del autor: https://hf.tst.eu/model#Huatuo-Ostrich-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
