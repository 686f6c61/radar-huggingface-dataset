# claaat/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo tencent/Hy-MT3-1.8B, publicada por el usuario claaat. El modelo base lo desarrolla Tencent y, segun la model card, esta orientado a tareas de traduccion automatica. El repo ofrece cinco variantes cuantizadas (desde Q3_K_M hasta Q8_0) pensadas para ejecutarse en llama.cpp, Ollama y LM Studio.

El modelo base cuenta con 1.791.080.448 parametros (aproximadamente 1,8B) y la cuantizacion mas pequena pesa 0,95 GB, lo que permite desplegarlo en GPU de consumo y en CPU. La relevancia de esta ficha radica en que el autor documenta metricas de fidelidad frente al modelo original (divergencia KL y coincidencia del siguiente token) usando una matriz de importancia (imatrix) optimizada, algo poco habitual en cuantizaciones comunitarias.

La licencia es Apache-2.0, heredada del modelo base. No obstante, no es una publicacion oficial de Tencent y la informacion tecnica sobre la arquitectura y el entrenamiento del modelo base no esta disponible en los datos proporcionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: tencent/Hy-MT3-1.8B) |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base tencent/Hy-MT3-1.8B en los datos disponibles. Dado el tamano (1,79B de parametros) y su proposito descrito como de traduccion, se trata presuntamente de un transformer decoder-only, pero la model card de esta cuantizacion no detalla ni la arquitectura, ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO u otras.

La innovacion documentada pertenece al proceso de cuantizacion, no al entrenamiento: el autor uso llama.cpp b13865 con una matriz de importancia (imatrix) para todos los tamanos inferiores a Q8_0, midiendo el dano de cada matriz y asignando mas bits a las partes sensibles. Las metricas de fidelidad (divergencia KL respecto al original y porcentaje de coincidencia del siguiente token) se midieron sobre 20.440 tokens de Wikipedia, preguntas y respuestas en 7 idiomas, instrucciones en ingles y tareas de Python, sin usar texto de test para generar los ficheros.

## Capacidades

- Generacion de texto condicionada por el modelo base.
- Traduccion automatica: el autor indica que el modelo esta disenado para traduccion.
- Conversacional: la etiqueta `conversational` figura en los tags del repo.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp, Ollama y LM Studio.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: el modelo base parece multilingue (el test cubre 7 idiomas), pero no se detalla la lista de idiomas.

## Casos de uso

- Traduccion automatica en local: el modelo base esta orientado a traduccion segun el autor; las variantes Q3_K_M o Q4_K_M permiten traducir en equipos sin GPU dedicada.
- Integracion en aplicaciones de escritorio con LM Studio: la cuantizacion Q5_K_M (1,30 GB) es la recomendada por el autor como opcion equilibrada y se carga directamente desde LM Studio.
- Pipelines de procesamiento de texto en CI o servidores sin GPU: llama.cpp con CPU y Q4_K_M (1,13 GB) permite procesar lotes de texto sin hardware acelerador.
- Bots conversacionales ligeros: la etiqueta `conversational` y el formato GGUF facultan su uso en Ollama (`ollama run hf.co/claaat/Hy-MT3-1.8B-GGUF:Q5_K_M`) para prototipos conversacionales.
- Evaluacion comparativa de cuantizaciones: los ficheros sirven para estudiar el trade-off tamano/fidelidad, ya que el repo publica divergencia KL y coincidencia del siguiente token para cada tamano.
- Despliegue en dispositivos de borde: las variantes de menos de 1,5 GB (Q3_K_M a Q6_K) caben en mini-PC o portatiles con CPU moderna; Q8_0 (1,91 GB) ofrece la maxima fidelidad disponible (divergencia 0,0021).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta metricas de fidelidad de la cuantizacion (divergencia KL y coincidencia del siguiente token), no de calidad de tarea:

| Fichero | Tamano | Distancia al original (KL, menor mejor) | Mismo siguiente token |
|---|---|---|---|
| Hy-MT3-1.8B-Q3_K_M.gguf | 0,95 GB | 0,1134 | 84,0% |
| Hy-MT3-1.8B-Q4_K_M.gguf | 1,13 GB | 0,0446 | 89,9% |
| Hy-MT3-1.8B-Q5_K_M.gguf | 1,30 GB | 0,0223 | 92,9% |
| Hy-MT3-1.8B-Q6_K.gguf | 1,47 GB | 0,0098 | 95,3% |
| Hy-MT3-1.8B-Q8_0.gguf | 1,91 GB | 0,0021 | 97,9% |

