# HaihengLiu/HSPO-7B

## Resumen

HSPO-7B es un checkpoint completo en BF16 de Qwen/Qwen2.5-VL-7B-Instruct, ajustado mediante aprendizaje por refuerzo sobre el conjunto de datos ViRL39K para mejorar el razonamiento multimodal. Lo desarrolla HaihengLiu y se publica en Hugging Face bajo licencia Apache 2.0. El modelo resuelve el problema de alinear mejor las predicciones del modelo con la evidencia visual en tareas de razonamiento sobre imagenes, un ambito donde los modelos vision-language tienden a alucinar detalles que no estan en la imagen.

La innovacion principal es Horizon Segment Policy Optimization (HSPO), descrito en el articulo "From Pivotal Tokens to Visual Horizons: Dual-Scale Policy Optimization for Multimodal Reasoning". HSPO agrupa predicciones vecinas en "horizontes visuales" utilizando dependencia visual y entropia de tokens; cada horizonte comparte una actualizacion de politica, con enfasis adicional en tokens individuales que dependen fuertemente de la imagen. El modelo tiene 8.292.166.656 parametros (aproximadamente 8.3B) y hereda la arquitectura Qwen2.5-VL del modelo base.

Es relevante ahora porque demuestra una tecnica de RL especifica para modelos multimodales que opera a dos escalas (token y horizonte visual), en lugar de aplicar RLHF/DPO generico sobre texto. El checkpoint se distribuye en formato safetensors para transformers, con pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language) |
| Parametros totales | 8.292.166.656 (~8.3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

HSPO-7B parte de Qwen/Qwen2.5-VL-7B-Instruct, un modelo vision-language de arquitectura transformer con codificador visual y decoder de lenguaje, y lo ajusta mediante aprendizaje por refuerzo sobre ViRL39K para razonamiento multimodal. El ajuste se realiza en precision BF16 y se reexporta para transformers. El metodo HSPO (Horizon Segment Policy Optimization) agrupa predicciones vecinas en horizontes visuales usando dependencia visual y entropia de tokens; cada horizonte comparte una actualizacion de politica, con enfasis extra en tokens individuales que dependen fuertemente de la imagen. Esta doble escala (token y horizonte) es la innovacion tecnica central descrita en el articulo asociado.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion detallada de ViRL39K, ni si se aplicaron fases adicionales de RLHF o DPO mas alla del ajuste HSPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) y razonamiento visual.
- Descripcion de imagenes y explicacion de la evidencia visual que sustenta la respuesta (el ejemplo de la model card pide "Describe the image and explain what supports your answer").
- Razonamiento multimodal multi-paso orientado a evidencia visual, gracias al ajuste con HSPO.
- Conversacion multimodal mediante plantilla de chat de Qwen2.5-VL (`apply_chat_template`).
- Compatible con text-generation-inference y endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning general: no disponible (solo se documenta razonamiento visual).
- Capacidades multilingues: no disponible (idiomas no listados).
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Razonamiento visual con justificacion: el modelo puede describir una imagen y explicar que elementos de la imagen sustentan la respuesta, util en tareas de inspeccion o verificacion donde se requiere trazabilidad de la evidencia.
- Asistencia en analisis de documentos con imagenes: al heredar Qwen2.5-VL-7B-Instruct, puede procesar capturas, diagramas o graficos y responder preguntas sobre ellos en conversaciones multi-turno mediante la plantilla de chat.
- Evaluacion de calidad de respuestas visuales: el ajuste HSPO enfatiza tokens que dependen de la imagen, lo que resulta adecuado para tareas donde la respuesta debe estar anclada en el contenido visual y no en conocimiento previo.
- Investigacion en RL para modelos multimodales: el checkpoint sirve como referencia reproducible de HSPO sobre ViRL39K para comparar con el modelo base y con otros metodos de RL multimodal.
- Prototipado de asistentes visuales: con 8.3B parametros y licencia Apache 2.0, es viable desplegar un asistente de imagen-texto en entornos de desarrollo con transformers y text-generation-inference.
- Generacion de descripciones tecnicas de imagenes: util para anotar o enriquecer catalogos de imagenes con explicaciones de los elementos clave que soportan cada descripcion.
- Integracion en pipelines de evaluacion de alucinacion visual: al estar ajustado para priorizar evidencia de la imagen, puede emplearse como modelo de referencia en benchmarks de fidelidad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16.6 GB de pesos (tamano del repo), por lo que se necesita al menos ~17-20 GB de VRAM para cargar el checkpoint completo en BF16, mas memoria para el codificador visual y el cache KV.
- GPU recomendadas para BF16: A100 40GB/80GB, H100, o GPUs consumer de gama alta con 24 GB o mas (RTX 3090, RTX 4090) si se usa cuantizacion o se gestiona el offload.
- Cabe en GPU consumer: si, en RTX 3090/4090 con 24 GB en BF16 ajustado, o en GPUs de 16 GB solo con cuantizacion (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: transformers (ejemplo oficial con `Qwen2_5_VLForConditionalGeneration`, `AutoProcessor`, `device_map="auto"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSPO-7B | ~8.3B | no disponible | Qwen2.5-VL-7B-Instruct + RL HSPO sobre ViRL39K | Apache 2.0 | Hugging Face (HaihengLiu/HSPO-7B) |
| Qwen2.5-VL-7B-Instruct | ~8.3B | no disponible | Vision-language instruct base | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| Otros modelos RL multimodales de ~7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo base Qwen2.5-VL-7B-Instruct, del que HSPO-7B hereda arquitectura, tamano y licencia, diferenciandose unicamente por el ajuste HSPO. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al heredar el modelo base, es previsible que arrastre los sesgos de Qwen2.5-VL-7B-Instruct, pero no se documentan.
- Riesgo de alucinacion: el ajuste HSPO busca reducir la dependencia de tokens no anclados en la imagen, pero no se publican metricas de fidelidad visual que cuantifiquen el riesgo residual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe revisar el archivo Notice del repositorio, ya que los pesos fueron modificados por el entrenamiento HSPO y los archivos se reexportaron para transformers.
- Caveat de produccion: el modelo tiene solo 14 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada; no hay benchmarks publicados ni evaluaciones independientes.
- Dependencia de version: el ejemplo oficial requiere Transformers 4.57.0, PyTorch, Accelerate y Pillow; versiones anteriores pueden no cargar el checkpoint correctamente.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware de baja VRAM sin cuantizacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaihengLiu/HSPO-7B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Articulo asociado (referenciado en la model card): "From Pivotal Tokens to Visual Horizons: Dual-Scale Policy Optimization for Multimodal Reasoning" (no se proporciona URL en la informacion disponible)
- Licencia Apache 2.0: archivo LICENSE en el repositorio del modelo
- Aviso de modificacion de pesos: archivo Notice en el repositorio del modelo
