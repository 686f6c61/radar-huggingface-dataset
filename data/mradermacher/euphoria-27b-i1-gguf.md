# mradermacher/Euphoria-27B-i1-GGUF

## Resumen
Euphoria-27B-i1-GGUF es la version cuantizada con imatrix del modelo ProjectEuphoria/Euphoria-27B, publicada por el cuantizador mradermacher el 20 de diciembre de 2026. Se trata de un modelo orientado a escritura creativa, afinado mediante continued pretraining y aprendizaje por refuerzo guiado por rubricas (rubric-guided RL), con un total de 26.895.998.464 parametros, lo que lo situa en la categoria de 27B denso.

El modelo base fue entrenado sobre los datasets Euphoria-Writing-Corpus-70M y Euphoria-Creative-Writing-Reasoning-SFT-300k, y esta pensado para generar texto narrativo, prosa literaria y razonamiento creativo de alta calidad. La version i1-GGUF ofrece 22 variantes de cuantizacion (desde IQ1_S de 7,8 GB hasta Q6_K de 22,2 GB) generadas con el metodo weighted/imatrix, lo que permite desplegarlo en hardware muy diverso, desde cuadernos de gama alta hasta GPUs de servidor.

La relevancia de esta publicacion radica en que concentra en un solo repositorio un amplio abanico de cuantizaciones del modelo, todas con calidad optimizada mediante imatrix, facilitando la ejecucion local en llama.cpp, Ollama y otro software compatible con GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no disponible el detalle exacto de atencion y capas) |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_XS, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas version i1 con imatrix) |
| Idiomas soportados | Ingles (segun la model card del modelo base) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en formato transformers/HF |

## Arquitectura y entrenamiento
El modelo es un transformer denso de 26.895.998.464 parametros. La model card del modelo base indica que se ha entrenado con continued pretraining sobre el corpus de escritura Euphoria-Writing-Corpus-70M (70 millones de tokens o muestras, el sufijo no aclara la unidad) y refinado con un SFT de razonamiento creativo de 300k ejemplos (Euphoria-Creative-Writing-Reasoning-SFT-300k).

El pipeline declarado en los metadatos de Hugging Face es "reinforcement-learning", y las etiquetas del modelo base incluyen "rubric-guided-rl" y "reinforcement-learning", lo que indica que tras el SFT se aplico una etapa de RL guiada por rubricas para mejorar la calidad de la escritura. No se dispone de informacion sobre el numero total de tokens de preentrenamiento, la composicion detallada del dataset, ni si se uso RLHF o DPO adicional.

La version i1-GGUF ha sido generada por mradermacher con cuantizacion ponderada mediante un fichero imatrix, lo que mejora la calidad respecto a cuantizaciones estaticas equivalentes en tamano.

## Capacidades
- Generacion de texto creativo y prosa literaria en ingles.
- Razonamiento creativo en varios pasos, reforzado mediante rubricas.
- Caso de uso conversacional: el modelo esta etiquetado como "conversational" en el Hub.
- Capacidades de vision: la model card de mradermacher la describe como "vision model" y menciona ficheros mmproj en el repositorio estatico, aunque no se detallan las capacidades visuales concretas.
- Multilingue: no disponible; la model card del modelo base declara solo ingles.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Etiquetas think: no disponible (no se mencionan en la model card).

