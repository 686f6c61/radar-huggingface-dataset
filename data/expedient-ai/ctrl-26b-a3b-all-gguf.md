# expedient-ai/CTRL-26B-A3B-All-GGUF

## Resumen

CTRL-26B-A3B · All · GGUF es la distribucion en formato GGUF del modelo CTRL-26B-A3B · All, publicado por expedient-ai. Se trata de un adaptador de conocimiento de soporte ("support-knowledge adapter") entrenado sobre todos los datasets de Expedient y fusionado (merged) en el modelo base Inkling 2 Mini. El resultado es un modelo de mezcla de expertos (MoE) con 26.400 millones de parametros totales y 3.400 millones activos por token, con capas intermedias repetidas (looped middle layers) y una ventana de contexto de 1.000.000 de tokens.

El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas multimodales de imagen y texto, aunque la model card no detalla la arquitectura del codificador visual. La relevancia de esta publicacion reside en que ofrece los pesos cuantizados en GGUF listos para llama.cpp, lo que permite ejecutar un modelo de 26B con solo 3,4B de parametros activos en hardware mas modesto que el que exigiria un denso equivalente.

Esta ficha se basa exclusivamente en la informacion disponible en la pagina de Hugging Face y en la model card del autor. No se han publicado resultados de benchmarks ni detalles completos del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas intermedias repetidas (looped middle layers), base Inkling 2 Mini |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) por token |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado: `CTRL-26B-A3B-All-Q8_0.gguf`, 27,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el checkpoint original esta en el repositorio base `expedient-ai/CTRL-26B-A3B-All` |
| Pipeline | image-text-to-text (multimodal imagen-texto) |
| Tamano del archivo Q8_0 | 27,8 GB |
| Checksums | Incluidos en el archivo `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con 26.4B parametros totales y 3.4B activos por token, construida sobre el modelo base Inkling 2 Mini. Una caracteristica distintiva es el uso de capas intermedias repetidas (looped middle layers), un patron que reutiliza bloques del transformer para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. La ventana de contexto alcanza 1.000.000 de tokens.

El proceso de entrenamiento consiste en un adaptador de conocimiento de soporte (support-knowledge adapter) entrenado sobre la totalidad de los datasets de Expedient y posteriormente fusionado en el modelo base. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo incorpora un modo de razonamiento configurable mediante la plantilla de chat (parametro `reasoning_effort`), con la opcion `"none"` para respuestas factuales cortas, lo que sugiere un entrenamiento orientado a razonamiento de esfuerzo variable. Tampoco se detalla la innovacion de decodificacion especulativa ni el mecanismo de atencion mas alla de la mencion a las capas repetidas.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable mediante la plantilla de chat (`reasoning_effort`), incluyendo un modo desactivado para respuestas cortas y factuales.
- Procesamiento multimodal imagen-texto, segun el pipeline declarado (image-text-to-text).
- Conocimiento especializado de soporte (support-knowledge) derivado del adaptador entrenado sobre los datasets de Expedient.
- Manejo de contextos muy largos, hasta 1.000.000 de tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Capacidad de razonamiento multi-paso, inferida de la existencia del modo de razonamiento configurable.
- Soporte de plantilla de chat estilo Jinja (`--jinja`) en llama.cpp, lo que facilita la integracion con herramientas que dependen de plantillas de conversacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.000.000 de tokens, manteniendo el historial completo de la interaccion y el conocimiento de soporte fusionado en el adaptador.
- Base de conocimiento de soporte tecnico: al estar entrenado sobre los datasets de Expedient, es adecuado para responder consultas sobre productos y procedimientos internos de esa organizacion, con el modo `reasoning_effort: none` para respuestas rapidas y factuales.
- Analisis de documentacion extensa: la ventana de contexto permite procesar manuales, contratos o repositorios de documentacion completos en una sola pasada sin troceado.
- Procesamiento de capturas y documentos escaneados: su pipeline image-text-to-text permite extraer y razonar sobre informacion contenida en imagenes junto con texto.
- Despliegue en local con llama.cpp: el archivo GGUF Q8_0 de 27,8 GB puede servirse con `llama-server` en estaciones de trabajo con suficiente memoria, sin depender de infraestructura en la nube.
- Asistente de razonamiento con esfuerzo ajustable: en pipelines donde se necesita alternar entre respuestas rapidas y analisis profundos, el parametro `reasoning_effort` permite adaptar el coste computacional por consulta.
- Prototipado de agentes multi-paso: la combinacion de contexto largo y modo de razonamiento lo hace util para tareas que requieren mantener estado y planificar, aunque la ausencia de datos sobre tool calling limita su uso en agentes que dependan de funciones externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la ficha del modelo base para los resultados de evaluacion, pero no incluye cifras en la informacion proporcionada. El archivo Q8_0 se describe como "el archivo de referencia para evaluacion", sin datos numericos asociados.

## Requisitos de hardware

- VRAM estimada para inferencia: el unico archivo publicado es Q8_0 de 27,8 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM unificada) mas el espacio para el contexto KV. Con contexto de 262.144 tokens (valor usado en el ejemplo de la model card) el consumo de KV cache es considerable y no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el Q8_0 requiere GPUs con 32 GB o mas (por ejemplo, A100 40/80 GB, H100, o combinaciones multi-GPU).
- Cabe en consumer GPU: el Q8_0 de 27,8 GB no cabe en GPUs de consumo de 24 GB (RTX 4090) sin offloading parcial a RAM; no se han publicado cuantizaciones menores (Q4, Q5) en este repositorio que permitan ajustarlo a 24 GB o menos.
- Opciones de despliegue: llama.cpp mediante `llama-server` con soporte de Inkling 2 (`inkling2`), que requiere una build especifica de llama.cpp. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Ejemplo de lanzamiento: `llama-server -m CTRL-26B-A3B-All-Q8_0.gguf -c 262144 -ngl 99 --jinja --temp 1.0 --top-p 1.0`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos disponibles del modelo evaluado y deja como "no disponible" los campos de los que no hay informacion verificada.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-26B-A3B · All · GGUF | 26,4B | 3,4B | 1.000.000 | Apache-2.0 | GGUF (Q8_0) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks en la informacion disponible, por lo que no es posible verificar su calidad frente a alternativas.
- La model card no detalla la composicion del dataset de entrenamiento, lo que impide evaluar sesgos conocidos; se desconoce si el adaptador de soporte introduce sesgos hacia dominios concretos de Expedient.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en el modo de razonamiento desactivado.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano ni en otros idiomas distintos del ingles.
- El unico archivo publicado es Q8_0 (27,8 GB), lo que limita el despliegue en hardware de consumo y no ofrece alternativas de cuantizacion mas agresivas.
- Requiere una build especifica de llama.cpp con soporte `inkling2`; no funciona con versiones estandar sin ese soporte.
- El pipeline image-text-to-text esta declarado, pero no se detalla la arquitectura del componente visual ni sus limitaciones.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Inkling 2 Mini y de los datasets de Expedient, cuyos terminos no se detallan.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/expedient-ai/CTRL-26B-A3B-All-GGUF
- Modelo base (checkpoint fusionado): https://huggingface.co/expedient-ai/CTRL-26B-A3B-All
- Modelo original de referencia: https://huggingface.co/expedient-ai/CTRL-26B-A3B
- Banner del modelo: https://huggingface.co/expedient-ai/CTRL-26B-A3B/resolve/main/assets/ctrl-26b-banner.webp
- llama.cpp (runtime requerido con soporte `inkling2`): no disponible en la informacion proporcionada como enlace directo.
