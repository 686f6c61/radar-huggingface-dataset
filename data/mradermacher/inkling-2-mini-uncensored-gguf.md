# mradermacher/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es la distribucion en formato GGUF del modelo OpenUncensored/Inkling-2-Mini-Uncensored, una variante "abliterated" (con los mecanismos de rechazo eliminados mediante intervencion sobre las activaciones internas) del modelo base Inkling-2-Mini. La publica mradermacher, un conocido cuantizador de la comunidad de Hugging Face que genera versiones GGUF de modelos populares para su uso en llama.cpp y entornos de inferencia local. El modelo cuenta con aproximadamente 26.070 millones de parametros totales segun los pesos en safetensors del modelo base.

La relevancia de esta ficha radica en dos aspectos. Por un lado, el modelo base emplea una arquitectura poco comun: un transformer con bucles (looped transformer) y mezcla de expertos (MoE), segun las etiquetas de la model card, lo que sugiere un diseno orientado a reutilizar capas computacionales para aumentar la profundidad efectiva sin incrementar proporcionalmente el coste. Por otro lado, la variante "uncensored" elimina los rechazos del modelo original, lo que la hace atractiva para investigadores que estudian alineamiento, seguridad y comportamiento de modelos, pero tambien plantea riesgos evidentes para despliegues en produccion.

La distribucion incluye cuantizaciones estaticas desde Q2_K hasta Q8_0, ademas de ficheros mmproj para capacidades multimodales (vision), lo que permite ejecutar el modelo en hardware de consumo con distintos compromisos de calidad y tamano. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y mezcla de expertos (MoE), segun etiquetas de la model card |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no detalla la arquitectura interna mas alla de las etiquetas, que indican un transformer con bucles ("looped-transformer") y mezcla de expertos ("moe"). Un transformer con bucles reutiliza un bloque de capas varias veces, lo que aumenta la profundidad efectiva del calculo sin multiplicar el numero de parametros del bloque; combinado con MoE, el modelo puede activar solo un subconjunto de expertos por token, reduciendo el coste computacional respecto a un modelo denso del mismo tamano total. No se dispone de informacion sobre el numero de parametros activos, el numero de expertos, el numero de bucles ni la dimension oculta.

Tampoco se especifican en la informacion disponible los datos de entrenamiento: numero de tokens, composicion del corpus, uso de RLHF/DPO u otras tecnicas de alineamiento. La variante "Uncensored" del modelo base se ha obtenido mediante "abliteration" (eliminacion de rechazos mediante intervencion sobre las direcciones de activacion asociadas a la negativa a responder), segun las etiquetas "abliterated", "abliteration" y "refusal-removal". Las etiquetas "nvfp4" y "mxfp8" sugieren que el modelo base o sus pesos podrian estar preparados para formatos de precision reducida (FP4/FP8) en hardware compatible, aunque no se detalla su uso en la cuantizacion GGUF.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales de vision: la distribucion incluye ficheros mmproj (Q8_0 y f16) que habilitan el procesamiento de imagenes en llama.cpp.
- Comportamiento sin rechazos ("uncensored"): el modelo no aplica las negativas tipicas del modelo base ante solicitudes que este rechazaria.
- Razonamiento y generacion de codigo: no se documenta explicitamente en la informacion disponible, pero es esperable en un modelo de ~26B; no hay confirmacion en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Modo "thinking" u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como cambia el comportamiento de un modelo al eliminar los mecanismos de rechazo, comparando respuestas con la version original del modelo base en experimentos controlados.
- Analisis de robustez de filtros de contenido: util para evaluar si los sistemas de moderacion externos detectan contenido problematico que un modelo abliterated podria generar, sin necesidad de usar el modelo en produccion.
- Evaluacion de arquitecturas con bucles y MoE: investigadores interesados en el rendimiento de transformers con bucles pueden ejecutar el modelo en local con llama.cpp y medir latencia, calidad y uso de memoria en distintas cuantizaciones.
- Procesamiento de imagenes en local: gracias a los ficheros mmproj, se puede usar el modelo para tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos sin conexion, con la cuantizacion Q4_K_M (17,6 GB) como compromiso razonable.
- Generacion de texto creativo sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles, donde el modelo base podria negarse a continuar; requiere revision humana por los riesgos asociados.
- Despliegue en hardware de consumo para experimentacion: con cuantizaciones Q2_K (11,0 GB) o Q3_K_S (12,7 GB) el modelo puede ejecutarse en GPUs de consumo con 12-16 GB de VRAM, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Analisis de sesgos y toxicidad: el modelo puede emplearse como sujeto de estudio para medir la prevalencia de sesgos y contenido toxico cuando se eliminan las barreras de rechazo, comparando con modelos alineados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizacion no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas; solo se referencia un grafico externo de perplejidad de tipos de cuantizacion (ikawrakow) y un analisis de Artefact2 sobre calidad de cuantizaciones, sin cifras concretas para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano del fichero GGUF, sin contar overhead de contexto y cache KV):
  - Q2_K: 11,0 GB
  - Q3_K_S: 12,7 GB; Q3_K_M: 13,8 GB; Q3_K_L: 14,3 GB
  - IQ4_XS: 14,9 GB
  - Q4_K_S: 16,2 GB; Q4_K_M: 17,6 GB
  - Q5_K_S: 18,7 GB; Q5_K_M: 20,0 GB
  - Q6_K: 23,6 GB
  - Q8_0: 27,9 GB
  - mmproj (vision): 0,4 GB (Q8_0) o 0,7 GB (f16)
