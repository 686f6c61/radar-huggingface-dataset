# exalandru/Mistral-Small-4-119B-2603-Mixed4bit-MLX

## Resumen

Mistral-Small-4-119B-2603-Mixed4bit-MLX es una cuantizacion de precision mixta a aproximadamente 4 bits por peso (4 bpw) del modelo mistralai/Mistral-Small-4-119B-2603, publicada por el usuario exalandru. El artefacto esta pensado para ejecucion en Apple Silicon mediante la libreria MLX y su extension mlx_vlm, que anade soporte para modelos de vision-lenguaje. La cuantizacion se realizo con mlx-vlm 0.6.13 y el repositorio ocupa 58,1 GB en formato safetensors.

El modelo base es un Mistral Small de cuarta generacion con 119B parametros, orientado a tareas de generacion de texto, razonamiento, codigo y comprension de imagenes (la model card indica que el modelo puede leer imagenes pero no generarlas ni procesar audio o video). El autor de la cuantizacion no aporta datos propios de arquitectura, contexto ni entrenamiento; toda la informacion tecnica del modelo original debe consultarse en la model card de mistralai.

La relevancia de esta ficha es practica: permite ejecutar un modelo de 119B en hardware de Apple con un peso de 58,1 GB, algo inviable en precision completa. La licencia declarada es Apache 2.0 y el modelo base cubre 24 idiomas segun las etiquetas de la model card, incluidos castellano, catalan no listado, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral Small 4; la model card del autor no detalla la arquitectura interna) |
| Parametros totales | 119B (segun el nombre del modelo base; recuento sin verificar por el autor de la cuantizacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits de precision mixta (~4 bpw), formato MLX |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 58,1 GB |

## Arquitectura y entrenamiento

No hay informacion en la documentacion proporcionada sobre la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas o cabezas). La model card del autor de la cuantizacion solo indica que se trata de una cuantizacion de precision mixta a ~4 bpw realizada con mlx-vlm 0.6.13 sobre mistralai/Mistral-Small-4-119B-2603. Tampoco se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica documentada es la propia cuantizacion: el esquema de precision mixta asigna distintos niveles de bits a distintas capas o tensores, reduciendo el peso total a 58,1 GB manteniendo, segun el autor, la calidad del modelo original. El formato MLX esta optimizado para memoria unificada de Apple Silicon, lo que permite cargar modelos que no cabrian en GPUs de consumo convencionales con VRAM discreta. La model card incluye un system prompt de referencia que describe el comportamiento esperado del asistente (Le Chat), incluyendo uso de herramientas, resolucion de fechas y respuesta en el idioma del usuario.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Mistral Small 4.
- Comprension de imagenes: la model card indica que el modelo puede leer imagenes, pero no generarlas.
- Tool calling / function calling: el system prompt incluido instruye al modelo a usar herramientas cuando la peticion requiera informacion actualizada o acciones externas.
- Razonamiento multi-paso y uso de agentes: el prompt de sistema describe flujos de aclaracion de peticiones ambiguas y uso prioritario de herramientas.
- Capacidades multilingues en 24 idiomas, incluidos castellano, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- No soporta audio ni video: la model card lo declara explicitamente.
- No dispone de navegacion web propia; el modelo debe usar herramientas externas para obtener informacion actualizada.

## Casos de uso

- Asistente local en Mac con Apple Silicon: cargar el modelo con mlx-vlm u oMLX permite disponer de un asistente de 119B en un equipo de sobremesa con memoria unificada de 64 GB o superior, sin depender de la nube.
- Atencion al cliente multilingue: el modelo responde en el idioma del usuario y puede gestionar conversaciones multi-turno; su cobertura de 24 idiomas lo hace adecuado para soporte en mercados europeos y asiaticos.
- Procesamiento de documentos con imagenes: al aceptar entradas de imagen, puede extraer informacion de capturas, formularios escaneados o diagramas dentro de un pipeline local de digitalizacion.
- Automatizacion con tool calling: integrado en un orquestador que exponga funciones (consulta de bases de datos, APIs internas), el modelo decide cuando invocar herramientas y como encadenar resultados.
- Generacion y revision de codigo en local: util para equipos que no pueden enviar codigo propietario a servicios externos, ejecutando el modelo en estaciones de trabajo Apple.
- Prototipado de agentes de investigacion: con un system prompt que fuerza la aclaracion de peticiones ambiguas, sirve para construir asistentes que pregunten antes de actuar en flujos de negocio.
- Traduccion y localizacion: su cobertura linguistica permite tareas de traduccion entre los 24 idiomas declarados, con la salvedad de que no se han publicado evaluaciones especificas de calidad por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 58,1 GB en safetensors a ~4 bpw; en MLX se necesita memoria unificada suficiente para pesos mas cache KV y overhead del runtime, por lo que se recomienda un minimo de 64 GB de memoria unificada y 96 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon con memoria unificada (series M2 Max/Ultra, M3 Max/Ultra, M4 Max y posteriores). No esta pensado para GPUs NVIDIA o AMD discretas, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 64 GB o superior; no en GPUs de consumo con VRAM discreta de 24 GB o menos.
- Opciones de despliegue: mlx-vlm (linea de comandos y API Python), oMLX (runtime mencionado por el autor). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del chip Apple concreto y del contexto utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-2603-Mixed4bit-MLX (este) | 119B (sin verificar) | no disponible | 4 bpw MLX | Apache 2.0 | Hugging Face, 134 descargas |
| mistralai/Mistral-Small-4-119B-2603 (base) | 119B | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo base | 119B | no disponible | variable | Apache 2.0 | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (119B) procede del nombre del modelo base y no ha sido verificado por el autor de la cuantizacion; no debe inferirse tamano de pesos ni VRAM a partir de el sin comprobar el repositorio.
- La cuantizacion a 4 bpw puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento matematico o codigo; el autor no publica evaluaciones comparativas.
- Riesgo de alucinacion inherente al modelo base; el system prompt de referencia recomienda usar herramientas y admitir desconocimiento cuando no haya informacion.
- No soporta audio ni video, y no puede navegar por internet por si mismo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mistralai/Mistral-Small-4-119B-2603 antes de desplegarlo en produccion.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon: no es portable a CUDA sin reconvertir los pesos.
- El repositorio tiene 0 likes y 134 descargas, lo que indica poca validacion comunitaria; conviene probar el modelo antes de adoptarlo.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/Mistral-Small-4-119B-2603-Mixed4bit-MLX
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Runtime oMLX: https://omlx.ai
- Libreria mlx-vlm: no disponible enlace directo en la informacion proporcionada
