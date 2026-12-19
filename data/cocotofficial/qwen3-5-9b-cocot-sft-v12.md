# cocotofficial/Qwen3.5-9B-CoCoT-SFT-v12

## Resumen

Qwen3.5-9B-CoCoT-SFT-v12 es un ajuste fino supervisado (SFT) del modelo Qwen3.5-9B, desarrollado por el usuario cocotofficial y publicado en Hugging Face bajo licencia Apache 2.0. El modelo está especializado en una tarea concreta: reconstruir imágenes de referencia ordenadas como escenas de Three.js, es decir, generar código JavaScript que reproduce visualmente una secuencia de imágenes de entrada. Se trata de un modelo multimodal (image-text-to-text) que combina comprensión de imagen con generación de código.

El ajuste se realizó sobre 4.698 ejemplos de entrenamiento con dos épocas, 148 pasos de optimizador, batch global de 64 y learning rate máximo de 1e-5. Durante el entrenamiento se congelaron el vision tower y el proyector multimodal, y la supervisión cubrió tanto el razonamiento como el código generado. Esta versión v12 corresponde a los pesos finales de SFT, antes de cualquier etapa de DPO o RL.

Su relevancia radica en que aborda una tarea de razonamiento espacial poco común: traducir imágenes a escenas 3D procedurales en Three.js, algo útil para prototipado rápido de escenas, generación de contenido 3D y pipelines de visión a código. Al estar basado en Qwen3.5-9B, hereda las capacidades generales del modelo base, aunque el autor advierte de que las reconstrucciones son aproximadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Tipo de ajuste | SFT (supervised fine-tuning) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con capacidad de procesar imágenes y texto. Sobre esa base, el ajuste fino congela el vision tower y el proyector multimodal, de modo que la adaptación se concentra en el modelo de lenguaje y en la generación de razonamiento y código. El dataset de entrenamiento consta de 4.698 ejemplos que conservan la pregunta final, las opciones disponibles y las imágenes originales; se eliminaron del mensaje de usuario las listas de objetos y las pistas de anotación por ejemplo, mientras que los objetivos del asistente se mantuvieron, incluidas las respuestas generadas originalmente con esas pistas.

El entrenamiento se ejecutó durante dos épocas, con 148 pasos de optimizador, batch global de 64 y learning rate máximo de 1e-5. La supervisión abarcó tanto el razonamiento como el código generado, lo que implica que el modelo aprende a producir una cadena de razonamiento seguida de código Three.js. Esta versión v12 representa los pesos finales de SFT antes de cualquier entrenamiento posterior con DPO o RL, por lo que no incorpora optimización por preferencias. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset más allá del recuento de ejemplos.

## Capacidades

- Generación de código Three.js a partir de imágenes de referencia ordenadas, con el objetivo de reconstruir escenas 3D aproximadas.
- Razonamiento espacial multimodal: interpretación de imágenes y traducción a geometría y disposición de objetos en una escena.
- Generación de razonamiento explícito previo al código (supervisado durante el SFT).
- Comprensión image-text-to-text heredada del modelo base Qwen3.5-9B.
- Capacidades generales de generación de texto y código del modelo base, aunque el ajuste está orientado a la tarea específica de reconstrucción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada para este ajuste concreto.

## Casos de uso

- Reconstrucción de escenas 3D para prototipado: dado un conjunto de imágenes de referencia ordenadas, el modelo genera código Three.js que aproxima la escena, útil para crear maquetas rápidas de entornos 3D sin modelado manual.
- Generación de contenido para experiencias web interactivas: el código Three.js producido puede integrarse en páginas web para visualizaciones 3D, al ser Three.js una librería estándar en el navegador.
- Pipelines de visión a código: el modelo puede formar parte de un flujo que recibe capturas o fotografías y devuelve código de escena, reduciendo el trabajo manual en tareas de digitalización de entornos.
- Investigación en razonamiento espacial: al supervisar razonamiento y código, sirve como base para estudiar cómo los modelos multimodales traducen percepción visual en geometría 3D.
- Educación y demostraciones de Three.js: el modelo puede generar ejemplos de escenas a partir de imágenes, útiles como material didáctico para aprender a construir escenas 3D.
- Evaluación de modelos multimodales en tareas de reconstrucción: al estar entrenado específicamente para esta tarea, puede usarse como referencia o punto de partida en comparativas de razonamiento espacial.
- Base para etapas posteriores de alineación: al ser los pesos finales de SFT antes de DPO/RL, es el punto de partida natural para quien quiera continuar el entrenamiento con optimización por preferencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9.409.813.744 parámetros y pesos en safetensors (repositorio de 18,8 GB), la inferencia en precisión completa (fp16/bf16) requiere del orden de 18-19 GB de VRAM solo para pesos, más memoria para el vision tower, el proyector y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de 24 GB o superiores (por ejemplo, RTX 4090, A100 40/80 GB, H100) para precisión completa.
- Cabe en consumer GPU: no disponible de forma confirmada; en cuantización de 8 bits o 4 bits podría reducirse el requisito, pero no se han publicado tipos de cuantización para este ajuste.
- Opciones de despliegue: el modelo usa la librería transformers y está marcado como endpoints_compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoCoT-SFT-v12 | 9.409.813.744 | no disponible | Reconstrucción de imágenes a Three.js (image-text-to-text) | Apache 2.0 | Hugging Face (cocotofficial) |
| Qwen/Qwen3.5-9B (base) | no disponible en la ficha | no disponible | Modelo multimodal general | no disponible en la ficha | Hugging Face |
| Alternativas de reconstrucción imagen a 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables específicos en la información proporcionada para establecer una comparativa cuantitativa. La comparación más directa es con el modelo base Qwen3.5-9B, del que este ajuste hereda arquitectura y capacidades generales, pero no se han publicado métricas que cuantifiquen la mejora en la tarea de reconstrucción.

## Limitaciones y advertencias

- Las reconstrucciones son aproximadas, según advierte el propio autor; no debe esperarse una reproducción fiel de la escena original.
- El código generado debe inspeccionarse en un entorno aislado antes de usarlo, ya que puede contener errores o comportamiento no deseado.
- El ajuste está orientado a una tarea muy específica (reconstrucción de imágenes a Three.js); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación medido ni evaluación de seguridad.
- No se dispone de información sobre idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene verificar las condiciones de la licencia del modelo base.
- Al ser los pesos finales de SFT antes de DPO/RL, no incorpora alineación por preferencias; puede producir salidas menos ajustadas a instrucciones que versiones posteriores.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.
- El repositorio ocupa 18,8 GB, lo que exige espacio de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-SFT-v12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
