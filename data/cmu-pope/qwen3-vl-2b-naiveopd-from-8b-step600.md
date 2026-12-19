# CMU-POPE/Qwen3-VL-2B-NaiveOPD-from-8B-step600

## Resumen

Qwen3-VL-2B-NaiveOPD-from-8B-step600 es un modelo multimodal de tipo image-text-to-text publicado por CMU-POPE, consistente en un ajuste fino del modelo base Qwen/Qwen3-VL-2B-Instruct mediante destilacion on-policy (on-policy distillation, OPD) a partir del profesor Qwen/Qwen3-VL-8B-Instruct. El modelo resuelve tareas de razonamiento multimodal sobre diagramas geometricos, entrenado especificamente sobre el split de entrenamiento del dataset Geometry3K.

Se trata de un baseline de investigacion dentro del grupo OPD: el estudiante genera sus propias soluciones a partir de la imagen y la pregunta, el profesor puntua cada token de esas rollouts y el estudiante minimiza la divergencia KL inversa por token respecto al profesor. El checkpoint corresponde al paso 600 de entrenamiento. En inferencia, el estudiante solo ve la imagen y la pregunta, sin acceso al profesor.

Su relevancia radica en que documenta una linea base reproducible de destilacion multimodal de un modelo de 8B a uno de 2B, con 2.127.532.032 parametros de pesos y licencia Apache 2.0, lo que facilita su uso y comparacion en entornos academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformers, clase qwen3_vl); detalles internos no disponibles |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct, un modelo multimodal de la familia Qwen3-VL orientado a tareas image-text-to-text con soporte conversacional. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni la composicion completa del dataset de preentrenamiento del modelo base.

El ajuste fino se realiza mediante destilacion on-policy con el profesor Qwen/Qwen3-VL-8B-Instruct sobre el split de entrenamiento de Geometry3K. El procedimiento es el siguiente: el estudiante muestrea soluciones a problemas de geometria a partir de la imagen y la pregunta; el profesor puntua cada token de cada rollout del estudiante; y el estudiante se entrena para minimizar la divergencia KL inversa por token respecto al profesor sobre sus propias muestras. El checkpoint publicado corresponde al paso 600. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases adicionales.

## Capacidades

- Generacion de texto multimodal a partir de imagen y pregunta (pipeline image-text-to-text).
- Razonamiento sobre diagramas geometricos, orientado a la resolucion de problemas de geometria del dataset Geometry3K.
- Formato conversacional con plantilla de chat (apply_chat_template) y generacion con max_new_tokens configurables.
- Salida de respuesta final en formato LaTeX dentro de cajas \\boxed{}, segun el ejemplo de uso de la model card.
- Soporte de procesamiento de imagenes mediante AutoProcessor y AutoModelForImageTextToText de transformers.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y modo agente: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolucion automatica de problemas de geometria a partir de diagramas: el modelo recibe una imagen de una figura geometrica y una pregunta textual, y genera una solucion paso a paso con la respuesta final en \\boxed{}. Es adecuado porque ha sido ajustado especificamente sobre Geometry3K.
- Evaluacion de tecnicas de destilacion on-policy: sirve como baseline reproducible para comparar variantes de OPD multimodal, dado que el checkpoint corresponde al paso 600 y el procedimiento esta documentado en la model card.
- Investigacion academica en razonamiento multimodal: permite estudiar la transferencia de capacidades de un profesor de 8B a un estudiante de 2B en tareas visuales con anotaciones verificables.
- Prototipado de asistentes educativos de matematicas visuales: el modelo puede integrarse en un pipeline de transformers para responder preguntas sobre figuras, con la salvedad de que su entrenamiento se limita a geometria.
- Generacion de datos sinteticos de soluciones geometricas: las rollouts del estudiante pueden emplearse para construir datasets de soluciones con formato LaTeX estandarizado.
- Despliegue en entornos con recursos limitados: con 2.127.532.032 parametros y pesos en safetensors de 4,3 GB, el modelo es viable en GPUs de consumo para inferencia de prototipo, aunque no se dispone de datos de latencia ni throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 4,3 GB en safetensors, lo que da una referencia del peso en precision de almacenamiento. La VRAM real dependera de la precision de carga y de la longitud de contexto, datos no disponibles.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma confirmada; por tamano de pesos (4,3 GB) es compatible con GPUs de consumo con VRAM suficiente, pero no se proporcionan requisitos oficiales.
- Opciones de despliegue: transformers con AutoModelForImageTextToText y AutoProcessor, segun el ejemplo de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-NaiveOPD-from-8B-step600 | 2.127.532.032 | no disponible | no disponible | apache-2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (profesor) | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la relacion base-profesor documentada en la model card.

## Limitaciones y advertencias

- El modelo esta ajustado especificamente sobre Geometry3K; su rendimiento fuera de tareas de geometria no esta documentado.
- Es un baseline de investigacion en el paso 600 de entrenamiento; no se indica que sea un modelo final optimizado.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente al modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 2B ajustado por destilacion, conviene validar las respuestas en produccion.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque se recomienda revisar los terminos del modelo base y del profesor.
- Caveat para produccion: el modelo se publica como baseline academico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni soporte asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-NaiveOPD-from-8B-step600
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset: hiyouga/geometry3k (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
