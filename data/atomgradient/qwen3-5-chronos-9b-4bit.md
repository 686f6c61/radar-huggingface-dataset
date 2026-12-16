# AtomGradient/Qwen3.5-Chronos-9B-4bit

## Resumen

Qwen3.5-Chronos-9B-4bit es un paquete de pesos cuantizados en 4 bits del modelo Qwen3.5-9B, adaptado por AtomGradient para su ejecución en el runtime Chronos (versión 0.6.16) sobre Apple Metal. El modelo base es un LLM de la familia Qwen3.5 desarrollado por Alibaba Qwen, orientado a generación de texto y preguntas sobre imágenes, y esta variante concreta empaqueta los pesos en formato safetensors de 4 bits junto con ficheros puente `.v9rk` para las funciones opcionales de memoria de Chronos.

El objetivo del paquete es el despliegue on-device en hardware Apple: el autor indica explícitamente que las preguntas sobre imágenes requieren Metal, lo que restringe el uso a Macs con GPU Apple Silicon o equipos con soporte Metal. El repositorio ocupa 11,0 GB, coherente con un modelo de 9B de parámetros almacenado en 4 bits más los ficheros auxiliares del SDK.

La relevancia de esta ficha es limitada pero concreta: se trata de una adaptación de terceros con muy poca tracción (13 descargas, 0 likes en el momento de la consulta), sin licencia declarada en la información disponible y publicada en diciembre de 2026. No sustituye a los pesos oficiales de Qwen3.5-9B para usos en producción, sino que ofrece una vía de ejecución local específica para el ecosistema Chronos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles de capas y atención no disponibles) |
| Parametros totales | 9B (según el nombre del paquete; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors 4-bit, con ficheros puente `.v9rk` y manifiesto con tamaños y SHA-256 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B: no se especifican número de capas, tipo de atención, dimensión de embeddings ni mecanismos de atención lineal o decodificación especulativa. El paquete es una adaptación de pesos de Qwen/Qwen3.5-9B realizada por AtomGradient para el backend Chronos 0.6.16 sobre Apple Metal, no un modelo entrenado desde cero.

Tampoco se documentan los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) ni si la cuantización a 4 bits se ha calibrado con algún método concreto (GPTQ, AWQ, bitsandbytes u otro). El autor remite a un fichero `NOTICE.md` para la atribución de los pesos originales. La única innovación técnica explícita del paquete es la integración con Chronos: el manifiesto lista los ficheros requeridos por el SDK con sus checksums, y los ficheros `.v9rk` habilitan funciones opcionales de memoria del runtime.

## Capacidades

- Generación de texto en inglés y otros idiomas (los idiomas concretos no están listados en la información disponible).
- Respuesta a preguntas sobre imágenes, con la restricción explícita de que requiere Metal.
- Modo de razonamiento controlable mediante el parámetro `disable_thinking` de la sesión de Chronos; la model card menciona etiquetas think en el flujo de generación.
- Ejecución local on-device mediante el SDK `chronos-infer==0.6.16`.
- Formateo de prompts mediante `format_capsule_prompt`, orientado a respuestas cortas y directas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de audio en la información disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el paquete está pensado para ejecutarse con `chronos-infer` sobre Metal, de modo que un desarrollador puede integrar generación de texto en una aplicación de escritorio sin depender de la nube. La cuantización a 4 bits reduce el espacio en disco del repositorio a 11,0 GB.
- Respuestas cortas y deterministas en herramientas de línea de comandos: el ejemplo de la model card pide "solo el nombre de la ciudad" para la capital de Japón, lo que encaja con tareas de extracción de entidades o respuestas de formato fijo.
- Preguntas sobre imágenes en flujos locales de inspección: con Metal habilitado, el modelo puede responder consultas visuales en un pipeline de escritorio, por ejemplo para etiquetar capturas o revisar documentos escaneados.
- Prototipado de aplicaciones con memoria persistente: los ficheros `.v9rk` del paquete habilitan las funciones opcionales de memoria de Chronos, útiles para asistentes que retienen contexto entre sesiones.
- Evaluación de modelos cuantizados en 4 bits: el paquete sirve como banco de pruebas para medir la degradación de calidad frente a los pesos oficiales de Qwen3.5-9B en tareas de generación de texto.
- Integración en entornos con requisitos de privacidad: al ejecutarse completamente en local con el SDK de Chronos, los prompts y las imágenes no salen del equipo, lo que resulta adecuado para datos sensibles.
- Docencia y experimentación con runtimes alternativos: permite comparar el rendimiento de Chronos frente a llama.cpp u Ollama sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 11,0 GB en disco, lo que da una cota superior del espacio de pesos en 4 bits; la memoria de trabajo adicional para el contexto y las activaciones no está documentada.
- GPU recomendadas: Apple Silicon con soporte Metal (requisito explícito para las preguntas sobre imágenes). No se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: no confirmada; el backend objetivo es Apple Metal, no CUDA.
- Opciones de despliegue: el SDK `chronos-infer==0.6.16` es la única vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y los ficheros `.v9rk` son específicos de Chronos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-9B-4bit | 9B (nombre del paquete) | No disponible | No disponible | Hugging Face, 13 descargas | Adaptación de terceros para Chronos sobre Metal |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Hugging Face (oficial) | Pesos originales; requiere runtime estándar (vLLM, transformers, llama.cpp) |
| Alternativas de 9B en 4 bits | No disponible | No disponible | No disponible | No disponible | No se dispone de datos suficientes para una comparativa cuantitativa |

La única comparación fiable es con el modelo base oficial: esta variante añade el empaquetado para Chronos y la cuantización a 4 bits, pero no se han publicado métricas que permitan cuantificar la pérdida de calidad respecto a los pesos originales.

## Limitaciones y advertencias

- Licencia no declarada en la información disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar el `NOTICE.md` del repositorio y la licencia del modelo base Qwen3.5-9B antes de usarlo en producción.
- Recuento de parámetros no verificado: el tamaño de 9B proviene del nombre del paquete, no de un recuento comprobado.
- Dependencia estricta de Chronos 0.6.16 y de Apple Metal: no es portable a CUDA ni a otros runtimes sin reconversión.
- Tracción mínima (13 descargas, 0 likes) y publicación reciente (diciembre de 2026): no hay evidencia comunitaria de estabilidad ni de calidad.
- Riesgo de alucinación inherente a los LLM de 9B, agravado por la cuantización a 4 bits, cuya calibración no se documenta.
- Idiomas soportados no listados: no se puede garantizar un rendimiento multilingüe fuera del inglés.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno largas sin medirla.
- Las preguntas sobre imágenes fallan si Metal no está disponible, según advierte el propio autor.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Aviso de atribución de pesos: `NOTICE.md` dentro del repositorio (no se ha podido verificar el enlace directo)
- SDK Chronos: `chronos-infer==0.6.16` (instalable vía pip; no se proporciona URL del repositorio)
