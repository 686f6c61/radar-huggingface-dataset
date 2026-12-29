# mradermacher/Finch-14B-GGUF

## Resumen

Finch-14B-GGUF es la distribucion en formato GGUF del modelo minnesotanlp/Finch-14B, a cargo del cuantizador mradermacher. El modelo original es un LLM de 14.768.307.200 parametros (14,8 mil millones) desarrollado por Minnesota NLP, ajustado y entrenado con tecnicas de evolution-fine-tuning, busqueda evolutiva y operadores de mutacion orientados a descubrimiento cientifico y optimizacion de codigo. Esta version GGUF facilita la inferencia local en CPU y GPU mediante llama.cpp y sus derivados, sin necesidad de depender de transformers o de infraestructura de servidor dedicada.

El modelo se presenta como una opcion para tareas de busqueda, descubrimiento y generacion de codigo, con un enfoque en el idioma ingles y licencia Apache 2.0. Su relevancia actual radica en que combina un tamano de 14B, manejable en GPU de consumo con cuantizaciones de 4 y 5 bits, con un ciclo de entrenamiento orientado a la optimizacion evolutiva de codigo. Esta ficha documenta la version GGUF, por lo que las especificaciones de arquitectura, entrenamiento y capacidades se heredan del modelo base cuando estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la informacion) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica segun la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; no hay quants ponderadas/imatrix por parte de mradermacher por el momento) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el repositorio original en formato transformers/Hugging Face) |

## Arquitectura y entrenamiento

Finch-14B se entrena y ajusta mediante tecnicas de evolution-fine-tuning y busca evolutiva, con mid-training sobre el dataset minnesotanlp/Finch-Collection. El entrenamiento incorpora un operador de mutacion (mutation-operator) orientado a descubrimiento cientifico y optimizacion de codigo, lo que sugiere un proceso iterativo de generacion, evaluacion y seleccion de variantes de codigo o hipotesis. No se especifica en la informacion disponible si hay RLHF o DPO, ni el numero exacto de tokens de entrenamiento o la composicion detallada del dataset.

La version GGUF que se documenta ha sido producida con un convert_type "hf" y quantize_version 2, generando cuantizaciones estaticas sin fichero imatrix. Se ofrecen desde 5,9 GB (Q2_K) hasta 15,8 GB (Q8_0) en disco, lo que permite desplegar el modelo en maquinas con distintas capacidades de memoria. La arquitectura subyacente no se detalla en la model card, aunque el tamano de 14,8B parametros y el pipeline etiquetado como conversational indican un LLM denso de propositos generales con capacidad de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta conversational).
- Optimizacion de codigo y descubrimiento cientifico mediante entrenamiento con busqueda evolutiva y operadores de mutacion.
- Razonamiento y generacion de codigo en el dominio de terapia genetica y biologia sintetica, segun las etiquetas discovery y scientific-discovery.
- Uso en el ecosistema transformers y en llama.cpp/Ollama gracias al formato GGUF.
- Soporte de cuantizacion desde 2 a 8 bits para ajustar calidad frente a requisitos de memoria.
- Capacidades multilingues: solo ingles documentado.
- Tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en pipelines de optimizacion evolutiva: el modelo puede proponer mutaciones y variantes de funciones o scripts que luego se evaluan automaticamente, aprovechando su ajuste con operador de mutacion.
- Descubrimiento cientifico asistido: generar hipotesis y disenos experimentales en dominios como terapia genetica o biologia sintetica, donde las etiquetas del modelo indican especializacion.
- Prototipado de herramientas de investigacion en local: al distribuirse en GGUF, se puede integrar en scripts de Python via llama-cpp-python o en interfaces como Ollama para experimentos offline sin GPU de datacenter.
- Exploracion de mutaciones en agentes de optimizacion de codigo: usar el modelo como generador de candidatos dentro de un bucle de evaluacion y seleccion en problemas de optimizacion combinatoria o de rendimiento.
- Chat tecnico en ingles para desarrolladores: conversaciones multi-turno sobre diseno de experimentos, algoritmos evolutivos y analisis de resultados, usando las cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y velocidad.
- Servidor local en estacion de trabajo: despliegue en una workstation con GPU consumer para tareas de generacion de codigo y analisis cientifico, sin depender de APIs externas, gracias a la licencia Apache 2.0 y a los ficheros GGUF de 8 a 10 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB con Q2_K, 8,7 GB con Q4_K_S, 9,1 GB con Q4_K_M, 10,6 GB con Q5_K_M, 12,2 GB con Q6_K y 15,8 GB con Q8_0; a esos numeros hay que anadir el overhead de contexto y KV cache.
- GPU recomendadas: no disponible de forma especifica en la informacion; por tamano, cuantizaciones Q4 y Q5 caben en GPUs consumer de 12 y 16 GB, y Q8_0 requiere 16-24 GB.
- Cabe en consumer GPU: si, para cuantizaciones Q2_K a Q5_K_M en tarjetas de 8, 12 y 16 GB; Q6_K y Q8_0 requieren al menos 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien el repositorio original en transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo ni de alternativas concretas en la informacion disponible, por lo que no se pueden construir comparativas cuantitativas fiables. Como referencia estructural, se trata de un LLM denso de 14,8B con licencia Apache 2.0 y distribucion GGUF, comparable en formato a otras cuantizaciones GGUF de modelos de 14B realizadas por el mismo autor, pero sin datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Solo se documenta soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La model card no detalla la arquitectura, el contexto maximo, el dataset de entrenamiento (mas alla del enlace a Finch-Collection) ni datos de alineacion (RLHF/DPO), lo que dificulta evaluar el comportamiento en produccion.
- Riesgo de alucinacion no evaluado en la informacion disponible; aplicar validacion en tareas de codigo y cientificas.
- Las cuantizaciones de baja precision (Q2_K, Q3_*) degradan la calidad; para produccion se recomiendan Q4_K_M o superiores.
- No hay quants ponderadas/imatrix publicadas por mradermacher en el momento de la ficha; podrian solicitarse via Community Discussion.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- El modelo se publico el 2026-12-29 con 0 descargas y 0 likes en el momento de la ficha; se trata de un lanzamiento inicial sin validacion de comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Finch-14B-GGUF
- Modelo base: https://huggingface.co/minnesotanlp/Finch-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/minnesotanlp/Finch-Collection
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Finch-14B-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- nethype GmbH: https://www.nethype.de/
- Perfil de nicoboss: https://huggingface.co/nicoboss
