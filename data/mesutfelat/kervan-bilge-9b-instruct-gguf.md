# mesutfelat/Kervan-Bilge-9B-Instruct-GGUF

## Resumen

Kervan-Bilge-9B-Instruct-GGUF es la distribucion en formato GGUF del modelo Kervan-Bilge-9B-Instruct, un modelo conversacional de 9.031.693.312 parametros desarrollado por el usuario comunitario mesutfelat y derivado de Bilge-9B-base, modelo creado por TÜBİTAK BİLGEM. Esta orientado a turco como idioma principal, con soporte secundario de ingles, y cubre generacion de texto, chat instructivo, modo de razonamiento opcional y llamadas a herramientas (tool calling). Se distribuye en cuatro niveles de cuantizacion (Q8_0, Q6_K, Q5_K_M y Q4_K_M) para su uso directo en llama.cpp y Ollama.

El modelo es relevante ahora porque permite ejecutar en local un modelo de ~9.000 millones de parametros ajustado al turco sobre hardware de consumo, con una licencia comunitaria especifica del ecosistema Bilge y con plantilla de chat y tokenizador verificados frente a los pesos originales. El repositorio ocupa 29,0 GB en el Hub y acumula 1.240 descargas desde su publicacion el 24 de diciembre de 2026.

Se trata de un modelo comunitario independiente: no es una version oficial de Bilge ni ha sido aprobado, probado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM, segun indica el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo decoder-only (familia Bilge); detalles finos de capas, atencion y cabeceras no disponibles |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de llama-server usa -c 8192 |
| Tipos de cuantizacion | GGUF: Q8_0 (9,6 GB), Q6_K (7,4 GB), Q5_K_M (6,4 GB), Q4_K_M (5,5 GB) |
| Idiomas soportados | Turco (tr) como idioma principal, ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, basada en Apache 2.0 con terminos adicionales) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en precision completa de 18,1 GB |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la conversion a GGUF de los pesos de Kervan-Bilge-9B-Instruct, cuyo origen es Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM. El libro de familia no documenta en la ficha el numero de capas, el mecanismo de atencion (estandar o con extensiones), la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO; esos datos no estan disponibles.

Si se detallan las peculiaridades de la conversion y de la plantilla de chat: el token de inicio no se agrega automaticamente porque la plantilla ya lo emite, y los tokens `<tool_call>` y `</tool_call>` se marcan como visibles para que los programas no los descarten. El tokenizador y la plantilla se validaron frente al original con 2.412 textos en turco (mismos tokens) y 85 conversaciones con y sin herramientas y modo de razonamiento (mismo prompt). La plantilla inserta un mensaje de sistema por defecto con el nombre y origen del modelo si el usuario no proporciona uno. Las cuantizaciones se generaron sin matriz de importancia (importance matrix).

## Capacidades

- Generacion de texto y conversacion multi-turno en turco e ingles.
- Modo de razonamiento opcional (etiquetas think), activado por defecto en llama.cpp y Ollama; se controla con `--reasoning off`, `"chat_template_kwargs": {"enable_thinking": false}` o `--think=false`.
- Tool calling y function calling con formato estructurado (`tool_calls` en `/v1/chat/completions` y marcadores `<tool_call>` / `</tool_call>` visibles).
- Instrucciones generales y razonamiento matematico basico: en la comprobacion del autor, Q4_K_M resuelve 34 de 60 preguntas de matematicas (35/60 el original) y 35 de 60 preguntas de instrucciones (34/60 el original).
- Orientado a chat instructivo; admite ajuste de muestreo con temperatura 0,6 y top_p 0,9 embebidos en los ficheros.
- No se documenta vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Chat en turco en local para prototipado: con Q4_K_M (5,5 GB) el modelo cabe en GPU de consumo y permite conversaciones instructivas sin salir del dispositivo, util para demos y pruebas de producto en turco.
- Integracion de agentes con herramientas en pipelines internos: el soporte de `tool_calls` permite encadenar llamadas a APIs o funciones locales, aunque el autor advierte que conviene revisar cada llamada antes de ejecutarla.
- Modo de razonamiento para tareas de analisis: activando el pensamiento por defecto se obtienen cadenas de razonamiento internas; util para depuracion de respuestas o para tareas que requieren descomposicion paso a paso.
- Despliegue de servidor compatible con OpenAI: `llama-server ... -c 8192` expone `/v1/chat/completions`, lo que permite conectar clientes existentes que hablen el protocolo de la API de OpenAI sin reescribir la integracion.
- Uso en entornos con requisitos de localizacion: la licencia comunitaria y el caracter local del modelo pueden encajar en proyectos que deban evitar el envio de datos a terceros, siempre que se cumplan los terminos de uso aceptable.
- Pruebas A/B de cuantizacion: los cuatro niveles permiten comparar fidelidad de siguiente token (99,1% en Q8_0 frente a 94,9% en Q4_K_M sobre ~9.000 tokens turcos) para elegir el compromiso entre memoria y calidad.
- Educacion y evaluacion de modelos en turco: util como referencia para investigadores que quieran medir el comportamiento de un modelo turco de 9.000 millones de parametros en llamadas a herramientas (127/160 en Q4_K_M, 128/160 en Q8_0).

