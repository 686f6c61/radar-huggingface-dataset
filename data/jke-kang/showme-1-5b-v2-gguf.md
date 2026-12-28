# jke-kang/showme-1.5b-v2-gguf

## Resumen

ShowMe-1.5B-v2 GGUF es la version cuantizada en formato GGUF Q8_0 del modelo ShowMe-1.5B-v2 de Null Labs, un modelo de 1.540 millones de parametros derivado de Qwen2.5-Coder-1.5B-Instruct. El modelo no responde directamente a preguntas sobre hojas de calculo: su tarea especifica es proponer varias interpretaciones posibles de una pregunta ambigua sobre una tabla (por ejemplo, "ingreso medio por cliente" puede referirse a la media de las transacciones o a la media de los totales por cliente) en forma de programas y lecturas en JSON.

La relevancia de esta publicacion es que permite ejecutar el modelo en CPU con llama.cpp sin GPU, mediante el binario llama-server y el fichero showme-1.5b-v2-q8_0.gguf de 1,646,572,704 bytes. La aplicacion ShowMe busca despues un ejemplo pequeno donde esas interpretaciones discrepan, deja que el usuario elija y exporta una formula con pruebas asociadas.

El modelo se ha ajustado sobre preguntas sinteticas de una sola tabla y esta orientado a un caso de uso acotado: agregados escalares o expresiones aritmeticas sobre una tabla, no automatizacion general de hojas de calculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-Coder-1.5B-Instruct; arquitectura Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion con `-c 4096`; limite maximo no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible (el repositorio no declara idiomas; las preguntas de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base original en safetensors segun el repositorio upstream |

## Arquitectura y entrenamiento

El modelo es un transformer de 1.540 millones de parametros derivado de Qwen2.5-Coder-1.5B-Instruct. El ajuste fino upstream se realizo sobre preguntas sinteticas de una sola tabla, segun indica la model card. El autor de esta publicacion (jke-kang) convierte los pesos fusionados del modelo `jke-kang/showme-1.5b-v2` a GGUF con el script `convert_hf_to_gguf.py` de llama.cpp (commit `6a1e889f728c662bff50916d71152465b059c69f`) y tipo de cuantizacion q8_0. No se ha realizado entrenamiento adicional sobre esta version cuantizada.

La salida esperada del modelo es un array JSON de lecturas y programas, por ejemplo `{"op":"agg","fn":"avg","col":"Revenue"}` para una media por filas. La model card no detalla la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La procedencia del fichero es el modelo fusionado `job_016`; la comprobacion local registrada (`job_023`, commit ShowMe `6abd5a2`) verifico el cableado de la aplicacion con una aclaracion guiada que exporto un libro de Excel y paso dos pruebas en el evaluador de ShowMe.

## Capacidades

- Generacion de interpretaciones multiples de preguntas sobre hojas de calculo en formato JSON estructurado.
- Produccion de programas (operaciones como `agg`, `avg`, agregados por columna) que representan cada interpretacion.
- Generacion de lecturas alternativas de una consulta ambigua.
- Convencion `{"op":"agg","fn":"avg","col":"Revenue"}` para expresar agregados escalares o expresiones aritmeticas sobre una tabla.
- Soporte de conversacion con `llama-server` mediante el endpoint `v1/chat/completions` (compatible con endpoints tipo OpenAI).
- Capacidad de aclaracion interactiva a traves de la aplicacion ShowMe (`showme clarify` y `showme.web`).
- Capacidad de exportacion de formulas de hoja de calculo con pruebas asociadas cuando se usa la aplicacion ShowMe.
- No se documentan capacidades de vision, audio, tool calling general ni agentes multi-paso.

## Casos de uso

- Aclaracion interactiva de preguntas ambiguas sobre hojas de calculo: la aplicacion ShowMe envia la pregunta y la tabla al modelo, recibe varias interpretaciones en JSON, busca una fila donde discrepan y permite al usuario elegir la correcta antes de exportar la formula.
- Generacion de formulas con pruebas: el modelo propone programas que la aplicacion evalua y exporta junto a tests grabados que pasaron en el evaluador de ShowMe, como en la ejecucion local `job_023`.
- Analitica sobre CSV en local sin GPU: con llama-server en CPU (4 hilos, contexto de 4096 tokens), un analista puede procesar preguntas sobre una tabla pequeña a unos 3,18 segundos medianos por llamada en un Ryzen 9 9900X con temperatura 0.
- Integracion en herramientas de hoja de calculo tipo Excel: la aplicacion exporta un libro `result.xlsx` con la formula elegida y sus pruebas, reutilizable en casos como "ingreso medio por cliente" o agregados por columna.
- Prototipado de asistentes de consulta sobre tablas: dado que el modelo emite JSON estructurado con operaciones concretas (`agg`, `avg`, columna), sirve como componente de un pipeline que valida y ejecuta esos programas.
- Evaluacion de ambiguedad en preguntas de negocio: el modelo produce dos o mas lecturas discrepantes que pueden usarse para medir si una especificacion analitica es precisa antes de implementar el calculo.
- Despliegue sin GPU en servidores de desarrollo: los ficheros `showme-1.5b-v2-q8_0.gguf` y `example.json` permiten arrancar llama-server con `--n-gpu-layers 0` y consultar el modelo con `curl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida de rendimiento documentada es una ejecucion CPU de 30 prompts de desarrollo en un Ryzen 9 9900X con llama.cpp b13747, 4 hilos y temperatura 0: mediana de 3,18 segundos por llamada a `generate`, incluyendo el parseo, excluyendo el arranque del modelo y la busqueda de previsualizacion, con el servidor en caliente y reutilizando prefijos de prompt. Los prompts de desarrollo influyeron en los patrones de entrenamiento, por lo que no constituyen una referencia de latencia garantizada.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en el fichero Q8_0, que ocupa 1,646,572,704 bytes (aproximadamente 1,53 GiB) y esta disenado para CPU.
- GPU recomendadas: no se indican; la model card propone ejecucion en CPU con `--n-gpu-layers 0`.
- Cabe en cualquier equipo apto para CPU con 4 hilos y memoria suficiente para cargar un fichero de 1,6 GB; no requiere GPU de consumo.
- Opciones de despliegue documentadas: llama.cpp b13747 con llama-server en `http://127.0.0.1:8788`; la aplicacion ShowMe con Python 3.12 se conecta en `http://127.0.0.1:8765/`.
- Latencia y throughput: mediana de 3,18 s por llamada a `generate` en 30 prompts de desarrollo con Ryzen 9 9900X, 4 hilos, temperatura 0, servidor en caliente y reutilizacion de prefijos de prompt. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ShowMe-1.5B-v2 GGUF (Q8_0) | 1.543.714.304 | 4096 tokens en el ejemplo de ejecucion | Interpretaciones de preguntas sobre una tabla | Apache 2.0 | Hugging Face, llama.cpp |
| ShowMe-1.5B-v2 (upstream) | no disponible en la informacion proporcionada | no disponible | Igual, pesos fusionados | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | no disponible en la informacion proporcionada | no disponible | Coder y chat general | no disponible | Hugging Face |

La informacion disponible no incluye modelos comparables adicionales ni metricas de rendimiento de los tres modelos para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo propone interpretaciones, no una respuesta final; la decision entre interpretaciones corresponde al usuario o a la aplicacion ShowMe.
- La cuantizacion Q8_0 puede cambiar las respuestas; las cifras de precision del modelo sin cuantizar no son aplicables directamente.
- La interpretacion pretendida puede faltar y los programas validos pueden ser incorrectos aunque pasen algunas pruebas; es necesario verificar el resultado de forma independiente.
- Ambito limitado a un agregado escalar o una expresion aritmetica sobre una tabla; no es automatizacion general de hojas de calculo.
- La ejecucion CPU de referencia emplea prompts de desarrollo que informaron los patrones de entrenamiento; no constituye una garantia de latencia ni de calidad en datos nuevos.
- El servidor llama-server recibe la pregunta y los datos de ejemplo y puede registrarlos o almacenarlos en cache; la model card recomienda usarlo solo en local y detener ambos procesos tras el uso.
- La salida del prompt de ejemplo no valida ni ejecuta por si sola los programas generados.
- No se declara el conjunto de idiomas soportados; los ejemplos del repositorio estan en ingles.
- La licencia Apache 2.0 obliga a mantener los ficheros LICENSE y NOTICE con la atribucion y las modificaciones.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/jke-kang/showme-1.5b-v2-gguf
- Modelo base upstream: https://huggingface.co/jke-kang/showme-1.5b-v2
- Modelo de partida: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Binario llama-server (llama.cpp b13747): https://github.com/ggml-org/llama.cpp/releases/tag/b13747