- GPU recomendadas: para Q8_0 y Q6_K, GPUs con 24 GB o mas (RTX 3090/4090, A100 40GB, H100). Para Q4_K_M, GPUs de 24 GB con margen para contexto. Para Q2_K y Q3_K_S, GPUs de 12-16 GB (RTX 3060 12GB, RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_M en GPUs de 12-24 GB; Q5 y superiores requieren 24 GB o mas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama (importando el GGUF), y servidores compatibles con la API de endpoints (la model card indica `endpoints_compatible`). Para el modelo base en safetensors, vLLM o TGI si la arquitectura esta soportada (no confirmado).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas (parametros activos, contexto) del modelo base en la informacion proporcionada, por lo que una comparativa cuantitativa fiable no es posible. A continuacion se comparan caracteristicas estructurales conocidas con alternativas de tamano y proposito similares, indicando "no disponible" donde falta informacion.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | ~26,07 B | no disponible | Apache 2.0 | GGUF, safetensors (base) | MoE con bucles, abliterated, vision |
| Modelo base Inkling-2-Mini (referencia) | no disponible | no disponible | no disponible | no disponible | Version alineada del que deriva este |
| Alternativas de ~24-32B densos (p. ej. familia Qwen o Mistral) | ~24-32 B | 32k-128k tipicamente | Apache 2.0 o similar | GGUF, safetensors | Densos, sin abliteration; datos concretos no verificados en esta ficha |

No se han identificado en la informacion disponible modelos comparables directos con arquitectura de bucles y MoE de este mismo autor o familia.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: no aplica los rechazos del modelo base, por lo que puede generar contenido danino, ilegal o sexualmente explicito. No es adecuado para produccion sin moderacion externa y revision humana.
- Idioma limitado al ingles: el campo `language` solo declara `en`; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; como todo modelo generativo, puede producir afirmaciones falsas con apariencia de veracidad.
- Sesgos conocidos: no se documentan en la model card; la eliminacion de rechazos puede amplificar sesgos y contenido toxico presente en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado; la licencia no exime de cumplir normativa aplicable (por ejemplo, en materia de contenido ilegal).
- Cuantizaciones de baja calidad: Q2_K y Q3_K_M estan marcadas por el autor como de menor calidad; para uso serio se recomienda Q4_K_M o superior.
- Sin datos de contexto ni de parametros activos: no es posible estimar con precision el coste de inferencia en escenarios de contexto largo.
- Fecha de creacion futura en los metadatos (2026-11-25): inconsistencia que conviene verificar antes de confiar en la fecha del repositorio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-Uncensored-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
