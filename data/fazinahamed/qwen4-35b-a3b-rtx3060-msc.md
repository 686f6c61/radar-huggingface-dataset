# fazinahamed/Qwen4-35B-A3B-RTX3060-MSC

## Resumen

Qwen4-35B-A3B-RTX3060-MSC es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario fazinahamed bajo el nombre de la tecnica "Mosaic". El objetivo declarado es hacer viable la inferencia de un modelo de gran tamano en una GPU de consumo de 12 GB de VRAM, en concreto la RTX 3060, apoyandose en RAM del sistema para alojar los expertos seleccionados y en un drafter reducido para decodificacion especulativa.

El paquete combina pesos principales en UD-IQ2_XXS (11,69 GB) con una tabla de consulta Q8_0 de 21,76 GB, sumando una descarga total de 33,45 GB. Mantiene una ventana de contexto declarada de 131.072 tokens y se ejecuta sobre llama.cpp con backend CUDA. El autor reporta una comparacion de calidad frente a Q8_0 en una prueba corta de 20 preguntas con respuesta cerrada, donde esta edicion obtuvo 17/20 frente a 18/20 del Q8.

La relevancia del artefacto es practica: demuestra un patron de despliegue hibrido GPU/RAM para modelos de tipo MoE con cuantizacion agresiva. No obstante, se trata de una publicacion con cero descargas y cero likes en el momento de la ficha, sin datos de idiomas declarados y con una evaluacion limitada a 20 preguntas, por lo que debe tratarse como material experimental y no como una opcion de produccion validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (heredada del modelo base Qwen4-35B-A3B); pesos en formato GGUF |
| Parametros totales | 56.376.690.560 (dato de safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | UD-IQ2_XXS (pesos principales) + Q2_K (drafter) + Q8_0 (tabla de consulta); claves y valores en Q4_0 durante la evaluacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; backend llama.cpp con CUDA |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE), segun se deduce del sufijo A3B y de la referencia del autor a "expertos seleccionados" y a un "drafter" de siguiente token. Esta publicacion no entrena el modelo: repaqueta los pesos del modelo base mediante cuantizacion. Los pesos principales provienen de Unsloth UD-IQ2_XXS, el drafter se cuantiza a Q2_K y se anade una tabla de consulta en Q8_0 que constituye la mayor parte del tamano del repo (21,76 GB de 33,45 GB).

La innovacion tecnica declarada es el esquema "Mosaic": reducir el tamano del drafter de decodificacion especulativa manteniendo intactos todos los tensores del camino principal de prediccion. El autor menciona tambien una variante con MTP (multi-token prediction) que, en su prueba, no altero las respuestas. La evaluacion de calidad se realizo con decodificacion greedy, sin modo thinking, semilla 1 y limite de 24 tokens por respuesta. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, segun el tag "conversational".
- Razonamiento aritmetico basico y resolucion de ecuaciones simples (multiplicaciones, factoriales, ecuaciones lineales).
- Consulta de hechos generales (capitales, simbolos quimicos, calendario).
- Extraccion de campos desde JSON y lectura de listas.
- Manipulacion de cadenas y evaluacion de expresiones cortas de Python, con errores observados en slicing y en el operador XOR.
- Traduccion de palabras sueltas y antonimos en ingles.
- Decodificacion especulativa con drafter reducido y soporte de MTP como variante.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en estaciones con RTX 3060: el esquema GPU/RAM permite ejecutar un modelo MoE de gran tamano en 12 GB de VRAM usando RAM del host para los expertos no residentes, adecuado para prototipado local sin acceso a GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad de IQ2_XXS frente a Q8_0 en tareas de respuesta cerrada, replicando el protocolo de 20 preguntas del autor.
- Asistente conversacional de bajo coste en ingles: el modelo responde correctamente a preguntas factuales y aritmeticas simples, apropiado para demos y entornos de prueba con presupuesto de hardware limitado.
- Extraccion de datos estructurados: la prueba muestra acierto en la extraccion de un campo desde JSON, lo que permite usarlo en pipelines ligeros de parsing de respuestas.
- Investigacion sobre decodificacion especulativa: la combinacion de drafter Q2_K con pesos principales IQ2_XXS sirve como banco de pruebas para estudiar el impacto del drafter en la calidad de generacion.
- Educacion y divulgacion: permite ilustrar en un equipo de consumo como funciona un MoE cuantizado y que compromisos de calidad introduce la compresion agresiva.
- Pruebas de regresion de prompts: el conjunto de 20 preguntas y el script de puntuacion publicados pueden reutilizarse como suite minima de verificacion tras cambios de configuracion en llama.cpp.

