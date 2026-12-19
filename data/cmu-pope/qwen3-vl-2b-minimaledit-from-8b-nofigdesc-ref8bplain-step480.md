# CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-noFigDesc-ref8Bplain-step480

## Resumen

Qwen3-VL-2B-MinimalEdit-from-8B-noFigDesc-ref8Bplain-step480 es un checkpoint de ajuste fino del modelo multimodal Qwen3-VL-2B-Instruct, publicado por el grupo CMU-POPE. Se trata de un experimento de destilación on-policy con edición mínima ("minimal-edit") orientado a razonamiento geométrico multimodal sobre el conjunto de datos Geometry3K. El modelo resultante mantiene la arquitectura y el tamaño del estudiante base (2.127.532.032 parámetros) y se distribuye en formato safetensors bajo licencia Apache 2.0.

La relevancia de este checkpoint es metodológica más que de producto: documenta una ablación concreta (sin descripción de figura en el prompt del profesor, con soluciones de referencia generadas por Qwen3-VL-8B a partir de imagen y pregunta) y el paso final de un entrenamiento de 480 pasos. No es un modelo generalista nuevo, sino una variante especializada para evaluar cómo la destilación con corrección selectiva de tokens mejora el razonamiento visual en modelos pequeños.

Al estar construido sobre Qwen3-VL-2B-Instruct, hereda las capacidades conversacionales y multimodales del estudiante, pero su uso previsto es la resolución de problemas de geometría a partir de diagramas e instrucciones textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal image-text-to-text, pipeline `image-text-to-text`) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 4.3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-2B-Instruct como estudiante y utiliza Qwen/Qwen3-VL-8B-Instruct como profesor. El método es una destilación on-policy con edición mínima: el estudiante genera soluciones a problemas de Geometry3K viendo únicamente la imagen y la pregunta; para cada rollout con respuesta final incorrecta, se proporciona al profesor una descripción textual de la figura y una solución de referencia verificada, se le pide que edite la solución del estudiante lo mínimo posible para corregirla, y se puntúan los tokens del propio estudiante bajo ese prompt de edición.

El entrenamiento combina la recompensa de tarea sobre los rollouts correctos con un término de KL inversa correctivo sobre los incorrectos, restringido a los tokens donde el profesor discrepa del estudiante (máscara correctiva de tokens), con un peso de edición de 0,01. La variante "noFigDesc" indica que en el prompt del profesor no se incluye descripción de figura, y las soluciones de referencia provienen de Qwen3-VL-8B resolviendo los problemas solo con imagen y pregunta. El checkpoint corresponde al paso 480 y es el final de esta ejecución. En inferencia, el estudiante ve únicamente la imagen y la pregunta.

## Capacidades

- Generación de texto multimodal a partir de imagen y pregunta (pipeline `image-text-to-text`).
- Razonamiento geométrico sobre diagramas y problemas de geometría (entrenado específicamente con Geometry3K).
- Formato de respuesta con respuesta final en `\boxed{}` según el ejemplo de uso de la model card.
- Conversación multimodal mediante plantilla de chat (`apply_chat_template`).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el entrenamiento cubre cadenas de razonamiento dentro de una sola respuesta.
- Capacidades multilingües: no disponibles en los metadatos.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Resolución automática de problemas de geometría a partir de diagramas: el modelo recibe una imagen de figura geométrica y un enunciado, y devuelve una solución razonada con la respuesta final en `\boxed{}`; es el escenario para el que fue entrenado explícitamente con Geometry3K.
- Evaluación de métodos de destilación multimodal: sirve como checkpoint de referencia para comparar variantes de minimal-edit on-policy distillation (con y sin descripción de figura, distintos pesos de edición y pasos de entrenamiento) en tareas de razonamiento visual.
- Tutoría educativa de geometría: integrado en una interfaz conversacional, puede explicar paso a paso la resolución de ejercicios escolares a partir de una foto del diagrama, aprovechando la plantilla de chat multimodal.
- Generación de datos sintéticos de razonamiento visual: al producir soluciones con cadena de razonamiento sobre figuras, puede emplearse para ampliar conjuntos de entrenamiento de modelos mayores o para validar pipelines de anotación.
- Prototipado de asistentes visuales de bajo coste: con 2,1 mil millones de parámetros, es viable desplegarlo en entornos con recursos limitados para tareas acotadas de interpretación de figuras y preguntas textuales.
- Investigación en corrección selectiva de tokens: el checkpoint permite reproducir y analizar el efecto de la máscara correctiva de tokens y del término de KL inversa en el comportamiento del estudiante frente al profesor de 8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (por ejemplo, precisión en Geometry3K) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 4,3 GB en safetensors, lo que corresponde aproximadamente a 4,3 GB de pesos en precisión de 16 bits; con cuantización a 8 bits se reduciría a unos 2,2 GB y a 4 bits a unos 1,1 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, el modelo cabe en GPU de consumo como RTX 4090 (24 GB) con margen amplio, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en precisión completa y en GPUs de 4-6 GB con cuantización (no verificado por el autor).
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (ejemplo oficial de la model card); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-2B-MinimalEdit (este) | 2,13B | no disponible | Destilación minimal-edit sobre Geometry3K | Apache 2.0 | Hugging Face (CMU-POPE) |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2B | no disponible | Modelo multimodal instructivo generalista | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (profesor) | ~8B | no disponible | Modelo multimodal instructivo generalista | Apache 2.0 | Hugging Face |

El checkpoint se distingue de su base por el ajuste específico en razonamiento geométrico y por la metodología de destilación; frente al profesor de 8B, conserva un tamaño cuatro veces menor a costa de especialización. No se dispone de datos comparativos de rendimiento entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se realizó sobre Geometry3K, por lo que el rendimiento fuera de tareas de geometría puede degradarse respecto al modelo base.
- Sesgos conocidos: no documentados en la información disponible; al heredar el base Qwen3-VL-2B-Instruct, arrastra los sesgos del modelo original y de Geometry3K.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en problemas geométricos puede producir razonamientos plausibles con respuestas incorrectas.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset Geometry3K.
- Caveat para producción: es un checkpoint de investigación (paso 480, descargas 0, sin benchmarks publicados); no se recomienda su uso en producción sin una evaluación propia previa.
- El prompt de entrenamiento del profesor incluía descripción de figura y solución de referencia, pero en inferencia el estudiante solo ve imagen y pregunta; cualquier uso que dependa de descripciones textuales de figuras no está cubierto por este entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMU-POPE/Qwen3-VL-2B-MinimalEdit-from-8B-noFigDesc-ref8Bplain-step480
- Modelo base (estudiante): https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/hiyouga/geometry3k
