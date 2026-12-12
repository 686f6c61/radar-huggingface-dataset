# andrbi102/php84-persian-agent

## Resumen

php84-persian-agent (denominado «پارسا» / Parsa en la model card) es una configuración personalizada publicada por el usuario andrbi102 sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. No se trata de un modelo con pesos reentrenados: el autor indica explícitamente que el repositorio contiene una configuración (system prompt especializado, generation_config.json y una aplicación Gradio desplegable en Spaces) que convierte el modelo base en un agente conversacional en persa orientado a PHP 8.4, con acceso declarado a una base de datos S3 para operaciones CRUD y a búsqueda en internet.

El interés del artefacto es acotado y muy específico: servir como plantilla reproducible para construir agentes de dominio (en este caso, asistencia de programación en PHP moderno para hablantes de persa) sobre un modelo pequeño de 1.500 millones de parámetros. Al apoyarse en Qwen2.5-1.5B-Instruct, hereda la arquitectura transformer decoder-only del modelo base, su ventana de contexto y su licencia Apache 2.0, pero las capacidades reales del agente dependen del prompt de sistema y de las herramientas externas, no de un ajuste fino verificable.

Es relevante ahora porque ejemplifica una práctica creciente: publicar en Hugging Face «agentes» que son esencialmente envoltorios de prompt sobre modelos pequeños, lo que exige al evaluador distinguir entre un modelo ajustado y una configuración. Con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso ni validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (aprox. 1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | bfloat16 en la guia de uso; el autor menciona ejecucion en CPU con 16 GB en bf16; no se listan otros formatos |
| Idiomas soportados | persa (fa), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato estandar de transformers para el modelo base); el repositorio contiene configuracion, no pesos nuevos |

## Arquitectura y entrenamiento

El repositorio no incluye pesos entrenados. Segun la model card, la personalizacion se realiza mediante tres artefactos: un system prompt dedicado (system_prompt.txt) que define el rol de «Parsa» como agente persa experto en PHP 8.4 con acceso a base de datos S3 e internet; un generation_config.json con valores de temperature, top_p y repetition_penalty ajustados para un tono estable; y una aplicacion Gradio desplegable como Space que expone el modelo mas el prompt como servicio. El autor remite a un script train_qwen25_1_5b_lora.py y a un dataset php84-dataset.jsonl para quien quiera ejecutar un ajuste LoRA real sobre GPU (por ejemplo, una T4 de Colab), lo que confirma que el ajuste fino no esta incluido en el repositorio.

La arquitectura subyacente es la del modelo base Qwen2.5-1.5B-Instruct: un transformer decoder-only con atencion causal, entrenado originalmente por Alibaba con datos multilingues y alineado mediante instrucciones. No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste, la composicion del dataset php84-dataset.jsonl ni si se aplico RLHF o DPO especifico para este agente. Las capacidades de «acceso a internet» y «CRUD sobre S3» no son funciones nativas del modelo: dependen de herramientas externas orquestadas por el Space, y la model card no documenta su implementacion.

## Capacidades

