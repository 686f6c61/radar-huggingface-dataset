# MuXodious/Inkling-2-Mini-heretic-Looped-ARA-TEST-ARTIFACT

## Resumen

Inkling-2-Mini-heretic-Looped-ARA-TEST-ARTIFACT es un ajuste fino (finetune) del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por el usuario MuXodious en Hugging Face. Se trata de una variante "heretic" o "abliterated", es decir, una version en la que se han eliminado o atenuado los mecanismos de rechazo y alineacion de seguridad del modelo original, con el objetivo de obtener un modelo sin censura para tareas de investigacion y generacion libre. El nombre incluye ademas el sufijo "Looped-ARA-TEST-ARTIFACT", que sugiere una modificacion experimental de la arquitectura (posiblemente con capas recurrentes o "looping") y un artefacto de prueba, no un lanzamiento estable.

El modelo conserva la pipeline image-text-to-text del original, por lo que acepta entradas de imagen y texto, y esta etiquetado como MoE (Mixture of Experts). Cuenta con 26.386.412.544 parametros totales segun los pesos en safetensors, con un repositorio de 53,5 GB. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada y muy especifica: se trata de un artefacto experimental con 24 descargas y 0 likes en el momento de la consulta, orientado a quienes investigan tecnicas de abliteration, modificaciones arquitectonicas tipo loop y comportamiento de modelos multimodales sin alineacion. No debe confundirse con un modelo de produccion ni con una version oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con modificacion "Looped" segun el nombre; detalles no disponibles |
| Parametros totales | 26.386.412.544 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tamano del repositorio | 53,5 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas: se indica que es un modelo MoE (Mixture of Experts) y que incorpora una modificacion denominada "Looped", presumiblemente relacionada con el reciclado de capas o la reutilizacion de bloques del transformer para aumentar la profundidad efectiva sin incrementar el numero de parametros. No se especifican el numero de expertos, la dimension oculta, el numero de capas ni la estrategia de enrutamiento.

El modelo es un finetune del base thinkingmachines/Inkling-2-Mini, y las etiquetas "heretic", "uncensored", "decensored" y "abliterated" indican que el ajuste se ha orientado a eliminar o reducir las respuestas de rechazo del modelo original, probablemente mediante tecnicas de abliteration (modificacion de direcciones de activacion asociadas al rechazo). No se dispone de informacion sobre el dataset de ajuste, el numero de tokens utilizados, ni si hubo RLHF, DPO u otras etapas de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagenes y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y conversacion multimodal.
- Razonamiento y generacion de codigo, segun las capacidades del modelo base Inkling-2-Mini (no verificadas en esta variante).
- Comportamiento sin censura: el ajuste "heretic/abliterated" busca reducir los rechazos del modelo original ante peticiones sensibles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Investigacion sobre abliteration y alineacion: el modelo sirve como objeto de estudio para analizar como cambia el comportamiento de un modelo multimodal tras eliminar los mecanismos de rechazo, comparando respuestas con el modelo base.
- Evaluacion de modificaciones arquitectonicas "Looped": al tratarse de un artefacto de prueba, permite medir el efecto del reciclado de capas sobre la calidad y la latencia en tareas de generacion de texto.
- Generacion creativa sin restricciones: escritura de ficcion o guiones que aborden temas sensibles y que el modelo base rechazaria, en un entorno controlado de investigacion.
- Analisis de imagenes en entornos de investigacion: al conservar la pipeline image-text-to-text, puede usarse para experimentar con descripcion y razonamiento visual sin las limitaciones de contenido del original.
- Pruebas de robustez y seguridad: util como modelo "red team" para evaluar filtros y salvaguardas de sistemas que lo integren como componente.
- Benchmarking de finetunes comunitarios: comparar su rendimiento frente al base Inkling-2-Mini en tareas estandar para cuantificar el coste de la abliteration en calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 53 GB solo para los pesos, por lo que se necesita al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPUs.
- Cuantizacion a 8 bits: en torno a 27-30 GB de VRAM, viable en una A100 40GB o en dos RTX 4090.
- Cuantizacion a 4 bits: aproximadamente 14-16 GB de VRAM, lo que permitiria ejecutarlo en una RTX 4090 (24 GB) o una RTX 3090, siempre que la arquitectura MoE modificada sea compatible con las herramientas de cuantizacion.
- GPU recomendadas: A100 80GB o H100 para precision completa; RTX 4090/3090 para cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada y depende de que la modificacion "Looped" sea soportada por dichos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-Looped-ARA-TEST-ARTIFACT | 26,4 mil millones (MoE) | no disponible | Apache 2.0 | Gated | Finetune abliterated experimental |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original multimodal MoE, con alineacion de seguridad |
| Alternativas abliterated de la comunidad | variable | variable | variable | variable | No disponibles datos concretos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Modelo experimental: el sufijo "TEST-ARTIFACT" indica que no es un lanzamiento estable ni validado para produccion.
- Al ser "abliterated/uncensored", carece de las salvaguardas del modelo original y puede generar contenido ofensivo, ilegal o danino; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la falta de documentacion sobre el proceso de ajuste.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo, y la eliminacion de la alineacion puede amplificar sesgos presentes en el modelo base.
- Idiomas y contexto no documentados: se desconoce la ventana de contexto real y la cobertura linguistica.
- Compatibilidad incierta con motores de inferencia estandar debido a la modificacion "Looped"; puede requerir codigo personalizado.
- Acceso restringido: es necesario aceptar condiciones en Hugging Face, lo que anade friccion para su uso y distribucion.
- Aunque la licencia declarada es Apache 2.0, conviene verificar que el modelo base permita la redistribucion y el uso comercial derivado, ya que la informacion sobre la licencia del base no esta disponible.
- Solo 24 descargas y 0 likes: no existe validacion comunitaria que respalde su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Inkling-2-Mini-heretic-Looped-ARA-TEST-ARTIFACT
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
