# CMU-POPE/Qwen3-VL-2B-PrivilegedOPD-from-8B-step600

## Resumen

Qwen3-VL-2B-PrivilegedOPD-from-8B-step600 es un modelo multimodal de tipo imagen-texto-a-texto publicado por el grupo CMU-POPE. Se trata de un ajuste fino del modelo base Qwen/Qwen3-VL-2B-Instruct (2.127.532.032 parametros) obtenido mediante destilacion on-policy privilegiada, una variante de destilacion en la que un profesor de mayor tamano (Qwen/Qwen3-VL-8B-Instruct) dispone de informacion adicional durante el entrenamiento: una descripcion textual de la figura del problema.

El modelo se entrena sobre el split de entrenamiento del dataset hiyouga/geometry3k, un conjunto de problemas de geometria con diagramas, y se presenta como baseline dentro de un grupo de experimentos de destilacion on-policy (OPD). En cada paso, el estudiante genera soluciones a partir de la imagen y la pregunta, el profesor puntua token a token cada rollout y el estudiante minimiza la divergencia KL inversa por token respecto al profesor sobre sus propias muestras. En inferencia, el estudiante ve unicamente la imagen y la pregunta, sin la descripcion textual privilegiada.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar estrategias de destilacion multimodal con profesor privilegiado en tareas de razonamiento geometrico, y demuestra que un modelo de 2B puede heredar parte de las capacidades de un profesor de 8B en un dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, vision-language) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de su base, Qwen/Qwen3-VL-2B-Instruct, orientada a tareas de imagen-texto-a-texto con un codificador visual acoplado a un modelo de lenguaje. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni resolucion de imagen soportada.

El entrenamiento consiste en destilacion on-policy con profesor privilegiado. El estudiante (2B) muestrea soluciones a problemas de Geometry3K a partir de la imagen y la pregunta; el profesor (Qwen3-VL-8B-Instruct) dispone ademas de una descripcion textual de la figura y puntua cada token de los rollouts del estudiante. La funcion de perdida es la divergencia KL inversa por token entre la distribucion del estudiante y la del profesor, evaluada sobre las muestras del propio estudiante. El checkpoint corresponde al paso 600 de entrenamiento. No se especifican el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text) mediante la pipeline de transformers.
- Razonamiento multimodal sobre diagramas y figuras, orientado a problemas de geometria.
- Resolucion de problemas matematicos de geometria con respuesta final en formato LaTeX (`\boxed{}`), segun el ejemplo de uso de la model card.
- Soporte de conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`).
- Generacion de hasta 2048 tokens nuevos en el ejemplo de inferencia proporcionado.
- Capacidades de tool calling, agentes, vision general, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de problemas de geometria con diagrama: el modelo recibe la imagen de la figura y el enunciado y devuelve la solucion paso a paso con la respuesta final en `\boxed{}`, aprovechando el ajuste especifico sobre Geometry3K.
- Asistente educativo de matematicas: integrado en una interfaz conversacional, puede explicar la resolucion de ejercicios geometricos a partir de una foto del enunciado, usando la plantilla de chat para mantener el contexto de la conversacion.
- Baseline de investigacion en destilacion multimodal: sirve como referencia reproducible (paso 600, profesor 8B con descripcion textual) para comparar variantes de destilacion on-policy en trabajos academicos.
- Evaluacion comparativa de tecnicas de profesor privilegiado: permite medir la ganancia de destilar desde un profesor que ve informacion adicional frente a un profesor que solo ve la imagen, al ser un baseline etiquetado como tal.
- Prototipado de pipelines de vision-lenguaje en entornos con recursos limitados: al tener 2.127 millones de parametros y pesos safetensors de 4.3 GB, es viable para experimentos en una sola GPU consumer.
- Generacion de datos sinteticos de geometria: puede producir soluciones etiquetadas para aumentar datasets de entrenamiento en el dominio geometrico, dado su ajuste sobre Geometry3K.
- Verificacion de respuestas en formato estructurado: el modelo produce la respuesta final dentro de `\boxed{}`, lo que facilita su extraccion automatica en pipelines de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,3 GB en precision completa (tamano del repo en safetensors); en cuantizacion de 8 bits aproximadamente 2,2 GB y en 4 bits aproximadamente 1,1 GB, estimaciones calculadas a partir del numero de parametros.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para precision completa; A100, H100 o RTX 4090 para mayor throughput.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o superiores en precision completa, y en tarjetas de 4-8 GB con cuantizacion.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (metodo documentado en la model card); el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-PrivilegedOPD-from-8B-step600 | 2.127.532.032 | no disponible | no disponible | Apache 2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (Qwen) |
| Qwen/Qwen3-VL-8B-Instruct (profesor) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (Qwen) |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no hay datos de benchmarks ni de contexto para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- El ajuste se realiza exclusivamente sobre el split de entrenamiento de Geometry3K, por lo que el dominio de especializacion es el razonamiento geometrico; el rendimiento fuera de ese dominio no esta documentado.
- Al ser un baseline de investigacion con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia publica de validacion en produccion.
- El profesor privilegiado utiliza una descripcion textual de la figura durante el entrenamiento, pero el estudiante no la recibe en inferencia; esto puede introducir una brecha entre el comportamiento destilado y la informacion realmente disponible en test.
- Riesgo de alucinacion en la resolucion de problemas geometricos no cuantificado; no se han publicado evaluaciones.
- No se especifican los idiomas soportados, aunque el modelo base Qwen3-VL es multilingue; la cobertura real tras el ajuste no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del dataset Geometry3K.
- No se documentan longitudes de contexto, resolucion de imagen soportada ni requisitos de version de transformers, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-PrivilegedOPD-from-8B-step600
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: https://huggingface.co/datasets/hiyouga/geometry3k
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
