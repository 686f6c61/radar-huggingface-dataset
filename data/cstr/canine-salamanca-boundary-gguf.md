# cstr/canine-salamanca-boundary-GGUF

## Resumen

`cstr/canine-salamanca-boundary-GGUF` es una conversion a GGUF del clasificador `mpilhlt/canine-salamanca-boundary-classifier`, desarrollado por Andreas Wagner y el proyecto School of Salamanca (MPI). La tarea del modelo es decidir si dos lineas transcritas adyacentes de un texto historico interrumpen una palabra, es decir, si existe un salto de linea dentro de una palabra. La salida es una puntuacion sigmoide por par de lineas que permite reconstruir palabras partidas en transcripciones diplomaticas.

El modelo se basa en `google/canine-s`, un encoder de caracteres de 118.996.993 parametros que opera sobre puntos de codigo Unicode en lugar de tokens subword. La conversion, realizada con CrispEmbed sobre GGML, conserva el clasificador y los vectores aritmeticos en F32 y cuantiza unicamente los pesos elegibles, con dos variantes publicadas (F16 y Q8_0) que mantienen paridad exacta de salida en el conjunto de control de 52 pares.

Su relevancia actual es acotada pero especifica: cubre una necesidad de edicion filologica computacional (deteccion de fronteras de palabra en corpus historicos en latin y castellano) y sirve como ejemplo de distribucion de clasificadores CANINE en formato GGUF para inferencia local sin dependencias de frameworks Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CANINE (encoder de caracteres, transformer sin tokenizacion subword) |
| Parametros totales | 118.996.993 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 puntos de codigo Unicode por linea, dos lineas por par de entrada |
| Tipos de cuantizacion | F16 y Q8_0 (clasificador y vectores aritmeticos en F32) |
| Idiomas soportados | latin (la) y castellano (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (inferencia con CrispEmbed sobre GGML) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura CANINE de `google/canine-s`: un encoder transformer que toma secuencias de puntos de codigo Unicode y las procesa mediante embeddings de caracteres seguidos de atencion por patrones locales y transformadores profundos. En esta aplicacion concreta, el grafo de inferencia consume 40 puntos de codigo de cada una de las dos lineas adyacentes y produce una puntuacion sigmoide con umbral publicado de `0.0016470615519210696` que indica si el salto de linea interrumpe una palabra.

La model card no documenta el proceso de entrenamiento del checkpoint original (numero de tokens, composicion del dataset, uso de RLHF o DPO). La conversion a GGUF realizada por CrispEmbed reorganiza los tensores para el grafo nativo y cuantiza los pesos elegibles, manteniendo en F32 el cabezal clasificador y las operaciones aritmeticas. Se publica una auditoria (`audit/release.json`) con SHA-256, revisiones de runtime y fuente, diferencias absolutas y coseno por etapa intermedia, y un listado por tensor de los payloads que permanecen identicos byte a byte.

## Capacidades

- Clasificacion binaria de fronteras de linea: dado un par de lineas transcritas (`left`, `right`), emite logit bruto, puntuacion sigmoide y decision de union (`join`).
- Deteccion de palabras partidas por salto de linea en transcripciones diplomaticas de textos historicos.
- Procesamiento a nivel de caracteres Unicode, robusto ante grafias historicas y variantes ortograficas sin necesidad de tokenizador subword.
- Inferencia local mediante executable nativo CrispEmbed (`crispembed-salamanca-canine`) sobre GGUF.
- Entrada por lotes en formato TSV (`id<TAB>left<TAB>right`), una fila por frontera.
- Cobertura linguistica limitada a latin y castellano historico segun los metadatos.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Reconstruccion de palabras en ediciones diplomaticas: dado un corpus transcrito linea a linea, el modelo evalua cada frontera adyacente y propone que pares deben unirse para recuperar palabras partidas por el salto de linea original, reduciendo el trabajo manual del editor.
- Pipeline de publicacion digital de fuentes historicas: integrado en un flujo como `svsal-poco`, permite normalizar transcripciones antes de indexarlas en un corpus de busqueda o en una edicion web.
- Control de calidad de transcripciones OCR/HTR: comparar las decisiones del clasificador con las transcripciones existentes para detectar errores sistematicos de segmentacion en documentos digitalizados.
- Procesamiento por lotes sin dependencias Python: el executable CrispEmbed sobre GGUF permite ejecutar la clasificacion en entornos con requisitos de reproducibilidad estricta (auditoria SHA-256 y runtime fijado).
- Entrenamiento y evaluacion de modelos derivados: el GGUF cuantizado sirve como referencia de paridad para validar nuevas conversiones o arquitecturas de inferencia sobre el mismo checkpoint.
- Archivado reproducible de modelos de investigacion: las variantes F16 y Q8_0 con paridad 52/52 sobre pares de control permiten distribuir el clasificador en un formato autocontenido de 0,4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la conversion (paridad respecto al checkpoint original), no de calidad editorial:

| Precision | Bytes | Coseno final | Salidas exactas |
|---|---:|---:|---:|
| F16 | 238.300.800 | 1,000000000 | 52/52 |
| Q8_0 | 126.879.360 | 0,999897599 | 52/52 |

El conjunto de paridad comprende 52 pares de entrada: 47 fronteras de desarrollo de Dux y 5 controles. La propia model card advierte de que la precision y el recall editoriales requieren una evaluacion separada sobre el corpus objetivo.

## Requisitos de hardware

- VRAM estimada: inferior a 0,25 GB para la variante F16 (238.300.800 bytes de pesos) y en torno a 0,13 GB para Q8_0 (126.879.360 bytes), mas el overhead del grafo GGML.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso GPUs de gama baja) y tambien en CPU sin GPU dedicada.
- No se requieren acceleradores de datacenter (A100, H100); el modelo esta disenado para ejecucion local ligera.
- Opciones de despliegue documentadas: executable nativo `crispembed-salamanca-canine` de CrispEmbed, construido con su submodulo GGML mediante CMake.
- No se documentan soportes para vLLM, Ollama, llama.cpp o TGI en la model card; la unica ruta oficial es el ejecutable CrispEmbed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion proporcionada. El modelo base `mpilhlt/canine-salamanca-boundary-classifier` es la referencia directa (misma tarea y pesos), y `google/canine-s` es el encoder subyacente, pero ninguno de los dos se distingue por ser un clasificador de fronteras de linea cuantizado en GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| cstr/canine-salamanca-boundary-GGUF | 118.996.993 | 40 puntos de codigo por linea, dos lineas por par | CC BY 4.0 | GGUF en Hugging Face, ejecutable CrispEmbed |
| mpilhlt/canine-salamanca-boundary-classifier | No disponible | No disponible | CC BY 4.0 | Checkpoint original en Hugging Face |
| google/canine-s | 121.000.000 (aprox.) | Hasta 2048 caracteres (encoder general) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es un clasificador binario de fronteras; no genera texto ni mantiene conversaciones.
- La ventana de entrada es de 40 puntos de codigo por linea: no procesa lineas mas largas sin truncamiento o segmentacion previa.
- La cobertura linguistica se limita a latin y castellano segun los metadatos; no hay evaluacion documentada en otras lenguas.
- La model card advierte explicitamente de que las metricas de paridad de conversion no equivalen a precision y recall editoriales: la validacion sobre el corpus objetivo es responsabilidad del usuario.
- El umbral sigmoide (`0.0016470615519210696`) es fijo y proviene del checkpoint original; cualquier ajuste requiere recalibracion externa.
- La licencia CC BY 4.0 permite uso comercial y derivados pero exige atribucion a Andreas Wagner, al proyecto School of Salamanca, citar el DOI del checkpoint y el pipeline `svsal-poco`, y conservar el aviso de licencia.
- La salida puede heredar sesgos del checkpoint original en funcion de la distribucion de los datos de entrenamiento; no se documenta el dataset, por lo que no es posible auditar su cobertura.
- El paquete GGUF solo se ha probado con el ejecutable CrispEmbed fechado en una revision concreta del repositorio; otros runtimes GGUF pueden no reproducir la paridad documentada.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente sin validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/canine-salamanca-boundary-GGUF
- Checkpoint base: https://huggingface.co/mpilhlt/canine-salamanca-boundary-classifier/tree/5502953e716422f146b277b7f8967d33fef011f3
- DOI del checkpoint: https://doi.org/10.57967/hf/8275
- Repositorio CrispEmbed (revision referenciada): https://github.com/CrispStrobe/CrispEmbed/tree/64193364c2d692b8874561c24a73e2b7cb96963c
- Pipeline svsal-poco: https://github.com/digicademy/svsal-poco
- Encoder subyacente google/canine-s: https://huggingface.co/google/canine-s
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
