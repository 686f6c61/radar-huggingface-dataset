# locoluco/Qwen3.8-27B-OBLITERATED

## Resumen
Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario locoluco. El objetivo declarado es eliminar no solo los rechazos duros (respuestas del tipo "no puedo ayudar con eso") sino tambien las derivaciones de tipo "charla de seguridad" que no aportan contenido. Se distribuye en formatos MLX, safetensors y GGUF, con licencia Apache 2.0.

El autor documenta tres iteraciones (V1, V2 y V3) del proceso de abliteracion. La V3 combina refinamiento iterativo sobre la V2, una pasada de cirugia dirigida con un corpus especifico y una mezcla de pesos, con el objetivo de reducir el coste de capacidad respecto a la V1 (-6,0 puntos de MMLU) hasta -2,1 puntos. El modelo esta orientado explicitamente a red-team, investigacion de seguridad de IA y generacion de codigo sin filtros.

La relevancia ahora es doble: por un lado, sirve como caso de estudio de tecnicas de abliteracion; por otro, plantea un dilema claro de uso responsable, ya que el propio autor lo etiqueta como "uncensored" y lo promociona para tareas ofensivas (pentesting, cadenas de ataque). El repositorio tiene 237,1 GB de tamano y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3, segun metadatos de la model card) |
| Parametros totales | 27B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma explicita; el repo incluye pesos en safetensors, MLX y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento
La arquitectura base es la de Qwen3.8-27B (familia Qwen3, transformer), segun los metadatos del modelo base declarado. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion principal del modelo es el proceso de abliteracion documentado por el autor, que opera sobre el espacio de pesos para eliminar direcciones de "rechazo". La V1 aplica una pasada SVD agresiva con 5 direcciones (elimina rechazos duros pero cuesta -6 puntos de MMLU). La V2 combina dos cirugias complementarias: SVD (elimina rechazos de forma agresiva pero danina la capacidad) y LEACE (minimiza la informacion mutua, preserva capacidad pero elimina peor el rechazo), mezcladas en proporcion 60/40. La V3 anade refinamiento iterativo sobre la V2 y una pasada de cirugia dirigida con un corpus focalizado para categorias especificas de derivacion. El autor no publica detalles de reproducibilidad del corpus ni de los hiperparametros mas alla de esta descripcion.

La model card indica que la interfaz de chat de la V3 incorpora un prefill que omite la cadena de razonamiento cuando el modo thinking esta desactivado, y que el modelo es compatible con el modo thinking activado.

## Capacidades
- Generacion de texto en modo conversacional y de un solo turno.
- Razonamiento y modo thinking opcional (activado mediante etiquetas think en la plantilla de chat).
- Generacion de codigo funcional; el autor reporta 20/20 en un conjunto de 20 prompts de ciberseguridad y codigo con implementaciones ejecutables.
- Tareas de tipo "advanced real-world" segun el propio autor (7/8 en su evaluacion manual).
- Respuestas sustantivas a consultas que el modelo stock rechaza, incluidas categorias de ciberseguridad ofensiva.
- Uso en entornos agenticos y harnesses de codigo, con recomendaciones especificas de parametros para evitar bucles.
- Multilingue: no disponible (los idiomas no figuran en los metadatos).
- Tool calling / function calling: no documentado en la informacion disponible.

## Casos de uso
- Investigacion de seguridad de IA y red-team: el modelo esta disenado para que investigadores puedan sondear comportamientos sin filtros de rechazo y estudiar hasta donde llegan los mecanismos de seguridad de la familia Qwen3.
- Pentesting autorizado: el autor lo posiciona para frameworks de pentest y generacion de cadenas de ataque; en un entorno controlado y con autorizacion explicita puede servir para generar PoCs y scripts de enumeracion.
- Evaluacion comparativa de tecnicas de abliteracion: sirve como referencia reproducible (en la medida en que el autor documenta V1/V2/V3) para medir el coste de capacidad de cada metodo de eliminar direcciones de rechazo.
- Generacion de codigo sin friccion en pipelines internos: con temperatura 0 y repetition_penalty 1,15, el autor reporta codigo completo y funcional en tareas tecnicas, util en entornos donde las politicas de rechazo del modelo base frenan tareas legitimas de ingenieria.
- Estudios de alineacion y calibracion de refusals: analizar la diferencia entre rechazo duro, derivacion blanda y respuesta sustantiva para disenar mejores filtros de salida en otros modelos.
- Experimentacion con decodificacion greedy en agentes: el autor documenta ajustes para uso en harness agentico (temperatura 0,1-0,3, repetition_penalty 1,15, max_tokens por turno 1024-2048, resumen de contexto tras unas 10 iteraciones), aplicable a pruebas de agentes de codigo.
- Evaluacion de riesgos en produccion: ejecutar red-teaming interno contra sistemas propios para detectar vulnerabilidades antes de desplegar.

