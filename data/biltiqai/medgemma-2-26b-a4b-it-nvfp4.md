# biltiqai/medgemma-2-26B-A4B-it-NVFP4

## Resumen

MedGemma 2 26B-A4B IT NVFP4 es una cuantización de precisión NVFP4 del checkpoint oficial de Google `google/medgemma-2-26B-A4B-it`, publicada por BiltIQ AI. El modelo base es un modelo multimodal de tipo image-text-to-text orientado al dominio médico, con arquitectura Mixture of Experts (la nomenclatura A4B indica aproximadamente 4 mil millones de parámetros activos sobre un total de 26 mil millones). Esta versión cuantizada está pensada para servir el modelo en hardware NVIDIA Blackwell, concretamente en la plataforma GB10, mediante vLLM.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un modelo médico multimodal de gran tamaño en formato de 4 bits, con un peso total de 18,79 GB repartido en dos shards, lo que lo hace viable en equipos de gama workstation con memoria unificada. El autor reporta una pérdida de precisión muy contenida frente al BF16 original: 278 respuestas correctas frente a 282 sobre un conjunto de 409 casos, una diferencia de −0,98 puntos porcentuales con intervalo de confianza del 95 % de −3,42 a +1,47.

Se trata de una cuantización post-entrenamiento (PTQ) realizada con NVIDIA Model Optimizer, calibrada específicamente sobre los expertos enrutados del modelo. No es un modelo nuevo ni un fine-tuning: es el mismo checkpoint de Google con los pesos comprimidos y un cast de la caché KV a FP8. Su uso y redistribución quedan sujetos a la licencia Health AI Developer Foundations (HAI-DEF) de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformer multimodal image-text-to-text; 26B totales con ~4B activos |
| Parametros totales | 26 mil millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | ~4 mil millones (aproximado, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en formato NVIDIA FP4) con calibracion de expertos enrutados y cast de cache KV a FP8 |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (HAI-DEF, Google) |
| Formato de pesos | safetensors (dos shards, 18,79 GB / 17,50 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos, en el que solo una fracción de los parámetros (del orden de 4 mil millones) se activa por token, lo que reduce el coste computacional por inferencia frente a un modelo denso de 26 mil millones. Procesa entradas de imagen y texto y genera texto, de ahí su pipeline `image-text-to-text`. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original de Google.

La innovación técnica de esta publicación concreta es la cuantización. Se aplicó la receta NVFP4 de NVIDIA Model Optimizer (revisión `d63def42`) para expertos, calibrada con 512 artículos de entrenamiento de CNN/DailyMail y hasta 512 tokens por artículo. Los pesos se exportaron en dos shards de 18,79 GB totales. El autor indica que se desactiva el modo de razonamiento (thinking) en las evaluaciones y que el servicio debe realizarse con la configuración de vLLM probada en su launcher público para GB10. No se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento en el dominio médico, heredadas del modelo base MedGemma 2.
- Procesamiento de imagen y texto conjuntamente (image-text-to-text): lectura de documentos, informes y viñetas médicas.
- Respuesta a preguntas clínicas de opción múltiple y de sí/no (evaluado en PubMedQA, MedMCQA y VQA-RAD).
- Extracción y verificación de listas de documentos en flujos administrativos sanitarios (prueba PM-JAY con checklists y recortes de documentos).
- Modo de razonamiento (etiquetas think) presente en el modelo base, aunque desactivado en las evaluaciones reportadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Triaje documental en aseguradoras sanitarias: el modelo puede clasificar y verificar listas de documentos (checklists) de expedientes, como en la prueba PM-JAY, comparando la documentación aportada con los requisitos de cada paquete. Es adecuado por su capacidad image-text y su coste de inferencia reducido en NVFP4.
- Respuesta a preguntas clínicas asistidas: integrado en un asistente que responde preguntas de opción múltiple sobre literatura y casos (PubMedQA, MedMCQA), con latencia mediana de 0,25 s por petición en PubMedQA según el autor.
- Lectura de imágenes médicas simples para preguntas de sí/no: útil en tareas de verificación visual acotadas (VQA-RAD), con latencia mediana de 2,11 s.
- Extracción de campos de documentos escaneados: procesamiento de recortes de documentos y regiones anotadas para extraer datos estructurados, con mejor rendimiento relativo en la prueba de recortes (22 aciertos NVFP4 frente a 20 en BF16).
- Despliegue en estaciones de trabajo con GPU Blackwell GB10: servir el modelo en local para prototipos y validación interna sin depender de la nube, gracias a los 18,79 GB de pesos.
- Investigación en cuantización de modelos médicos: servir como referencia reproducible para estudiar el impacto de NVFP4 en tareas clínicas frente al BF16 original.
- Preprocesamiento en pipelines de revisión de siniestros: estimación de duración de estancia o comprobación de requisitos, siempre con revisión humana, dado el rendimiento limitado observado en la prueba de duración de estancia (9 aciertos NVFP4 frente a 12 en BF16).

## Benchmarks y rendimiento

Resultados reportados por el autor (temperatura 0, semilla 42, thinking desactivado, dos clientes concurrentes):

| Evaluacion | Casos | BF16 correctos | NVFP4 correctos |
|---|---:|---:|---:|
| PubMedQA | 100 | 67 | 67 |
| MedMCQA | 200 | 137 | 135 |
| VQA-RAD yes/no | 32 | 25 | 25 |
| PM-JAY document checklist | 34 | 21 | 20 |
| PM-JAY document mark crops | 27 | 20 | 22 |
| PM-JAY length of stay | 16 | 12 | 9 |
| **Total** | **409** | **282** | **278** |

La diferencia agregada fue de −0,98 puntos porcentuales, con intervalo de confianza del 95 % (bootstrap pareado y estratificado) de −3,42 a +1,47. NVFP4 recuperó 11 respuestas y perdió 15 respecto a BF16. Latencias medianas: PubMedQA 0,512 s (BF16) frente a 0,250 s (NVFP4); VQA-RAD 2,343 s frente a 2,114 s. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 18,79 GB (17,50 GiB); con caché KV en FP8 y overhead de vLLM, se recomienda al menos 24 GB de memoria disponible.
- GPU recomendadas: plataforma NVIDIA GB10 (objetivo declarado del autor); GPUs Blackwell en general. Para otras arquitecturas no se garantiza el soporte de NVFP4.
- Cabe en GPU consumer: no confirmado; un modelo de 18,79 GB podría caber en GPUs con 24 GB o más, pero NVFP4 requiere soporte de hardware Blackwell.
- Opciones de despliegue: vLLM con la configuración probada del launcher público del autor; transformers como librería declarada. No se documentan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: latencias medianas reportadas de 0,25 s (PubMedQA) y 2,11 s (VQA-RAD) con dos clientes concurrentes; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| biltiqai/medgemma-2-26B-A4B-it-NVFP4 | 26B totales / ~4B activos | no disponible | NVFP4 | HAI-DEF | Hugging Face |
| google/medgemma-2-26B-A4B-it (BF16) | 26B totales / ~4B activos | no disponible | BF16 safetensors | HAI-DEF | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 26B totales / ~4B activos | no disponible | variable | HAI-DEF | no disponible en la informacion |

La comparación directa de rendimiento entre esta versión y el BF16 está cubierta en la tabla de benchmarks. No se dispone de datos de otros modelos médicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF: uso y redistribución sujetos al acuerdo de Google, incluidas las restricciones de la sección 3.2 y la Prohibited Use Policy; revisar antes de cualquier uso comercial.
- El autor advierte que la seguridad clínica, las decisiones de reclamación de extremo a extremo y la precisión sobre historiales completos de pacientes requieren evaluación independiente.
- Ambos modelos (BF16 y NVFP4) marcaron erróneamente las ocho listas de verificación completas como documentación faltante, lo que indica un fallo sistemático en esa tarea.
- La cuantización introduce degradación: pérdida neta de 4 respuestas correctas sobre 409 casos y caída notable en la prueba de duración de estancia (9 frente a 12).
- Riesgo de alucinación inherente a modelos generativos: no usar como sustituto del juicio clínico.
- Idiomas soportados no documentados; no asumir cobertura multilingüe.
- Longitud de contexto no disponible; no planificar casos de uso con ventanas largas sin verificación previa.
- NVFP4 requiere hardware NVIDIA Blackwell; en otras GPUs el checkpoint puede no ser utilizable.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/biltiqai/medgemma-2-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it/tree/7b3cfd24a9016d61812993108993b225c840f38e
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Launcher vLLM para GB10: https://github.com/Aarna-Tech-Consultants-Private-Limited/medgemma-2-nvfp4-vllm
- Recetas de NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer/blob/d63def425b15f7f2a158617acf74a6b030bbc066/modelopt_recipes/ptq.md
- vLLM upstream: https://github.com/vllm-project/vllm