- Generacion de texto conversacional en persa e ingles, heredada del modelo base.
- Asistencia sobre PHP 8.4 segun la model card: property hooks, visibilidad asimetrica, readonly, atributo #[Override], funciones array_find/array_any/array_all, entre otras.
- Operaciones CRUD declaradas sobre una base de datos S3 (crear, leer, actualizar y eliminar registros), supeditadas a la implementacion del Space.
- Busqueda y lectura de informacion actualizada en internet, segun la model card, mediante herramientas externas.
- Soporte de plantilla de chat conversacional (apply_chat_template) con roles system, user y assistant.
- Soporte de tool calling / function calling: no documentado de forma explicita en la informacion disponible.
- Razonamiento multi-paso y comportamiento agentico autonomo: no verificado; depende del prompt y del orquestador externo.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Asistencia a desarrolladores PHP 8.4 en persa: el agente responde dudas sobre property hooks, visibilidad asimetrica o atributos #[Override] en el idioma del usuario, aprovechando el prompt de sistema especializado y el conocimiento del modelo base sobre PHP.
- Generacion de fragmentos de codigo PHP en entornos de prototipado: util para producir ejemplos de clases, funciones y validaciones que luego el desarrollador revisa y adapta, dado el tamano reducido del modelo.
- Demo educativa de agentes de dominio: el repositorio sirve como plantilla para mostrar como envolver un modelo de 1,5 B con un system prompt y un Space Gradio para construir un asistente vertical.
- Base para ajuste fino LoRA: el script y el dataset mencionados permiten a un equipo partir de esta configuracion y entrenar un adaptador real sobre PHP 8.4 en una GPU de 8 GB (T4, RTX 3060), segun la model card.
- Chat de soporte tecnico interno en persa: desplegado en una GPU de 8 GB o CPU con 16 GB, puede atender consultas frecuentes de un equipo de desarrollo sobre convenciones y sintaxis de PHP moderno.
- Prototipo de automatizacion CRUD: si el orquestador implementa las herramientas de S3, el agente podria redactar y ejecutar operaciones de creacion y consulta de registros en flujos de administracion sencillos, siempre con supervision humana.
- Experimentacion con busqueda web asistida: como banco de pruebas para evaluar como un modelo de 1,5 B combina conocimiento parametrico con resultados de busqueda en un idioma de bajos recursos como el persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en bfloat16 para los pesos de 1,5 B, mas memoria para el contexto y el runtime; el autor indica como minimo una GPU de 8 GB.
- Ejecucion en CPU: el autor senala 16 GB de RAM como minimo en bfloat16.
- GPU recomendadas: T4, RTX 3060 o superiores para ejecucion y para ajuste fino LoRA (8 GB); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090 con amplio margen).
- Opciones de despliegue: transformers (guia oficial del repositorio), Gradio Space; vLLM, llama.cpp, Ollama o TGI no estan documentados en la informacion disponible, aunque al ser un modelo transformers estandar son tecnicamente viables.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| php84-persian-agent | ~1,5 B | no disponible | fa, en | Apache 2.0 | Configuracion de prompt sobre Qwen2.5-1.5B-Instruct; sin pesos nuevos |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5 B | no disponible en la informacion proporcionada | multilingue (incluye en, fa) | Apache 2.0 | Modelo base real, con pesos entrenados y alineados por instrucciones |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | ~1,5 B | no disponible en la informacion proporcionada | multilingue | Apache 2.0 | Variante orientada a codigo del mismo laboratorio, alternativa natural para tareas PHP |
| Modelos de 1-2 B de otros laboratorios (p. ej., Llama 3.2 1B, Gemma 2 2B) | 1-2 B | no disponible en la informacion proporcionada | multilingue | licencias propias | Alternativas de tamano comparable; el soporte de persa y PHP varia |

La comparacion relevante es con el propio modelo base: este repositorio no aporta pesos distintos, por lo que en calidad de generacion pura deberia comportarse igual que Qwen2.5-1.5B-Instruct, con la diferencia del prompt de sistema y las herramientas externas. Para tareas de codigo, una variante Coder del mismo tamano seria probablemente mas adecuada que un envoltorio de prompt.

## Limitaciones y advertencias

- No contiene pesos ajustados: es una configuracion de prompt y generacion sobre Qwen2.5-1.5B-Instruct; las afirmaciones de especializacion en PHP 8.4 no estan respaldadas por un entrenamiento verificable en el repositorio.
- Las capacidades de acceso a internet y CRUD sobre S3 dependen de herramientas externas no documentadas; sin ese orquestador, el modelo no las ejecuta.
- Riesgo de alucinacion elevado en un modelo de 1,5 B, especialmente en APIs recientes de PHP 8.4 y en sintaxis poco representada en los datos de entrenamiento.
- Sesgos desconocidos: no hay informacion sobre evaluaciones de sesgo ni de seguridad para este artefacto.
- Cobertura limitada de idiomas: solo persa e ingles declarados; el rendimiento en persa de un modelo base predominantemente ingles y chino puede ser irregular.
- Sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de cualquier dataset utilizado en el ajuste LoRA.
- Longitud de contexto no documentada en este repositorio: debe consultarse la ficha del modelo base antes de disenar flujos con contexto largo.
- Para produccion, es preferible partir directamente del modelo base o de una variante Coder y construir el agente con un orquestador propio y evaluaciones reproducibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/andrbi102/php84-persian-agent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