Comparacion con la mezcla estandar de llama.cpp (tabla de la model card):

| Tamano | Fichero de claaat | Mezcla estandar |
|---|---|---|
| Q3_K_M | 0,1134 | 0,2256 |
| Q4_K_M | 0,0446 | 0,0704 |
| Q5_K_M | 0,0223 | 0,0245 |
| Q6_K | 0,0098 | 0,0126 |

Referencia frente a la cuantizacion oficial de Tencent (medida sobre los mismos 20.440 tokens): el Q4_K_M de Tencent ocupa 1,35 GB con distancia 0,0420 y 90,5% de coincidencia; el Q4_K_M de claaat ocupa 1,13 GB con distancia 0,0446. El Q8_0 coincide en ambos repos (1,91 GB, 0,0021, 97,9%).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB (Q3_K_M) a 2 GB (Q8_0) para los pesos, mas la memoria de la cache KV, que depende del contexto (no disponible en la informacion).
- GPU: cabe holgadamente en cualquier GPU de consumo con 2-4 GB de VRAM o mas (por ejemplo, RTX 3060, GTX 1650, integradas con memoria compartida); tambien funciona en CPU.
- Opciones de despliegue: llama.cpp (comando `llama-cli -hf claaat/Hy-MT3-1.8B-GGUF:Q5_K_M`), Ollama (`ollama run hf.co/claaat/Hy-MT3-1.8B-GGUF:Q5_K_M`), LM Studio (buscar `claaat/Hy-MT3-1.8B-GGUF`). vLLM y TGI no estan mencionados; TGI soporta GGUF parcialmente, pero no esta documentado aqui.
- Latencia y throughput: no disponibles; el autor indica que no midio velocidad.
- Alternativas mas comprimidas: el proyecto AngelSlim de Tencent publica una cuantizacion de 2 bits (0,60 GB) y otra de 1,25 bits (0,46 GB) del mismo modelo; el autor no las probo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-GGUF (claaat) | 1,79B | no disponible | GGUF (Q3_K_M a Q8_0) | Apache-2.0 | Hugging Face, llama.cpp, Ollama, LM Studio |
| tencent/Hy-MT3-1.8B-GGUF | 1,79B | no disponible | GGUF (Q4_K_M, Q8_0) | Apache-2.0 | Hugging Face (oficial) |
| AngelSlim/Hy-MT3-1.8B-2bit-GGUF | 1,79B (2 bits) | no disponible | GGUF | no disponible | Hugging Face (0,60 GB) |
| AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF | 1,79B (1,25 bits) | no disponible | GGUF | no disponible | Hugging Face (0,46 GB) |

No se dispone de alternativas de otros autores en la informacion suministrada; la comparacion se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La metrica de distancia mide fidelidad frente al original, no la calidad de las respuestas.
- El autor no probo velocidad ni textos largos; el comportamiento en contextos extendidos es desconocido.
- El modelo base es solo de texto: no hay soporte de imagen ni audio.
- Existe riesgo de contaminacion: el modelo pudo entrenarse con textos publicos usados en el test; esto aplica igual a todas las variantes.
- El modelo esta disenado para traduccion, pero la calidad de sus traducciones no fue evaluada por el autor de la cuantizacion.
- No es una publicacion oficial de Tencent; el autor solo cuantiza el modelo y atribuye todo el credito al equipo original.
- El repo tiene 0 descargas y 0 likes en el momento de crear la ficha, por lo que no hay validacion comunitaria.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos, pero al no ser oficial conviene revisar tambien la licencia del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repo de la cuantizacion: https://huggingface.co/claaat/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Cuantizacion oficial de Tencent: https://huggingface.co/tencent/Hy-MT3-1.8B-GGUF
- Variante 2 bits de AngelSlim: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-2bit-GGUF
- Variante 1,25 bits de AngelSlim: https://huggingface.co/AngelSlim/Hy-MT3-1.8B-1.25bit-GGUF
