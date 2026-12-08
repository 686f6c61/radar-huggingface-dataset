# mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF

## Resumen

Qwen4-35B-A3B-Rebel-i1-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Qwen4-35B-A3B-Rebel, un derivado "abliterated" (sin censura) del modelo Qwen4-35B-A3B de Alibaba. El trabajo de cuantizacion lo firma mradermacher, un conocido publicador de cuantizaciones GGUF con tecnicas imatrix, que en este caso ha generado los ficheros a partir del modelo base mediante su pipeline habitual (quantize_version 2, output_tensor_quantised 1). El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, aunque las implicaciones de un modelo "abliterated" merecen atencion.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 56.376.690.560 parametros totales, segun los datos reales de safetensors, y una designacion nominal de 35B-A3B que sugiere 35 mil millones de parametros totales y 3 mil millones activos por token. La discrepancia entre el nombre comercial y el recuento real de parametros es habitual en este tipo de publicaciones y conviene tenerla en cuenta al planificar el despliegue. El contexto, los idiomas y las capacidades detalladas no estan disponibles en la informacion proporcionada.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion GGUF lista para usar con llama.cpp y entornos compatibles; por otro, advierte de que el modelo subyacente es una variante "heretic/uncensored/abliterated", lo que implica que se ha modificado el comportamiento de rechazo del modelo original, con las implicaciones eticas y de seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repositorio |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 3B (segun designacion A3B del nombre; no confirmado en datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero imatrix para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de la etiqueta MoE y la designacion A3B (3 mil millones de parametros activos). El modelo base richardyoung/Qwen4-35B-A3B-Rebel deriva de Qwen4-35B-A3B, del que no se aportan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

Lo que si se sabe es que el modelo base ha sido sometido a un proceso de "abliteration" (etiquetas heretic, uncensored, decensored, abliterated), una tecnica que modifica los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento. El resultado es un modelo que responde a peticiones que el original rechazaria. Esta cuantizacion concreta se ha generado con tecnicas imatrix (weighted/imatrix quants), que usan una matriz de importancia para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional (tag conversational en el repositorio).
- Capacidad multimodal: la model card indica explicitamente "This is a vision model", con ficheros mmproj disponibles en el repositorio estatico.
- Comportamiento "uncensored/abliterated": responde sin los filtros de rechazo del modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (en); no se confirman otros idiomas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como el proceso de abliteration afecta al comportamiento de rechazo, comparando respuestas con el Qwen4 original en el mismo conjunto de prompts.
- Evaluacion de cuantizaciones: al ofrecerse 24 variantes de cuantizacion (desde IQ1_S hasta Q6_K), sirve para medir la degradacion de calidad y perplexidad segun el nivel de compresion en un MoE de este tamano.
- Despliegue local en hardware de consumo: las cuantizaciones de 2-4 bits permiten ejecutar un modelo de 56B parametros totales en equipos con VRAM limitada, aprovechando que solo se activan ~3B parametros por token.
- Generacion creativa sin restricciones: para proyectos de escritura, guiones o narrativa donde se necesita un modelo que no aplique filtros de contenido, con la supervision editorial correspondiente.
- Analisis de documentos e imagenes: gracias a la capacidad de vision declarada, puede procesar capturas, diagramas o documentos escaneados en flujos de extraccion de informacion.
- Prototipado de asistentes conversacionales en ingles: con llama.cpp u Ollama se puede montar un endpoint local rapido para pruebas de concepto antes de pasar a infraestructura mayor.
- Creacion de cuantizaciones propias: el fichero imatrix incluido (0,5 GB) permite generar cuantizaciones personalizadas con la matriz de importancia del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la cuantizacion i1-Q2_K ocupa 25,7 GB; el resto de variantes no detalla tamanos en la informacion, pero por la escala del modelo se situan por encima. Para Q4_K_M se puede estimar un rango de 35-40 GB, aunque no es un dato confirmado.
- GPU recomendadas: para las cuantizaciones bajas (Q2, IQ2, IQ3) hace falta al menos una GPU de 24-32 GB (RTX 3090/4090, A6000); para cuantizaciones medias y altas (Q4-Q6) se recomienda A100 80 GB o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones mas agresivas (IQ1, IQ2, Q3), con posible offload parcial a RAM si la VRAM es justa.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el fichero imatrix se necesita la herramienta de cuantizacion de llama.cpp.
- Latencia y throughput: no disponibles. Al ser MoE con ~3B parametros activos, el throughput por token deberia ser notablemente superior al de un denso de 56B, pero no hay mediciones publicadas en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Rebel-i1-GGUF (este) | 56,4B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante abliterated, cuantizada con imatrix |
| Qwen4-35B-A3B (original) | ~35B nominales | no disponible | Apache 2.0 | safetensors | Modelo base con alineamiento intacto |
| richardyoung/Qwen4-35B-A3B-Rebel | ~35B nominales | no disponible | Apache 2.0 | safetensors | Version abliterated sin cuantizar |
| mradermacher/Qwen4-35B-A3B-Rebel-GGUF | ~35B nominales | no disponible | Apache 2.0 | GGUF | Cuantizaciones estaticas del mismo modelo base |

## Limitaciones y advertencias

- El modelo es una variante "abliterated/uncensored": se ha eliminado deliberadamente el comportamiento de rechazo, por lo que puede generar contenido danino, ilegal o sesgado sin filtros. No es adecuado para produccion orientada al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion: no hay datos de evaluacion de veracidad en la informacion proporcionada, y el proceso de abliteration puede degradar capacidades de razonamiento y factualidad.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el desplegador.
- La discrepancia entre el nombre (35B) y los parametros reales (56,4B) puede llevar a infraestimar los requisitos de memoria.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad, conviene tratarlo como experimental.
- La cuantizacion i1-Q2_K (25,7 GB) es de baja calidad; el propio autor sugiere que IQ3_XXS probablemente sea mejor a tamano similar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-i1-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Rebel-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Rebel-i1-GGUF
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
