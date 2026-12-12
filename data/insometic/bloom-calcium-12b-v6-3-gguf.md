# Insometic/Bloom-Calcium-12B-v6.3-GGUF

## Resumen

Bloom-Calcium-12B-v6.3-GGUF es una distribucion en formato GGUF de un ajuste fino del modelo denso google/gemma-4-12b-it, publicado por el usuario Insometic bajo el sello /nsometic. El modelo se presenta como una propuesta "local-first": su objetivo declarado es ofrecer razonamiento y generacion de texto de calidad en GPUs de consumo, con un pico de VRAM de entre 10,0 y 11,5 GB manteniendo una ventana de contexto completa de 32.768 tokens. El repositorio contiene los pesos cuantizados en Q4_K_M para su uso con llama.cpp.

Con 11.907.350.576 parametros totales (aproximadamente 12B) y arquitectura densa derivada de la familia Gemma, el modelo cubre cuatro idiomas (aleman, ingles, frances y espanol) y esta pensado para despliegues conversacionales y de razonamiento en entornos sin acceso a la nube. La model card menciona un ecosistema complementario propio que incluye un embedder multilingue ONNX-INT8, memoria a largo plazo con ChromaDB, RAG de espacio de trabajo y un enrutador de razonamiento en tres niveles.

Es relevante ahora porque ocupa el nicho de modelos de ~12B que caben en tarjetas de 12 GB con contexto largo, y porque el autor ha publicado una version posterior (v1.1) que, segun sus propias cifras, mejora la adherencia a instrucciones y el rendimiento matematico. La ficha se centra en la version v6.3/v1.0 documentada en este repositorio, que el autor mantiene con fines de archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4, base google/gemma-4-12b-it) |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (fichero principal); KV-cache en q4_0 |
| Idiomas soportados | aleman (de), ingles (en), frances (fr), espanol (es) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 12B parametros construido sobre la arquitectura Gemma 4 y derivado del checkpoint instructivo google/gemma-4-12b-it. No se trata de una arquitectura MoE ni hibrida: todos los parametros se activan en cada token, lo que explica el pico de VRAM relativamente alto para su tamano cuando se ejecuta con contexto completo. La cuantizacion Q4_K_M reduce el peso de los pesos a unos 7 GB, pero el coste de la KV-cache a 32k tokens con cache q4_0 eleva el consumo total hasta el rango de 10,0-11,5 GB indicado por el autor. La model card menciona el uso de imatrix en el proceso de cuantizacion, segun la etiqueta del repositorio.

No se dispone de informacion detallada sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni si se aplicaron tecnicas de RLHF o DPO. La model card tampoco documenta innovaciones arquitectonicas propias; el valor diferencial declarado esta en el ajuste fino y en el ecosistema de inferencia (enrutador de razonamiento en tres niveles, pipeline de verificacion Deep-Path + Cryo-Verify) que acompana al modelo, aunque ese pipeline no forma parte del fichero GGUF y debe reproducirse externamente.

## Capacidades

- Generacion de texto conversacional multi-turno en aleman, ingles, frances y espanol.
- Razonamiento paso a paso y resolucion de problemas matematicos, con resultados reportados en MATH-500 cuando se ejecuta dentro del pipeline de verificacion del autor.
- Seguimiento de instrucciones verificables, medido con IFEval.
- Soporte de contexto largo de hasta 32.768 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con endpoints de tipo OpenAI (etiqueta endpoints_compatible) para integracion en servidores compatibles.
- Capacidad de operar con memoria a largo plazo y RAG si se integra con el ecosistema /nsometic descrito (ChromaDB, embedder ONNX-INT8).
- No se documenta soporte nativo de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno con 32k tokens de contexto en una GPU de 12 GB, lo que permite desplegarlo en estaciones de trabajo sin conexion a servicios en la nube.
- Razonamiento matematico asistido: con el pipeline de verificacion del autor, se reporta un 77,4% en MATH-500; en modo de una sola pasada sirve para resolver problemas de nivel medio en entornos educativos o de analisis.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir contratos, informes o articulos completos sin truncar el texto, en cualquiera de los cuatro idiomas soportados.
- Atencion al cliente multilingue: cubre aleman, ingles, frances y espanol con un unico modelo, lo que simplifica el despliegue en empresas con clientela europea.
- Generacion de codigo y explicaciones tecnicas: aunque no se documenta un benchmark de codigo, el modelo puede usarse para autocompletar, explicar fragmentos y generar scripts en un entorno de desarrollo local con llama.cpp.
- Prototipado de agentes con RAG: combinado con el embedder ONNX-INT8 y ChromaDB del ecosistema /nsometic, sirve para construir asistentes que consultan una base documental propia sin salir de la maquina.
- Investigacion y evaluacion de modelos: al ser un ajuste fino sobre Gemma 4 12B con licencia Gemma, es util para estudiar el efecto del ajuste fino y de la cuantizacion Q4_K_M en tareas de razonamiento e instrucciones.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los siguientes. Deben interpretarse con cautela porque el resultado de MATH-500 se obtuvo dentro de un pipeline externo de verificacion en varios pasos, no en modo de una sola pasada.

