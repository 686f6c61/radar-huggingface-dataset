# jke-kang/showme-1.5b-v5-gguf

## Resumen

ShowMe-1.5B-v5 GGUF Q8_0 es una version cuantizada y optimizada para CPU del modelo ShowMe-1.5B-v5 de Null Labs, derivado a su vez de Qwen2.5-Coder-1.5B-Instruct. Su funcion no es responder directamente a preguntas sobre hojas de calculo, sino proponer posibles interpretaciones (significados) de una pregunta ambigua sobre una tabla, devolviendo un array JSON con lecturas y formulas candidatas para que el usuario elija.

El modelo esta empaquetado en formato GGUF con cuantizacion Q8_0 (1,646,572,864 bytes, SHA-256 `91db14ba...`), pensado para ejecutarse con llama.cpp en equipos sin GPU. Se integra con la aplicacion ShowMe v0.3, que busca pequenos fragmentos de la tabla donde las formulas candidatas discrepan y permite guardar la respuesta elegida como prueba.

Su relevancia actual radica en el enfoque: en lugar de forzar al LLM a calcular agregados sobre hojas de calculo (tarea propensa a errores), lo usa como generador de hipotesis interpretativas que luego se ejecutan y verifican fuera del modelo. Es un caso de estudio de descomposicion entre razonamiento y ejecucion determinista en un modelo de 1.5B parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-1.5B-Instruct como base, segun la model card) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0 (archivo unico `showme-1.5b-v5-q8_0.gguf`) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (generado con `convert_hf_to_gguf.py --outtype q8_0` desde pesos merged fp16) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion Q8_0 de los pesos merged fp16 de ShowMe-1.5B-v5 (step 400, jobs `job_115` / `job_136`), convertidos con llama.cpp en el commit `6a1e889f728c662bff50916d71152465b059c69f` (`job_140`). No hubo entrenamiento adicional durante la cuantizacion. El modelo base declarado en los metadatos del Hub es `jke-kang/showme-1.5b-v5`, y este a su vez se apoya en Qwen2.5-Coder-1.5B-Instruct.

Los detalles de entrenamiento sintetico se remiten a la model card del modelo upstream (ShowMe-1.5B-v5); esta ficha no dispone de ellos. La model card advierte que las comprobaciones de formulas durante el entrenamiento no constituyen verificacion en Microsoft Excel. El modelo esta especializado en una tarea muy acotada: devolver un array JSON de lecturas y programas candidatos para una pregunta sobre una tabla, o un array vacio si no hay sugerencia.

## Capacidades

- Generacion de texto estructurado en JSON: devuelve arrays de lecturas y programas candidatos para una pregunta sobre una hoja de calculo.
- Razonamiento sobre significado de preguntas ambiguas: propone multiples interpretaciones (por ejemplo, "quien gasto mas" como compra individual mayor o como total mayor).
- Generacion de formulas de hoja de calculo para agregados, comparaciones de grupos, filtros, aritmetica y algunas busquedas de valor unico.
- Capacidad conversacional con interfaz de chat completions compatible con la API de `/v1/chat/completions` de llama.cpp.
- Se integra con la aplicacion ShowMe v0.3 para explorar propuestas, ejecutarlas sobre una tabla y guardar respuestas como tests.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido segun la informacion disponible.
- Alcance limitado: una tabla y un valor a la vez; no cubre operaciones arbitrarias de hoja de calculo.

## Casos de uso

- Analisis exploratorio de hojas de calculo en local sin GPU: el modelo se ejecuta con llama-server en CPU (por ejemplo, 4 hilos) y propone formulas candidatas que el usuario revisa en el navegador antes de aplicarlas en LibreOffice Calc.
- Desambiguacion de preguntas de negocio ambiguas: ante una consulta como "quien gasto mas", el modelo devuelve varias lecturas para que el analista elija la interpretacion correcta.
- Generacion asistida de formulas con verificacion externa: las propuestas se recalculan en una hoja de calculo real (la model card reporta 237 comprobaciones superadas en 27 libros con LibreOffice Calc), evitando confiar directamente en la salida del LLM.
- Construccion de tests de regresion para pipelines de datos: la aplicacion ShowMe permite guardar la respuesta elegida como test, de modo que el modelo ayuda a producir casos de prueba sobre tablas.
- Prototipado de asistentes para hojas de calculo en entornos aislados: con servidores loopback sin autenticacion, resulta adecuado para experimentacion en una maquina de un solo usuario.
- Educacion y formacion en analisis de datos: los ejemplos guiados con semillas fijas permiten demostrar por que una misma pregunta admite varias formulas y como elegir la adecuada.
- Integracion en pipelines con API compatible OpenAI: el endpoint `/v1/chat/completions` permite conectar el modelo a herramientas existentes que consuman esa interfaz, siempre que se asuma la limitacion de una tabla y un valor por peticion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de tiempo de CPU:

