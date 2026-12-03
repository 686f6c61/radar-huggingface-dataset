# nativ-community/flint-v1.1-4bit

## Resumen

Flint v1.1 4-bit es una cuantización en formato MLX del modelo Flint v1.1 desarrollado por Recursive, publicada por la comunidad nativ-community para su ejecución local en Apple Silicon. Se trata de un modelo de generación de texto orientado a tareas de programación: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests, con soporte de razonamiento y uso de herramientas en múltiples turnos.

El modelo original es un transformer de tipo mixture-of-experts (MoE) con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que permite una inferencia relativamente ligera pese al tamaño total. Esta versión concreta aplica cuantización afín de 4 bits con tamaño de grupo 64, reduciendo el almacenamiento de pesos a 22,39 GB, un tamaño manejable en equipos Mac con memoria unificada de gama alta.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de casi 40.000 millones de parámetros en hardware de consumo Apple, con una ventana de contexto configurada en 262.144 tokens compartida entre entrada y salida. La licencia Apache 2.0 facilita su uso comercial con atribución a Recursive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según el modelo base Flint v1.1 |
| Parametros totales | 39.785.299.488 (39,8 B) |
| Parametros activos | Aproximadamente 2,5 B por token |
| Longitud de contexto | 262.144 tokens (compartidos entre entrada y salida) |
| Tipos de cuantizacion | 4 bits afín, tamaño de grupo 64 (esta versión); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con atribución a Recursive) |
| Formato de pesos | MLX safetensors (4 bits); el modelo base en otros formatos no detallado |

## Arquitectura y entrenamiento

El modelo base Flint v1.1, de Recursive, emplea una arquitectura transformer con mezcla de expertos: 39,8 mil millones de parámetros totales de los cuales unos 2,5 mil millones se activan por token. Esta relación de activación permite un coste computacional por token propio de un modelo mucho más pequeño, manteniendo la capacidad representacional de un modelo grande. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación destacable de esta publicación es la cuantización en 4 bits con grupo de 64 sobre el checkpoint original, empaquetada en formato MLX para aprovechar la memoria unificada de los chips Apple. El modelo incorpora un modo de razonamiento con presupuesto configurable (etiquetas think) y está diseñado para uso de herramientas en múltiples turnos. La model card no especifica detalles adicionales sobre atención, decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento explícito con presupuesto de tokens configurable mediante etiquetas think y el parámetro `--thinking-budget`.
- Generación y edición de código: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas y function calling en múltiples turnos, según la guía del modelo original.
- Razonamiento multi-paso orientado a agentes de programación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión: el tag `mlx-vlm` indica compatibilidad con el ecosistema MLX-VLM, pero la model card no confirma capacidades de visión en este checkpoint.

## Casos de uso

- Asistente de programación local en Mac: el modelo se ejecuta con MLX-VLM en Apple Silicon y permite autocompletar, explicar y refactorizar código sin enviar datos a servicios externos, gracias a sus 22,39 GB de pesos en 4 bits.
- Investigación de bases de código: con 262.144 tokens de contexto puede ingerir varios ficheros y trazas de error en una sola conversación para localizar la causa de un fallo.
- Corrección de errores asistida: el modo de razonamiento con presupuesto configurable permite al modelo analizar el problema paso a paso antes de proponer un parche.
- Implementación de funcionalidades guiada por tests: el soporte de tool calling y multi-turno permite iterar entre ejecución de tests y edición de código dentro de un agente.
- Generación de tests unitarios: el modelo puede leer el código fuente y producir casos de prueba, con un presupuesto de salida recomendado de al menos 32.768 tokens incluyendo razonamiento.
- Agente de CI/CD local: integrado en pipelines mediante MLX-VLM, puede revisar diffs y sugerir correcciones antes de fusionar cambios, manteniendo el código dentro de la infraestructura propia.
- Prototipado en equipos sin GPU dedicada: al ejecutarse en memoria unificada de Mac, sirve para desarrolladores que no disponen de A100 o H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 22,39 GB solo para pesos; hay que sumar la caché de conversación y los buffers de trabajo, por lo que se recomienda bastante más memoria que el tamaño del checkpoint.
- Hardware objetivo: Apple Silicon con memoria unificada; la model card no especifica un mínimo oficial, pero por el tamaño de pesos y la caché conviene un equipo con 32 GB o más de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables a este checkpoint, que está empaquetado para MLX; para esas GPU habría que usar el modelo base en otro formato.
- Cabe en GPU de consumo: no en el sentido habitual (CUDA); está pensado para Mac con memoria unificada.
- Despliegue: MLX-VLM 0.8.2 (`python -m mlx_vlm.generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos por token | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| Flint v1.1 4-bit (esta ficha) | 39,8 B | ~2,5 B | 262.144 | MLX 4 bits | Apache 2.0 |
| Flint v1.1 (RecursiveSI) | 39,8 B | ~2,5 B | No disponible | No disponible | Apache 2.0 |
| Otras variantes MLX de Flint v1.1 | No disponible | ~2,5 B | No disponible | MLX | Apache 2.0 |

No se dispone de datos de rendimiento comparado con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización en 4 bits puede degradar la calidad respecto al checkpoint original; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en tareas de código donde puede inventar APIs o funciones inexistentes.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del inglés.
- El contexto de 262.144 tokens se comparte entre entrada y salida, por lo que prompts largos reducen el espacio disponible para la respuesta.
- Requiere memoria adicional sobre los 22,39 GB de pesos para la caché de conversación y buffers; en equipos con memoria justa puede fallar.
- Dependencia de MLX y de Apple Silicon: no es portable a CUDA sin convertir el checkpoint.
- La licencia Apache 2.0 exige atribución a Recursive; conviene revisar los términos del modelo base antes de uso comercial.
- El repositorio tiene muy pocas descargas y ningún like en el momento de la consulta, lo que limita la validación comunitaria de esta cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/flint-v1.1-4bit
- Modelo base original: https://huggingface.co/RecursiveSI/flint-v1.1
- Colección de variantes MLX de Flint v1.1: https://huggingface.co/collections/nativ-community/flint-v11-6b1015334cbd09496ca5006d
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Sitio de Nativ: https://runnativ.ai/