## Casos de uso
- Generacion de ficcion y narrativa de forma local: el modelo esta especializado en escritura creativa en ingles, por lo que puede usarse para redactar relatos, capitulos de novela y guiones con alta calidad estilistica, ejecutandose en local gracias a las cuantizaciones GGUF de 15-22 GB.
- Asistente de escritura con razonamiento por rubricas: la etapa de rubric-guided RL permite pedirle textos que cumplan criterios concretos (tono, voz narrativa, estructura), adecuado para editoriales o escritores que quieran iterar sobre borradores.
- Prototipado en cuadernos y estaciones de trabajo: las variantes IQ3_M (12,9 GB) e IQ4_XS (15,5 GB) permiten ejecutar el modelo en GPUs consumer de 16-24 GB (por ejemplo, RTX 4080 o RTX 4090) mediante llama.cpp u Ollama, ideal para experimentacion sin coste de API.
- Generacion de datos sinteticos creativos: al ser un modelo afinado para escritura, puede utilizarse para crear corpus de entrenamiento o aumentar datasets de narrativa en pipelines internos.
- Despliegue en servidores con multiples GPUs: las variantes Q5_K_M (19,5 GB) y Q6_K (22,2 GB) ofrecen casi la calidad del modelo original y pueden servirse con llama.cpp o vLLM (si acepta GGUF) en GPUs como A100 o H100.
- Evaluacion comparativa de cuantizaciones: al incluir 22 variantes con imatrix, el repositorio sirve para estudios empiricos de calidad frente a tamano en modelos de 27B, usando el fichero imatrix disponible para generar cuantizaciones propias.
- Integracion en herramientas de escritura conversacional: la etiqueta "conversational" y la compatibilidad con endpoints (endpoints_compatible) permiten conectarlo a interfaces tipo chat con API compatible con OpenAI.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun cuantizacion: entre 7,8 GB (IQ1_S) y 22,2 GB (Q6_K); las variantes recomendadas (Q4_K_M 16,9 GB, Q5_K_M 19,5 GB) requieren en torno a 17-20 GB de VRAM mas overhead de contexto.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para las variantes altas y despliegue concurrente.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) con IQ3_M o IQ4_XS; en GPUs de 12 GB con Q3_K_S o IQ3_XXS, a costa de calidad.
- Despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; tambien LM Studio; TGI y vLLM solo si admitenGGUF o si se convierte el modelo base.
- Latencia y throughput: no disponible.
- El repositorio completo ocupa 306,6 GB, asi que conviene descargar unicamente la cuantizacion deseada y no el repo entero.
- Para modelos con vision, mradermacher indica que los ficheros mmproj estan en el repositorio estatico (Euphoria-27B-GGUF), no en este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Euphoria-27B-i1-GGUF (este) | 26,9B | no disponible | no disponible | GGUF (22 cuantizaciones) | Especializado en escritura creativa, RL por rubricas |
| Euphoria-27B (base) | 26,9B | no disponible | no disponible | transformers/HF | Modelo original sin cuantizar |
| Euphoria-27B-GGUF (static) | 26,9B | no disponible | no disponible | GGUF estatico | Version estatica de mradermacher, sin imatrix |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; el modelo esta entrenado principalmente en ingles y sobre un corpus especifico de escritura creativa, lo que puede sesgar el estilo y el contenido hacia ese dominio.
- Riesgo de alucinacion: como cualquier modelo generativo, puede inventar hechos, citas o referencias, especialmente en contextos no narrativos.
- Limitaciones de idioma: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Restricciones de licencia: la licencia no esta disponible en el Hub, por lo que no se puede asumir uso comercial sin consultar al autor del modelo base (ProjectEuphoria).
- Caveat de cuantizacion: las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S tienen calidad muy reducida segun el propio autor ("for the desperate", "very low quality"); para produccion se recomienda Q4_K_M o superior.
- La model card menciona que es un "vision model", pero los ficheros mmproj no estan en este repositorio, por lo que las capacidades de vision no estan disponibles aqui sin descargar el repo estatico.
- No hay datos publicados de benchmarks ni de longitud de contexto, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- El pipeline declarado es "reinforcement-learning", lo que puede implicar comportamientos de estilo muy marcados; conviene validar en el caso de uso concreto antes de desplegar en produccion.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/mradermacher/Euphoria-27B-i1-GGUF
- Modelo base: https://huggingface.co/ProjectEuphoria/Euphoria-27B
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Euphoria-27B-GGUF
- Pagina de resumen del modelo: https://hf.tst.eu/model#Euphoria-27B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset de escritura: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Writing-Corpus-70M
- Dataset SFT de razonamiento creativo: https://huggingface.co/datasets/ProjectEuphoria/Euphoria-Creative-Writing-Reasoning-SFT-300k
