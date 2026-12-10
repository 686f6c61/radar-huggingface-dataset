# kerasformers/qwen3.5-0.8b-base

## Resumen

Qwen3.5-0.8B-Base es un modelo de lenguaje y vision de tipo image-text-to-text desarrollado originalmente por el equipo Qwen de Alibaba. Esta ficha concreta, publicada por el usuario kerasformers bajo el identificador `kerasformers/qwen3.5-0.8b-base`, es una conversion pura a Keras 3 del modelo original `Qwen/Qwen3.5-0.8B-Base`, pensada para el framework ZeroModels. El objetivo de esta conversion es permitir que una unica implementacion se ejecute sin modificaciones sobre TensorFlow, PyTorch o JAX, lo que facilita la portabilidad entre backends sin reescribir codigo.

El modelo es un VLM nativo: combina una torre de vision Qwen3-VL con un decodificador de texto denso que mezcla Gated-DeltaNet y atencion completa con compuertas (gated-full-attention). Con 0,8 mil millones de parametros, se situa en la gama ligera, adecuada para prototipado, experimentacion con arquitecturas hibridas y despliegue en hardware modesto. Los pesos se almacenan en bfloat16 y el repositorio ocupa 1,7 GB.

La relevancia de esta publicacion radica en su enfoque de interoperabilidad: el mismo conjunto de pesos se carga con `Qwen3_5ConditionalGenerate` para tareas multimodales o con `Qwen3_5TextGenerate` para generacion de texto puro, descartando la torre de vision. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: torre de vision Qwen3-VL + decodificador de texto denso con Gated-DeltaNet y atencion completa con compuertas |
| Parametros totales | 0,8 mil millones (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos Keras 3 en bfloat16, cargables desde TensorFlow, PyTorch o JAX |

## Arquitectura y entrenamiento

La arquitectura combina dos componentes diferenciados. Por un lado, una torre de vision basada en Qwen3-VL que procesa las imagenes de entrada. Por otro, un decodificador de texto denso que alterna capas con Gated-DeltaNet (una variante de atencion lineal con estado recurrente) y capas de atencion completa con compuertas. Esta mezcla busca reducir el coste computacional del contexto largo manteniendo la capacidad de recuperacion de informacion de la atencion completa. El modelo es multimodal nativo, no un adaptador acoplado a un LLM de texto.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card unicamente remite a la model card original de Qwen para los detalles de entrenamiento y terminos de uso. La conversion a Keras 3 no altera los pesos, solo el formato de carga y ejecucion.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Comprension de imagenes y respuesta a preguntas sobre ellas (image-text-to-text).
- Descripcion de imagenes y conversacion multimodal con turnos alternos de imagen y texto.
- Carga dual: modo multimodal completo o modo solo texto, descartando la torre de vision.
- Ejecucion sobre tres backends de Keras 3 (TensorFlow, PyTorch, JAX) sin cambios en el codigo.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado de pipelines multimodales: cargar el modelo con `Qwen3_5ConditionalGenerate` y el procesador `Qwen3_5Processor` para pasar una imagen y una pregunta en una sola llamada, util para validar rapidamente ideas de producto sin infraestructura pesada.
- Descripcion automatica de imagenes en lotes pequenos: con 0,8B de parametros y pesos en bfloat16, el modelo cabe en una GPU de consumo y permite generar pies de foto o alt-text para catalogos y repositorios de imagenes.
- Evaluacion de arquitecturas hibridas: investigadores que quieran estudiar el comportamiento de Gated-DeltaNet frente a atencion completa pueden usar esta conversion como banco de pruebas en JAX o PyTorch sin depender del stack de transformers.
- Educacion y docencia: el tamano reducido y la licencia Apache 2.0 lo hacen adecuado para cursos sobre modelos multimodales, mostrando la carga de pesos, el procesamiento de imagenes y la generacion en un unico script.
- Portabilidad entre backends: equipos que necesiten ejecutar el mismo modelo en TensorFlow en produccion y en JAX para experimentacion pueden reutilizar el mismo repositorio cambiando solo la variable `KERAS_BACKEND`.
- Generacion de texto ligera en ingles: mediante `Qwen3_5TextGenerate`, el modelo sirve para tareas de completado y resumen de texto corto en entornos con recursos limitados, sin cargar la torre de vision.
- Pruebas de integracion en CI: el reducido tamano del repositorio (1,7 GB) permite incluirlo en pipelines de integracion continua para verificar que las actualizaciones de Keras 3 no rompen la carga de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para los pesos en bfloat16, mas el espacio de activaciones y cache KV, que depende de la longitud de contexto (no disponible). En la practica, se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte para bfloat16, como A100, H100, L40S o RTX 4090. Tambien funciona en GPUs de gama media si se convierte a float16 o float32.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 6 GB o mas de VRAM, aunque el dato exacto no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: Keras 3 con backend TensorFlow, PyTorch o JAX mediante la libreria ZeroModels. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kerasformers/qwen3.5-0.8b-base | 0,8B | no disponible | Imagen + texto | Apache 2.0 | Hugging Face (ZeroModels) |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | Imagen + texto | Apache 2.0 | Hugging Face (original) |
| Otros VLM ligeros de la familia Qwen | no disponible | no disponible | Imagen + texto | Apache 2.0 | Hugging Face |

La comparacion con alternativas de otros fabricantes no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo original es el formato de pesos y la libreria de carga, no la arquitectura ni los pesos en si.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Al ser un modelo base, no ha pasado por ajuste de instrucciones ni por RLHF segun la informacion disponible, por lo que puede no seguir instrucciones de forma fiable.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en tareas de conocimiento factual y en descripciones de imagenes ambiguas.
- La longitud de contexto no esta documentada, lo que dificulta planificar cargas de trabajo con entradas largas.
- El repositorio tiene solo 8 descargas y 0 likes, por lo que no cuenta con validacion comunitaria significativa.
- La libreria ZeroModels y el autor de la conversion no son el equipo oficial de Qwen; para produccion conviene evaluar tambien los pesos originales.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original de Qwen por si hubiera terminos adicionales.
- No se documentan capacidades de tool calling, agentes ni modo thinking, por lo que no deberia asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kerasformers/qwen3.5-0.8b-base
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Qwen3.5 en ZeroModels: https://imvision12.github.io/ZeroModels/qwen3_5/
- Coleccion de Hugging Face de Qwen3.5 en ZeroModels: https://huggingface.co/collections/zeromodels/qwen35-6a8eae1cbe71158a012768e2
