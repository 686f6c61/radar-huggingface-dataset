# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B-GGUF es la coleccion de cuantizaciones en formato GGUF publicada por KarLexAI sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos y una tabla de embeddings de n-gramas de 20.000 millones de parametros. El modelo base esta desarrollado por el equipo Qwen y este repositorio lo redistribuye cuantizado en 1 y 2 bits para su uso con llama.cpp en equipos con VRAM limitada.

La relevancia del repositorio esta en su enfoque de cuantizacion de baja precision: el autor publica dos familias de ficheros, KLX2 y KLX (esta ultima reconstruida el 21 de diciembre de 2026), con el objetivo de reducir la divergencia KL respecto al modelo en BF16 manteniendo el mismo consumo de memoria GPU que las cuantizaciones dinamicas de Unsloth. Segun la model card, los ficheros KLX2 necesitan entre 11,09 GB y 12,17 GB de pesos en GPU, lo que permite ejecutar un modelo MoE de 35.000 millones de parametros en tarjetas de 16 GB.

El repositorio soporta entrada de texto e imagen (pipeline image-text-to-text), incluye etiquetas think para razonamiento, y esta publicado bajo licencia Apache 2.0. Acumula 52.134 descargas y 8 likes desde su creacion el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con tabla de embeddings de n-gramas; cuantizacion GGUF para llama.cpp |
| Parametros totales | 55.518.065.792 (metadatos del Hub); la model card indica 35B totales mas una tabla de n-gramas de 20B |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | No disponible (la model card menciona pruebas con libros de 32K tokens, pero no declara la ventana maxima) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XS-S, IQ2_S, IQ2_M (1 y 2 bits) |
| Idiomas soportados | No disponibles (la evaluacion cubre conjuntos en ingles, chino, japones y frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors solo para el modelo base Qwen/Qwen4-35B-A3B) |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de tipo transformer con 35.000 millones de parametros totales y 3.000 millones activos por token, complementada con una tabla de embeddings de n-gramas de 20.000 millones de parametros que, segun la model card, se mapea en memoria desde disco y no ocupa VRAM cuando se usa llama.cpp con `-ngl 99`. El pipeline declarado es image-text-to-text, por lo que la arquitectura incorpora un codificador de vision para procesar imagenes junto a texto. Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio no reside en el modelo base sino en la cuantizacion: KarLexAI publica ficheros de 1 y 2 bits optimizados para reducir la divergencia KL frente al BF16. Los ficheros KLX2 emplean exactamente los mismos tipos de tensor y tabla de n-gramas que los ficheros dinamicos de Unsloth del mismo nombre, por lo que llama.cpp asigna la misma memoria GPU, pero logran una divergencia KL entre un 1,9 % y un 4,1 % menor en el promedio de 11 conjuntos de evaluacion. Los ficheros KLX, reconstruidos el 21 de diciembre de 2026, mantienen tamano y tipos de tensor respecto a la version de diciembre pero reducen la divergencia KL entre un 8,8 % y un 31,8 % segun el fichero.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de etiquetas think segun las etiquetas del repositorio.
- Procesamiento de imagen y texto (image-text-to-text), con evaluacion especifica de vision en la model card.
- Uso de herramientas (tool calling), evaluado con una tarea especifica que puntua 85,0 frente a 87,2 del BF16 en el fichero KLX2-IQ2_XS.
- Contexto largo: evaluado sobre libros de 32K tokens con una puntuacion de 95,3 frente a 97,3 del BF16.
- Capacidades multilingues parcialmente documentadas: los conjuntos de evaluacion incluyen chino, japones y frances, con divergencias KL mas altas en japones (0,227) y chat multilingue (0,261) que en ingles o codigo.
- Ejecucion con llama.cpp estandar ("stock llama.cpp"), sin necesidad de builds modificados.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).

## Casos de uso