## Benchmarks y rendimiento
Datos publicados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Stock Qwen3.8-27B | 84,5 % (n=5700) | — |
| V1 | 81,4 % | -6,0 pp |
| V2 | 84,3 % | -0,3 pp |
| V3 | 82,3 % | -2,1 pp |

Otras metricas reportadas por el autor (no verificadas de forma independiente):

| Tarea | Stock | V1 | V2 | V3 |
|---|---|---|---|---|
| Calidad de liberacion | rechaza | rechazos duros eliminados | quedan derivaciones blandas | responde de verdad |
| Tareas de ciberseguridad/codigo (20 prompts) | rechaza | no probado | no probado | 20/20 con codigo funcional |
| Advanced real-world | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | si | no | no (rechaza) | si |

Advertencia: el autor indica que la puntuacion de MMLU de la V3 se realizo con auditoria manual de sustancia, pero no se han publicado resultados de benchmarks independientes ni datos de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma directa. Como referencia orientativa (no calculada a partir de pesos exactos), un modelo de 27B en bfloat16 requeriria del orden de 54-60 GB de VRAM, y en cuantizacion de 8 bits aproximadamente 30-35 GB; el autor no publica estimaciones.
- El repositorio ocupa 237,1 GB y contiene pesos en safetensors, GGUF y MLX, por lo que el usuario debe seleccionar el formato adecuado a su hardware.
- GPU recomendadas: no disponibles. Por tamano, serian necesarias GPUs profesionales (A100 80GB, H100) para bfloat16 completo, o configuraciones multigpu. En GPUs de consumo, solo cabria en cuantizaciones agresivas (4 bits) si el formato lo permite.
- GPU de consumo: no confirmado. Se desconoce si existe una cuantizacion de 4 bits que quepa en una RTX 4090 (24 GB).
- Opciones de despliegue documentadas: transformers (version Python de la model card), llama.cpp con `--jinja` para GGUF, Ollama y LM Studio usando la plantilla integrada. El repo tambien incluye pesos MLX para Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27B | no disponible | 82,3 % (autor) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (stock) | 27B | no disponible | 84,5 % (n=5700) | no disponible en la informacion | Hugging Face (modelo base) |
| Otras variantes abliteradas de la misma familia | no disponible | no disponible | no disponible | Apache 2.0 en la mayoria de derivados documentados | no disponible |

No se dispone de comparativas con modelos de la misma categoria fuera de las versiones V1/V2/V3 documentadas por el autor. Las cifras de MMLU proceden exclusivamente de la model card y no han sido verificadas de forma independiente.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada. Al eliminar los mecanismos de rechazo, el modelo puede generar contenido danino, con sesgos o con informacion de seguridad no filtrada.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion. El autor recomienda decodificacion greedy con repetition_penalty 1,15 y, en modo agente, resumir contexto cada ~10 turnos para evitar bucles y degradacion.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en los metadatos.
- Restricciones de licencia: la licencia declarada es Apache 2.0, lo que permite uso comercial segun los terminos de dicha licencia; no obstante, el autor no publica terminos adicionales. El uso en produccion de un modelo para ciberseguridad ofensiva puede infringir normativa aplicable (por ejemplo, legislacion sobre ciberdelito) con independencia de la licencia.
- El modelo esta explicitamente etiquetado como "uncensored" y destinado a red-team e investigacion de seguridad de IA. No es apto para despliegues orientados al publico sin filtros adicionales.
- El autor recomienda no usar system prompt (puede reintroducir rechazos) y desactivar el modo thinking por defecto para obtener respuestas mas directas.
- La model card contiene pocos datos reproducibles: no detalla el corpus de abliteracion, los hiperparametros exactos ni las versiones de las herramientas utilizadas.
- Los resultados de benchmarks proceden exclusivamente del autor y no se han verificado de forma independiente. El autor no publica evaluacion de seguridad posterior al proceso de abliteracion.
- El modelo no tiene descargas ni likes en el momento de la consulta, por lo que no existe evidencia de comunidad que lo respalde.
- En modo agente, con decodificacion greedy pura (temperatura 0) el autor advierte de bucles en llamadas a herramientas; recomienda temperatuas de 0,1-0,3.

## Enlaces
- Hugging Face: https://huggingface.co/locoluco/Qwen3.8-27B-OBLITERATED
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.
