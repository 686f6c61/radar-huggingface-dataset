# AlexanderSmirnov310/gpt-oss-20b-GGUF

## Resumen

`AlexanderSmirnov310/gpt-oss-20b-GGUF` es una reproducción en formato GGUF del modelo `openai/gpt-oss-20b`, publicada por el usuario AlexanderSmirnov310 y generada con las herramientas de Unsloth. Se trata de una cuantización de un modelo de pesos abiertos de OpenAI disenado para razonamiento, tareas agénticas y uso general por parte de desarrolladores, con arquitectura MoE (mezcla de expertos) de 21B parámetros totales y 3,6B activos.

El interés de esta ficha reside en que la versión GGUF permite ejecutar el modelo en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF, manteniendo la licencia permisiva Apache 2.0 del modelo original. El repositorio tiene un tamano de 179 GB y contiene múltiples ficheros de cuantización; no se han publicado resultados de benchmarks ni detalles de entrenamiento específicos en la información disponible de esta reproducción.

La relevancia actual del modelo base radica en su combinación de contexto largo, capacidades de tool calling y ejecución local dentro de aproximadamente 16 GB de memoria gracias a su cuantización nativa MXFP4 en las capas MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer |
| Parametros totales | 20.914.757.184 (aproximadamente 21B) |
| Parametros activos | 3,6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (múltiples niveles; el repo incluye un F32 con MXFP4 convertido a BF16 sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio derivado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` emplea una arquitectura MoE con 21B parámetros totales y 3,6B activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. Las capas MoE se entrenaron con cuantización nativa MXFP4, lo que reduce el requisito de memoria hasta aproximadamente 16 GB para ejecutar el modelo. El modelo fue entrenado con el formato de respuesta harmony de OpenAI, y la model card advierte de que debe usarse con ese formato para funcionar correctamente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La reproducción GGUF ha sido generada por Unsloth, que documenta sus cuantizaciones dinámicas 2.0 y publica guías para ejecutar y ajustar el modelo.

## Capacidades

- Generación de texto conversacional y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Cadena de pensamiento completa accesible mediante etiquetas think, orientada a depuración y no a mostrarse al usuario final.
- Soporte nativo de function calling y tool calling.
- Capacidades agénticas: navegación web y ejecución de código Python según la documentación del modelo base.
- Salidas estructuradas (Structured Outputs).
- Ajuste fino (fine-tuning) permitido por licencia y soportado por herramientas como Unsloth.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de razonamiento: ejecutar el GGUF en una estación de trabajo con 16 GB de VRAM o memoria unificada para consultas de razonamiento con esfuerzo configurable, ajustando el nivel de esfuerzo según la latencia aceptable.
- Agente de automatización con tool calling: integrar el modelo en un bucle agéntico que invoque funciones externas (APIs, bases de datos) aprovechando su soporte nativo de function calling.
- Generación y ejecución de código en pipelines: usar el modelo para proponer código Python y ejecutarlo en un entorno controlado, apoyándose en la capacidad de ejecución de código documentada.
- Atención al cliente multi-turno: desplegar el modelo con llama.cpp u Ollama para conversaciones con historial, siempre aplicando el formato harmony para evitar degradación de la calidad.
- Extracción de información estructurada: emplear Structured Outputs para convertir texto libre en JSON validado en procesos de ETL o clasificación documental.
- Prototipado y experimentación académica: ajustar el modelo con Unsloth en un notebook de Colab gratuito para tareas especializadas, gracias a la licencia Apache 2.0 y al bajo requisito de memoria.
- Despliegue en entornos sin conexión: servir el GGUF en infraestructura local con endpoints compatibles con la API de OpenAI, útil en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16 GB para el modelo base con cuantización nativa MXFP4; las cuantizaciones GGUF del repositorio permiten reducir el requisito según el nivel elegido (los niveles más bajos pueden caber en GPUs de consumo de 8-12 GB, aunque no se especifican cifras exactas en la información disponible).
- GPU recomendadas: el modelo base está pensado para ejecutarse en una única GPU H100 en el caso de la variante 120b; para el 20b se apunta a hardware de consumo con 16 GB de memoria. No se detallan modelos concretos de GPU en la información proporcionada.
- Cabe en GPU de consumo: sí, según la model card del modelo base (aproximadamente 16 GB de memoria).
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF, y Transformers con `transformers serve` para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b (este GGUF) | 21B totales / 3,6B activos | no disponible | Apache 2.0 | GGUF | Hugging Face |
| gpt-oss-120b | 117B totales / 5,1B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con `gpt-oss-120b`, la variante mayor de la misma familia, orientada a producción y razonamiento de alta exigencia y pensada para una única H100. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo debe usarse con el formato harmony; la model card advierte de que no funcionará correctamente en caso contrario.
- La cadena de pensamiento completa no está pensada para mostrarse a usuarios finales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe sin datos.
- Licencia Apache 2.0: permite uso comercial sin restricciones copyleft, pero conviene revisar los términos del modelo base de OpenAI.
- Esta reproducción GGUF es una publicación de terceros (AlexanderSmirnov310) con 0 descargas y 0 likes; no cuenta con validación de la comunidad ni del autor original, por lo que se recomienda verificar la integridad de los ficheros antes de usarla en producción.
- El tamano del repositorio (179 GB) indica que contiene múltiples cuantizaciones; es necesario seleccionar el fichero adecuado al hardware disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlexanderSmirnov310/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Guía de ejecución de Unsloth: https://docs.unsloth.ai/models/gpt-oss-how-to-run-and-fine-tune
- Documentación de gpt-oss en Unsloth: https://docs.unsloth.ai/basics/gpt-oss
- Cuantizaciones dinámicas Unsloth 2.0: https://docs.unsloth.ai/basics/unsloth-dynamic-v2.0-gguf
- Repositorio Unsloth: https://github.com/unslothai/unsloth/
- Blog de Unsloth sobre gpt-oss: https://unsloth.ai/blog/gpt-oss
- Notebook de fine-tuning: https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/gpt-oss-(20B)-Fine-tuning.ipynb
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Sitio oficial de gpt-oss: https://gpt-oss.com
- Guías de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- System card: https://openai.com/index/gpt-oss-model-card
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Colección de Unsloth para gpt-oss: https://huggingface.co/collections/unsloth/gpt-oss-6892433695ce0dee42f31681
