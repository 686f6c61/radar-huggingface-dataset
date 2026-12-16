# Me-Daniel/Bienenelfe-Mini-GGUF

## Resumen

Bienenelfe-Mini GGUF es una coleccion de cuatro cuantizaciones GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, un modelo de mezcla de expertos (MoE) bilingue aleman-ingles de 11,9 mil millones de parametros totales y 0,65 mil millones activos por token. La publica el usuario Me-Daniel y esta pensada para ejecutarse en Macs con Apple Silicon y tarjetas graficas con poca memoria, con tamanos de archivo que van de 4,99 GB a 8,45 GB.

El valor diferencial de esta publicacion no es el modelo en si, sino el proceso de cuantizacion: el autor aplica un reparto asimetrico de bits (atención y experto compartido a Q8_0, expertos enrutados a tipos IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS o Q5_K segun la capa) calibrado con una matriz de importancia bilingue. El resultado son archivos que, a igualdad o menor tamano, presentan una divergencia KL respecto a los pesos BF16 originales entre un 34% y un 63% menor que las cuantizaciones estandar de Aleph-Alpha del mismo tamano.

Es relevante ahora porque demuestra que una cuantizacion bien disenada permite ejecutar un MoE de 11,9B en GPUs de 8-12 GB y en Macs de 12-16 GB con una deriva minima respecto al modelo original, algo critico para despliegues en local con presupuesto de memoria ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 11.924.513.024 (11,9B) |
| Parametros activos | 0,65B por token |
| Longitud de contexto | No disponible en la informacion (la model card menciona mediciones a 32K de contexto) |
| Tipos de cuantizacion | IQ3_XS, IQ3_M, IQ4_XS, Q5_K_M (con capas internas en Q8_0, Q6_K, IQ2_S, IQ3_XXS, IQ3_S, Q5_K, Q5_0 y MXFP4) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-Mini es un transformer de mezcla de expertos con 11,9B parametros totales y 0,65B activos por token, disenado para generacion de texto conversacional en aleman e ingles. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la model card proporcionada.

La innovacion tecnica destacable de esta publicacion reside en la cuantizacion. El autor mantiene atencion, experto compartido y embeddings en Q8_0 (solo unos 0,34 GB a 8 bits) porque mover la atencion de IQ4_XS a IQ3_XXS incrementaba la KL un 70%. Los expertos enrutados asumen el coste: proyecciones gate y up en IQ2_S (capas 0-24), IQ3_XXS (25-44) e IQ3_S (45-49) en los archivos pequenos, elegidas a partir de una lista de precios medida por grupos de cinco capas. Las proyecciones down de los expertos usan MXFP4 re-codificado (4,25 bits) con escalas por bloque elegidas mediante la matriz de importancia, ya que llama.cpp estandar ignora esa matriz para MXFP4. La matriz de importancia se calibro con texto en ingles y aleman.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento matematico: evaluado con MGSM en ambos idiomas.
- Llamada a herramientas (tool calling / function calling) simple: evaluado con BFCL.
- Razonamiento multi-paso con "reasoning effort" configurable (la model card menciona modo de esfuerzo bajo en las pruebas).
- Capacidades multilingues limitadas a aleman e ingles.
- Compatible con el template de chat del modelo original.
- No se mencionan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Asistentes conversacionales en local en Macs Apple Silicon de 12-16 GB: el archivo de 5,4 GB o 8,5 GB se ejecuta con llama.cpp y ofrece respuestas con deriva minima respecto al modelo BF16, ideal para prototipos sin conexion.
- Atencion al cliente bilingue aleman-ingles: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K (segun las mediciones de la model card) en un espacio de 5,6-9,0 GB de memoria.
- Generacion de codigo asistida en entornos con GPU de 8-12 GB: el archivo de 5,0 GB cabe en tarjetas de 8 GB y mantiene la distribucion de salida un 50% mas cerca del original que el IQ3_XXS estandar.
- Automatizacion de llamadas a herramientas (function calling): el modelo obtiene un 88-90% en BFCL simple tool calls, adecuado para pipelines donde el modelo decide que API invocar.
- Razonamiento matematico en produccion ligera: con un 94-95% en MGSM ingles y 86-87% en aleman, sirve para calculos encadenados en asistentes educativos o financieros de baja latencia.
- Despliegue en edge computing o portatiles sin GPU dedicada: las cuantizaciones de 5,0 y 5,4 GB permiten inferencia en CPU con llama.cpp o en GPUs integradas.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye mediciones de KL y benchmarks que sirven de referencia para investigadores que estudian el impacto de la cuantizacion en MoE.

## Benchmarks y rendimiento

Divergencia KL respecto a los pesos BF16 originales (menor es mejor), 16 fragmentos de 2048 tokens por conjunto de texto, medido el 12 de diciembre de 2026 con llama.cpp b13186:

