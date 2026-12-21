# mradermacher/Pascal-Base-12B-GGUF

## Resumen

Pascal-Base-12B-GGUF es la version cuantizada en formato GGUF del modelo Delta-Vector/Pascal-Base-12B, un modelo de lenguaje de aproximadamente 11.766 millones de parametros (11,77 B) publicado por el usuario mradermacher. El modelo original es el resultado de una fusion de modelos (merge) realizada con mergekit, segun las etiquetas de la model card, y esta orientado a generacion de texto conversacional en ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0, ademas de variantes IQ y ficheros mmproj multimodales), lo que permite ejecutarlo en hardware de consumo con llama.cpp, Ollama u otros motores compatibles con GGUF. El repositorio ocupa 83,9 GB en total y acumula 130 descargas.

No se dispone de informacion publicada sobre la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni la licencia del modelo original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 11.766.034.176 (aproximadamente 11,77 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); modelo base en formato transformers |
| Modelo base | Delta-Vector/Pascal-Base-12B |
| Metodo de creacion | merge (mergekit) y cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) |
| Tamano del repositorio | 83,9 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones de embeddings o cabezas de atencion) en la informacion disponible. La model card unicamente indica que el modelo base fue creado mediante una fusion con mergekit, lo que sugiere que Delta-Vector/Pascal-Base-12B combina pesos de otros modelos, pero no se detallan los modelos de origen ni la receta de fusion.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de post-entrenamiento como RLHF o DPO. La cuantizacion GGUF la realiza mradermacher mediante un proceso estatico (quantize_version 2) con conversion desde el formato Hugging Face. Existe una variante adicional con cuantizaciones ponderadas/imatrix en el repositorio mradermacher/Pascal-Base-12B-i1-GGUF, que suele ofrecer mejor calidad a igual tamano.

## Capacidades

- Generacion de texto en ingles, orientada a uso conversacional segun las etiquetas del repositorio.
- Compatibilidad con endpoints (etiqueta endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Soporte multimodal potencial: el repositorio incluye ficheros mmproj (mmproj-Q8_0 de 0,7 GB y mmproj-f16 de 1,0 GB), lo que sugiere capacidad de procesamiento de imagenes o entrada multimodal en el modelo base, aunque no se detalla en la informacion disponible.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo de pensamiento ni soporte de audio.

## Casos de uso

- Chat conversacional local en ingles: el modelo puede desplegarse con llama.cpp u Ollama usando las cuantizaciones Q4_K_M (7,4 GB) o Q5_K_M (8,5 GB), adecuadas para equipos de consumo con 8-12 GB de VRAM o RAM unificada, ofreciendo respuestas conversacionales sin depender de la nube.
- Prototipado de aplicaciones de IA en estaciones de trabajo: gracias a la compatibilidad con endpoints y al formato GGUF, puede integrarse rapidamente en pipelines de prueba para evaluar la calidad de la fusion antes de adoptar el modelo en produccion.
- Inferencia en entornos con recursos limitados: las cuantizaciones Q2_K (4,9 GB) y Q3_K_S (5,6 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU con suficiente RAM, a costa de una mayor perdida de calidad.
- Procesamiento de documentos e imagenes (si se confirma la capacidad multimodal): los ficheros mmproj permiten acompanar al modelo con un proyector multimodal, habilitando tareas de descripcion de imagenes o preguntas visuales en ingles con llama.cpp.
- Servicio de generacion de texto autoalojado: mediante vLLM o TGI con los pesos originales en formato transformers, o mediante llama.cpp server con GGUF, se puede exponer una API interna para tareas de redaccion y resumen en ingles.
- Evaluacion comparativa de cuantizaciones: el amplio rango de niveles (de Q2_K a Q8_0, mas IQ4_XS) permite medir el impacto de la cuantizacion en perplejidad y calidad generativa, util para decidir el compromiso optimo entre tamano y rendimiento en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF): Q2_K aproximadamente 4,9 GB; Q3_K_S 5,6 GB; Q4_K_S 7,0 GB; Q4_K_M 7,4 GB; Q5_K_M 8,5 GB; Q6_K 9,8 GB; Q8_0 12,6 GB. A estas cifras hay que anadir el espacio para la ventana de contexto (KV cache), que depende de la longitud de contexto configurada y no se especifica.
- GPU recomendadas: no hay datos especificos del autor; por tamano, las cuantizaciones Q4_K_M y Q5_K_M encajan en GPUs de 8-12 GB (por ejemplo RTX 3060 12 GB, RTX 4070 12 GB), mientras que Q8_0 requiere 16 GB o mas (RTX 4080, RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en GPUs con 8-12 GB para cuantizaciones Q4/Q5; las cuantizaciones bajas (Q2_K, Q3_K_S) pueden ejecutarse parcialmente en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier motor compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se compara con otros modelos de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Pascal-Base-12B-GGUF | 11,77 B | no disponible | no disponible | GGUF en Hugging Face |
| Mistral-Nemo-Base-12B (referencia) | 12 B | no disponible en esta ficha | Apache 2.0 (segun su model card) | GGUF y transformers |
| Gemma-2-9B (referencia) | 9 B | no disponible en esta ficha | Gemma Terms of Use | GGUF y transformers |

Nota: los datos de los modelos de referencia se incluyen solo como orientacion de categoria; no se han verificado en la informacion proporcionada para esta ficha y no deben tomarse como comparativa de rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: al no constar la licencia del modelo base ni de la cuantizacion, no se puede garantizar el uso comercial sin verificar previamente los terminos en el repositorio Delta-Vector/Pascal-Base-12B.
- Solo ingles: el modelo esta etiquetado unicamente para el idioma en, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: al ser un modelo base fusionado sin documentacion sobre post-entrenamiento (RLHF/DPO), es probable que presente alucinaciones y falta de alineacion, aunque no hay datos publicados que lo confirmen.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que dificulta planificar despliegues con conversaciones largas o documentos extensos.
- Procedencia de la fusion desconocida: no se detallan los modelos de origen ni la receta de mergekit, lo que limita la trazabilidad y la evaluacion de sesgos heredados.
- Capacidad multimodal no confirmada: la presencia de ficheros mmproj sugiere soporte multimodal, pero no hay documentacion que describa que modalidades ni con que calidad.
- Repositorio con pocas descargas (130) y sin likes: no hay evidencia comunitaria de calidad ni evaluaciones independientes.
- El tamano del repositorio (83,9 GB) incluye todas las cuantizaciones; descargar el conjunto completo puede ser costoso en almacenamiento y ancho de banda.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Pascal-Base-12B-GGUF
- Modelo base: https://huggingface.co/Delta-Vector/Pascal-Base-12B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Pascal-Base-12B-i1-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Pascal-Base-12B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre GGUF de TheBloke: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
