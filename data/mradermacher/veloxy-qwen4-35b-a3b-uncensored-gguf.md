# mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored-GGUF es la distribucion en formato GGUF, publicada por mradermacher, del modelo zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored. Se trata de un modelo de arquitectura MoE (Mixture of Experts) derivado de la familia Qwen4, con 35.000 millones de parametros nominales y aproximadamente 3.000 millones de parametros activos por token, segun indica el nombre del modelo. El modelo base ha sido modificado para eliminar el rechazo (uncensored/abliterated) y se presenta como "kl-guarded", lo que sugiere que las modificaciones se han acotado para limitar la divergencia respecto al modelo original.

La relevancia de esta ficha radica en que mradermacher ofrece cuantizaciones estaticas listas para usar en llama.cpp y derivados (Ollama, LM Studio, etc.), con tamanos que van desde 25,7 GB en Q2_K hasta 60,4 GB en Q8_0, lo que permite ejecutar un modelo de 56.376.690.560 parametros totales en hardware de consumo o en servidores modestos. El modelo esta etiquetado como multimodal (incluye ficheros mmproj) y declara soporte para ingles y turco.

La licencia declarada es Apache 2.0 y el repositorio ocupa 413,0 GB, ya que agrupa todas las cuantizaciones. No se dispone de informacion detallada sobre arquitectura interna, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiquetada como qwen4_moe; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre |
| Parametros activos | Aproximadamente 3B segun el nombre (A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; ficheros mmproj Q8_0 y f16; variantes imatrix i1-GGUF en repo separado |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |
| Tamano del repositorio | 413,0 GB |
| Descargas | 1376 |
| Likes | 0 |
| Fecha de creacion | 2026-12-13 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de la familia Qwen4, con 56.376.690.560 parametros totales en los metadatos del Hub y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura "35B-A3B". No se dispone de informacion sobre el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento. La model card no detalla los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La modificacion principal respecto al modelo original es la eliminacion del comportamiento de rechazo (uncensored/abliterated), acompanada de la etiqueta "kl-guarded", que indica que el proceso de abliteracion se ha realizado con una restriccion de divergencia KL para limitar el deterioro de las capacidades generales. La model card tambien menciona "veloxy-core" como etiqueta, sin explicar su significado. Al tratarse de una cuantizacion estatica generada con herramientas de mradermacher, no se introduce ningun cambio arquitectonico adicional mas alla de la cuantizacion de los pesos.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Razonamiento y respuesta a instrucciones, segun la naturaleza del modelo base Qwen4.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16) como suplemento multimodal, lo que indica soporte de vision, aunque no se detallan las tareas concretas.
- Modo "uncensored": el modelo ha sido modificado para reducir los rechazos ante solicitudes que el modelo original bloquearia.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante APIs compatibles con el formato de transformers.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre modos de pensamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Generacion de texto en turco e ingles: el modelo declara soporte para ambos idiomas, por lo que es adecuado para aplicaciones de traduccion, redaccion o atencion al cliente en esos mercados.
- Analisis de imagenes con modelos multimodales: gracias a los ficheros mmproj, puede desplegarse en llama.cpp con soporte de vision para tareas de descripcion de imagenes o extraccion de informacion visual.
- Investigacion sobre seguridad y alineacion: al ser un modelo abliterated, resulta util para estudiar el comportamiento de modelos sin filtros de rechazo y comparar con el modelo original.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_S (35,3 GB) y Q4_K_M (36,7 GB) permiten ejecutar el modelo en GPUs con 48 GB de VRAM o en configuraciones con offload a CPU.
- Prototipado rapido con Ollama o LM Studio: los ficheros GGUF son directamente compatibles con estas herramientas, lo que facilita pruebas locales sin infraestructura de servidor.
- Servidores de inferencia con llama.cpp: la disponibilidad de cuantizaciones desde Q2_K hasta Q8_0 permite ajustar el equilibrio entre calidad y recursos segun el entorno de produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un grafico de perplejidad de ikawrakow y referencias a analisis de cuantizaciones, utiles para seleccionar el nivel de cuantizacion adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q3_K_S ~27,9 GB; Q3_K_M ~29,6 GB; Q3_K_L ~31,0 GB; IQ4_XS ~31,8 GB; Q4_K_S ~35,3 GB; Q4_K_M ~36,7 GB; Q5_K_S ~40,8 GB; Q5_K_M ~41,6 GB; Q6_K ~51,8 GB; Q8_0 ~60,4 GB. A estas cifras hay que sumar la VRAM del contexto y, en su caso, los ficheros mmproj (0,7-1,0 GB).
- GPU recomendadas: para Q8_0 se necesita una GPU con al menos 64-80 GB (A100 80GB, H100 80GB). Para Q4_K_M, una RTX 6000 Ada (48 GB) o A6000 (48 GB) es suficiente. Para Q2_K o Q3_K_S, una RTX 4090 (24 GB) no basta por si sola y requeriria offload parcial a CPU.
- Cabe en GPU de consumo: parcialmente. En una RTX 4090 de 24 GB solo caben las cuantizaciones mas bajas con offload a RAM del sistema; en una GPU de 48 GB caben Q4_K_M y Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF. La etiqueta endpoints_compatible sugiere compatibilidad con APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con ~3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored-GGUF | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Abliterated, multimodal (mmproj), en/tr |
| Modelo base zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | transformers | Version sin cuantizar |
| Variantes i1-GGUF de mradermacher | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | GGUF imatrix | Cuantizaciones ponderadas de mayor calidad |
| Modelos Qwen4 MoE originales | No disponible | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de otros autores.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar el rechazo (abliterated); esto puede degradar la calidad en tareas que requieren matices de seguridad y aumenta el riesgo de generar contenido inapropiado.
- La etiqueta "kl-guarded" sugiere que se ha limitado la divergencia respecto al original, pero no hay datos cuantitativos sobre la perdida de capacidades.
- Riesgo de alucinacion no evaluado; no se han publicado benchmarks.
- Soporte linguistico limitado a ingles y turco; no se declara soporte para castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las modificaciones de abliteracion pueden tener implicaciones legales o eticas que el usuario debe evaluar.
- El repositorio ocupa 413 GB; descargar todas las cuantizaciones no es practico, conviene seleccionar una.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones con ventanas largas.
- El pipeline no esta disponible en los metadatos, por lo que la integracion con transformers puede requerir configuracion manual.
- Los ficheros mmproj indican soporte multimodal, pero no se detallan las capacidades exactas ni su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored
- Cuantizaciones imatrix (i1-GGUF): https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A3B-Uncensored-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- Grafico de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