## Benchmarks y rendimiento

| Prueba | Correctas | Igual que Q8_0 |
|---|---:|---:|
| Q8_0 (referencia) | 18/20 | Referencia |
| RTX 3060 MSC | 17/20 | 16/20 |
| RTX 3060 con MTP | 17/20 | 16/20 |

| Modelo previo | Archivo principal | Coincidencia de token top-1 con Q8 | Perplejidad relativa a Q8 |
|---|---:|---:|---:|
| UD-Q4_K_M | 23,66 GB | 95,46% | 1,023x |
| UD-IQ2_XXS | 11,88 GB | 90,54% | 1,037x |
| Ora 2,6 bpw | 11,87 GB | 86,34% | 1,295x |

La prueba de 20 preguntas cubre aritmetica, hechos, extraccion, cadenas y expresiones cortas de Python; cada pregunta vale cinco puntos porcentuales y no mide recall de documentos largos ni razonamiento extendido. La comparacion de tokens top-1 se realizo sobre 24 fragmentos de 512 tokens de *Pride and Prejudice* con llama-perplexity. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12 GB en RTX 3060 segun el autor; requiere RAM del host adicional para alojar los expertos seleccionados y la tabla de consulta.
- Descarga total: 33,45 GB (11,69 GB de pesos principales, 21,76 GB de tabla de consulta Q8_0).
- GPU objetivo: RTX 3060 de 12 GB. No se documentan requisitos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con el esquema Mosaic y RAM del sistema.
- Despliegue: llama.cpp con backend CUDA; el autor menciona tambien una build de CPU optimizada para el host (AVX2) que supero las mismas 17 preguntas.
- Latencia y throughput: no disponibles.
- Contexto: 131.072 posiciones asignadas en la evaluacion, con claves y valores en Q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en prueba corta | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RTX3060-MSC | 56,38 B (repo) | 131.072 | 17/20 | apache-2.0 | GGUF en HF, 0 descargas |
| Qwen4-35B-A3B UD-Q4_K_M | no disponible | no disponible | no evaluado en la prueba de 20 | apache-2.0 (base) | GGUF en HF |
| Qwen4-35B-A3B UD-IQ2_XXS | no disponible | no disponible | no evaluado en la prueba de 20 | apache-2.0 (base) | GGUF en HF |
| Qwen4-35B-A3B Ora 2,6 bpw | no disponible | no disponible | no evaluado en la prueba de 20 | no disponible | GGUF en HF |

Las tres alternativas comparten el mismo modelo base y se comparan en la informacion disponible solo por tamano de archivo principal, coincidencia de token top-1 y perplejidad relativa frente a Q8_0. No hay datos de rendimiento en benchmarks estandar para ninguna de ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Evaluacion de calidad muy limitada: 20 preguntas de respuesta cerrada, sin medicion de recall de documentos largos, razonamiento extendido ni proyectos de codigo.
- Errores observados en tareas de codigo: el modelo devolvio `1000000` donde se esperaba `12` para `10 ^ 6` en Python y `gho` donde se esperaba `ght` en un slicing; el autor recomienda ejecutar los fragmentos antes de confiar en ellos.
- Fallo en inversion de cadenas: ni esta edicion ni Q8_0 invirtieron correctamente `mosaic`.
- Cuantizacion agresiva IQ2_XXS: la coincidencia de token top-1 con Q8_0 es del 90,54% y la perplejidad relativa 1,037x, lo que implica deriva respecto al modelo completo.
- Dependencia de RAM del host: el esquema requiere memoria del sistema ademas de la VRAM, con impacto en latencia no documentado.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; la evaluacion es integramente en ingles.
- Sin datos de sesgos ni de alucinacion medidos; el modelo base no se describe en la informacion disponible.
- Licencia apache-2.0 declarada, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Publicacion con cero descargas y cero likes: sin validacion independiente por parte de la comunidad.
- El autor advierte que la coincidencia de token en una novela no implica el mismo porcentaje de respuestas correctas ni generaciones identicas.

## Enlaces

- Hugging Face: https://huggingface.co/fazinahamed/Qwen4-35B-A3B-RTX3060-MSC
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evaluacion completa (referenciada en la model card): ./evaluation.json
- Script de puntuacion (referenciado en la model card): ./runtime/quality_gpu.py
- Texto usado en la comparacion de perplejidad: https://www.gutenberg.org/ebooks/1342