## Benchmarks y rendimiento

| Prueba | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | Precision completa |
|---|---:|---:|---:|---:|---:|
| Mismo siguiente token (sobre ~9.000 tokens turcos) | 99,1% | 97,2% | 96,8% | 94,9% | - |
| Peticiones de herramienta | 128/160 | 129/160 | 128/160 | 127/160 | 130/160 |
| Conocimiento | 116/200 | 115/200 | 116/200 | 114/200 | 115/200 |
| Chat | 54/90 | 51/90 | 49/90 | 54/90 | 54/90 |
| Matematicas | no disponible | no disponible | no disponible | 34/60 | 35/60 |
| Instrucciones | no disponible | no disponible | no disponible | 35/60 | 34/60 |
| Tamano del fichero | 9,6 GB | 7,4 GB | 6,4 GB | 5,5 GB | 18,1 GB |

El autor aclara que estas cifras son comprobaciones de dano por cuantizacion, no benchmarks formales, y que unas pocas respuestas de diferencia son normales. La comparacion publicada con Defne se ejecuto sobre los pesos originales, no sobre estos GGUF. No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas memoria para el contexto. El autor recomienda dejar 1 a 2 GB de margen; con Q4_K_M (5,5 GB) y ventana de 8.192 tokens se puede asumir un rango orientativo de 7 a 8 GB, y de 11 a 12 GB para Q8_0 (9,6 GB).
- GPU recomendadas: no se citan modelos concretos en la informacion disponible. Por tamano, Q4_K_M y Q5_K_M encajan en GPUs de consumo de 8 a 16 GB; Q8_0 requiere 12 GB o mas para caber con contexto.
- Compatibilidad con consumer GPU: si, al menos con los niveles Q4_K_M y Q5_K_M en tarjetas de 8-12 GB; el autor no publica una lista de tarjetas probadas.
- Motores de despliegue: llama.cpp (build del 11 de diciembre de 2026 o posterior, probado con b13368), llama-cli, llama-server y Ollama 0.40.25 o posterior (`ollama run mfelat/kervan`). LM Studio no fue probado y requiere una version con soporte de Bilge. Los pesos completos originales se ejecutaron en MLX y vLLM, segun la ficha.
- Latencia y throughput: no disponibles. El autor advierte de que el modelo puede repetirse, por lo que recomienda fijar un limite de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kervan-Bilge-9B-Instruct-GGUF | 9,03B | No disponible (ejemplo con -c 8192) | bilge-community-1.0 | Hugging Face, Ollama | Cuantizaciones GGUF con comprobaciones de fidelidad |
| Kervan-Bilge-9B-Instruct | 9,03B | No disponible | bilge-community-1.0 | Hugging Face | Pesos originales (18,1 GB en precision completa); MLX y vLLM |
| Defne | No disponible | No disponible | No disponible | No disponible | Solo se menciona que la comparacion publicada se ejecuto con los pesos originales |
| Bilge-9B-base (TÜBİTAK BİLGEM) | No disponible | No disponible | Bilge (base) | No disponible | Modelo base del que deriva Kervan; no se documentan cifras en la ficha |

No se dispone de mas modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor reconoce fallos conocidos: Kervan se repite en ocasiones, comete errores en llamadas a herramientas, puede equivocarse sobre su propio origen y puede dar consejos inseguros. Conviene fijar limite de tokens y revisar cada llamada a herramienta.
- Riesgo de alucinacion no cuantificado; las pruebas de conocimiento (114-116/200) y chat (49-54/90) muestran un margen amplio de error incluso en precision completa.
- Cobertura linguistica limitada a turco e ingles; no se documenta rendimiento en castellano ni en otros idiomas.
- La longitud de contexto no esta especificada en la ficha; el ejemplo de despliegue usa 8.192 tokens y no hay garantia documentada mas alla de eso.
- Licencia `bilge-community-1.0`: incorpora Apache 2.0 con terminos adicionales y condiciones de uso aceptable que aplican tanto al modelo como a sus salidas. Debe revisarse LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial o de marca.
- Es un modelo comunitario independiente: no cuenta con aprobacion, pruebas, certificacion ni respaldo de TÜBİTAK o TÜBİTAK BİLGEM.
- Requiere llama.cpp del 11 de diciembre de 2026 o posterior; versiones antiguas fallan con el error `unknown pre-tokenizer type: 'bilge'`.
- Las cuantizaciones se generaron sin matriz de importancia, lo que puede afectar la calidad en niveles bajos respecto a conversiones con imatrix.
- El modo de razonamiento viene activado por defecto en llama.cpp y Ollama; si se comparan resultados con las cifras publicadas hay que desactivarlo para que sean comparables.
- La plantilla anade un mensaje de sistema por defecto con el nombre y origen del modelo si no se proporciona uno, lo que puede influir en respuestas sobre identidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct-GGUF
- Modelo base (pesos originales): https://huggingface.co/mesutfelat/Kervan-Bilge-9B-Instruct
- Pagina de Ollama: https://ollama.com/mfelat/kervan
- Licencia Bilge: https://bilge.gov.tr/license
