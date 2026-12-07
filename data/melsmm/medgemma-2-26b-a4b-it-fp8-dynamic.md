# melsmm/medgemma-2-26B-A4B-it-FP8-Dynamic

## Resumen

MedGemma-2-26B-A4B-it-FP8-Dynamic es una cuantizacion en FP8 dinamico del modelo multimodal medico google/medgemma-2-26B-A4B-it, publicada por el usuario melsmm en Hugging Face. Se trata de una variante de la familia Gemma 4 con arquitectura Mixture of Experts (MoE), disenada para tareas de imagen-texto a texto en el ambito sanitario: interpretacion de imagenes medicas, respuesta a preguntas clinicas y generacion de texto asistida por contexto visual.

El modelo conserva los 25.805.936.206 parametros totales del original (aproximadamente 26B), de los cuales solo una fraccion se activa por token gracias al esquema A4B (around 4B activos). La cuantizacion a FP8 dinamico reduce el peso del repositorio a 27,2 GB, lo que facilita su despliegue en infraestructura con GPU de memoria media-alta mediante vLLM, que es el runtime explicitamente soportado segun las etiquetas del repositorio.

Su relevancia radica en que combina un modelo medico especializado de gran tamano con una cuantizacion lista para produccion, lo que permite servir cargas de trabajo clinicas multimodales con menor huella de VRAM. El acceso esta restringido (gated) y la licencia es health-ai-developer-foundations, lo que condiciona su uso a la aceptacion previa de terminos especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.805.936.206 (aproximadamente 26B) |
| Parametros activos | esquema A4B (aproximadamente 4B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico (compressed-tensors) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento

El modelo base es google/medgemma-2-26B-A4B-it, un transformer con capas Mixture of Experts de la familia Gemma 4, adaptado al dominio medico y ajustado con instrucciones (sufijo -it). La variante publicada aqui no reentrena el modelo: aplica una cuantizacion post-entrenamiento a FP8 con esquema dinamico mediante la libreria compressed-tensors, de modo que los pesos se almacenan en 8 bits y las activaciones se escalan en tiempo de ejecucion. El pipeline declarado es image-text-to-text, lo que confirma que mantiene la torre de vision del original.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset medico ni si se aplicaron fases de RLHF o DPO en el modelo base, ya que la model card del repositorio cuantizado no los documenta. La innovacion tecnica principal de esta publicacion es la cuantizacion FP8 dinamica compatible con vLLM, que reduce el peso a 27,2 GB y permite servir el modelo con mayor eficiencia de memoria sin modificar la logica de atencion ni la seleccion de expertos.

## Capacidades

- Generacion de texto y razonamiento clinico en el dominio medico.
- Comprension de imagenes medicas (image-text-to-text): radiologia, dermatologia y otras modalidades visuales.
- Respuesta a preguntas visuales (VQA) sobre estudios e informes.
- Generacion de texto asistida por contexto multimodal.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Modo thinking, audio u otras capacidades especiales: no documentado en la informacion disponible.

## Casos de uso

- Triaje radiologico asistido: el modelo puede recibir una imagen de radiografia junto con una pregunta en lenguaje natural y devolver una descripcion estructurada de hallazgos, aprovechando su pipeline image-text-to-text para priorizar casos antes de la revision del radiologo.
- Segunda lectura de informes: dado un estudio de imagen y un borrador de informe, el modelo puede generar una version ampliada o contrastar hallazgos, sirviendo como borrador para el especialista.
- Educacion medica: generacion de explicaciones sobre imagenes clinicas para estudiantes, con contexto visual y preguntas de seguimiento.
- Documentacion clinica multimodal: transcripcion de hallazgos visuales a texto estructurado para integrarlos en historia clinica electronica.
- Investigacion retrospectiva: procesamiento por lotes de cohortes de imagenes medicas para extraer descripciones textuales y facilitar busquedas semanticas.
- Despliegue en infraestructura contenida: gracias a la cuantizacion FP8 y a los aproximadamente 4B parametros activos, puede servirse en vLLM con menor VRAM que el modelo original, lo que permite montar prototipos en entornos con GPU de gama alta consumer o profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 27,2 GB en FP8; para inferencia con overhead de activaciones y cache KV se recomienda al menos 32-40 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) queda por debajo del peso de los pesos y no es suficiente sin offloading.
- Cabe en consumer GPU: no de forma holgada; requiere GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: vLLM (soporte explicito segun las etiquetas), con compressed-tensors FP8 dinamico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| medgemma-2-26B-A4B-it-FP8-Dynamic (este) | 25,8B totales / aprox. 4B activos | no disponible | health-ai-developer-foundations | gated en Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 25,8B totales / aprox. 4B activos | no disponible | health-ai-developer-foundations | gated en Hugging Face |
| Otras variantes cuantizadas de MedGemma 2 | no disponible | no disponible | segun autor | no disponible |

## Limitaciones y advertencias

- Modelo de uso clinico asistido: no sustituye el juicio de un profesional sanitario; cualquier salida debe ser validada por personal cualificado.
- Riesgo de alucinacion en descripciones de imagenes y recomendaciones clinicas, especialmente en modalidades poco representadas.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza un rendimiento homogeneo fuera del ingles.
- Licencia health-ai-developer-foundations: restringe el uso comercial y exige aceptar terminos adicionales; el acceso al repositorio esta gated.
- La cuantizacion FP8 puede introducir degradacion sutil en tareas de percepcion fina; conviene validar contra el modelo base antes de produccion.
- No hay datos publicados de benchmarks para esta variante cuantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/melsmm/medgemma-2-26B-A4B-it-FP8-Dynamic
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
