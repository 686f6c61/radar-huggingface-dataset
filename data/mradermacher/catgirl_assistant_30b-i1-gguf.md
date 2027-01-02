# mradermacher/Catgirl_Assistant_30B-i1-GGUF

## Resumen

Catgirl_Assistant_30B-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo imatrix, del modelo SicariusSicariiStuff/Catgirl_Assistant_30B, un ajuste fino de 30B orientado a roleplay, escritura creativa y asistencia conversacional con una persona de personaje felina (nekomimi). Lo publica mradermacher, un conocido cuantizador de la comunidad open source, y esta pensado para ejecucion local en herramientas compatibles con GGUF como llama.cpp, Ollama o LM Studio.

El modelo base cuenta con 27.854.794.240 parametros en pesos completos (etiquetado comercialmente como 30B por su origen), esta entrenado sobre el dataset SicariusSicariiStuff/UBW_Tapestries y hereda la licencia Apache 2.0. Su relevancia actual radica en que permite desplegar un modelo conversacional de gran tamano en hardware de consumo gracias a las cuantizaciones IQ que reducen el peso hasta aproximadamente 10,8 GB en i1-Q2_K, manteniendo el enfoque en roleplay sin censura y generacion de ficcion.

La model card identifica el modelo como multimodal (menciona archivos mmproj en el repositorio estatico), aunque los detalles de vision no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles especificos no disponibles) |
| Parametros totales | 27.854.794.240 (etiquetado como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1 con imatrix: Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix); modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

Se trata de un modelo transformer de tipo decoder-only de aproximadamente 27,9 mil millones de parametros, ajustado a partir de un modelo base no especificado en la informacion disponible. El repositorio original indica un ajuste fino sobre el dataset SicariusSicariiStuff/UBW_Tapestries, orientado a conversacion de personaje, roleplay y escritura creativa. No se documentan el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

La innovacion principal de esta version es la cuantizacion con imatrix (importancia ponderada) realizada por mradermacher, que permite obtener cuantizaciones de alta calidad en rangos muy bajos de bits, desde IQ1 hasta Q6_K, facilitando la ejecucion local en GPU de consumo. La model card menciona que, al tratarse de un modelo de vision, los archivos mmproj correspondientes estarian en el repositorio estatico (Catgirl_Assistant_30B-GGUF), aunque no se detallan las capacidades de vision.

## Capacidades

- Generacion de texto y escritura creativa de ficcion e historias.
- Roleplay y conversacion de personaje con persona felina (nekomimi, estilo kawaii y tsundere segun las etiquetas).
- Asistencia conversacional sin censura (etiqueta "uncensored").
- Capacidades multilingues: solo ingles segun los metadatos.
- Posible soporte multimodal (vision) segun la model card, con archivos mmproj en el repositorio estatico; detalles no disponibles.
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Roleplay interactivo en local: el modelo gestiona conversaciones multi-turno con un personaje nekomimi coherente, encajando con su ajuste fino sobre datasets de ficcion y conversacion.
- Escritura creativa y generacion de historias: util para redactar relatos y ficcion con tono kawaii o tsundere, su nicho principal segun las etiquetas del modelo.
- Asistentes de personaje en proyectos de videojuegos o novelas visuales: se puede integrar como backend de dialogos para personajes NPC con una voz consistente.
- Experimentacion en investigacion sobre personalidad y tuning de personajes: sirve como caso de estudio de ajuste fino orientado a personas concretas en modelos de 30B.
- Despliegue en entornos sin conexion: las cuantizaciones IQ permiten ejecutarlo en estaciones de trabajo locales sin depender de servicios en la nube.
- Prototipado de interfaz conversacional en escritorio con Ollama o LM Studio: el formato GGUF y la amplia gama de cuantizaciones facilitan pruebas rapidas en hardware modesto.
- Generacion de contenido para comunidades de fan fiction y bots de chat, dado su enfoque sin censura y de roleplay.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion): ~10,8 GB en i1-Q2_K; el rango de cuantizaciones disponibles abarca desde ~10 GB hasta mas de 30 GB en Q6_K.
- GPU recomendadas: para cuantizaciones medias (Q4_K_M o superior), GPUs con 24 GB como RTX 3090/4090 o A6000; para cuantizaciones bajas (IQ2/IQ3), GPUs de 12-16 GB como RTX 4070 Ti o 4080.
- Cabe en GPU de consumo: si, especialmente en RTX 4090 y RTX 3090 con cuantizaciones Q4 o inferiores; en GPUs de 12 GB solo caben cuantizaciones muy bajas como IQ2 o Q2_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier backend compatible con GGUF; los archivos mmproj, si existen, permitirian despliegue multimodal.
- Latencia y throughput estimados: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Catgirl_Assistant_30B-i1-GGUF | 27,9B | no disponible | sin benchmarks | Apache 2.0 | GGUF en Hugging Face |
| Catgirl_Assistant_30B (base) | 27,9B | no disponible | sin benchmarks | Apache 2.0 | full weights en Hugging Face |
| Catgirl_Assistant_30B-GGUF (estatico) | 27,9B | no disponible | sin benchmarks | Apache 2.0 | GGUF en Hugging Face |
| Modelos de roleplay 30B alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un ajuste de roleplay sin censura, puede producir contenido inapropiado o no seguro en contextos profesionales.
- Riesgo de alucinacion: no evaluado en la informacion; los modelos de roleplay suelen priorizar coherencia de personaje sobre precision factual.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base original y los datos de entrenamiento pueden tener condiciones adicionales no detalladas aqui.
- Caveat de produccion: las cuantizaciones IQ1 e IQ2 degradan la calidad de forma notable; para uso serio se recomienda Q4_K_M o superior. La cuantizacion i1-Q2_K es el unico archivo listado con tamano concreto en la model card (10,8 GB), lo que la hace poco adecuada para tareas exigentes.
- El modelo esta etiquetado como "uncensored", por lo que conviene aplicar filtros o politicas de contenido antes de exponerlo a usuarios finales.
- Aviso de contenido: la model card contiene terminos como "schizorambling" y "shitposting" en las etiquetas, indicando datos de entrenamiento de baja formalidad.

## Enlaces

- Repositorio GGUF imatrix: https://huggingface.co/mradermacher/Catgirl_Assistant_30B-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Catgirl_Assistant_30B-GGUF
- Modelo base: https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B
- Dataset de entrenamiento: https://huggingface.co/datasets/SicariusSicariiStuff/UBW_Tapestries
- Pagina de resumen de cuantizaciones de mradermacher: https://hf.tst.eu/model#Catgirl_Assistant_30B-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos a mradermacher: https://huggingface.co/mradermacher/model_requests
