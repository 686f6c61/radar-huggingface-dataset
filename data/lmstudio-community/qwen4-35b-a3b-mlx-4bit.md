# lmstudio-community/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal desarrollado por Qwen (Alibaba) con arquitectura Mixture of Experts (MoE), disenado para tareas de generacion de texto e imagen-a-texto. Este repositorio concreto, publicado por lmstudio-community, es una cuantizacion de 4 bits del modelo original realizada con MLX, el framework de Apple Machine Learning Research, y esta optimizada para ejecutarse en Apple Silicon (chips M1/M2/M3/M4). El modelo base cuenta con 55.964.637.075 parametros totales en sus pesos, aunque el nombre comercial "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, una configuracion MoE habitual en la familia Qwen.

La relevancia de esta version radica en que permite ejecutar un modelo de gran escala y capacidades multimodales en hardware de consumo Apple, gracias a la cuantizacion 4-bit y al backend MLX, que aprovecha la memoria unificada de los chips Apple. El repo ocupa 32,2 GB, lo que lo hace viable en equipos con 32 GB o mas de memoria unificada. La licencia Apache 2.0 facilita su uso comercial y su integracion en productos derivados.

Al tratarse de una cuantizacion comunitaria, no debe confundirse con el modelo oficial: las capacidades, benchmarks y limitaciones descritos a continuacion corresponden a lo que se puede inferir del modelo base y del proceso de cuantizacion, no a una evaluacion independiente de esta version concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, tipo qwen4_moe |
| Parametros totales | 55.964.637.075 (pesos del repo); nombre comercial 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), compatible con transformers |
| Tamano del repo | 32,2 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Apple Silicon (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con atencion transformer y capacidad multimodal (entrada de imagen y texto, salida de texto), segun indican los tags `qwen4_moe` e `image-text-to-text`. La nomenclatura "35B-A3B" es la convencion de Qwen para indicar parametros totales y parametros activos por token, de modo que el modelo activaria aproximadamente 3 mil millones de parametros en cada paso, lo que reduce el coste computacional frente a un modelo denso del mismo tamano. Los pesos reales del repositorio suman 55.964.637.075 parametros, una cifra superior a la del nombre comercial, algo habitual cuando se incluyen capas de vision y embeddings.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de este repositorio es el proceso de cuantizacion 4-bit con MLX mediante `mlx_vlm`, que reduce el peso a 32,2 GB y permite inferencia en memoria unificada de Apple Silicon, manteniendo el formato safetensors y la compatibilidad con la libreria transformers.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y tareas de vision-lenguaje.
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4.
- Capacidades multilingues: no confirmadas en esta ficha por falta de datos.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno directamente en un equipo Apple Silicon con 32 GB o mas de memoria unificada, sin depender de la nube, gracias a la cuantizacion 4-bit y al backend MLX.
- Analisis de imagenes en escritorio: al ser un modelo image-text-to-text, permite describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre fotografias en aplicaciones locales de macOS.
- Prototipado de aplicaciones multimodales: desarrolladores que quieran validar flujos de vision-lenguaje en local antes de desplegar en servidores pueden usar esta version para iterar rapidamente sin coste de API.
- Investigacion y experimentacion con MoE: el modelo permite estudiar el comportamiento de arquitecturas MoE multimodales en hardware de consumo, comparando la calidad de la cuantizacion 4-bit frente al modelo original.
- Generacion de contenido asistida por imagen: redaccion de pies de foto, resumenes de graficos o informes a partir de capturas, integrable en herramientas de productividad para macOS.
- Educacion y demos offline: uso en entornos sin conectividad o con requisitos de privacidad, donde el procesamiento local de imagenes y texto evita enviar datos a servicios externos.
- Integracion en pipelines de LM Studio: al estar etiquetado como `endpoints_compatible`, puede servirse mediante la API local de LM Studio y consumirse desde aplicaciones que esperan una interfaz compatible con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 32,2 GB en cuantizacion 4-bit, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada; 36 GB o 48 GB ofrecen mayor margen para el contexto y el runtime.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Max, M3 Max, M4 Max, M2 Ultra, M3 Ultra) por su mayor ancho de banda de memoria. No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no es compatible de forma nativa con GPU discretas NVIDIA o AMD.
- Opciones de despliegue: MLX (mediante `mlx_vlm`), LM Studio con backend MLX, y transformers para carga en entornos compatibles. No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este formato concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (este) | 55,96B en pesos; nombre 35B-A3B | no disponible | Imagen-texto | Apache 2.0 | Hugging Face (LM Studio) |
| Qwen4-35B-A3B (original) | 35B-A3B | no disponible | Imagen-texto | Apache 2.0 | Hugging Face (Qwen) |
| Otras cuantizaciones GGUF del mismo base | no disponible | no disponible | Imagen-texto | Apache 2.0 | no disponible |

La comparativa se limita al modelo original y a variantes del mismo base, ya que no se dispone de datos de rendimiento ni de especificaciones de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion 4-bit, puede producirse una perdida de calidad respecto al modelo original, especialmente en tareas de razonamiento complejo o vision detallada.
- Es un modelo comunitario: LM Studio no garantiza su exactitud, integridad ni fiabilidad, y declina responsabilidad sobre el contenido generado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas visuales cuando la imagen es ambigua o de baja calidad.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Idiomas soportados no confirmados; el rendimiento en castellano no esta verificado.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores con GPU NVIDIA sin reconversion.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base original y citar adecuadamente a Qwen y a LM Studio.
- Solo 7 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Organizacion Qwen: https://huggingface.co/Qwen
- LM Studio: https://lmstudio.ai
- Discord de LM Studio: https://discord.gg/aPQfnNkxGC
- MLX (Apple Machine Learning Research): https://github.com/ml-explore
- mlx_vlm: https://github.com/Blaizzy/mlx-vlm
