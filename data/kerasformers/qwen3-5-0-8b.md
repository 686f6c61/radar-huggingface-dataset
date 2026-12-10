# kerasformers/qwen3.5-0.8b

## Resumen

qwen3.5-0.8b es una conversión a Keras 3 del modelo Qwen/Qwen3.5-0.8B, publicada por el usuario kerasformers bajo el paraguas del proyecto ZeroModels. No se trata de un modelo entrenado desde cero, sino de una reimplementación de los pesos originales de Alibaba Qwen en Keras 3, de modo que una única implementación puede ejecutarse sin modificaciones sobre TensorFlow, PyTorch o JAX. El repositorio aloja el modelo visión-lenguaje completo en bfloat16, con un peso aproximado de 1,7 GB.

El modelo subyacente es un VLM nativo: combina una torre de visión Qwen3-VL con un decodificador de texto denso híbrido de tipo Gated-DeltaNet y atención completa con compuertas. Con 0,8 mil millones de parámetros, se posiciona en la gama ultraligera, pensada para prototipado rápido, experimentación con distintos backends de Keras y despliegue en hardware modesto.

Su relevancia actual reside en la portabilidad: permite a desarrolladores que trabajan en el ecosistema Keras evaluar y desplegar un modelo multimodal de última generación sin depender de transformers. La licencia Apache 2.0 facilita su uso comercial, aunque conviene tener en cuenta que esta ficha describe una conversión comunitaria y no la publicación oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de visión Qwen3-VL + decodificador de texto denso híbrido Gated-DeltaNet / atención completa con compuertas |
| Parametros totales | 0,8 mil millones (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en bfloat16; no se documentan otras cuantizaciones en el repositorio |
| Idiomas soportados | Inglés (en) según los metadatos de la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Keras en bfloat16, cargados mediante la librería zeromodels; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos componentes. Por un lado, una torre de visión heredada de Qwen3-VL que procesa imágenes y las proyecta al espacio del decodificador de texto. Por otro, un decodificador de lenguaje denso que mezcla capas de Gated-DeltaNet (un mecanismo de estado recurrente con compuertas) y capas de atención completa también con compuertas, un diseño híbrido que busca reducir el coste computacional en secuencias largas manteniendo la capacidad de atención global.

Esta conversión no aporta información sobre el entrenamiento original: la model card remite a la ficha de Qwen/Qwen3.5-0.8B para los detalles de datos, número de tokens, composición del corpus y posibles fases de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa. La contribución técnica de este repositorio es la reimplementación en Keras 3 con paridad entre backends (TensorFlow, PyTorch y JAX), incluyendo dos clases de carga: `Qwen3_5ConditionalGenerate` para imagen y texto, y `Qwen3_5TextGenerate` para texto únicamente, que descarta la torre de visión.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Comprensión de imágenes y respuesta en formato image-text-to-text: descripción de imágenes, respuesta a preguntas visuales y conversación multimodal.
- Carga selectiva como modelo de lenguaje puro mediante `Qwen3_5TextGenerate`, equivalente a `Qwen3_5ForCausalLM` de transformers.
- Ejecución intercambiable sobre tres backends de Keras 3 (TensorFlow, PyTorch y JAX) sin cambios en el código.
- Procesamiento multimodal integrado mediante `Qwen3_5Processor`, que acepta conversaciones con contenido de tipo imagen y texto.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües adicionales al inglés: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado de asistentes visuales: un desarrollador puede cargar `Qwen3_5ConditionalGenerate` con el backend que prefiera y construir un pipeline de descripción de imágenes o respuesta a preguntas visuales en pocas líneas, sin salir del ecosistema Keras.
- Evaluación comparativa de backends: el mismo código permite medir latencia y consumo de memoria en TensorFlow, PyTorch y JAX sobre el mismo modelo, útil para decidir la infraestructura de despliegue.
- Generación de texto ligera en entornos con recursos limitados: al tratarse de un modelo de 0,8 mil millones de parámetros con pesos en bfloat16 (repositorio de 1,7 GB), puede ejecutarse en GPUs de consumo para tareas de completado de texto y clasificación.
- Extracción de información de documentos escaneados: combinando la torre de visión con el decodificador de texto se pueden transcribir o resumir capturas y formularios en inglés.
- Educación e investigación en Keras: sirve como referencia didáctica de una implementación multimodal completa y portable entre backends, útil para cursos y experimentos de arquitectura.
- Componente de pipelines de moderación de contenido visual: el modelo puede generar descripciones de imágenes que alimenten un clasificador posterior, siempre que se valide su precisión en el dominio concreto.
- Integración en aplicaciones de escritorio o edge con backend JAX o TensorFlow: la portabilidad facilita empaquetar el modelo en entornos donde PyTorch no está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 y 0,8 mil millones de parámetros, el peso del modelo ronda 1,6-1,7 GB; sumando cachés y activaciones, una estimación prudente es de 2 a 4 GB de VRAM para texto y algo más para el modo multimodal, aunque no se documentan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar GPUs de consumo como RTX 3060, RTX 4060 o superiores, sin confirmación del autor.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del repositorio (1,7 GB), pero no hay confirmación explícita.
- Opciones de despliegue: la vía documentada es la librería zeromodels sobre Keras 3 con backend TensorFlow, PyTorch o JAX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasformers/qwen3.5-0.8b | 0,8 mil millones | no disponible | Imagen + texto | Apache 2.0 | Hugging Face (conversión Keras) |
| Qwen/Qwen3.5-0.8B | 0,8 mil millones | no disponible | Imagen + texto | Apache 2.0 | Hugging Face (modelo original) |
| Otros VLM ligeros de la familia Qwen3-VL | no disponible | no disponible | Imagen + texto | no disponible | no disponible |

La comparación más directa es con el modelo original de Alibaba: comparten pesos y licencia, y se diferencian únicamente en el formato de carga y el ecosistema (Keras 3 frente a transformers). No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una conversión comunitaria: el autor del repositorio es kerasformers, no Alibaba Qwen; la fidelidad numérica respecto a los pesos originales no está verificada en la información disponible.
- Idioma: los metadatos solo declaran inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo sin consultar la ficha del modelo base.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de imágenes y respuestas a preguntas visuales.
- Sesgos: no se documentan en la model card; deben evaluarse empíricamente antes de un despliegue en producción.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos del modelo base y las licencias de las dependencias de Keras y zeromodels.
- Madurez del ecosistema: la librería zeromodels y la arquitectura qwen3_5 son recientes; la API puede cambiar y el soporte de la comunidad es limitado (0 likes y 145 descargas en el momento de la consulta).
- Sin soporte documentado para cuantizaciones GGUF o despliegue en motores de inferencia de alto rendimiento, lo que limita su uso en producción a gran escala.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerasformers/qwen3.5-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentación de Qwen3.5 en ZeroModels: https://imvision12.github.io/ZeroModels/qwen3_5/
- Colección de Qwen3.5 en Hugging Face: https://huggingface.co/collections/zeromodels/qwen35-6a8eae1cbe71158a012768e2
