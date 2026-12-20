# Ali0044/RecoverJEV-EVI

## Resumen

RecoverJEV-EVI es un modelo probabilistico de decision orientado a la recuperacion de agentes de IA que usan herramientas (tool-using agents). Lo desarrolla el autor Ali0044 y se distribuye bajo licencia Apache 2.0 a traves del repositorio de Hugging Face Ali0044/RecoverJEV-EVI. No es un modelo de lenguaje generativo: no tiene parametros neuronales ni pesos en formato safetensors o GGUF, sino que consiste en tablas JSON de utilidad esperada que el paquete Python `recoverjev` carga y evalua en CPU mediante la biblioteca estandar.

El problema que resuelve es concreto: cuando un agente que consulta una fuente de datos (por ejemplo, un feed de pedidos) sufre un timeout o recibe filas sospechosas, debe decidir entre reintentar la misma fuente, verificar contra una referencia alternativa, liberar un resultado ya verificado o escalar a una persona. Cada lectura adicional tiene un coste, y la decision optima depende de ese coste. RecoverJEV-EVI modela explicitamente el valor de la evidencia (Expected Value of Information, EVI) para recomendar la accion con mayor utilidad esperada.

Su relevancia actual radica en que propone un enfoque ligero y determinista para la recuperacion de agentes: inferencia offline en CPU, sin GPU ni clave de API, con dos planificadores incluidos (uno de tipo factorial) y una API que cubre prediccion puntual, prediccion por lotes, inspeccion de integridad y recuperacion guiada con trazas. La version del modelo es 1.0.0 y el paquete Python asociado es 1.1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo probabilistico de utilidad esperada (EVI) basado en tablas JSON; no es una red neuronal |
| Parametros totales | no disponible (no aplica: no hay pesos neuronales) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: la entrada es un objeto `Observation` con campos estructurados) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponibles (la documentacion incluye una guia en arabe, pero no se declara soporte multilingue del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tablas JSON cargadas por el paquete `recoverjev`; no se usan safetensors ni GGUF |

## Arquitectura y entrenamiento

RecoverJEV-EVI no sigue una arquitectura transformer, MoE ni SSM. Es un planificador probabilistico que evalua acciones candidatas (retry, verify, release, escalate) calculando su utilidad esperada a partir del valor de la informacion adicional. La entrada es una observacion estructurada con campos como `status`, `expected_records`, `received_records` y `verification_latency_ms`; la salida es una decision con puntuaciones por accion, un indicador `release_eligible` y la lista de comprobaciones fallidas.

El repositorio incluye dos planificadores ajustados (uno de ellos denominado FactorialEVI) y el paquete `recoverjev` realiza la inferencia con la biblioteca estandar de Python, sin dependencias de GPU. No se han publicado en la informacion disponible detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable es el uso explicito del coste de verificacion en la formula de utilidad: al variar el precio simulado de la comprobacion (por ejemplo, entre 14 y 46 ms), la recomendacion cambia de VERIFY a RETRY y luego a ESCALATE aunque el fallo subyacente sea el mismo.

## Capacidades

- Recomendacion de una accion ante un fallo o una respuesta sospechosa: `model.predict(obs)` devuelve la accion, puntuaciones y comprobaciones fallidas.
- Prediccion por lotes de peticiones independientes: `model.predict_batch(observations)` mantiene el orden de entrada.
- Inspeccion de integridad sin planificacion: `model.inspect_integrity(obs)` devuelve una firma, violaciones y un indicador de elegibilidad.
- Recuperacion guiada con adaptadores sincronos: `model.recover(...)` ejecuta una secuencia acotada de lecturas y devuelve un resultado con traza.
- Recuperacion asincrona: `await model.recover_async(...)` con timeouts por lectura.
- Modo demostracion por linea de comandos: `python -m recoverjev demo` imprime las recomendaciones de los dos planificadores en JSON.
- Carga desde Hugging Face mediante el extra `recoverjev[hub]`, con soporte de `revision="v1.0.0"` para instantaneas reproducibles.
- Inferencia offline en CPU, sin servicio alojado, GPU ni clave de API.
- No se declaran capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling generativo ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Gestion de timeouts en feeds de pedidos: un agente que solicita 28 pedidos y recibe 0 filas puede consultar `predict` para decidir entre reintentar la fuente que fallo o verificar contra una referencia alternativa, teniendo en cuenta el coste de cada lectura adicional.
- Validacion de filas sospechosas antes de liberar resultados: `inspect_integrity` permite comprobar una candidata sin planificar y obtener una firma, violaciones y un indicador de elegibilidad, util para bloquear datos inconsistentes en pipelines de ingestion.
- Orquestacion acotada de lecturas en agentes sincronos: `recover(...)` dirige una secuencia limitada de lecturas y devuelve una traza, adecuado para integrar en servicios Python que ya poseen un flujo de trabajo.
- Clientes asincronos con timeouts por lectura: `recover_async(...)` encaja en servicios que consultan varias fuentes en paralelo y necesitan acotar la latencia de cada lectura.
- Ajuste de politicas sensibles al coste: al variar el precio simulado de verificacion (14 a 46 ms) la recomendacion cambia de VERIFY a RETRY y a ESCALATE, lo que permite calibrar la politica segun el coste real de cada comprobacion en produccion.
- Procesamiento por lotes de peticiones independientes: `predict_batch` devuelve decisiones en el orden de entrada, util para evaluar lotes de incidencias en informes o auditorias.
- Escalado a intervencion humana: cuando el coste de verificacion es alto, el planificador recomienda ESCALATE, lo que sirve para definir umbrales de derivacion a operadores.
- Despliegue en entornos sin GPU o desconectados: al ejecutarse en CPU con la biblioteca estandar y permitir exportar y cachear tablas, es viable en maquinas aisladas sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia se ejecuta en CPU con la biblioteca estandar de Python.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: si, siempre que disponga de Python 3.10 o superior.
- Opciones de despliegue: paquete Python `recoverjev` (instalacion base o con extra `recoverjev[hub]` para leer desde Hugging Face), ejecucion offline con tablas cacheadas o exportadas, y modo demo por CLI (`python -m recoverjev demo`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. El modelo usa valores de latencia de verificacion como entrada de la formula de coste (por ejemplo, 14, 36 y 46 ms en el ejemplo de la model card), pero esos numeros no miden la red ni fijan un timeout de socket.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se identifican modelos comparables de la misma categoria (planificadores probabilisticos de recuperacion de agentes basados en EVI).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento libre; solo recomienda acciones a partir de observaciones estructuradas.
- La entrada debe respetar el esquema de `Observation` (`status`, `expected_records`, `received_records`, `verification_latency_ms`); fuera de ese esquema el modelo no esta disenado para operar.
- Los precios de verificacion que aparecen en los ejemplos son valores simulados que entran en la formula de coste; no representan latencias reales de red ni timeouts de socket.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni evaluacion externa, por lo que no es posible valorar su robustez fuera de los escenarios descritos.
- La documentacion incluye una guia en arabe, pero no se declara soporte multilingue del modelo; los campos de entrada estan en ingles.
- La distribucion antigua `recoverjev-evi` comparte el nombre de importacion con `recoverjev`; el autor recomienda mantenerlas en entornos separados para evitar conflictos.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo se presenta como investigacion; conviene validar su comportamiento en el dominio concreto antes de llevarlo a produccion.
- El repositorio tiene un tamano de 0.0 GB y 109 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ali0044/RecoverJEV-EVI
- Guia de inicio: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/README.md
- Referencia de API: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/api.md
- Recetas para agentes: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/recipes.md
- CLI y resolucion de problemas: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/operations.md
- Estudio: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/research.md
- Guia en arabe: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/docs/arabic.md
- Paquete en PyPI: https://pypi.org/project/recoverjev/1.1.1/
- Wheel: https://huggingface.co/Ali0044/RecoverJEV-EVI/resolve/main/sdk/1.1.1/recoverjev-1.1.1-py3-none-any.whl?download=true
- Codigo fuente con tests: https://huggingface.co/Ali0044/RecoverJEV-EVI/resolve/main/sdk/1.1.1/recoverjev-1.1.1.tar.gz?download=true
- Sumas de verificacion: https://huggingface.co/Ali0044/RecoverJEV-EVI/blob/main/sdk/1.1.1/SHA256SUMS
- Notebook: https://huggingface.co/Ali0044/RecoverJEV-EVI/resolve/main/docs/RecoverJEV.ipynb?download=true
