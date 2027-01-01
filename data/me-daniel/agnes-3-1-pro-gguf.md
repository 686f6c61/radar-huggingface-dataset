# Me-Daniel/Agnes-3.1-Pro-GGUF

## Resumen

Agnes 3.1 Pro GGUF es la cuantizacion en formato GGUF del modelo Agnes 3.1 Pro de Agnes AI, una arquitectura MoE (mixture of experts) de aproximadamente 198.000 millones de parametros disenada para programacion, tareas de oficina y uso de herramientas, con capacidad multimodal de entrada de texto e imagenes. La cuantizacion la publica el usuario Me-Daniel en Hugging Face y esta pensada para ejecutarse directamente en llama.cpp sin parches, con un unico archivo de pesos de 67 GB distribuido en tres partes que llama.cpp carga de forma automatica.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 200B en hardware de consumo alto o estaciones de trabajo (Mac de 96 GB, DGX Spark de 128 GB, GPU de 96 GB o configuraciones mixtas de GPU de 24 GB mas 64 GB de RAM) gracias a una tabla de busqueda de expertos de unos 51.000 millones de parametros que permanece en el SSD y se lee bajo demanda. El modelo soporta modo de razonamiento activable o desactivable, tool calling y contexto de hasta 128K tokens segun la maquina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con modulo multimodal de imagenes |
| Parametros totales | 197.682.708.160 (aproximadamente 198B) |
| Parametros activos | aproximadamente 51B residen en una tabla de busqueda en SSD; el resto de parametros activos no se detalla |
| Longitud de contexto | 64K a 128K tokens segun la maquina (hasta 256K requiere unos 78 GB, no cabe en Mac de 96 GB) |
| Tipos de cuantizacion | GGUF cuantizado: matrizes gate y up de expertos a ~3 bits (IQ3_XXS, primera y ultima capa IQ4_XS), matrices down a 4,5 bits (IQ4_NL), tabla de busqueda IQ4_NL, resto de capas a 6 bits o mas |
| Idiomas soportados | en, zh |
| Licencia | Qwen Community License 1.0 (licencia comunitaria; terminos adicionales para grandes empresas y proveedores de servicio) |
| Formato de pesos | GGUF (llama.cpp), archivo unico de 67 GB en tres partes; tamano del repo 97,9 GB incluyendo la tabla de busqueda |

## Arquitectura y entrenamiento

El modelo base Agnes 3.1 Pro de Agnes AI emplea una arquitectura MoE con 56 capas, cada una con 512 expertos de los que se activan 10, mas una tabla de busqueda separada de aproximadamente 51B de parametros. La cuantizacion se ha generado a partir de los pesos originales de Agnes AI usando llama.cpp, con datos de importancia (imatrix) propios obtenidos de respuestas generadas por el propio modelo con su plantilla de chat y de texto plano. La plantilla de chat es la original de Agnes AI sin modificar; en 21 casos de prueba, llama.cpp produjo el mismo texto y tokens que transformers.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el modelo base. La model card indica que se trata de una version comunitaria no fabricada ni revisada por Agnes AI.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable o desactivable mediante la plantilla de chat (`enable_thinking`); niveles de esfuerzo `low`, `medium` y `xhigh`.
- Soporte de tool calling / function calling: el autor reporta 364 de 400 en BFCL, aunque indica que solo se probaron llamadas individuales y no ejecuciones largas de agentes.
- Capacidad multimodal de entrada: comprension de imagenes (5 de 5 aciertos en pruebas del autor); se puede desactivar con `--no-mmproj` para ahorrar memoria.
- Soporte multilingue limitado a ingles y chino.
- Contexto largo con deteccion de hechos ocultos: 16 de 16 en textos de 32K y 50K tokens.
- Aritmetica y matematicas: 97 de 100 en GSM8K.
- Seguimiento de instrucciones sin modo pensamiento: 173 de 200 en IFEval.
- Estabilidad en generacion: 0 de 60 respuestas atascadas en bucle.
- Orientado a programacion, tareas de oficina y uso de herramientas.

## Casos de uso

- Asistente de programacion en estacion de trabajo: el modelo puede generar y revisar codigo con un contexto de 64K o 128K tokens, suficiente para mantener en memoria varios ficheros de un repositorio mediano, y soporta tool calling para integrarse en editores y pipelines.
- Automatizacion de tareas de oficina con documentos largos: con 64K-128K tokens de contexto y la prueba de deteccion de hechos en textos de 50K, es adecuado para resumir informes extensos, extraer datos de contratos o responder preguntas sobre manuales en ingles o chino.
- Atencion al cliente multilingue en ingles y chino: las conversaciones multi-turno se benefician de la ventana de contexto larga y de la desactivacion del modo pensamiento para respuestas rapidas.
- Agentes con tool calling en flujos de trabajo acotados: el modelo puede invocar funciones individuales de forma fiable (364/400 en BFCL), por lo que encaja en automatizaciones de un solo paso o cadenas cortas; el autor advierte que no se han probado ejecuciones largas de agentes.
- Analisis de imagenes en documentos: la capacidad image-text-to-text permite procesar capturas, graficos o fotos junto con texto, por ejemplo para revisar tickets o extraer datos de formularios escaneados.
- Despliegue local en Mac de 96 GB o DGX Spark: para equipos que no pueden usar GPU de datacenter, la cuantizacion permite ejecutar un modelo de ~198B con 64K-128K de contexto en memoria unificada, manteniendo la tabla de busqueda en SSD.
- Entornos mixtos GPU de 24 GB mas 64 GB de RAM: escenario de investigacion o desarrollo que permite probar el modelo en 64K de contexto con hardware heterogeneo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card sobre el archivo cuantizado:

