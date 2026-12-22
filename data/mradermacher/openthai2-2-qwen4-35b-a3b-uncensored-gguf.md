# mradermacher/OpenThai2.2-Qwen4-35b-a3b-uncensored-GGUF

## Resumen

OpenThai2.2-Qwen4-35b-a3b-uncensored-GGUF es la version cuantizada en formato GGUF del modelo mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) orientado al tailandes y al ingles. Lo publica mradermacher, conocido por generar cuantizaciones GGUF de modelos abiertos para su uso en llama.cpp y entornos de inferencia local. El modelo base deriva de la familia Qwen4 y ha sido sometido a un proceso de "abliteration" (ablacion de la direccion de rechazo) para eliminar las respuestas de negativa del modelo.

La relevancia de esta ficha radica en que combina tres caracteristicas poco frecuentes: especializacion en tailandes, arquitectura MoE con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos (segun la nomenclatura a3b), y una variante sin censura. El repositorio GGUF ofrece 13 cuantizaciones estaticas (desde Q2_K de 25,7 GB hasta Q8_0 de 60,4 GB) mas dos ficheros mmproj para capacidades multimodales, lo que permite desplegar el modelo en hardware muy diverso.

El modelo se publica bajo licencia Apache 2.0 y esta etiquetado para conversacion en tailandes e ingles. Su tamano total de pesos (56.376.690.560 parametros) y el tamano del repositorio (413,0 GB) reflejan la suma de todas las cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de Qwen4 |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura "a3b" sugiere ~3.000 millones, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts (MoE), segun las etiquetas del repositorio y la nomenclatura "35b-a3b" del nombre. La arquitectura base procede de la familia Qwen4, aunque la model card no detalla la configuracion exacta de expertos, el numero de capas ni la dimension de los estados ocultos. Los metadatos del Hub indican 56.376.690.560 parametros totales, un valor que no coincide con los "35b" del nombre comercial, probablemente porque el nombre refleja los parametros activos o una convencion de nombrado del autor original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si menciona explicitamente que el modelo base ha sido "abliterated" mediante "refusal-direction-ablation", una tecnica que identifica y elimina la direccion del espacio de activaciones asociada a las respuestas de rechazo. La cuantizacion la realiza mradermacher con cuantizaciones estaticas (sin imatrix ponderada, que el autor indica no estar disponible en el momento de la publicacion). Se incluyen ficheros mmproj (Q8_0 y f16) que sugieren soporte multimodal, aunque la model card no detalla que modalidades cubre.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Razonamiento y respuesta a instrucciones en un modelo de tipo chat.
- Capacidades multimodales: la presencia de ficheros mmproj-Q8_0 y mmproj-f16 indica soporte de entrada multimodal (probablemente vision), aunque no se detalla en la model card.
- Comportamiento sin censura: la ablacion de la direccion de rechazo reduce las negativas del modelo a peticiones que otros modelos rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a tailandes e ingles segun las etiquetas del repositorio.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno en tailandes con un rendimiento nativo, algo poco comun en modelos abiertos, lo que lo hace adecuado para empresas que operan en Tailandia y necesitan un asistente conversacional desplegado en local.
- Traduccion y adaptacion tailandes-ingles: al estar entrenado en ambos idiomas, puede usarse para tareas de traduccion, resumen o reescritura entre tailandes e ingles en pipelines documentales.
- Generacion de contenido sin restricciones editoriales: la variante "uncensored" permite su uso en aplicaciones donde las negativas del modelo resultan problematicas, como generacion creativa, analisis de contenido sensible o investigacion sobre sesgos y seguridad.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, es util para estudiar el efecto de la ablacion de la direccion de rechazo en el comportamiento del modelo, comparandolo con la version original.
- Despliegue en hardware de consumo: gracias a las cuantizaciones GGUF (Q4_K_M de 36,7 GB, Q3_K_M de 29,6 GB), puede ejecutarse en estaciones de trabajo con 32-48 GB de VRAM o en configuraciones con offloading a CPU mediante llama.cpp.
- Procesamiento multimodal local: los ficheros mmproj permiten incorporar entrada de imagenes en entornos locales usando llama.cpp, util para tareas de descripcion de imagenes o extraccion de informacion visual en tailandes.
- Prototipado rapido con Ollama o llama.cpp: al ser GGUF, se integra directamente en estas herramientas para pruebas de concepto sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K (25,7 GB): ~26-28 GB de VRAM.
  - Q3_K_M (29,6 GB): ~30-32 GB de VRAM.
  - IQ4_XS (31,8 GB): ~32-34 GB de VRAM.
  - Q4_K_M (36,7 GB): ~37-40 GB de VRAM.
  - Q5_K_M (41,6 GB): ~42-45 GB de VRAM.
  - Q6_K (51,8 GB): ~52-55 GB de VRAM.
  - Q8_0 (60,4 GB): ~61-64 GB de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (2x RTX 4090 de 24 GB para cuantizaciones Q4 o inferiores con offloading parcial).
- Cabe en GPU de consumo: si, en cuantizaciones Q2_K a Q4_K_S con offloading parcial a CPU; en una RTX 4090 de 24 GB solo cabe con offloading sustancial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y otros motores compatibles con GGUF. Para el modelo base en transformers, vLLM o TGI (no confirmado para esta variante cuantizada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OpenThai2.2-Qwen4-35b-a3b-uncensored-GGUF | 56,4B totales (MoE) | no disponible | th, en | Apache 2.0 | GGUF | Version abliterated, cuantizaciones estaticas |
| mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored | 56,4B totales (MoE) | no disponible | th, en | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Qwen4 (familia base) | no disponible | no disponible | multilingue | no disponible | no disponible | Arquitectura de referencia |

No se dispone de datos suficientes para comparar el rendimiento con alternativas concretas como Typhoon, SeaLLM u otros modelos especializados en tailandes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; la ablacion de la direccion de rechazo puede incrementar la probabilidad de generar contenido sensible o inapropiado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo de lenguaje, puede generar informacion falsa con apariencia de veracidad.
- Limitaciones de contexto o idioma: el soporte se limita a tailandes e ingles; no se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la tecnica de abliteration pueden tener implicaciones legales o eticas que el usuario debe evaluar.
- Caveats para produccion: la ausencia de benchmarks publicados impide estimar su calidad frente a alternativas; las cuantizaciones estaticas (sin imatrix) pueden degradar la calidad en comparacion con cuantizaciones ponderadas; el tamano del repositorio (413 GB) y el numero de ficheros pueden complicar la gestion de descargas.
- La model card no detalla la configuracion de expertos ni el mecanismo exacto de ablacion, lo que limita la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/OpenThai2.2-Qwen4-35b-a3b-uncensored-GGUF
- Modelo base: https://huggingface.co/mondxy/OpenThai2.2-Qwen4-35b-a3b-uncensored
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#OpenThai2.2-Qwen4-35b-a3b-uncensored-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos (mradermacher): https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
