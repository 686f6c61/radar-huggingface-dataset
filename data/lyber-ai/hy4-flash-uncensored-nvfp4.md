# lyber-ai/Hy4-flash-UNCENSORED-NVFP4

## Resumen

Hy4-flash-UNCENSORED-NVFP4 es una cuantizacion en formato NVFP4 (4 bits en coma flotante, esquema de compresion de precisión de NVIDIA) del modelo Hy4-flash-FP8 de Tencent Hunyuan, publicada por el usuario lyber-ai. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) con 145.961.689.510 parametros totales (aproximadamente 146 mil millones), derivado de la familia Hunyuan Hy4 y orientada a generacion de texto conversacional, razonamiento, tool calling y vision. La publicacion elimina los filtros de alineamiento del modelo base (de ahi la etiqueta "uncensored") y se distribuye bajo acceso restringido en Hugging Face.

El modelo conserva las capacidades multimodales e idiomaticas del base: soporta ingles, chino, espanol, frances, japones, coreano y ruso, e incluye etiquetas think para razonamiento explicito. La cuantizacion NVFP4 reduce el peso del repositorio a 222,8 GB, lo que facilita su despliegue en infraestructura con GPUs Blackwell que soportan nativamente este formato. El pipeline declarado es text-generation y la libreria transformers.