| Benchmark | Modo / configuracion | Resultado | Notas |
|---|---|---|---|
| HuggingFaceH4/MATH-500 | Medium (Deep-Path + Cryo-Verify) | 77,4% (387/500) | Sin herramientas externas (ni Python ni web) |
| google/IFEval | Standard (Fast-Path) | 67,3% prompt-strict / 75,8% instruction-strict | TTFT inferior a un segundo |

El autor advierte explicitamente que ejecutar el fichero GGUF en modo de una sola pasada producira el comportamiento estandar de un solo turno, no las cifras del pipeline. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 10,0 y 11,5 GB en pico con contexto completo de 32k y KV-cache q4_0, segun el autor.
- GPU recomendadas: tarjetas con 12 GB o mas, como RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, A100 o H100. El modelo esta disenado para el limite de 12 GB.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores; en GPUs de 8 GB no cabria con contexto completo y requeriria reducir la ventana o descargar capas a CPU.
- Opciones de despliegue: llama.cpp (llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o llama-cpp-python. La etiqueta endpoints_compatible sugiere compatibilidad con servidores de API de tipo OpenAI.
- Parametros de inferencia sugeridos por el autor: temperatura 0,30, min-p 0,05, repeat-penalty 1,02, -ngl 99.
- Latencia y throughput: no disponibles mas alla de la mencion de TTFT inferior a un segundo en modo Fast-Path.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bloom-Calcium-12B-v6.3 (este) | ~11,9B densos | 32.768 | Gemma Terms of Use | GGUF en Hugging Face |
| google/gemma-4-12b-it (base) | ~12B densos | no disponible en la informacion | Gemma Terms of Use | Pesos originales en Hugging Face |
| Bloom-Calcium-12B-v1.1 (version posterior del autor) | ~12B densos | no disponible en la informacion | Gemma Terms of Use | GGUF en Hugging Face |

No se dispone de datos de benchmarks de la base google/gemma-4-12b-it ni de la version v1.1 en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable. La model card de v1.1 afirma un 90,9% en IFEval (+23,6 pp) y un 81,8% en MATH-500 (+4,4 pp) bajo 12 GB de VRAM, pero esas cifras no son verificables con los datos de este repositorio.

## Limitaciones y advertencias

- El resultado de MATH-500 (77,4%) depende de un pipeline externo de verificacion en varios pasos; en inferencia estandar el rendimiento sera inferior y no esta cuantificado.
- No hay informacion publica sobre sesgos, datos de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos de sesgo y de alucinacion.
- El modelo solo cubre cuatro idiomas (de, en, fr, es); el rendimiento en otros idiomas, incluido el castellano con variantes regionales, no esta documentado.
- La licencia Gemma Terms of Use y la Prohibited Use Policy imponen restricciones al uso comercial y al uso aceptable; es obligatorio revisarlas antes de desplegar en produccion.
- El autor mantiene este repositorio con fines de archivo y recomienda la version v1.1, que es 100% standalone; usar v6.3/v1.0 implica depender de un pipeline externo para reproducir las cifras publicadas.
- El contexto maximo de 32k con KV-cache q4_0 puede degradar la calidad en comparacion con cache en precision completa; no se han publicado evaluaciones de degradacion por longitud.
- No se documenta soporte de tool calling ni de agentes multi-paso nativos, por lo que su uso en pipelines agenticos requiere orquestacion externa.
- El consumo de VRAM cercano a 12 GB deja poco margen en GPUs de 12 GB para otros procesos graficos simultaneos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Insometic/Bloom-Calcium-12B-v6.3-GGUF
- Version posterior recomendada por el autor: https://huggingface.co/Insometic/Bloom-Calcium-12B-v1.1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark IFEval: https://huggingface.co/datasets/google/IFEval
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
