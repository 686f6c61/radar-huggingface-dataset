# aliciannz/prelude-base-GGUF

## Resumen

`aliciannz/prelude-base-GGUF` es un conjunto de cuantizaciones en formato GGUF del modelo base `openeurollm/prelude-base`, publicadas por el usuario aliciannz el 22 de diciembre de 2026 y generadas con llama.cpp. Se trata, por tanto, de una redistribucion cuantizada y no de un modelo entrenado de forma independiente: el trabajo tecnico del repositorio consiste en convertir los pesos originales a los distintos niveles de cuantizacion K-quants y Q8_0 para su uso en llama.cpp y Ollama.

El modelo subyacente tiene 9.093.567.488 parametros (aproximadamente 9,1 mil millones), lo que lo situa en la gama de modelos de ~9B, un tamano que permite inferencia en GPU de consumo con cuantizaciones de 4 bits. El repositorio ocupa 77,2 GB e incluye once ficheros GGUF, desde F16 (18,19 GB) hasta Q2_K (3,80 GB).

Su relevancia practica es la de cualquier cuantizacion GGUF: permite ejecutar el modelo base en hardware modesto, con CPU o GPU consumer, mediante llama.cpp, Ollama o servidores compatibles con la API de endpoints. Al ser un modelo base (no instruct), esta pensado para continuar el texto o servir de punto de partida para ajuste fino, no para seguir instrucciones de forma directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `openeurollm/prelude-base`; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.093.567.488 (~9,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de cada fichero GGUF:

| Fichero | Tamano |
|---|---|
| prelude-base-f16.gguf | 18,19 GB |
| prelude-base-Q8_0.gguf | 9,67 GB |
| prelude-base-Q6_K.gguf | 7,47 GB |
| prelude-base-Q5_K_M.gguf | 6,53 GB |
| prelude-base-Q5_K_S.gguf | 6,40 GB |
| prelude-base-Q4_K_M.gguf | 5,65 GB |
| prelude-base-Q4_K_S.gguf | 5,43 GB |
| prelude-base-Q3_K_L.gguf | 5,00 GB |
| prelude-base-Q3_K_M.gguf | 4,69 GB |
| prelude-base-Q3_K_S.gguf | 4,33 GB |
| prelude-base-Q2_K.gguf | 3,80 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `openeurollm/prelude-base`: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o vocabulario. Tampoco se documentan los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo unico verificable en este repositorio es el proceso de cuantizacion: los pesos se convirtieron a GGUF con llama.cpp el 22 de diciembre de 2026, empleando el esquema habitual de K-quants (Q2_K a Q6_K) mas Q8_0 y F16 como referencia sin perdida apreciable. El campo `base_model_relation: quantized` confirma que se trata de una conversion de pesos del modelo original, sin reentrenamiento ni modificacion de la arquitectura.

## Capacidades

- Generacion de texto autoregresiva como modelo base: completa secuencias a partir de un prefijo, sin ajuste instruccional.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible (no se indican idiomas soportados).
- No se documenta modo de razonamiento, vision, audio ni otras modalidades.
- Ejecucion local via llama.cpp (CLI y servidor) y Ollama, con compatibilidad de endpoints declarada en los tags del repositorio.

## Casos de uso

- Continuacion de texto y generacion libre en local: usar el modelo base con un prompt de prefijo para completar documentos, articulos o codigo, aprovechando la cuantizacion Q4_K_M (5,65 GB) en una GPU de consumo.
- Punto de partida para ajuste fino: al ser un modelo base de ~9,1B, puede servir como inicializacion para fine-tuning supervisado o LoRA en tareas concretas, y las cuantizaciones GGUF permiten validar rapidamente el comportamiento antes de invertir en entrenamiento.
- Prototipado de pipelines de inferencia: el servidor de llama.cpp (`llama server`) expone una API compatible con endpoints, util para integrar el modelo en pruebas de integracion de aplicaciones antes de migrar a un modelo instruct.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye once niveles (Q2_K a F16), lo que permite medir la degradacion de perplejidad y calidad entre cuantizaciones en un mismo modelo y elegir el punto de equilibrio tamano/calidad.
- Despliegue en entornos sin GPU: la variante Q2_K (3,80 GB) o Q3_K_S (4,33 GB) permite ejecutar el modelo en CPU con RAM moderada, util para pruebas offline o entornos air-gapped.
- Generacion de embeddings o representaciones internas: al ser un modelo base, las activaciones intermedias pueden extraerse con llama.cpp para tareas de similitud o clasificacion, aunque no se documenta un uso especifico para ello.
- Investigacion sobre modelos europeos de ~9B: el modelo base pertenece al proyecto openeurollm, por lo que este repositorio facilita su reproduccion y analisis en formato abierto GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada a partir del tamano del fichero):
  - Q2_K: ~4 GB
  - Q3_K_M: ~5 GB
  - Q4_K_M: ~6 GB
  - Q5_K_M: ~7 GB
  - Q6_K: ~8 GB
  - Q8_0: ~10 GB
  - F16: ~18-19 GB
- GPU recomendadas: para Q4_K_M, una GPU con 8 GB de VRAM o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para Q8_0 o F16, GPU de 12-24 GB (RTX 4090, A10, L4); para despliegue en servidor, A100 o H100 si se busca alto throughput con F16.
- Cabe en GPU consumer: si, con cuantizaciones de Q2_K a Q6_K en tarjetas de 6-8 GB; Q8_0 requiere 10-12 GB.
- Opciones de despliegue: llama.cpp (`llama cli`, `llama server`), Ollama (`ollama run hf.co/aliciannz/prelude-base-GGUF:Q4_K_M`). No se documenta soporte en vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de especificaciones detalladas (contexto, licencia, idiomas) que permitan una comparativa rigurosa. Como referencia de categoria, se listan modelos abiertos de tamano comparable, aunque la comparacion cuantitativa no esta disponible:

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| aliciannz/prelude-base-GGUF | ~9,1B | no disponible | no disponible | si (11 variantes) |
| openeurollm/prelude-base | ~9,1B | no disponible | no disponible | no disponible |
| Llama 3.1 8B | ~8B | 128K | Llama 3.1 Community | si (ampliamente disponible) |
| Mistral 7B | ~7,2B | 32K | Apache 2.0 | si (ampliamente disponible) |
| Gemma 2 9B | ~9,2B | 8K | Gemma Terms | si (ampliamente disponible) |

Los datos de contexto y licencia de los modelos comparables son los publicos habituales de cada familia; los del modelo de esta ficha no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones de forma fiable y no debe usarse tal cual en aplicaciones conversacionales sin ajuste o prompting adecuado.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base `openeurollm/prelude-base` antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se conoce la ventana maxima, lo que limita el diseno de aplicaciones con contexto largo.
- Riesgo de alucinacion: inherente a los modelos de lenguaje base; sin datos de evaluacion no puede cuantificarse.
- Sesgos conocidos: no disponibles; al no documentarse la composicion del dataset de entrenamiento, no pueden evaluarse sesgos potenciales.
- Cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay pipeline declarado en el Hub; se trata de una publicacion reciente y sin validacion comunitaria.
- El modelo fue publicado en diciembre de 2026; la informacion sobre el modelo base puede haber cambiado desde entonces.

## Enlaces

- Repositorio GGUF: https://huggingface.co/aliciannz/prelude-base-GGUF
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