La relevancia de esta ficha es doble: por un lado, documenta una variante cuantizada de un modelo MoE de gran tamano; por otro, advierte de que se trata de una modificacion no oficial del modelo de Tencent, con acceso restringido y con la eliminacion deliberada de las salvaguardas del modelo original, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; familia hy_v4_flash (Hunyuan Hy4) |
| Parametros totales | 145.961.689.510 (aprox. 146 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits en coma flotante), formato compressed-tensors; modelo base en FP8 |
| Idiomas soportados | en, zh, es, fr, ja, ko, ru |
| Licencia | tencent-hunyuan (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (compressed-tensors, 8-bit declarado en tags; NVFP4 en el nombre) |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del checkpoint tencent/Hy4-flash-FP8, que pertenece a la familia Hunyuan Hy4 de Tencent. La arquitectura es de tipo Mixture of Experts (MoE) con transformer, segun las etiquetas del repositorio (moe, hy_v4_flash, hunyuan). El numero total de parametros registrado en los safetensors es de 145.961.689.510. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la dimension oculta ni el numero de capas.

En cuanto al entrenamiento, la informacion proporcionada no detalla el volumen de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base incluye capacidades de razonamiento (etiquetas think) y de tool calling, lo que sugiere un post-entrenamiento orientado a instrucciones y agentes, pero no se confirma en los datos disponibles. La innovacion tecnica destacable de esta publicacion concreta es la cuantizacion NVFP4 mediante compressed-tensors, que reduce el peso a 222,8 GB y esta pensada para aprovechar la aceleracion de hardware Blackwell de NVIDIA; no se documentan innovaciones adicionales en el repositorio.

## Capacidades

- Generacion de texto conversacional multi-turno en siete idiomas (en, zh, es, fr, ja, ko, ru).
- Razonamiento explicito mediante etiquetas think, segun las etiquetas del repositorio (reasoning).
- Tool calling y function calling, segun la etiqueta tool-calling.
- Capacidades de vision, segun la etiqueta vision del repositorio.
- Uso como modelo base para agentes y razonamiento multi-paso, derivado de las capacidades de tool calling y reasoning.
- Generacion de codigo y matematicas: no confirmado explicitamente en la informacion disponible, aunque es esperable en un modelo de esta familia; se indica como no verificado.
- Modo "uncensored": el autor declara la eliminacion de filtros de alineamiento del modelo base, lo que cambia el comportamiento en contenido sensible.

## Casos de uso

- Asistente conversacional multilingue: el modelo cubre espanol, ingles, chino, frances, japones, coreano y ruso, por lo que puede desplegarse como backend de atencion al cliente en mercados con esos idiomas, aprovechando su naturaleza conversacional.
- Automatizacion de agentes con tool calling: al soportar function calling, puede integrarse en orquestadores de agentes que consulten APIs, bases de datos o servicios internos y encadenen varias llamadas.
- Razonamiento asistido con traza explicita: las etiquetas think permiten separar el razonamiento interno de la respuesta final, util en tareas de analisis, planificacion o depuracion donde se quiera auditar el proceso.
- Procesamiento de documentos con componente visual: la capacidad de vision permite extraer informacion de capturas, formularios o diagramas en pipelines de digitalizacion.
- Investigacion sobre alineamiento y seguridad: al ser una variante sin censura de un modelo base, sirve para estudiar el comportamiento de modelos MoE sin salvaguardas y comparar con la version original.
- Generacion de contenido creativo sin restricciones de filtro: util para escritura, guiones o lluvia de ideas donde los filtros del modelo base resultan limitantes, siempre con revision humana.
- Despliegue en infraestructura NVIDIA Blackwell: la cuantizacion NVFP4 esta pensada para GPUs con soporte nativo de ese formato, lo que permite servir el modelo con menor huella de memoria que el checkpoint FP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 222,8 GB en NVFP4; se necesita al menos esa cantidad de memoria agregada, mas overhead de KV cache y activaciones. Con 146 B de parametros totales en 4 bits, el peso ronda los 73 GB teoricos, pero el tamano real del repo (222,8 GB) sugiere que la cuantizacion no aplica a todas las capas o incluye pesos auxiliares; debe planificarse con el tamano real del checkpoint.
- GPU recomendadas: GPUs NVIDIA Blackwell (serie B200/B100 o RTX 50) por el soporte nativo de NVFP4; tambien cabe en configuraciones multi-GPU con A100 o H100 si el runtime soporta el formato compressed-tensors.
- GPU de consumo: no cabe en una unica GPU de consumo convencional (RTX 4090 con 24 GB) por el tamano del checkpoint; requeriria multiples GPUs o una GPU Blackwell de gama alta con suficiente memoria.
- Opciones de despliegue: transformers con soporte compressed-tensors; vLLM y TGI si incorporan soporte NVFP4; llama.cpp/Ollama no estan confirmados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| lyber-ai/Hy4-flash-UNCENSORED-NVFP4 | 146 B (MoE) | no disponible | tencent-hunyuan | Acceso restringido (gated) |
| tencent/Hy4-flash-FP8 (base) | 146 B (MoE) | no disponible | tencent-hunyuan | Hugging Face (Tencent) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas concretas; la comparacion se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo "uncensored": el autor declara la eliminacion de los filtros de alineamiento, lo que aumenta el riesgo de generar contenido danino, ofensivo o ilegal; no es apto para produccion sin moderacion externa.
- Riesgo de alucinacion: como todo modelo generativo de gran tamano, puede producir informacion falsa con apariencia de veracidad; la cuantizacion a 4 bits puede degradar ligeramente la calidad respecto al checkpoint FP8.
- Perdida de precision por cuantizacion: NVFP4 reduce la precision numerica y puede afectar a tareas sensibles como matematicas o razonamiento largo; no se han publicado evaluaciones de la degradacion.
- Licencia tencent-hunyuan: es una licencia "other" con posibles restricciones de uso comercial; debe revisarse antes de cualquier despliegue productivo, y el acceso esta restringido en Hugging Face.
- Modificacion no oficial: no es una publicacion de Tencent; el autor lyber-ai no ofrece garantias de integridad ni de fidelidad respecto al modelo base.
- Idiomas: aunque cubre siete idiomas, el rendimiento en espanol, frances, japones, coreano y ruso puede ser inferior al de ingles y chino, idiomas dominantes en la familia Hunyuan.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar casos de uso con documentos largos.
- Escasa validacion comunitaria: el repositorio registra 1 descarga y 1 like, sin evidencia de pruebas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Hy4-flash-UNCENSORED-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy4-flash-FP8
- Repositorio de Tencent Hunyuan: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
