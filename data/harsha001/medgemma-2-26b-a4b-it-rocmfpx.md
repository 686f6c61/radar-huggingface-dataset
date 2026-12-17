# Harsha001/medgemma-2-26B-A4B-it-ROCmFPX

## Resumen

MedGemma-2-26B-A4B-it-ROCmFPX es una cuantizacion comunitaria del modelo google/medgemma-2-26B-A4B-it, un modelo multimodal de tipo image-text-to-text orientado al ambito medico. La ficha corresponde al repositorio publicado por el usuario Harsha001 en Hugging Face, que redistribuye el modelo base en formato GGUF con cuantizacion ROCmFPX (variantes ROCmFP4), pensada para ejecucion en GPUs AMD y, segun las etiquetas del repositorio, tambien en Vulkan y en equipos con Strix Halo.

El modelo base emplea una arquitectura MoE (Mixture of Experts) con 25.233.142.251 parametros totales y 4B de parametros activos por token, segun la nomenclatura A4B del identificador. Esta combinacion permite un coste de inferencia cercano a un modelo de 4B activos manteniendo la capacidad de representacion de un modelo de 26B. El repositorio ocupa 43,0 GB e incluye pesos cuantizados con imatrix.

La relevancia de esta ficha es acotada: se trata de una cuantizacion de terceros, con 3 descargas y 0 likes en el momento de la consulta, sujeta a acceso restringido (gated) y a la licencia Health AI Developer Foundations de Google. No se dispone de informacion sobre idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 25.233.142.251 (aproximadamente 25,2B) |
| Parametros activos | 4B (segun la nomenclatura A4B del identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFPX / ROCmFP4 (GGUF cuantizado, con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (licencia "other", acceso restringido/gated) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible solo permite confirmar que el modelo base es google/medgemma-2-26B-A4B-it, un modelo multimodal de tipo image-text-to-text con arquitectura MoE de 25,2B parametros totales y 4B activos. Los detalles concretos de la arquitectura (numero de expertos, dimensiones de las capas, mecanismo de atencion, codificador visual) no estan disponibles en la informacion proporcionada.

Tampoco se dispone de datos sobre el entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas especificas. La unica informacion tecnica adicional del repositorio es que la cuantizacion se ha realizado con imatrix y que las etiquetas mencionan ROCmFPX, ROCmFP4, AMD, ROCm, Vulkan y Strix Halo, lo que indica que el objetivo del cuantizador es la ejecucion en hardware AMD y en GPUs integradas de la plataforma Strix Halo.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text): el modelo recibe imagenes junto con texto y produce texto.
- Orientacion al dominio medico, heredada del modelo base MedGemma.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia en triaje de imagenes medicas: el modelo puede recibir una imagen (por ejemplo, una radiografia) junto con una consulta en texto y generar una descripcion o una sugerencia preliminar, aprovechando su naturaleza image-text-to-text y su especializacion medica.
- Soporte a profesionales sanitarios en documentacion clinica: generacion de resumenes o borradores de informes a partir de texto e imagenes asociadas, con revision humana obligatoria.
- Educacion medica y simulacion de casos: generacion de explicaciones sobre hallazgos en imagenes para estudiantes, usando el modelo como herramienta de apoyo formativo.
- Prototipado de aplicaciones de salud en hardware AMD: el formato GGUF con cuantizacion ROCmFPX/ROCmFP4 permite desplegar el modelo en GPUs AMD o en equipos Strix Halo para pruebas de concepto locales, sin depender de GPUs NVIDIA.
- Investigacion sobre cuantizacion de modelos MoE multimodales: el repositorio sirve como referencia para evaluar el impacto de ROCmFP4 con imatrix en un MoE de 25,2B con 4B activos.
- Despliegue en entornos con recursos limitados: al tener solo 4B parametros activos por token, la inferencia es mas asequible que la de un modelo denso de 25B, lo que facilita su uso en estaciones de trabajo con una unica GPU.
- Integracion en pipelines de imagen-texto: gracias a la etiqueta endpoints_compatible, puede conectarse a infraestructura de inferencia compatible con endpoints para tareas de analisis de imagenes acompanadas de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 43,0 GB en total, por lo que el conjunto de pesos cuantizados puede requerir del orden de decenas de GB, aunque el tamano exacto de cada variante ROCmFPX/ROCmFP4 no se detalla en la informacion proporcionada.
- GPU recomendadas: el repositorio esta orientado a hardware AMD (etiquetas ROCm, ROCmFPX, ROCmFP4) y a plataformas Strix Halo; no se especifican modelos concretos de GPU.
- Compatibilidad con GPU de consumo: no disponible. Las etiquetas mencionan Strix Halo, que integra GPU AMD en APU, pero no se confirma que quepa en GPUs de consumo convencionales.
- Opciones de despliegue: al estar en formato GGUF, es compatible con runtimes que consumen GGUF (por ejemplo llama.cpp), aunque no se detallan opciones concretas en la informacion proporcionada. vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harsha001/medgemma-2-26B-A4B-it-ROCmFPX | 25,2B totales / 4B activos | no disponible | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| google/medgemma-2-26B-A4B-it (modelo base) | 25,2B totales / 4B activos | no disponible | no disponible | health-ai-developer-foundations (gated) | Hugging Face, acceso restringido |
| Otras cuantizaciones GGUF del mismo modelo base | 25,2B totales / 4B activos | no disponible | no disponible | heredada del modelo base | no disponible |

No se dispone de datos de rendimiento ni de contexto para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una cuantizacion de terceros (usuario Harsha001), no un modelo oficial de Google; la precision y el comportamiento pueden diferir del modelo base.
- La cuantizacion ROCmFP4/ROCmFPX introduce perdida de precision respecto a los pesos originales; no se han publicado evaluaciones del impacto en calidad.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- La licencia health-ai-developer-foundations impone restricciones de uso; es obligatorio revisar sus terminos antes de cualquier uso comercial o clinico.
- Modelo orientado al ambito medico: no debe utilizarse como sustituto del criterio de un profesional sanitario; existe riesgo de alucinacion en contenido clinico.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de su idoneidad en produccion.
- El repositorio tiene un historial minimo (3 descargas, 0 likes) y fue creado y actualizado el mismo dia, lo que reduce la evidencia disponible sobre su fiabilidad.
- No se especifican requisitos de hardware detallados ni rendimiento medido; el despliegue en produccion requeriria validacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Harsha001/medgemma-2-26B-A4B-it-ROCmFPX
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia Health AI Developer Foundations: no disponible en la informacion proporcionada (referenciada como "health-ai-developer-foundations" en los metadatos del repositorio)
