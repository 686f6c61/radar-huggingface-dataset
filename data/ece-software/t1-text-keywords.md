# ECE-Software/t1-text-keywords

## Resumen

t1-text-keywords es un componente de moderacion de texto desarrollado por ECE-Software dentro de la coleccion ECE Connect T1 Models. Segun la model card, no se trata de un modelo generativo al uso, sino de una capa de filtrado por palabras clave que el servidor de ECE Connect descarga al arrancar; el autor indica explicitamente que no lo usan el Worker, el Space ni la aplicacion movil. Su funcion es, por tanto, actuar como primer nivel de defensa en el pipeline de moderacion del lado servidor, descartando o marcando contenido a partir de coincidencias lexicas antes de aplicar tecnicas mas costosas.

La informacion publica disponible es muy escasa: la model card se limita a una descripcion de una linea y a la coleccion a la que pertenece. No se documentan arquitectura, numero de parametros, longitud de contexto, datos de entrenamiento ni resultados de evaluacion. Las etiquetas del repositorio (moderation, text, t1) y la licencia Apache 2.0 son practicamente los unicos metadatos tecnicos confirmados.

Por su naturaleza de filtro por palabras clave, es relevante para equipos que necesiten un mecanismo de moderacion determinista y de baja latencia, pero no debe confundirse con un clasificador semantico entrenado: no hay evidencia publicada de que realice inferencia neuronal ni de que generalice mas alla de las coincidencias lexicas que contenga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como filtro de palabras clave del lado servidor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del componente. La model card lo describe unicamente como una "capa de filtrado por palabras clave del lado servidor para la moderacion de ECE Connect", lo que sugiere un mecanismo basado en listas de terminos y reglas de coincidencia mas que un transformer entrenado. No hay datos sobre volumen de entrenamiento, composicion del corpus, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas asociadas.

Tampoco se documenta el proceso de construccion del lexicon ni los criterios de mantenimiento o actualizacion del mismo, aspectos criticos en cualquier sistema de moderacion basado en palabras clave.

## Capacidades

- Filtrado de texto por palabras clave orientado a moderacion de contenido.
- Integracion como componente de arranque del servidor de ECE Connect, descargado automaticamente al iniciar.
- Uso previsto exclusivamente del lado servidor; el autor excluye explicitamente su uso en el Worker, el Space y la aplicacion movil.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Moderacion de primera pasada en el backend de ECE Connect: el servidor descarga el componente al arrancar y lo aplica como filtro rapido antes de cualquier analisis mas costoso, reduciendo la carga sobre etapas posteriores.
- Bloqueo determinista de terminos prohibidos: al basarse en coincidencias lexicas, ofrece resultados reproducibles y auditables, utiles cuando se requiere justificar por que se ha rechazado un mensaje.
- Prefiltrado de bajo coste en pipelines de contenido generado por usuarios: descartar mensajes con terminos de la lista antes de invocar un clasificador semantico o un LLM moderador, ahorrando latencia y coste por token.
- Cumplimiento de politicas internas de comunidad: mantener una lista versionada de terminos vetados y aplicarla de forma centralizada en el servidor, con actualizaciones controladas por el equipo.
- Registro y trazabilidad de bloqueos: al ser un filtro explicito, cada rechazo puede asociarse a la palabra clave que lo provoco, lo que facilita la revision manual y la elaboracion de informes.
- Capa de defensa en profundidad: combinarlo con moderacion semantica para cubrir tanto coincidencias exactas como variantes ofuscadas que el filtro lexico no detecte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al describirse como filtro de palabras clave del lado servidor, es probable que no requiera GPU, aunque esto no se confirma en la documentacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: integrado en el servidor de ECE Connect segun la model card; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECE-Software/t1-text-keywords | Filtro de palabras clave para moderacion | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de moderacion semantica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa tecnica con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La documentacion publica es minima: no hay arquitectura, parametros, contexto ni evaluacion, lo que impide valorar su calidad de forma objetiva.
- Un filtro por palabras clave es vulnerable a evasión trivial mediante homoglifos, espaciado, sustituciones de caracteres, errores ortograficos intencionados o cambio de idioma.
- No se documentan sesgos, pero cualquier lista de terminos refleja las decisiones editoriales de sus autores y puede sobrerrepresentar o infrarrepresentar ciertos contextos linguisticos.
- Riesgo de falsos positivos en usos legitimos de terminos incluidos en la lista (por ejemplo, en contextos educativos, clinicos o de denuncia).
- Idiomas soportados no declarados: no puede asumirse cobertura multilingue.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor restringe de facto el contexto de uso a su propio servidor, por lo que su reutilizacion fuera de ECE Connect requeriria validacion adicional.
- No sustituye a un sistema de moderacion semantica en produccion; debe combinarse con otras capas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ECE-Software/t1-text-keywords
- Coleccion ECE Connect T1 Models: https://huggingface.co/collections/ECE-Software/ece-connect-t1-models-6ac7442819e5aa2b520b0003
