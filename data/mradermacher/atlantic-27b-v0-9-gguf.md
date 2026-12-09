# mradermacher/Atlantic-27B-v0.9-GGUF

## Resumen

Atlantic-27B-v0.9 es un modelo multimodal de tipo transformer con aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors), desarrollado originalmente por krummholz-ai y distribuido en formato GGUF por mradermacher. El modelo esta orientado a dominios especializados: pesca, silvicultura y recuperacion de informacion (retrieval), segun las etiquetas de su model card, y esta marcado como "deprecated" por el propio autor del repositorio de cuantizaciones.

La relevancia de esta ficha reside en que se trata de una cuantizacion estatica (no imatrix) de un modelo base especializado en dominios tecnicos, lo que permite ejecutarlo en hardware mas modesto que el modelo original. El repositorio ofrece un conjunto amplio de cuantizaciones GGUF, desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), ademas de los ficheros mmproj necesarios para el procesamiento multimodal.

El modelo esta publicado bajo licencia Apache 2.0, soporta unicamente ingles y esta disenado para uso conversacional. La etiqueta "deprecated" sugiere que el autor original recomienda versiones posteriores o alternativas, por lo que conviene evaluarlo con cautela para nuevos desarrollos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (no se detalla la variante exacta en la informacion disponible) |
| Parametros totales | 26.895.998.464 (aprox. 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un transformer multimodal con capacidad de procesamiento de imagenes (los ficheros mmproj indican proyeccion visual). El modelo base es krummholz-ai/Atlantic-27B-v0.9, con 26,9 mil millones de parametros. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

Las etiquetas de la model card indican especializacion en pesca, silvicultura y retrieval, lo que sugiere un ajuste fino sobre dominios tecnicos concretos. El repositorio de mradermacher contiene unicamente cuantizaciones estaticas; las cuantizaciones con imatrix (pesos ponderados) se distribuyen en un repositorio separado (Atlantic-27B-v0.9-i1-GGUF), lo que puede afectar a la calidad relativa de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento multimodal: incluye ficheros mmproj para entrada de imagenes.
- Recuperacion de informacion (retrieval) en dominios especializados.
- Conocimiento especializado en pesca y silvicultura.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking, vision o audio: vision confirmada por mmproj; thinking y audio no disponibles.

## Casos de uso

- Consulta tecnica sobre pesca: el modelo puede responder preguntas sobre artes de pesca, especies, regulacion o tecnicas, gracias a su ajuste especifico en el dominio.
- Asistencia en silvicultura: interpretacion de documentacion forestal, identificacion de especies a partir de imagenes (con mmproj) y recomendaciones de gestion.
- Recuperacion de informacion documental: integracion en pipelines RAG para dominios tecnicos en ingles, aprovechando su especializacion en retrieval.
- Analisis de imagenes de campo: uso del modulo mmproj para describir o clasificar imagenes relacionadas con pesca y bosques.
- Prototipado en local: al ofrecer cuantizaciones desde 11,2 GB, permite probar el modelo en estaciones de trabajo con GPU de consumo.
- Investigacion academica: evaluacion de modelos especializados en dominios frente a modelos generalistas en tareas de retrieval tecnico.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q4_K_M: aproximadamente 16,8 GB.
  - Q5_K_M: aproximadamente 19,4 GB.
  - Q6_K: aproximadamente 22,2 GB.
  - Q8_0: aproximadamente 28,7 GB.
  - Q2_K: aproximadamente 11,2 GB.
- Anadir el fichero mmproj (0,7-1,0 GB) si se usa la entrada multimodal.
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) para Q4/Q5.
- Cabe en GPU de consumo: si, en RTX 4090/3090 para cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con Q2_K o Q3_K_S y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base es compatible con transformers y endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables identificados en la informacion proporcionada. Se indica "no disponible" para los campos de rendimiento. Como referencia estructural, se puede comparar con otros transformers multimodales de ~27B en GGUF, pero sin datos de rendimiento no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Atlantic-27B-v0.9 (este) | 26,9B | no disponible | Apache 2.0 | GGUF |
| Alternativas de ~27B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta marcado como "deprecated" por el autor de las cuantizaciones; puede no recibir mantenimiento.
- Solo soporta ingles; no es adecuado para produccion en castellano u otros idiomas.
- Es un modelo especializado en pesca, silvicultura y retrieval; su rendimiento en dominios generales puede ser inferior al de modelos generalistas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en dominios tecnicos conviene validar las respuestas con fuentes primarias.
- Las cuantizaciones estaticas de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior.
- No se dispone de informacion sobre sesgos conocidos, longitud de contexto ni datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero al estar marcado como deprecated conviene evaluar alternativas antes de integrarlo en productos.
- El repositorio ocupa 189,4 GB, por lo que la descarga completa requiere espacio considerable; conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-GGUF
- Modelo base: https://huggingface.co/krummholz-ai/Atlantic-27B-v0.9
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Atlantic-27B-v0.9-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Atlantic-27B-v0.9-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
