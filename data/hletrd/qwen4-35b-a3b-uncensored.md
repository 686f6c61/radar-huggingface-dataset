# hletrd/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario hletrd en Hugging Face el 23 de diciembre de 2026. Se trata de una variante "abliterated" y "uncensored": según las etiquetas del repositorio, se han modificado los pesos para eliminar o reducir los mecanismos de rechazo del modelo base, de modo que responda a peticiones que el modelo original declinaría. El pipeline declarado es image-text-to-text, por lo que conserva la entrada de imágenes junto con texto.

El modelo base emplea una arquitectura MoE con 35.000 millones de parámetros nominales, mientras que los metadatos del Hub informan de 56.823.261.843 parámetros totales en los pesos almacenados, una cifra que no coincide con la denominación A3B y que conviene verificar antes de dimensionar hardware. El repositorio ocupa 113,7 GB en formato safetensors y la licencia declarada es Apache 2.0. Con 46 descargas y 0 likes en el momento de la consulta, es un modelo recién publicado, de uso experimental y con acceso restringido (gated) en el Hub.

Su relevancia ahora mismo es limitada pero específica: cubre el nicho de modelos MoE multimodales sin filtros de seguridad para investigación sobre alineación, evaluación de salvaguardas y casos de uso donde el modelo base resulta demasiado restrictivo. No obstante, la ausencia de documentación técnica, benchmarks y datos de entrenamiento publicados limita seriamente su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag qwen4_moe) multimodal image-text-to-text, basada en Qwen/Qwen4-35B-A3B |
| Parametros totales | 56.823.261.843 segun metadatos del Hub (el nombre del modelo indica 35B totales; no disponible la cifra oficial del modelo base) |
| Parametros activos | 3B segun la denominacion A3B (no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (solo safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 113,7 GB |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen/Qwen4-35B-A3B, un modelo multimodal de Qwen con arquitectura MoE, es decir, con expertos dispersos que activan solo una fraccion de los parametros en cada token (de ahi la denominacion A3B). El pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada y genera texto como salida. El tag abliterated indica que el autor ha aplicado la tecnica de abliteration, que consiste en identificar las direcciones de activacion asociadas al rechazo de peticiones y proyectarlas fuera de los pesos, eliminando asi el comportamiento de negativa sin reentrenamiento completo. El tag uncensored refuerza esa intencion.

No se publican datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. Tampoco se documenta la metodologia exacta de abliteration ni el conjunto de evaluacion empleado para verificar que el modelo mantiene capacidades tras la modificacion de pesos. La discrepancia entre los 35B del nombre y los 56,8B de los metadatos del Hub sugiere que los pesos pueden incluir componentes adicionales (codificador de vision, expertos no contabilizados en la denominacion comercial) o que la etiqueta del modelo base no refleja el tamano real; sin model card detallada, no es posible resolverlo.

## Capacidades

- Generacion de texto y razonamiento en el mismo esquema que el modelo base Qwen4-35B-A3B, aunque sin evaluaciones publicadas que lo confirmen tras el ajuste.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text): descripcion de imagenes, preguntas visuales y conversaciones con imagenes adjuntas.
- Comportamiento sin filtros de rechazo (abliterated/uncensored): responde a peticiones que el modelo base declinaria, lo que incluye contenido sensible o de doble uso.
- Compatibilidad con transformers y vllm (etiquetas del repositorio) y con endpoints compatibles (endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Investigacion sobre alineacion y salvaguardas: el modelo permite estudiar como responde un LLM sin los mecanismos de rechazo de un modelo de referencia, comparando tasa de cumplimiento de peticiones peligrosas frente al original Qwen4-35B-A3B en entornos controlados de laboratorio.
- Evaluacion de sistemas de moderacion: generar respuestas a peticiones sensibles para construir conjuntos de datos sinteticos que sirvan para entrenar o probar clasificadores de contenido y filtros de entrada/salida.
- Red teaming de aplicaciones: probar la robustez de asistentes desplegados frente a prompts, midiendo si la ausencia de rechazos del modelo introduce vulnerabilidades en cadenas de agentes.
- Procesamiento visual en dominio restringido: al aceptar imagenes y texto, puede usarse para describir o analizar imagenes en entornos de investigacion donde el modelo base rechaza alucinadamente contenido legitimo (por ejemplo, documentacion medica o forense).
- Generacion creativa sin restricciones para proyectos editoriales, narrativa adulta o contenido artistico donde los sistemas de seguridad del modelo base suponen una friccion excesiva y el usuario asume la responsabilidad del contenido.
- Experimentacion docente: ejemplo didactico de como un ajuste de pesos (abliteration) altera el comportamiento de seguridad de un modelo multimodal, para cursos de seguridad de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion. Como referencia orientativa a partir del tamano del repositorio (113,7 GB en safetensors, lo que corresponde aproximadamente a 56,8B parametros en precision bf16/fp16), la carga completa en precision nativa requiere del orden de 110-120 GB de VRAM mas margen para la KV cache. Con cuantizacion a 4 bits el peso rondaria los 30-35 GB, pero el repositorio no publica variantes cuantizadas GGUF ni AWQ/GPTQ.
- GPU recomendadas: por encima de la informacion publicada, un despliegue en precision nativa necesita configuraciones multi-GPU como 2x H100 80 GB o 2x A100 80 GB, o tarjetas profesionales con 141 GB como la H200, dado que una sola GPU consumer no puede contener el modelo completo.
- ¿Cabe en consumer GPU?: en precision nativa no. Solo seria viable en una RTX 4090 (24 GB) o similar si se generan cuantizaciones de 4 bits o inferiores, opcion no publicada en el repositorio; en ese caso, ademas, las capas de vision y el enrutamiento de expertos deben verificarse por compatibilidad con el backend.
- Opciones de despliegue: transformers y vLLM segun los tags del repositorio (qwen4_moe se alinea con soporte de vLLM para MoE). No consta soporte documentado de llama.cpp, Ollama ni TGI, ni ficheros GGUF en el repo.
- Latencia y throughput estimados: no disponible. En un MoE con 3B activos sobre vLLM cabria esperar un throughput alto por token activado, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored | 56,8B en metadatos Hub / 3B segun nombre | no disponible | Apache 2.0 | safetensors | Gated, 46 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B segun denominacion | no disponible | Apache 2.0 (heredable) | safetensors | Publico en Qwen (no verificado en esta consulta) |
| Otras variantes "uncensored" de modelos MoE de 30-40B (p. ej. tuneos comunitarios de Qwen) | variable | no disponible | variable | safetensors / GGUF | Comunidad, sin documentacion comparable |

Solo existe comparacion directa con el modelo base, del que este es un ajuste fino. Frente a el, la diferencia es el comportamiento de rechazo eliminado via abliteration, a costa de una posible degradacion en calidad y seguridad que no ha sido cuantificada. No se dispone de datos comparativos de benchmarks con otros modelos abliterados de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: el ajuste abliteration modifica direcciones de activacion en todo el modelo y puede degrader capacidades como el seguimiento de instrucciones o la precision factual; no hay evals que confirmen la preservacion de la calidad del modelo base.
- Sesgos y seguridad: al eliminar los mecanismos de rechazo, el modelo puede generar contenido dañino, ilegal o inseguro sin advertencia; no es adecuado para despliegue orientado a usuarios generales.
- Ausencia de model card: no se documentan fotografias de entrenamiento, datos de ajuste, idiomas, contexto, ni la metodologia exacta de abliteration; la evaluacion tecnica es practicamente imposible con los datos publicados.
- Discrepancia de parametros: 56,8B en metadatos frente a 35B del nombre y 3B activos presuntamente; planificar hardware sin verificar los tensores reales puede llevar a errores de despliegue.
- Tamano de repo de 113,7 GB: requiere almacenamiento y ancho de banda considerables; no hay cuantizaciones publicadas que faciliten el uso en hardware asequible.
- Licencia Apache 2.0 declarada sobre un derivado de un modelo de Qwen: conviene comprobar que los terminos del modelo base son compatibles, ya que la licencia de un fine-tune no puede ampliar los derechos del original. Si el modelo base fuese Qwen con licencia propia, podria haber restricciones adicionales.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es un modelo de descarga directa.
- Confianza documental baja: autor con 0 likes y 46 descargas, repositorio creado y actualizado en dos dias; sin historial de calidad ni revisión comunitaria.
- Restriccion de uso responsable: dado el caracter uncensored, su uso en produccion exige filtros propios de entrada y salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
