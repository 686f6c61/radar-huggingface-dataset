# KarLexAI/Qwen4-35B-A3B-GGUF

## Resumen

KarLexAI/Qwen4-35B-A3B-GGUF es una coleccion de cuantizaciones GGUF de baja precision del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos y una tabla de embeddings de n-gramas de 20.000 millones de parametros. La publica KarLexAI, un tercero independiente, sobre el modelo base de Qwen, y esta disenada para ejecutarse con llama.cpp estandar (stock) admitiendo entrada de texto e imagen.

El problema que resuelve es el de llevar un MoE de este tamano a GPU de consumo (16 GB y 24 GB de VRAM) mediante cuantizacion extrema de 1 y 2 bits, manteniendo la fidelidad al modelo original medida en divergencia KL. El autor publica dos familias: KLX2, que iguala o reduce ligeramente la memoria GPU de los ficheros Dynamic de Unsloth con menor divergencia KL, y KLX, con las descargas mas pequenas y la tabla de n-gramas almacenada a 2,25 bits.

La relevancia actual reside en que permite ejecutar localmente un modelo de razonamiento y vision de 35B con solo 11-20 GB de pesos en GPU, algo impensable con el modelo en BF16. El repositorio acumula 46.772 descargas y 8 likes, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con tabla de embeddings de n-gramas de 20B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el modelo base se describe como 35B MoE |
| Parametros activos | 3B (segun la model card del autor) |
| Longitud de contexto | no disponible (la evaluacion incluye conjuntos de libros de 32K tokens) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_XS-S, IQ2_S, IQ2_M (1 y 2 bits) |
| Idiomas soportados | no disponible (la evaluacion cubre ingles, chino, japones y frances) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 251,7 GB |
| Runtime | llama.cpp estandar (stock) |
| Modalidades | Texto e imagen (pipeline image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B de parametros activos por token y una tabla de embeddings de n-gramas de 20B que, segun la model card, se mapea en memoria desde disco y no forma parte de los pesos cargados en GPU con `-ngl 99`. Esta tabla es la que explica la diferencia entre el tamano de descarga (19-26 GB) y el peso real en GPU (11-20 GB).

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Si se detalla el metodo de cuantizacion: los ficheros KLX2 emplean exactamente los mismos tipos de tensor y tabla de n-gramas que los ficheros Dynamic de Unsloth del mismo nombre, de modo que llama.cpp asigna la misma memoria GPU; los ficheros KLX se reconstruyeron el 21 de diciembre de 2026 con el metodo KLX2, manteniendo tamano y tipos de tensor pero mejorando la cercania al modelo original entre un 9% y un 32%. La divergencia KL se mide frente al modelo BF16 sobre 11 conjuntos de texto.

## Capacidades

- Generacion de texto conversacional y razonamiento (etiquetas think mencionadas en los tags del modelo).
- Procesamiento de imagen junto con texto (image-text-to-text): vision integrada.
- Tool calling / function calling, evaluado explicitamente en los benchmarks del autor.
- Razonamiento multi-paso y contexto largo (evaluado con libros de 32K tokens).
- Capacidades multilingues: los conjuntos de evaluacion incluyen chino, japones y frances ademas de ingles.
- Generacion de codigo y matematicas (conjuntos de evaluacion especificos de codigo y matematicas).
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistente local en GPU de 16 GB: los ficheros KLX2-IQ2_XXS (11,09 GB de pesos en GPU) y KLX2-IQ2_XS (12,17 GB) caben en tarjetas de 16 GB, permitiendo un asistente conversacional con vision y razonamiento sin servidor remoto.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling (85,0-85,8 puntos de precision en la evaluacion del autor) y contexto largo (95,3-96,0 en la prueba de contexto largo), adecuado para flujos de soporte con consulta a sistemas externos.
- Analisis de documentos e imagenes: al admitir entrada image-text-to-text, puede procesar capturas, formularios o diagramas junto a texto; la evaluacion de vision da 88,6 puntos en KLX2-IQ2_XS.
- Generacion de codigo en pipelines locales: los conjuntos de codigo muestran divergencia KL de 0,082-0,084 frente a BF16, lo que permite asistencia de codigo en entornos sin conexion con llama.cpp.
- Razonamiento sobre contexto largo: la prueba con libros de 32K tokens (KL 0,160-0,162) indica que el modelo mantiene coherencia en documentos extensos, util para resumen y extraccion de informacion.
- Despliegue en Apple silicon o CPU: con memoria unificada o uso solo de CPU, los ficheros KLX (descargas de 19,29-25,68 GB) reducen el consumo de RAM al competir todo el fichero por memoria, siendo KLX-IQ1_S la opcion mas ligera (19,29 GB).
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las metricas de divergencia KL y las tareas del autor con el mismo build de llama.cpp para validar tecnicas de cuantizacion de 1-2 bits en MoE.

## Benchmarks y rendimiento

El autor publica resultados propios frente al modelo BF16 y frente a los ficheros Dynamic de Unsloth, con el mismo build de llama.cpp y ajustes.

Tareas (mayor es mejor):

| Fichero | Precision | Tool calling | Contexto largo | Vision |
|---|---|---|---|---|
| BF16 | 92,8 | 87,2 | 97,3 | 86,0 |
| KLX2-IQ2_XS / UD-IQ2_XS | 92,1 / 90,7 | 85,0 / 87,8 | 95,3 / 94,7 | 88,6 / 88,0 |
| KLX2-IQ2_XS-S / UD-IQ2_XS | 91,6 / 90,7 | 85,8 / 87,8 | 96,0 / 94,7 | 88,2 / 88,0 |
| KLX2-IQ2_XXS / UD-IQ2_XXS | 91,9 / 90,6 | 85,5 / 87,3 | 96,7 / 97,3 | 83,5 / 86,6 |

Divergencia KL frente a BF16 (menor es mejor), 11 conjuntos:

| Fichero | Pesos GPU | KLX2 / Unsloth | Diferencia | Conjuntos mas cercanos a BF16 |
|---|---|---|---|---|
| IQ2_XS | 12,17 GB | 0,134 / 0,140 | -4,1% [-4,5, -3,7] | 9 de 11 |
| IQ2_XS-S | 12,10 GB | 0,137 / 0,140 | -1,9% [-2,3, -1,5] | 9 de 11 |
| IQ2_XXS | 11,09 GB | 0,162 / 0,169 | -3,9% [-4,3, -3,4] | 9 de 11 |

Los 11 conjuntos son Wikipedia, chat, codigo Python, matematicas, uso de herramientas, Wikipedia en chino, japones y frances, texto web, chat multilingue y libros de 32K tokens. El autor advierte que con estos tamanos de muestra (1.200 / 400 / 150 / 300 elementos) diferencias de unos 3 puntos estan dentro del ruido entre ejecuciones, y que los ficheros KLX2 son 1,8-2,8 puntos peores en tool calling y 3,1 puntos peores en vision en el caso de IQ2_XXS. La velocidad de generacion coincide con la de los ficheros de Unsloth al usar los mismos tipos de tensor.

## Requisitos de hardware

- Pesos en GPU con `-ngl 99`: de 11,09 GB (KLX2-IQ2_XXS) a 19,64 GB (KLX-IQ2_M); hay que sumar la cache KV.
- GPU de 16 GB: KLX2-IQ2_XXS (11,09 GB), KLX2-IQ2_XS-S (12,10 GB) y KLX2-IQ2_XS (12,17 GB) son las opciones recomendadas por el autor para tarjetas de 16 GB.
- GPU de 24 GB: KLX-IQ2_S (18,59 GB) y KLX-IQ2_M (19,64 GB) estan pensados para tarjetas de 24 GB.
- Descarga mas pequena: KLX-IQ1_S, 19,29 GB de descarga y 13,25 GB de pesos en GPU.
- Apple silicon o solo CPU: todo el fichero compite por RAM; los KLX (19,29-25,68 GB de descarga) son preferibles por su menor tamano.
- Runtime: llama.cpp estandar (stock); el autor indica que la velocidad coincide con los ficheros de Unsloth al compartir tipos de tensor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KarLexAI/Qwen4-35B-A3B-GGUF (KLX2/KLX) | 55,5B totales (metadatos), 3B activos | no disponible | Apache-2.0 | GGUF 1-2 bits | Menor KL que Unsloth en 9 de 11 conjuntos; peor en tool calling (1,8-2,8 puntos) |
| Unsloth Dynamic IQ2_XS / IQ2_XXS (Qwen4-35B-A3B) | mismos pesos | no disponible | Apache-2.0 | GGUF 2 bits | Misma memoria GPU; mejor tool calling y vision en IQ2_XXS |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 3B activos | no disponible | Apache-2.0 | BF16 | Referencia de calidad; no cabe en GPU de consumo |

Los ficheros KLX2 se comparan directamente con los Dynamic de Unsloth del mismo nombre porque usan identicos tipos de tensor y tabla de n-gramas; la diferencia esta en el metodo de cuantizacion, no en el reparto de memoria.

## Limitaciones y advertencias

- La cuantizacion de 1-2 bits introduce degradacion medible: divergencia KL de 0,071 a 0,162 frente a BF16 segun fichero.
- El tool calling de los ficheros KLX2 es 1,8-2,8 puntos inferior al de los ficheros de Unsloth; KLX2-IQ2_XXS pierde 3,1 puntos en vision (intervalo del 95%: -6,7 a +0,4).
- En los conjuntos de codigo y libros de 32K, los ficheros KLX2 estan ligeramente mas lejos de BF16 que los de Unsloth.
- Los tamanos de muestra de la evaluacion (1.200 / 400 / 150 / 300 elementos) implican que diferencias de unos 3 puntos son ruido entre ejecuciones.
- Los ficheros KLX2 en tamanos IQ1 (8,9-10,0 GB de pesos GPU) no se publicaron porque puntuaron 5-14 puntos por debajo de los de Unsloth en las pruebas de vision del autor.
- La tabla de n-gramas de 20B se mapea desde disco; en CPU o memoria unificada todo el fichero compite por RAM, por lo que el rendimiento depende del almacenamiento.
- No hay informacion sobre sesgos, idiomas oficialmente soportados ni restricciones adicionales de la licencia Apache-2.0 en la informacion proporcionada.
- Al ser una cuantizacion de terceros, la calidad final depende del modelo base Qwen/Qwen4-35B-A3B y del build de llama.cpp empleado.

## Enlaces

- Hugging Face: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero KLX2-IQ2_XXS: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XXS.gguf
- Fichero KLX2-IQ2_XS-S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XS-S.gguf
- Fichero KLX2-IQ2_XS: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX2-IQ2_XS.gguf
- Fichero KLX-IQ1_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_S.gguf
- Fichero KLX-IQ1_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ1_M.gguf
- Fichero KLX-IQ2_S: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_S.gguf
- Fichero KLX-IQ2_M: https://huggingface.co/KarLexAI/Qwen4-35B-A3B-GGUF/blob/main/Qwen4-35B-A3B-KLX-IQ2_M.gguf
