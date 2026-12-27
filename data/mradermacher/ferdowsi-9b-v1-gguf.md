# mradermacher/ferdowsi-9b-v1-GGUF

## Resumen

ferdowsi-9b-v1-GGUF es la distribucion en formato GGUF del modelo base ClueyLabs/ferdowsi-9b-v1, un modelo conversacional bilingue persa (farsi)-ingles de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) publicado como research preview y construido sobre la familia Qwen 3.5. La cuantizacion la firma mradermacher, que ofrece un catalogo completo de variantes estáticas desde Q2_K hasta f16, ademas de dos suplementos multimodales mmproj.

El modelo resuelve un nicho poco cubierto: inferencia local y despliegue en servidores propios con buen soporte del persa, una lengua con escasa representacion en modelos abiertos de 9B. Incluye capacidades de tool calling y de razonamiento con etiquetas think, lo que lo hace apto para agentes y automatizaciones que deban operar en persa e ingles indistintamente.

Su relevancia inmediata radica en que el formato GGUF permite ejecutarlo con llama.cpp, Ollama y motores compatibles en GPU de consumo, y los metadatos del modelo base indican compatibilidad con vLLM y endpoints compatibles, ademas de pesos safetensors originales. La licencia Apache 2.0 facilita el uso comercial, y el repo GGUF completo ocupa 85,6 GB por acumular todas las cuantizaciones en un unico espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la informacion del repo indica familia Qwen 3.5; no se detalla si es transformer denso, MoE o hibrida) |
| Parametros totales | 9.197.093.888 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; ademas mmproj-f16 y mmproj-Q8_0 para multimodal |
| Idiomas soportados | persa (fa) e ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones publicadas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de la etiqueta "qwen3.5" que aparece en los tags. Dado que es un checkpoint de 9,2 mil millones de parametros, se trata de un modelo denso de gran tamano dentro de la familia indicada, pero el repo no confirma si emplea atencion lineal, atencion completa o alguna forma hibrida. Tampoco se especifica si incorpora mezcla de expertos.

Tampoco se documenta el proceso de entrenamiento: no hay datos sobre el numero de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion. La model card solo indica que es un research preview y que soporta razonamiento con etiquetas think y tool calling. El modelo fue cuantizado por mradermacher con un flujo estatico (quantize_version 2, convert_type hf), y existe una version aparte con cuantizaciones ponderadas/imatrix en mradermacher/ferdowsi-9b-v1-i1-GGUF.

## Capacidades

- Generacion de texto conversacional multilingue en persa (farsi) e ingles, con soporte nativo de cambio de idioma dentro de una misma conversacion.
- Razonamiento con etiquetas think, lo que permite modos de pensamiento extendido.
- Tool calling / function calling, util para agentes que invocan APIs o herramientas externas.
- Soporte de conversaciones multi-turno, segun el tag conversational del repo.
- Capacidades multimodales: el repo incluye suplementos mmproj, lo que indica que el modelo base puede procesar entradas visuales junto con texto.
- Compatibilidad con vLLM y endpoints compatibles, lo que facilita su despliegue como servicio OpenAI-like.
- Adecuado para investigacion y prototipado, dado el caracter de research preview.

## Casos de uso