| Prueba | Resultado |
|---|---|
| Matematicas (GSM8K) | 97 de 100 |
| Tool calls (BFCL) | 364 de 400 (45/50 en el conjunto con umbral de aceptacion, 319/350 anadidos despues) |
| Seguimiento de instrucciones sin pensamiento (IFEval) | 173 de 200 |
| Deteccion de hechos ocultos en textos de 32K y 50K tokens | 16 de 16 |
| Lectura de imagenes | 5 de 5 |
| Respuestas atascadas en bucle | 0 de 60 |
| Velocidad de escritura en RTX PRO 6000 | 115 tokens/s (prompt de 4.000 tokens y respuesta de 256 tokens con llama.cpp b13186) |

No hay comparacion con los pesos originales ni datos de MMLU u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria estimada: pesos 67,4 GB, imagenes ~1,3 GB, memoria de trabajo ~0,9 GB, contexto 2,1 GB a 64K o 4,2 GB a 128K; total orientativo de 72 GB a 64K y 74 GB a 128K. En la tarjeta de prueba se midieron 72,0 GB a 64K con imagenes.
- Tabla de busqueda de expertos: necesita 28,8 GB en SSD; llama.cpp la lee bajo demanda.
- Mac con 96 GB: solo hasta 64K de contexto (la GPU tiene ~77 GB por defecto; 256K requeriria ~78 GB). No cabe en Mac de 64 GB.
- Mac o DGX Spark con 128 GB: hasta 128K de contexto.
- GPU de 96 GB (probada en RTX PRO 6000): hasta 128K de contexto.
- GPU de 24 GB con 64 GB de RAM: 64K de contexto (dimensionado por calculo, no probado).
- Despliegue: llama.cpp version b13186 o superior mediante `llama-server -hf Me-Daniel/Agnes-3.1-Pro-GGUF:67G`; otras herramientas compatibles con GGUF no se mencionan en la informacion disponible.
- Latencia y throughput: 115 tokens/s de generacion en RTX PRO 6000; no se dan metricas de prefill ni latencia por peticion.
- No hay modelo draft para decodificacion especulativa.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables en la misma categoria y tamano.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes 3.1 Pro GGUF | ~198B (MoE, ~51B en tabla de busqueda) | 64K-128K | Qwen Community License 1.0 | Hugging Face, GGUF para llama.cpp |
| Alternativas de referencia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado de forma especifica; los datos de contexto largo son pruebas puntuales (16 de 16) y no un ridículo exhaustivo.
- Idiomas: solo ingles y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Tool calling: el autor advierte que solo se probaron llamadas individuales, no ejecuciones largas de agentes; en produccion conviene validar cadenas multi-paso antes de confiar en flujos autónomos.
- Comparacion con pesos originales: no se ha probado la cuantizacion contra el modelo base de Agnes AI, por lo que la perdida de calidad por la cuantizacion (~3 bits en matrices gate y up de expertos) no esta cuantificada.
- Restricciones de licencia: Qwen Community License 1.0 incluye terminos adicionales para grandes empresas y para quien ofrece el modelo como servicio; revisar el LICENSE y NOTICE antes de uso comercial.
- Hardware: no cabe en Mac de 64 GB; 256K de contexto no es viable en 96 GB; algunas configuraciones estan dimensionadas por calculo y no probadas.
- Latencia: la tabla de busqueda en SSD introduce lectura dependiente del almacenamiento; no se documentan metricas de latencia ni de prefill.
- Version comunitaria: no fabricada ni revisada por Agnes AI.

## Enlaces

- Hugging Face del modelo cuantizado: https://huggingface.co/Me-Daniel/Agnes-3.1-Pro-GGUF
- Modelo base: Agnes-AI/Agnes-3.1-Pro (referencia en metadatos, sin URL directa proporcionada)
- Licencia: https://huggingface.co/Me-Daniel/Agnes-3.1-Pro-GGUF/blob/main/LICENSE
- NOTICE de cambios de la cuantizacion: https://huggingface.co/Me-Daniel/Agnes-3.1-Pro-GGUF/blob/main/NOTICE
- llama.cpp (releases y repositorio): https://github.com/ggml-org/llama.cpp/releases
