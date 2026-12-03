# mradermacher/Vesper-31B-Nocturne-heretic-i1-GGUF

## Resumen

Vesper-31B-Nocturne-heretic-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo sh0ck0r/Vesper-31B-Nocturne-heretic. El modelo base es un transformer denso de aproximadamente 30.700 millones de parametros (30,7 B), afinado para roleplay conversacional, contenido para adultos y escenarios multijugador, y marcado por sus autores como "heretic", "abliterated" y "decensored", es decir, con las capas de rechazo y moderacion eliminadas o atenuadas respecto al modelo de partida.

La relevancia de esta ficha no esta en el modelo en si, sino en el trabajo de cuantizacion: mradermacher publica un conjunto amplio de variantes con cuantizacion por importancia (imatrix) que van desde 7,3 GB (IQ1_S) hasta 25,3 GB (Q6_K). Esto permite ejecutar un modelo de 31 B en hardware de consumo, desde tarjetas con 8-12 GB de VRAM en las variantes mas agresivas hasta configuraciones de 24 GB en Q4_K_M o Q5_K_M.

La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque las etiquetas del modelo advierten de contenido NSFW y "not-for-all-audiences". El repositorio ocupa 334,8 GB en total y acumula 6.499 descargas. La model card no detalla arquitectura interna, contexto, datos de entrenamiento ni benchmarks, por lo que buena parte de las especificaciones tecnicas figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no se especifica variante en la model card) |
| Parametros totales | 30.697.345.596 (30,7 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (todas con imatrix) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers como libreria declarada) |

## Arquitectura y entrenamiento

La model card del repositorio de cuantizacion no aporta informacion sobre la arquitectura interna del modelo base: solo se indica que es un transformer de 30,7 B de parametros. No se detalla el numero de capas, dimensiones ocultas, mecanismo de atencion ni si incorpora alguna innovacion como atencion lineal o decodificacion especulativa. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus) ni si hubo fases de RLHF, DPO u otro tipo de alineamiento.

Lo que si se deduce de las etiquetas y del nombre es el proceso de "abliteration" o "decensoring": el modelo base Vesper-31B-Nocturne-heretic ha sido modificado para eliminar o reducir los mecanismos de rechazo, lo que se traduce en una menor tasa de respuestas negativas ante peticiones sensibles. La model card menciona que se trata de un modelo de vision ("This is a vision model"), aunque los ficheros mmproj, si existen, se alojan en el repositorio de cuantizaciones estaticas, no en este. La cuantizacion se realizo con imatrix (matriz de importancia) y el pipeline de mradermacher, con version de cuantizacion 2 y cuantizacion de tensores de salida activada.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y narrativa interactiva.
- Soporte de personajes multiples y escenarios de ensemble, segun las etiquetas del modelo.
- Contenido para adultos y NSFW sin las restricciones habituales de los modelos alineados (comportamiento "heretic"/"abliterated").
- Capacidad de vision declarada por el autor de la cuantizacion, condicionada a la disponibilidad de ficheros mmproj en el repositorio estatico.
- Generacion de texto en ingles; no se declaran otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No se documenta modo "thinking" ni capacidades de audio.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta afinado especificamente para mantener personajes consistentes en dialogos multi-turno, lo que lo hace adecuado para aplicaciones de ficcion interactiva y compania virtual.
- Narrativa interactiva con multiples personajes: la etiqueta "multi-character" y "ensemble" sugiere que puede gestionar escenas con varios interlocutores, util para motores de historias ramificadas.
- Despliegue en hardware de consumo: las variantes IQ2 e IQ3 (8,8-14,5 GB) permiten ejecutar un modelo de 31 B en GPUs de 12-16 GB, algo imposible con los pesos en precision completa.
- Experimentacion en investigacion sobre alineamiento: al ser un modelo "abliterated", sirve para estudiar el efecto de eliminar capas de rechazo en el comportamiento del modelo, comparandolo con su version original.
- Generacion de contenido creativo para adultos: escritura de ficcion erotica o guiones maduros donde los modelos alineados rechazan la peticion, con la advertencia legal y etica correspondiente.
- Pruebas de cuantizacion y evaluacion de calidad: el repositorio ofrece 24 variantes del mismo modelo, lo que permite medir el impacto de la cuantizacion en perplejidad y coherencia para un modelo de 31 B.
- Inferencia local con llama.cpp u Ollama: los ficheros GGUF son compatibles con el ecosistema estandar de inferencia local, lo que facilita prototipos sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, mas overhead de contexto y KV cache):
  - IQ1_S: 7,3 GB; IQ1_M: 7,8 GB.
  - IQ2_XXS a IQ2_M: 8,8-11,0 GB.
  - Q2_K a IQ3_S: 11,1-13,9 GB.
  - IQ3_M a Q3_K_L: 14,5-16,7 GB.
  - IQ4_XS a Q4_1: 16,8-19,6 GB.
  - Q5_K_S a Q5_K_M: 21,4-21,9 GB.
  - Q6_K: 25,3 GB.
- GPU recomendadas:
  - RTX 3060 12 GB / RTX 4070 12 GB: variantes IQ2 e IQ3 bajas.
  - RTX 4080 16 GB / RTX 4060 Ti 16 GB: IQ3_M, Q3_K_L, IQ4_XS.
  - RTX 4090 24 GB: Q4_K_M, Q4_1, Q5_K_S con contexto moderado.
  - A100 40/80 GB, H100: Q6_K y margen amplio para contexto largo.
- Cabe en GPU de consumo: si, desde 8 GB en las variantes IQ1/IQ2 (con calidad degradada) hasta 24 GB en Q4_K_M/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. Para vision, requiere el fichero mmproj del repositorio estatico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vesper-31B-Nocturne-heretic-i1-GGUF | 30,7 B | No disponible | Apache 2.0 | GGUF (24 cuantizaciones) | Roleplay NSFW, abliterated, vision declarada |
| Vesper-31B-Nocturne-heretic (base) | 30,7 B | No disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Vesper-31B-Nocturne-heretic-GGUF (estatico) | 30,7 B | No disponible | Apache 2.0 | GGUF estatico | Cuantizaciones sin imatrix; aloja mmproj |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y para adultos: el modelo esta etiquetado como "not-for-all-audiences" y no es apto para entornos sin control de edad o sin moderacion.
- Ausencia de alineamiento: al ser "abliterated" y "decensored", no rechaza peticiones que los modelos estandar bloquearian, lo que implica riesgo de generar contenido danino, ilegal o sesgado si no se filtra en la aplicacion.
- Riesgo de alucinacion: no se documenta ninguna evaluacion de factualidad; en roleplay el riesgo es inherente y en usos informativos es alto.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea deficiente.
- Contexto: no se especifica la longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones muy largas.
- Calidad de las cuantizaciones bajas: las variantes IQ1 e IQ2 degradan notablemente la coherencia; el propio autor las describe como "for the desperate".
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales sobre material para adultos; la responsabilidad recae en el desplegador.
- Modelo de vision: la funcionalidad visual depende de ficheros mmproj alojados en otro repositorio; sin ellos, el modelo es solo de texto.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval ni similares, por lo que no se puede comparar objetivamente con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Vesper-31B-Nocturne-heretic-i1-GGUF
- Modelo base: https://huggingface.co/sh0ck0r/Vesper-31B-Nocturne-heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Vesper-31B-Nocturne-heretic-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Vesper-31B-Nocturne-heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