- Atencion al cliente en persa: un asistente que gestione conversaciones multi-turno con hablantes de farsi y cambie a ingles cuando el usuario lo pida. El modelo esta disenado explicitamente como bilingue persa-ingles y su tamano de 9B permite desplegarlo en infraestructura propia sin depender de APIs de terceros.
- Agentes internos con tool calling: dado que soporta function calling y razonamiento con etiquetas think, puede integrarse en pipelines de automatizacion (consulta de bases de datos, llamadas a APIs REST, generacion de tickets) en entornos donde la presencia del persa es habitual.
- Extraccion de informacion o resumen de documentos en farsi: el modelo puede procesar contratos, informes o correos en persa y devolver resumenes estructurados o en ingles, aprovechando su capacidad bilingue.
- Soporte a investigacion academica persa: investigadores que necesiten un modelo abierto, con licencia Apache 2.0, para estudiar tradicion, NLP persa o evaluar modelos bilingues en dominio lingüistico persa.
- Chatbot on-premise en GPU de consumo: gracias a las cuantizaciones Q4_K_S/Q4_K_M (5,6-5,9 GB), puede ejecutarse en una RTX 4060 Ti 16 GB, una RTX 4070 o una RTX 4090 con llama.cpp u Ollama, cubriendo casos de privacidad en los que no se puede enviar datos a nube.
- Servicio conversacional multimodal: el suplemento mmproj permite alimentar imagenes al modelo, util para identificacion de documentos escaneados, lectura de recibos o asistencia visual en persa e ingles.
- Generacion de codigo auxiliar en proyectos con documentacion persa: aunque el foco es conversacional, un modelo Qwen 3.5 de 9B suele ser competente en codigo; se emplearia como copiloto de bajo coste cuando el contexto de trabajo mezcla codigo y anotaciones en farsi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia, segun cuantizacion: Q2_K ≈ 4,1 GB; Q3_K_M ≈ 4,9 GB; Q4_K_S ≈ 5,6 GB; Q4_K_M ≈ 5,9 GB; Q5_K_M ≈ 6,8 GB; Q6_K ≈ 7,7 GB; Q8_0 ≈ 9,9 GB; f16 ≈ 18,5 GB. A estas cifras conviene sumar el overhead de contexto KV cache, que depende de la longitud de contexto (no disponible).
- GPU de consumo: cabe holgadamente en RTX 4060 Ti 16 GB, RTX 4070 Ti, RTX 4080 y RTX 4090 con Q4_K_M o Q5_K_M; en RTX 3090/4090 se puede usar Q6_K o Q8_0 para mejor calidad. En tarjetas de 8 GB solo entran cuantizaciones Q2_K o Q3_K, con perdida de calidad notable.
- GPU de datacenter: A100, H100, L40S y GPUs con 24 GB o mas pueden ejecutar Q8_0 o f16 y servir peticiones en paralelo con vLLM o TGI.
- Opciones de despliegue: llama.cpp (directo con GGUF), Ollama (requiere importar el GGUF o usar el repo mradermacher), vLLM (con soporte GGUF o con pesos safetensors del modelo base), TGI (via safetensors), y cualquier servidor compatible OpenAI que acepte GGUF.
- Latencia y throughput: no disponibles; el repo no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ferdowsi-9b-v1-GGUF (este) | ~9,2B | no disponible | apache-2.0 | GGUF (mradermacher), safetensors (ClueyLabs) | Bilingue persa-ingles, tool calling, think, multimodal via mmproj |
| Qwen 3.5 9B (familia base) | ~9B | no disponible | segun checkpoints oficiales (no disponible) | safetensors, GGUF de terceros | La etiqueta "qwen3.5" sugiere herencia parcial de arquitectura, pero no se detalla |
| Modelos persa abiertos comparables de ~7-9B | no disponible | no disponible | varian | varian | No hay cifras concretas en la informacion disponible |

No hay en la informacion disponible datos suficientes para comparar benchmarks ni contexto con alternativas concretas. La comparativa de arriba queda limitada a los parametros y la licencia del modelo propio.

## Limitaciones y advertencias

- Modelo marcado como research preview: puede presentar regresiones en tareas no vistas y no hay garantia de estabilidad para produccion critica.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en farsi la alucinacion es especialmente relevante por la menor representacion de la lengua en datasets.
- Cobertura idiomatica limitada: solo persa e ingles estan declarados; el rendimiento en arabe u otros idiomas relacionados no esta verificado.
- Longitud de contexto no publicada: no se puede planificar con seguridad el numero de turnos o el tamano de documentos en produccion, y el coste de KV cache puede crecer mas de lo previsto.
- Cuantizaciones muy agresivas (Q2_K, Q3_K_S) degradan la calidad mas de lo que sugiere el tamano; el propio repo recomienda Q4_K_S/Q4_K_M para un equilibrio calidad/velocidad.
- El repo ocupa 85,6 GB al acumular todas las variantes; al descargar, seleccionar solo el fichero GGUF necesario para evitar consumo de disco y ancho de banda innecesario.
- Licencia Apache 2.0: permisiva y comercialmente usable, pero conviene revisar la licencia del modelo base ClueyLabs/ferdowsi-9b-v1 por si incluye terminos adicionales (no verificados aqui).
- Soporte multimodal depende de cargar los ficheros mmproj por separado; no todos los motores (vLLM, Ollama, llama.cpp) los soportan de la misma forma ni con el mismo rendimiento.
- Sesgos: el repo no documenta evaluaciones de sesgo; al ser bilingue persa-ingles, puede heredar sesgos del pretraining en farsi/ingles, incluidos sesgos culturales y estereotipos.
- Tool calling y modo think pueden incrementar notablemente el consumo de tokens; conviene fijar limites de generacion en produccion.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/ferdowsi-9b-v1-GGUF
- Modelo base (safetensors): https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/ferdowsi-9b-v1-i1-GGUF
- Pagina de vista general con lista de descargas: https://hf.tst.eu/model#ferdowsi-9b-v1-GGUF
- FAQ y peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Lectura de referencia sobre uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre calidad de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa patrocinadora del cuantizador: https://www.nethype.de/
