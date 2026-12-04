# Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP es una cuantizacion de 4 bits del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario Chungulus. Se trata de una conversion realizada con el cuantizador en streaming oMLX, que conserva la cabeza MTP (multi-token prediction) nativa del modelo original y esta pensada para ejecutarse con la libreria MLX en hardware Apple Silicon. El resultado es un checkpoint en formato safetensors cuantizado, con un tamano de repositorio de 35,2 GB.

El modelo pertenece a la familia Qwen4 en su variante 35B-A3B, es decir, una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y 3 mil millones activos por token. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada (imagen y texto). La ficha del modelo base lo etiqueta como "uncensored", lo que implica que se ha reducido o eliminado el alineamiento de seguridad respecto al modelo original.

La relevancia de esta publicacion es doble: por un lado, permite ejecutar un modelo MoE multimodal de gran tamano en equipos con memoria unificada de Apple mediante MLX y cuantizacion de 4 bits; por otro, la retencion de la cabeza MTP habilita decodificacion especulativa nativa, lo que puede mejorar el throughput de generacion. No obstante, la informacion publicada es muy escasa: no hay datos de benchmarks, idiomas ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP; multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | aproximadamente 3B (denominacion A3B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (oQ4e-MTP, precision por tensor definida en la configuracion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con aproximadamente 35B de parametros totales y 3B activos, segun la nomenclatura del nombre. La variante aqui publicada es una cuantizacion de 4 bits realizada con el cuantizador en streaming oMLX, que asigna precision por tensor (oQ4e) y conserva la cabeza MTP (multi-token prediction) del modelo original. Esta cabeza permite predecir varios tokens por paso, lo que habilita tecnicas de decodificacion especulativa integradas en el propio modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La etiqueta "uncensored" sugiere que el alineamiento de seguridad fue reducido o eliminado respecto al Qwen4 original, pero no se detalla el metodo. Tampoco se documenta la arquitectura interna del encoder visual ni la estrategia de fusion multimodal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de entrada multimodal image-text-to-text (imagenes y texto combinados).
- Razonamiento y generacion de codigo, heredados de la familia Qwen4 (no verificado en esta cuantizacion).
- Decodificacion especulativa mediante la cabeza MTP retenida.
- Ejecucion en hardware Apple Silicon a traves de MLX.
- Comportamiento sin censura en las respuestas (segun la denominacion del modelo base).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 4 bits (35,2 GB) puede cargarse en equipos Apple Silicon de gama alta (por ejemplo, Mac Studio con 64 GB o mas) usando MLX, permitiendo ejecutar un MoE de 35B sin GPU dedicada.
- Prototipado de asistentes multimodales: el pipeline image-text-to-text permite construir demos que reciben imagenes y texto y generan respuestas conversacionales, util para pruebas de concepto en local.
- Generacion de texto asistida por decodificacion especulativa: la cabeza MTP retenida permite acelerar la generacion en entornos MLX, adecuado para aplicaciones interactivas donde la latencia importa.
- Investigacion sobre alineamiento y censura: al ser una variante "uncensored", sirve para estudiar diferencias de comportamiento respecto al modelo alineado en tareas de evaluacion de seguridad.
- Experimentacion con cuantizacion oQ4e: util para investigadores que quieran medir el impacto de la cuantizacion por tensor y la retencion de MTP en calidad y velocidad frente al modelo en precision completa.
- Desarrollo de pipelines de vision-lenguaje en local: integrable en flujos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos, siempre que se validen los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 35,2 GB en 4 bits; se recomienda al menos 48-64 GB de memoria unificada para cargar el modelo con margen para el contexto y el encoder visual.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo son chips Apple Silicon (M2 Max, M2 Ultra, M3 Max, M3 Ultra, M4 Max y superiores). No esta pensado para GPU NVIDIA directamente.
- Cabe en GPU de consumo: no en el sentido habitual; requiere memoria unificada de Apple de gama alta. No es compatible de forma nativa con CUDA.
- Opciones de despliegue: MLX con soporte Qwen4 y la cabeza MTP (segun la model card, "oMLX with Qwen4 support"). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP | 56,8B totales / ~3B activos | no disponible | Apache 2.0 | safetensors MLX 4 bits | Cuantizacion MLX con MTP; solo Apple Silicon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen4-35B-A3B (original) | ~35B totales / ~3B activos | no disponible | no disponible | safetensors | Version alineada de referencia |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La informacion publicada es minima: no hay datos de benchmarks, idiomas, contexto ni composicion del entrenamiento, lo que impide evaluar su calidad de forma rigurosa.
- Al ser una variante "uncensored", es probable que genere contenido sin los filtros de seguridad del modelo original; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado; al no haber evaluaciones publicadas, no puede estimarse su fiabilidad en tareas factuales.
- La cuantizacion de 4 bits puede degradar la calidad respecto al modelo en precision completa, especialmente en razonamiento y codigo.
- Dependencia de MLX y del soporte especifico de Qwen4 con cabeza MTP: no es portable a otros runtimes sin conversion adicional.
- Uso comercial permitido por la licencia Apache 2.0, pero la responsabilidad sobre el contenido generado y el cumplimiento normativo recae en el desplegador.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-MLX-oQ4e-MTP
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/5b438b32b6332ddaafd8ce9a61ff52c86c2dfcff
