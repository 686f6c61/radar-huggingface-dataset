# huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF

## Resumen

Huihui-Inkling-2-Mini-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicada por el usuario huihui-ai. El autor aplica una tecnica de abliteracion cruda y experimental sobre las capas 8 a 12 (indexadas desde 0) del transformer, sin ablacionar la parte de expertos del modelo, con el objetivo de eliminar las respuestas de rechazo que el modelo original produce ante ciertas peticiones. El resultado se distribuye en formato GGUF, lo que permite su ejecucion con llama.cpp y herramientas compatibles.

El modelo base es un Mixture-of-Experts (MoE) multimodal de tipo image-text-to-text con aproximadamente 26.070 millones de parametros totales, segun los pesos en safetensors del repositorio. La ventana de contexto indicada en los ejemplos de uso de llama.cpp es de 262.144 tokens. El repositorio empaqueta varias familias de cuantizaciones GGUF procedentes de terceros (unsloth, ISTA-DASLab con GSQ-RCO y ggml-org), lo que explica su gran tamano de 290,9 GB.

La relevancia de esta ficha es doble: por un lado documenta un caso de estudio de abliteracion parcial sobre un MoE multimodal; por otro, advierte de que se trata de una prueba de concepto sin garantias de seguridad, publicada bajo licencia Apache 2.0 pero explicitamente desaconsejada por el propio autor para uso en produccion o en aplicaciones publicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text; transformer con capas de expertos (segun tags del repo) |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con -c 262144) |
| Tipos de cuantizacion | GGUF en varias familias: unsloth, GSQ-RCO y ggml-org; incluye BF16; los pesos ablacionados en GSQ-RCO se convierten a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture-of-Experts multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). La informacion disponible no detalla el numero de expertos, el numero de parametros activos por token ni la composicion del dataset de entrenamiento. Tampoco se especifica si hubo fases de RLHF o DPO en el modelo original.

La intervencion de huihui-ai consiste en una abliteracion parcial: se modifican las direcciones de rechazo en las capas 8 a 12 (indexadas desde 0) del transformer, dejando intacta la parte de expertos del MoE. El autor describe el metodo como una implementacion cruda de prueba de concepto basada en remove-refusals-with-transformers, sin emplear TransformerLens. Las cuantizaciones del directorio GSQ-RCO se obtienen aplicando la ablacion directamente sobre el GGUF original, convirtiendo los pesos afectados a Q8_0, lo que hace que esos ficheros sean ligeramente mas grandes que los pesos de origen.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto combinados (image-text-to-text), con capacidad de responder sobre imagenes.
- Razonamiento de tipo MoE con activacion dispersa de expertos (el numero de expertos activos no esta disponible).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Ejecucion local mediante llama.cpp en formato GGUF.
- Supresion (parcial) de respuestas de rechazo gracias a la abliteracion de las capas 8-12.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como la abliteracion parcial de capas concretas afecta a la tasa de rechazos y a la calidad general de las respuestas, comparandolo con el modelo base sin modificar.
- Evaluacion de tecnicas de cuantizacion: al reunir cuantizaciones de tres origenes (unsloth, GSQ-RCO y ggml-org), permite comparar el efecto de cada pipeline de cuantizacion sobre un mismo modelo ablacionado.
- Procesamiento de documentos largos con imagenes: gracias a los 262.144 tokens de contexto y a la entrada multimodal, puede analizar informes extensos con graficos o capturas intercaladas en un entorno local controlado.
- Experimentacion con llama.cpp en hardware de consumo: los ficheros GGUF permiten probar el modelo en equipos sin GPUs de datacenter, siempre en entornos de prueba aislados.
- Generacion de contenido creativo sin filtros en entornos de investigacion: util para estudiar el comportamiento del modelo en dominios donde el modelo original rechaza peticiones, con revision manual obligatoria de las salidas.
- Docencia y demostraciones sobre riesgos de modelos sin alineacion: sirve para ilustrar en un aula o laboratorio los riesgos de desplegar modelos sin filtros de seguridad.
- Analisis forense de contenido generado: util para construir conjuntos de datos de prueba sobre respuestas no filtradas y evaluar clasificadores de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, un modelo de 26,07 mil millones de parametros en BF16 requiere aproximadamente 52 GB solo para los pesos; en Q8_0 rondaria los 26-28 GB; en cuantizaciones de 4 bits, alrededor de 14-16 GB, sin contar cache KV ni overhead.
- El contexto de 262.144 tokens incrementa de forma notable el consumo de memoria para la cache KV; en la practica conviene reducirlo segun el hardware.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, un modelo de este calibre en BF16 encaja en A100 80 GB o H100; las cuantizaciones de 4 bits pueden caber en GPUs consumer de 16-24 GB (por ejemplo, RTX 4090 o RTX 4080), aunque no hay confirmacion oficial.
- Despliegue: llama.cpp es la via documentada por el autor (ejemplo con llama-cli y -c 262144). Otras opciones como vLLM, Ollama o TGI no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated | 26,07 mil millones | 262.144 tokens | Imagen y texto | Apache 2.0 | Version sin rechazos, GGUF, prueba de concepto |
| thinkingmachines/Inkling-2-Mini | 26,07 mil millones (mismo base) | no disponible | Imagen y texto | Apache 2.0 | Modelo original con alineacion de seguridad |
| unsloth/Inkling-2-Mini-GGUF | no disponible | no disponible | Imagen y texto | Apache 2.0 (heredada) | Cuantizaciones GGUF del modelo base, sin abliterar |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | no disponible | no disponible | Imagen y texto | no disponible | Cuantizaciones GSQ-RCO del modelo base |

## Limitaciones y advertencias

- El propio autor califica la abliteracion como una implementacion cruda de prueba de concepto; solo se ablacionan las capas 8-12 y no la parte de expertos, por lo que la supresion de rechazos es parcial e impredecible.
- Riesgo elevado de generar contenido sensible, controvertido o inapropiado; no ha pasado optimizacion de seguridad.
- No es apto para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- El autor desaconseja su uso directo en produccion o en aplicaciones comerciales de cara al publico y recomienda entornos de investigacion, prueba o controlados.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje y agravado por la falta de evaluacion del modelo ablacionado.
- Idiomas soportados no declarados; el rendimiento fuera del ingles (o de los idiomas del modelo base) es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el autor declina responsabilidad alguna por las consecuencias derivadas del uso del modelo.
- El repositorio pesa 290,9 GB por acumular varias familias de cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- El contexto de 262.144 tokens exige mucha memoria; reducirlo con -c en llama.cpp si el hardware no lo soporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Documentacion de unsloth para Inkling-2-Mini: https://unsloth.ai/docs/models/inkling-2-mini
- Cuantizaciones GSQ-RCO: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Cuantizaciones ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Metodo de abliteracion de referencia: https://github.com/Sumandora/remove-refusals-with-transformers
- Ko-fi del autor: https://ko-fi.com/huihuiai