| Archivo | Tamano | Wikipedia EN | Wikipedia DE | Codigo | Prosa (libros) | Chats tool-call |
|---|---|---|---|---|---|---|
| Este 5,0 GB | 4,99 GB | 0,077 | 0,086 | 0,083 | 0,074 | 0,210 |
| Este 5,36 GB | 5,36 GB | 0,059 | 0,063 | 0,067 | 0,056 | 0,197 |
| Este 6,5 GB | 6,53 GB | 0,035 | 0,037 | 0,044 | 0,031 | 0,149 |
| Este 8,5 GB | 8,45 GB | 0,021 | 0,021 | 0,031 | 0,019 | 0,120 |
| IQ3_XXS (Aleph-Alpha) | 5,37 GB | 0,171 | 0,156 | 0,153 | 0,159 | 0,329 |
| IQ4_XS (Aleph-Alpha) | 6,57 GB | 0,070 | 0,074 | 0,072 | 0,066 | 0,211 |
| Q4_K_M (Aleph-Alpha) | 8,00 GB | 0,062 | 0,058 | 0,066 | 0,056 | 0,190 |
| Q6_K (Aleph-Alpha) | 10,77 GB | 0,032 | 0,031 | 0,041 | 0,028 | 0,151 |

Benchmarks de tarea (mismo harness: llama-server con el template de chat del modelo, decodificacion greedy, reasoning effort bajo, medido el 12 de diciembre de 2026):

| Archivo | MGSM ingles (250) | MGSM aleman (250) | BFCL simple tool calls (400) |
|---|---|---|---|
| Original (BF16), referencia | 94,0% | 88,4% | 88,5% |
| Este 5,0 GB | 94,8% | 86,4% | 90,0% |
| Este 5,36 GB | 95,2% | 86,8% | 88,2% |
| Este 6,5 GB | 95,2% | 86,4% | 89,0% |
| Este 8,5 GB | 94,4% | 87,2% | 87,8% |
| IQ3_XXS (Aleph-Alpha, 5,37 GB) | 90,4% | 83,6% | 89,5% |
| IQ4_XS (Aleph-Alpha, 6,57 GB) | 95,2% | 86,4% | 90,5% |

Los cuatro archivos estan a nivel del original en las tres tareas (test pareado por item, p >= 0,22). El IQ3_XXS, del mismo tamano que el archivo de 5,4 GB, es inferior en matematicas en ambos idiomas (p = 0,022 en ingles, p = 0,017 en aleman). Los errores estandar son de aproximadamente +/-1,5 a +/-2 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia a 32K de contexto: 5,6 GB (archivo de 5,0 GB), 5,9 GB (5,4 GB), 7,1 GB (6,5 GB) y 9,0 GB (8,5 GB).
- GPU recomendadas: tarjetas de 8 GB para el archivo de 5,0 GB; de 10 GB para el de 6,5 GB; de 12 GB para el de 8,5 GB. La model card no menciona A100, H100 ni modelos concretos de NVIDIA.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB. Para Macs, el archivo de 5,4 GB esta pensado para Macs de 12 GB y el de 8,5 GB para Macs de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-perplexity); la model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bienenelfe-Mini GGUF (esta publicacion) | 11,9B totales, 0,65B activos | Mediciones a 32K | KL 0,021-0,086 segun archivo; MGSM 86-95%; BFCL 88-90% | Apache 2.0 | GGUF, llama.cpp |
| Bienenelfe-Mini IQ3_XXS (Aleph-Alpha) | 11,9B totales, 0,65B activos | No disponible | KL 0,156-0,329; MGSM 83,6-90,4%; BFCL 89,5% | Apache 2.0 | GGUF |
| Bienenelfe-Mini IQ4_XS (Aleph-Alpha) | 11,9B totales, 0,65B activos | No disponible | KL 0,066-0,211; MGSM 86,4-95,2%; BFCL 90,5% | Apache 2.0 | GGUF |
| Bienenelfe-Mini Q6_K (Aleph-Alpha) | 11,9B totales, 0,65B activos | No disponible | KL 0,028-0,151 | Apache 2.0 | GGUF |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo, especialmente en tool calling (BFCL 88-90% implica un 10-12% de fallos).
- Limitaciones de contexto o idioma: el modelo solo soporta aleman e ingles; no hay datos sobre otros idiomas. La longitud maxima de contexto no esta confirmada explicitamente, aunque las mediciones se hicieron a 32K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Aleph-Alpha/Bienenelfe-Mini.
- Caveats para produccion: el scoring de chats tool-call en las mediciones KL puntua los tokens especiales del template como texto plano (limitacion de llama-perplexity), lo que infla todos los valores por igual. Los errores estandar de los benchmarks son de +/-1,5 a +/-2 puntos. El archivo de 5,0 GB usa atencion y embeddings en Q6_K en lugar de Q8_0, una eleccion medida para ese tamano concreto.
- La cuantizacion MXFP4 re-codificada depende de un codificador propio que usa la matriz de importancia; llama.cpp estandar ignora esa matriz para MXFP4, aunque los bloques resultantes siguen siendo MXFP4 estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Bienenelfe-Mini-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