- Despliegue local en GPU de 16 GB: los ficheros KLX2-IQ2_XXS (11,09 GB de pesos en GPU) y KLX2-IQ2_XS (12,17 GB) permiten ejecutar un MoE de 35B en tarjetas como RTX 4080 o 4060 Ti de 16 GB, dejando margen para la cache KV.
- Asistente conversacional con razonamiento en estaciones de trabajo: los ficheros KLX-IQ2_S e IQ2_M (18,59 GB y 19,64 GB de pesos en GPU) caben en GPU de 24 GB como la RTX 4090 y ofrecen divergencia KL de 0,073 y 0,071, las mas bajas de la coleccion.
- Analisis de imagenes con descripcion textual: el pipeline image-text-to-text permite tareas de vision-lenguaje; en la evaluacion de vision los ficheros KLX2-IQ2_XS obtienen 88,6 frente a 86,0 del BF16, por lo que son adecuados para prototipos de inspeccion visual o descripcion de documentos.
- Procesamiento de documentos largos: los libros de 32K tokens puntuan 95,3 en KLX2-IQ2_XS frente a 97,3 del BF16, lo que hace viable el resumen o la extraccion de informacion en documentos extensos siempre que se configure la cache KV adecuada.
- Ejecucion en Apple silicon o solo CPU: en memoria unificada o uso CPU-only el fichero completo compite por la RAM, por lo que los ficheros KLX de menor descarga (KLX-IQ1_S con 19,29 GB) son la opcion mas adecuada.
- Pipelines de agentes con tool calling: el modelo soporta llamadas a herramientas, aunque la model card advierte que los ficheros KLX2 puntuan entre 1,8 y 2,8 puntos menos que los de Unsloth en esta tarea, por lo que conviene validar el comportamiento en el caso de uso concreto.
- Evaluacion comparativa de cuantizaciones: el repositorio documenta divergencia KL por conjunto (Wikipedia, chat, codigo, matematicas, tool use, chino, japones, frances, web, chat multilingue y libros de 32K), lo que sirve como referencia para elegir el fichero segun el dominio de la aplicacion.

## Benchmarks y rendimiento

La model card proporciona evaluaciones propias del autor sobre tareas (mayor es mejor):

| Modelo | Precision | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|
| BF16 | 92,8 | 87,2 | 97,3 | 86,0 |
| KLX2-IQ2_XS | 92,1 | 85,0 | 95,3 | 88,6 |
| UD-IQ2_XS (Unsloth) | 90,7 | 87,8 | 94,7 | 88,0 |
| KLX2-IQ2_XS-S | 91,6 | 85,8 | 96,0 | 88,2 |
| UD-IQ2_XS (Unsloth) | 90,7 | 87,8 | 94,7 | 88,0 |
| KLX2-IQ2_XXS | 91,9 | 85,5 | 96,7 | 83,5 |
| UD-IQ2_XXS (Unsloth) | 90,6 | 87,3 | 97,3 | 86,6 |

Divergencia KL frente a BF16 (menor es mejor), promedio de 11 conjuntos:

| Fichero | Pesos en GPU | KL divergencia | Cambio frente a referencia |
|---|---|---|---|
| KLX2-IQ2_XXS | 11,09 GB | 0,162 | -3,9 % frente a UD-IQ2_XXS (0,169) |
| KLX2-IQ2_XS-S | 12,10 GB | 0,137 | -1,9 % frente a UD-IQ2_XS (0,140) |
| KLX2-IQ2_XS | 12,17 GB | 0,134 | -4,1 % frente a UD-IQ2_XS (0,140) |
| KLX-IQ1_S | 13,25 GB | 0,126 | -31,8 % frente a la version de diciembre (0,185) |
| KLX-IQ1_M | 14,32 GB | 0,111 | -28,1 % frente a la version de diciembre (0,154) |
| KLX-IQ2_S | 18,59 GB | 0,073 | -16,5 % frente a la version de diciembre (0,088) |
| KLX-IQ2_M | 19,64 GB | 0,071 | -8,8 % frente a la version de diciembre (0,078) |

La model card advierte que con los tamanos de muestra empleados (1.200, 400, 150 y 300 elementos) las diferencias de unos 3 puntos estan dentro del ruido entre ejecuciones. Los puntos debiles declarados de los ficheros KLX2 son tool calling (1,8 a 2,8 puntos por debajo de Unsloth), vision en KLX2-IQ2_XXS (3,1 puntos por debajo, con intervalo del 95 % de -6,7 a +0,4), y code y libros de 32K ligeramente mas lejos del BF16 que los ficheros de Unsloth.