| Medicion | Valor |
|---|---|
| Hardware | AMD Ryzen 9 9900X, 4 hilos, llama.cpp b13747, `--n-gpu-layers 0` |
| Tiempo mediano greedy, 30 preguntas numericas | 6,01 s |
| Tiempo mediano greedy, 30 preguntas de texto | 4,77 s |
| Conjunto de evaluacion | WikiTableQuestions, split de entrenamiento (dev sets, `job_140`, ShowMe `0d8052f`) |
| Notas | Tras warm-up scripted; incluye procesamiento de prompt y generacion, no arranque del servidor ni vistas previas |

Ademas, la model card indica que los seis ejemplos ficticios del pipeline ShowMe (`job_141`, greedy) produjeron 27 libros recalculados en LibreOffice Calc con 237 comprobaciones superadas; esta medicion valida la implementacion, no la precision del modelo ni la intencion del usuario.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; el archivo Q8_0 ocupa 1,646,572,864 bytes (aproximadamente 1,6 GB) y puede cargarse integramente en RAM.
- GPU recomendadas: no se especifican; el caso de uso principal es CPU con `--n-gpu-layers 0`. Cualquier GPU con al menos 2 GB de VRAM podria alojar el modelo, aunque no hay datos de rendimiento en GPU.
- Cabe en GPU de consumo: si, en principio, por tamano (1,6 GB), aunque no hay mediciones publicadas.
- Opciones de despliegue: llama.cpp (version b13747 citada en la model card) mediante `llama-server`, y la aplicacion ShowMe v0.3 (`python -m showme.web`). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: en Ryzen 9 9900X con 4 hilos, medianas greedy de 6,01 s (preguntas numericas) y 4,77 s (preguntas de texto) por peticion, incluyendo prompt y generacion.
- Requisitos de seguridad: la configuracion manual usa servidores loopback sin autenticacion; debe ejecutarse en una maquina de un solo usuario de confianza y detener ambos procesos tras el uso.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia estructural, el modelo se apoya en Qwen2.5-Coder-1.5B-Instruct, del que hereda arquitectura y tamano (1.543.714.304 parametros), pero no hay datos que permitan comparar su rendimiento especifico en tareas de hojas de calculo.

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v5 GGUF Q8_0 | 1.543.714.304 | 8192 (segun comando de ejemplo) | Proponer interpretaciones y formulas para preguntas sobre tablas | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | No disponible en esta informacion | No disponible en esta informacion | Generacion de codigo general | No disponible en esta informacion | Hugging Face |
| ShowMe-1.5B-v5 (fp16 Transformers) | No disponible en esta informacion | No disponible en esta informacion | Igual que el GGUF, en formato Transformers | Apache-2.0 (segun la model card) | Hugging Face |

## Limitaciones y advertencias

- El modelo propone posibles significados, no respuestas finales; las propuestas pueden ser incompletas, no soportadas o incorrectas incluso cuando superan los tests guardados.
- Alcance restringido: una tabla y un valor a la vez; solo cubre agregados, comparaciones de grupos, filtros, aritmetica y algunas busquedas de valor unico, no operaciones arbitrarias de hoja de calculo.
- La aplicacion ShowMe puede proponer formulas mediante reglas de redaccion o generar variaciones sobre propuestas, de modo que puede devolver resultados que el modelo por si solo no propuso.
- La cuantizacion y el runtime difieren del modelo en Transformers; no se debe asumir el mismo rendimiento.
- Las comprobaciones de formulas durante el entrenamiento no equivalen a verificacion en Microsoft Excel; conviene comprobar el significado y recalcular el libro de forma independiente.
- Riesgo de alucinacion en las formulas o interpretaciones propuestas, dado que el modelo no valida, aclara ni ejecuta los programas.
- No hay lista de idiomas soportados en la informacion disponible; la model card original esta en ingles y no se documenta cobertura multilingue.
- El servidor de modelo ve el prompt y los datos de ejemplo, y puede registrarlos o almacenarlos en cache; la configuracion manual no tiene autenticacion.
- Licencia Apache-2.0: se deben consultar LICENSE y NOTICE para atribucion y modificaciones; no se identifican restricciones adicionales para uso comercial en la informacion disponible.
- Riesgo de sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/jke-kang/showme-1.5b-v5-gguf
- Modelo base ShowMe-1.5B-v5: https://huggingface.co/jke-kang/showme-1.5b-v5
- Aplicacion ShowMe (Space): https://huggingface.co/spaces/jke-kang/showme
- Modelo upstream Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Release de llama.cpp b13747: https://github.com/ggml-org/llama.cpp/releases/tag/b13747
