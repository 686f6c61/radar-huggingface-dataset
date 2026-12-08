# GrillingWithJorge/Qwen4-35B-A3B-oQ3e-fp16

## Resumen

Qwen4-35B-A3B-oQ3e-fp16 es una cuantización de 3 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario GrillingWithJorge. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de tipo Mixture of Experts (MoE) con capacidad de entrada de imagen y texto (pipeline image-text-to-text) y una ventana de contexto que no se detalla en la información disponible. Esta versión concreta está empaquetada en formato MLX y pensada para ejecutarse en Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo de Apple. El autor aplica la herramienta oMLX 0.8.5 con el método oQ nivel 3 mejorado (oQ3e) y elimina las capas de predicción multi-token (MTP), reduciendo el peso del repositorio a 31,3 GB. El dtype elegido es float16 en lugar de bfloat16 porque los chips M1 y M2 no tienen soporte nativo de bfloat16 y lo ejecutan más lento.

El modelo conserva la entrada de visión del modelo original y requiere ejecución de código remoto (trust_remote_code), igual que el modelo base. La licencia es Apache 2.0, lo que facilita su uso comercial. No hay información publicada sobre idiomas soportados ni sobre benchmarks en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun tag qwen4_moe del repositorio |
| Parametros totales | 55.964.637.075 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (oQ nivel 3 mejorado, oQ3e), dtype float16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts, tal como indica el tag qwen4_moe del repositorio. La cuantizacion se realizo con oMLX 0.8.5 mediante la funcion quantize_oq_streaming, con oq_level=3, enhanced=True, dtype float16 y preserve_mtp=False. Esto ultimo implica que las capas de prediccion multi-token (MTP) del modelo original fueron eliminadas en esta build, lo que reduce el tamaño y simplifica la inferencia a costa de perder esa capacidad de decodificacion especulativa nativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. El pipeline image-text-to-text y el flag text_only=False en el script de cuantizacion confirman que la torre de vision se conserva en esta version. El autor indica que en chips M3 o posteriores una build en bfloat16 puede ser mejor opcion, ya que esos chips si tienen soporte nativo para ese dtype.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Entrada multimodal de imagen y texto: el pipeline es image-text-to-text y la cuantizacion preserva la torre de vision (text_only=False).
- Ejecucion en Apple Silicon mediante MLX, optimizada para chips M1 y M2 con dtype float16.
- Requiere trust_remote_code=True para cargar el modelo, tanto en Python como en aplicaciones y servidores.
- Soporte de tool calling, agentes, thinking mode o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en Mac con chip M1 o M2: el modelo esta empaquetado en MLX y en float16 precisamente para estos chips, lo que permite ejecutar un MoE de casi 56.000 millones de parametros en un equipo de sobremesa o portatil de Apple sin GPU dedicada.
- Prototipado de aplicaciones multimodales en local: al conservar la entrada de imagen, se puede usar para describir imagenes, responder preguntas sobre capturas o extraer informacion de documentos escaneados sin enviar datos a la nube.
- Evaluacion de modelos MoE en hardware de consumo: util para investigadores que quieran medir el comportamiento de un MoE cuantizado a 3 bits antes de comprometerse con infraestructura mayor.
- Desarrollo de asistentes de escritorio privados: al ejecutarse en local con MLX, los datos no salen del equipo, lo que encaja en flujos con requisitos de privacidad.
- Pruebas de pipelines image-text-to-text en macOS: sirve para validar integraciones con frameworks MLX antes de desplegar la version completa del modelo base.
- Docencia y experimentacion: el tamaño de 31,3 GB y la licencia Apache 2.0 permiten distribuir el modelo en entornos academicos con equipos Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni comparaciones con el modelo base sin cuantizar.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 31,3 GB, por lo que se necesita al menos esa cantidad de memoria unificada disponible para cargar los pesos; conviene reservar margen adicional para el contexto y el runtime de MLX.
- GPU recomendadas: chips Apple Silicon M1 y M2 (objetivo declarado del autor por el uso de float16). En M3 o posteriores el autor sugiere una build en bfloat16.
- Cabe en consumer GPU de Apple: si, en equipos con memoria unificada suficiente (por ejemplo, configuraciones de 32 GB o mas). No se indica compatibilidad con GPUs NVIDIA ni AMD.
- Opciones de despliegue: libreria MLX y herramienta oMLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-fp16 (este) | 55.964.637.075 | no disponible | 3 bits, float16, MLX | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la informacion | no disponible | sin cuantizar | Apache 2.0 | Hugging Face |
| Alternativas de mismo tamaño o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3 bits: puede degradar la calidad de las respuestas frente al modelo base sin cuantizar, especialmente en tareas de razonamiento o codigo.
- Eliminacion de las capas MTP: se pierde la prediccion multi-token del modelo original, lo que puede afectar al rendimiento en decodificacion.
- Requiere ejecucion de codigo remoto (trust_remote_code=True): supone un riesgo de seguridad si se carga codigo de terceros sin revisar.
- Dirigido especificamente a Apple Silicon: no es utilizable directamente en GPUs NVIDIA, AMD ni en CPU convencionales sin conversion adicional.
- En chips M3 o posteriores el uso de float16 puede no ser optimo; el autor recomienda una build en bfloat16 para esos casos.
- Idiomas soportados no documentados: no se puede garantizar el comportamiento multilingue sin probarlo.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible, pero son inherentes a los modelos de lenguaje de gran escala.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos completos del modelo base Qwen/Qwen4-35B-A3B.
- Repositorio sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ3e-fp16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