## Requisitos de hardware

- VRAM para pesos en GPU (con `-ngl 99`): entre 11,09 GB (KLX2-IQ2_XXS) y 19,64 GB (KLX-IQ2_M), segun el fichero. Hay que sumar la cache KV.
- GPU de 16 GB: KLX2-IQ2_XXS, KLX2-IQ2_XS-S y KLX2-IQ2_XS caben con margen para cache KV. Tambien KLX-IQ1_S (13,25 GB) y KLX-IQ1_M (14,32 GB), aunque en estos la cache KV reduce el margen.
- GPU de 24 GB: KLX-IQ2_S (18,59 GB) y KLX-IQ2_M (19,64 GB) son las opciones recomendadas; permiten ventanas de contexto mas amplias al quedar espacio para la cache KV.
- Consumer GPU: si, en tarjetas de 16 GB o mas (RTX 4080, 4060 Ti de 16 GB) y en tarjetas de 24 GB (RTX 4090). No hay datos sobre GPU de 8 o 12 GB.
- Apple silicon y CPU-only: la tabla de n-gramas y el fichero completo compiten por RAM unificada, por lo que los ficheros KLX con menor descarga (KLX-IQ1_S, 19,29 GB) son los mas adecuados.
- Despliegue: llama.cpp estandar (los ficheros estan disenados para builds sin modificaciones), compatible con endpoints. No se documenta soporte especifico para vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que la velocidad de generacion coincide con los ficheros de Unsloth del mismo nombre porque los tipos de tensor son iguales.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Pesos en GPU | Contexto | KL divergencia (11 conjuntos) | Licencia |
|---|---|---|---|---|---|---|
| KLX2-IQ2_XS (este repo) | 35B MoE, 3B activos | IQ2_XS | 12,17 GB | No disponible | 0,134 | Apache 2.0 |
| UD-IQ2_XS (Unsloth) | 35B MoE, 3B activos | IQ2_XS dinamico | 12,17 GB | No disponible | 0,140 | Apache 2.0 |
| KLX-IQ2_M (este repo) | 35B MoE, 3B activos | IQ2_M | 19,64 GB | No disponible | 0,071 | Apache 2.0 |
| BF16 (Qwen base) | 35B MoE, 3B activos | 16 bits | No disponible | No disponible | 0 (referencia) | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: todos los ficheros son de 1 o 2 bits, con divergencias KL de 0,071 a 0,162 frente al BF16. En tareas de tool calling los ficheros KLX2 estan 1,8 a 2,8 puntos por debajo de los de Unsloth.
- Vision degradada en KLX2-IQ2_XXS: 3,1 puntos por debajo de Unsloth en la tarea de vision, con intervalo del 95 % entre -6,7 y +0,4.
- Diferencias dentro del ruido: con muestras de 150 a 1.200 elementos, las diferencias de unos 3 puntos no son concluyentes segun el propio autor.
- Idiomas: la model card no declara la lista de idiomas soportados; las divergencias KL mas altas se dan en japones (0,227) y chat multilingue (0,261), lo que sugiere mayor degradacion fuera del ingles y del codigo.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; la divergencia KL respecto al BF16 implica un riesgo adicional de desviacion en dominios poco representados (code, chino, japones, frances).
- Licencia: Apache 2.0 permite uso comercial, pero el repositorio es una cuantizacion de terceros y no se documentan modificaciones de la model card original de Qwen; conviene verificar las condiciones del modelo base.
- Memoria: los pesos en GPU no incluyen la cache KV; contextualizar con cuidado en GPU de 16 GB.
- No se documentan requisitos de version minima de llama.cpp, ni el modo de configurar imagenes en llama.cpp, ni el formato exacto de las etiquetas think.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros GGUF:
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XXS.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XS-S.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XS.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_S.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_M.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_S.gguf
  - https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_M.gguf
