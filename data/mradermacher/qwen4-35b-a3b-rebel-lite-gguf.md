# mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-Lite-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel-Lite, un derivado afinado del Qwen4-35B-A3B de Alibaba. El autor de la cuantizacion es mradermacher, especialista en publicar versiones GGUF de modelos abiertos para su uso con llama.cpp y herramientas compatibles. La model card etiqueta el modelo como "heretic", "uncensored", "decensored" y "abliterated", lo que indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir las negativas del modelo a generar cierto tipo de contenido.

El modelo base es un Mixture of Experts (MoE) con 56.376.690.560 parametros totales segun los safetensors publicados, aunque el nombre comercial indica 35B y 3B activos, lo que sugiere que el nombre no coincide exactamente con el recuento real de pesos. La ventana de contexto, el numero de tokens de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada.

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales: una arquitectura MoE de gran tamano, una modificacion de alineamiento orientada a eliminar restricciones de seguridad y una publicacion en GGUF con 12 cuantizaciones distintas (desde Q2_K hasta Q8_0, mas dos ficheros mmproj para vision). El repositorio ocupa 413 GB y acumula 12.236 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun tags del modelo |
| Parametros totales | 56.376.690.560 |
| Parametros activos | no disponible (el nombre indica 3B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE (tag "moe") basado en la familia Qwen4, con un recuento total de 56.376.690.560 parametros en safetensors. El nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales y 3 mil millones activos por token, pero el recuento real de pesos no coincide con esa cifra, por lo que la discrepancia debe tenerse en cuenta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

La innovacion tecnica destacable es la aplicacion de una ablacion de direcciones de rechazo (abliteration), que modifica los pesos para eliminar la direccion interna asociada a la negativa a responder. El resultado se etiqueta como "heretic", "uncensored" y "decensored". Esta modificacion se realiza sobre el modelo base richardyoung/Qwen4-35B-A3B-Rebel-Lite, que a su vez deriva del Qwen4-35B-A3B original. La cuantizacion GGUF la realiza mradermacher con la herramienta habitual de conversion a formato GGUF, e incluye ficheros mmproj para el codificador multimodal, lo que confirma que el modelo base incorpora vision.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y respuesta a instrucciones, aunque el nivel de alineamiento esta alterado por la ablacion.
- Capacidades multimodales: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte de entrada de imagenes (vision).
- Arquitectura MoE con activacion dispersa, lo que reduce el coste de inferencia respecto a un modelo denso del mismo tamano total.
- No se confirma soporte de tool calling ni function calling en la informacion disponible.
- No se confirma soporte de agentes ni razonamiento multi-paso explicito.
- Capacidades multilingues limitadas al ingles segun el campo language de la model card.
- No se confirma modo thinking ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion de direcciones de rechazo comparando respuestas con el Qwen4 original, util para papers sobre robustez de salvaguardas.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera contenido adulto o temas sensibles, aprovechando la modificacion "uncensored" y la licencia Apache 2.0.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en equipos con 48 GB de VRAM o en configuraciones con CPU y RAM abundante mediante llama.cpp.
- Analisis de imagenes en local: el fichero mmproj permite procesar imagenes junto con texto en un entorno sin conexion, adecuado para entornos con requisitos de privacidad.
- Experimentacion con arquitecturas MoE: util para investigadores que quieran medir latencia y throughput de un MoE de ~56B parametros totales con activacion dispersa en hardware consumer.
- Fine-tuning posterior: al estar bajo Apache 2.0 y disponible en safetensors en el modelo base, se puede reentrenar o adaptar con LoRA para dominios especificos.
- Evaluacion de sesgos: sirve como caso de estudio de como la ablacion afecta a la calidad y coherencia de las respuestas en tareas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_M ~29,6 GB; IQ4_XS ~31,8 GB; Q4_K_M ~36,7 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que sumar el espacio para el contexto KV cache y, si se usa vision, el fichero mmproj (0,7-1,0 GB).
- GPU recomendadas: A100 80 GB o H100 para Q6_K y Q8_0 con contexto largo; RTX 4090 (24 GB) no permite cargar ninguna cuantizacion completa, aunque es posible el offloading parcial a RAM.
- Cabe en consumer GPU solo con offloading parcial: Q2_K y Q3_K_S pueden repartirse entre VRAM y RAM del sistema en equipos con 32-64 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para el modelo base en safetensors, vLLM o TGI si el soporte de la arquitectura Qwen4 MoE esta disponible.
- Latencia y throughput estimados: no disponibles. La naturaleza MoE con ~3B activos (segun el nombre) sugiere una velocidad de generacion superior a la de un modelo denso de 56B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-Lite-GGUF (este) | 56,4B totales | no disponible | Apache 2.0 | GGUF en HF | Abliterado, vision via mmproj |
| Qwen4-35B-A3B (original) | ~35B (segun nombre) | no disponible | Apache 2.0 | safetensors en HF | Alineado, sin ablacion |
| richardyoung/Qwen4-35B-A3B-Rebel-Lite | no disponible | no disponible | Apache 2.0 | safetensors en HF | Modelo base del que deriva esta cuantizacion |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes. La comparativa se limita a parametros, licencia y formato de publicacion.

## Limitaciones y advertencias

- La ablacion de direcciones de rechazo puede degradar la coherencia general del modelo y aumentar la probabilidad de respuestas daninas, sesgadas o factualmente incorrectas.
- Riesgo elevado de alucinacion: al eliminar mecanismos de negativa, el modelo puede generar afirmaciones falsas con mayor seguridad aparente.
- El modelo esta entrenado y etiquetado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterado puede entrar en conflicto con las politicas de proveedores de servicios en la nube y con la normativa de la UE sobre IA (AI Act), que exige evaluaciones de riesgo para modelos de proposito general.
- No se dispone de informacion sobre la ventana de contexto real, lo que impide planificar despliegues con documentos largos.
- El recuento de parametros (56,4B) no coincide con el nombre comercial (35B), lo que puede inducir a error al dimensionar hardware.
- La model card no documenta la tecnica exacta de ablacion ni los datos usados para el afinado, lo que dificulta la reproducibilidad.
- El repositorio ocupa 413 GB, por lo que la descarga completa requiere planificacion de almacenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-Lite-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-Lite-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
