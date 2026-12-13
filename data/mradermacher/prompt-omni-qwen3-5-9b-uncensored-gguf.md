# mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF

## Resumen

Prompt-Omni-Qwen3.5-9B-Uncensored es un modelo de lenguaje multimodal (VLM) de aproximadamente 8.950 millones de parametros, derivado de la familia Qwen3.5 y publicado por el usuario master-is-six. Se trata de una variante "uncensored" y "abliterated", es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteration para reducir la tasa de negativas del modelo. La version aqui descrita es la cuantizacion estatica en formato GGUF realizada por mradermacher, pensada para inferencia local en hardware de consumo.

El modelo esta orientado a tareas de ingenieria de prompts y generacion de prompts para imagenes, ademas de conservar capacidades conversacionales y multimodales propias de la base Qwen3.5. Su relevancia actual radica en que ofrece un VLM de ~9B con licencia Apache 2.0 y multiples niveles de cuantizacion (desde Q2_K hasta f16), lo que permite desplegarlo en GPUs de gama media y en CPU mediante llama.cpp.

La informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada. La model card se centra en los detalles de cuantizacion y no aporta datos tecnicos sobre el entrenamiento ni resultados de evaluacion, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5 (detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado post-entrenado ("post-trained") de la familia Qwen3.5, con un proceso de abliteration aplicado sobre el modelo base para eliminar la direccion de rechazo en el espacio de activaciones. La model card lo etiqueta como "dual-mode-uncensored" y "zero-refusal", lo que sugiere la existencia de modos de comportamiento diferenciados, aunque no se documenta el mecanismo concreto. La componente multimodal se distribuye como fichero mmproj separado (proyeccion visual), compatible con llama.cpp.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card del repositorio de cuantizacion no incluye estos datos y el modelo base no los detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagenes como entrada (VLM multimodal, via fichero mmproj).
- Generacion y refinado de prompts para modelos de imagen (prompt engineering, image-prompt).
- Comportamiento "uncensored" con tasa de rechazo reducida mediante abliteration.
- Modo dual de comportamiento segun el tag "dual-mode-uncensored" (mecanismo no documentado).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de prompts para modelos de difusion: el modelo puede transformar descripciones vagas en prompts detallados y estructurados para generadores de imagenes, aprovechando su entrenamiento especifico en image-prompt.
- Asistencia en ingenieria de prompts: util para iterar y optimizar prompts de sistemas LLM, ya que combina conocimiento conversacional con la especializacion declarada en prompt-engineering.
- Descripcion y analisis de imagenes en local: gracias a la componente multimodal (mmproj) y a las cuantizaciones ligeras, puede ejecutarse en equipos sin GPU dedicada para tareas de captioning o extraccion de informacion visual.
- Prototipado de asistentes conversacionales sin restricciones de contenido: adecuado para entornos de investigacion donde se necesita estudiar el comportamiento del modelo sin capas de rechazo, con la debida supervision.
- Despliegue en CPU o GPUs de gama media: las cuantizaciones Q4_K_S y Q4_K_M (5,5-5,8 GB) permiten inferencia en portatiles con 8 GB de RAM/VRAM mediante llama.cpp.
- Experimentacion academica sobre abliteration: sirve como caso de estudio para comparar el comportamiento de un modelo con y sin capas de rechazo en tareas controladas.
- Traduccion y generacion bilingue ingles-chino: util para flujos de trabajo que requieran ambos idiomas, aunque sin garantias de calidad fuera de ese par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (aproximada, segun tamano de fichero):
  - Q2_K: ~4,0 GB
  - Q3_K_M: ~4,8 GB
  - Q4_K_S / Q4_K_M: ~5,5-5,8 GB
  - Q5_K_M: ~6,6 GB
  - Q6_K: ~7,5 GB
  - Q8_0: ~9,6 GB
  - F16: ~18,0 GB
  - Sumar ~0,7-1,0 GB adicionales si se usa la componente multimodal (mmproj).
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o superior; Q8_0 requiere 12-16 GB (RTX 4070 Ti, RTX 4080); F16 requiere 24 GB (RTX 4090, A100 40 GB).
- Cabe en GPU de consumo: si, en todas las cuantizaciones hasta Q8_0 en GPUs de 12 GB o mas; las cuantizaciones Q4 caben en 8 GB.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion/importacion), y cualquier runtime compatible con GGUF; para la parte multimodal se requiere llama.cpp con soporte mmproj.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prompt-Omni-Qwen3.5-9B-Uncensored (este) | 8,95B | no disponible | Apache 2.0 | GGUF, safetensors | VLM uncensored, en/zh |
| Qwen3.5-9B base (familia) | ~9B | no disponible | no disponible | safetensors | Modelo original con capas de rechazo |
| Alternativas de ~9B uncensored | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificables |

No se dispone de informacion suficiente para establecer comparaciones cuantitativas con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Al ser un modelo abliterated/uncensored, puede generar contenido inapropiado, ofensivo o danino; requiere supervision y filtros externos en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan estimarlo.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada; no se debe asumir una ventana grande sin verificacion empirica.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluaciones de seguridad traslada al integrador toda la responsabilidad legal y etica.
- La model card del repositorio de cuantizacion no documenta el proceso de entrenamiento ni el comportamiento del "modo dual", lo que dificulta la reproducibilidad.
- El tamano del repositorio (83,5 GB) incluye todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/master-is-six/Prompt-Omni-Qwen3.5-9B-Uncensored
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Prompt-Omni-Qwen3.5-9B-Uncensored-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Prompt-Omni-Qwen3.5-9B-Uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
