# CMU-POPE/GLM-4.6V-Flash-MinimalEdit-from-GLM-4.6V-step280

## Resumen

GLM-4.6V-Flash-MinimalEdit-from-GLM-4.6V-step280 es un modelo multimodal de tipo image-text-to-text obtenido mediante destilación on-policy con edición mínima (*minimal-edit on-policy distillation*) sobre el modelo base zai-org/GLM-4.6V-Flash. Lo publica la organización CMU-POPE en Hugging Face y está orientado a razonamiento multimodal en el dominio de la geometría, entrenado específicamente con el split de entrenamiento del dataset Geometry3K.

El modelo emplea un modelo profesor (zai-org/GLM-4.6V) que, ante soluciones incorrectas del estudiante, recibe una descripción textual de la figura y una solución de referencia verificada, y edita la solución del estudiante lo mínimo posible para corregirla. El estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un término correctivo de KL inversa restringido a los tokens donde el profesor discrega del estudiante (máscara correctiva de tokens), con un peso de edición de 0.01. El checkpoint corresponde al paso 280 de entrenamiento.

Es relevante porque ilustra una técnica de destilación on-policy aplicada a modelos de visión-lenguaje para mejorar el razonamiento geométrico sin necesidad de anotaciones densas, y porque el modelo se distribuye con licencia MIT y pesos en safetensors compatibles con transformers, lo que facilita su evaluación y reproducción. El entrenamiento se realizó con el modo de pensamiento desactivado y un límite de 2048 tokens de respuesta; la evaluación debe hacerse de la misma forma (`enable_thinking=False`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-4V (transformer multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 10.292.777.472 (~10,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del modelo base zai-org/GLM-4.6V-Flash, que pertenece a la familia GLM-4V de modelos multimodales de tipo image-text-to-text. Los metadatos del Hub indican 10.292.777.472 parámetros totales y un tamaño de repositorio de 20,6 GB. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensión de atención, mecanismo de visión, etc.) ni sobre la longitud de contexto máxima.

El entrenamiento consiste en una destilación on-policy con edición mínima (*minimal-edit on-policy distillation*). El estudiante muestrea soluciones a problemas de Geometry3K a partir únicamente de la imagen y la pregunta. Para cada rollout con respuesta final incorrecta, el profesor (zai-org/GLM-4.6V) recibe una descripción textual de la figura y una solución de referencia verificada, y se le pide que edite la solución del estudiante lo mínimo posible para hacerla correcta; a continuación se puntúan los propios tokens del estudiante bajo ese prompt de edición. El estudiante se entrena con la recompensa de tarea en sus rollouts correctos y con un término correctivo de KL inversa en los incorrectos, restringido a los tokens donde el profesor discrega del estudiante (máscara correctiva de tokens), con un peso de edición de 0.01. El checkpoint publicado corresponde al paso 280 del grupo "main". En tiempo de test el estudiante ve únicamente la imagen y la pregunta. El entrenamiento se realizó con el modo de pensamiento desactivado y un límite de 2048 tokens de respuesta.

## Capacidades

- Generación de texto multimodal a partir de imagen y pregunta (pipeline image-text-to-text).
- Razonamiento geométrico sobre diagramas: el entrenamiento se centra en problemas de Geometry3K, con la respuesta final delimitada entre `|begin_of_box|` y `|end_of_box|`.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte de modo de pensamiento desactivable (`enable_thinking=False`); el modelo fue entrenado con el modo de pensamiento desactivado y debe evaluarse igual.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión general fuera del dominio de geometría, audio ni multilingüismo específico.

## Casos de uso

- Resolución automática de problemas de geometría a partir de diagramas: el modelo recibe una imagen de figura geométrica y una pregunta ("Find x") y devuelve la solución con la respuesta final entre `|begin_of_box|` y `|end_of_box|`, gracias a su entrenamiento específico en Geometry3K.
- Evaluación de técnicas de destilación on-policy: sirve como checkpoint de referencia (paso 280, peso de edición 0.01) para reproducir y comparar métodos de destilación con profesor GLM-4.6V sobre modelos de visión-lenguaje.
- Investigación en razonamiento multimodal: permite estudiar cómo la edición mínima de soluciones incorrectas por parte de un profesor mejora el razonamiento del estudiante sin anotaciones densas.
- Generación de datos sintéticos de geometría: el modelo puede producir soluciones paso a paso para problemas de Geometry3K que luego se filtran o verifican para construir datasets de entrenamiento.
- Asistente educativo en geometría: integrado en una aplicación de tutoría, el modelo puede explicar la resolución de un problema a partir de la imagen del enunciado, con la ventaja de que el modo de pensamiento desactivado reduce la latencia de respuesta.
- Integración en pipelines de transformers: al ser compatible con `AutoModelForImageTextToText` y `AutoProcessor`, puede desplegarse en servicios de inferencia basados en la librería transformers para tareas de image-text-to-text.
- Benchmarking de modelos multimodales: útil como punto de comparación frente al modelo base GLM-4.6V-Flash para medir el efecto de la destilación en el dominio geométrico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 10,3 mil millones de parámetros en safetensors, se requiere aproximadamente 20,6 GB en precisión completa (bf16/fp16) solo para los pesos; en cuantización de 8 bits rondaría los 10-11 GB y en 4 bits unos 5-6 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: para inferencia en precisión completa se recomienda una GPU con al menos 24 GB de VRAM (por ejemplo, A100 40/80 GB, H100 o RTX 4090). Con cuantización de 8 o 4 bits podría caber en GPUs consumer de 12-16 GB, aunque no se ha verificado.
- Cabe en GPU consumer: previsiblemente en RTX 4090 (24 GB) en bf16; en GPUs de 12-16 GB solo con cuantización no oficial.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (según la model card); no se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de la familia GLM-4V podría ser compatible con vLLM si esta soporta la arquitectura glm4v.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-MinimalEdit-from-GLM-4.6V-step280 | ~10,3 mil millones | no disponible | no disponible | MIT | Hugging Face (CMU-POPE) |
| zai-org/GLM-4.6V-Flash (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (zai-org) |
| zai-org/GLM-4.6V (profesor) | no disponible | no disponible | no disponible | no disponible | Hugging Face (zai-org) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación de destilación estudiante-profesor.

## Limitaciones y advertencias

- El modelo está entrenado específicamente en el dominio de geometría (Geometry3K); su rendimiento fuera de ese dominio no está documentado y previsiblemente será inferior al del modelo base.
- El entrenamiento se realizó con el modo de pensamiento desactivado y un límite de 2048 tokens de respuesta; la model card advierte de que la evaluación debe hacerse de la misma forma (`enable_thinking=False`), por lo que activar el modo de pensamiento puede degradar los resultados.
- Riesgo de alucinación en razonamiento geométrico: al ser un modelo destilado sobre un dataset concreto, puede producir soluciones plausibles pero incorrectas en problemas fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales del modelo base zai-org/GLM-4.6V-Flash que pudieran aplicar.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que indica que es un checkpoint de investigación reciente y poco validado por la comunidad.
- No se han publicado resultados de benchmarks que permitan verificar la mejora frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CMU-POPE/GLM-4.6V-Flash-MinimalEdit-from-GLM-4.6V-step280
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Modelo profesor: https://huggingface.co/zai-org/GLM-4.6V
- Dataset: hiyouga/geometry3k (referenciado en la model card)
