# mradermacher/Seligo2-31B-GGUF

## Resumen

Seligo2-31B-GGUF es la distribucion en formato GGUF del modelo Seligo2-31B desarrollado por OmniJev, cuantizada por mradermacher. Se trata de un modelo de lenguaje de 31B de parametros orientado a la toma de decisiones y la calibracion de confianza, segun las etiquetas de la model card (decision-model, calibration, flide, system-one). El modelo base OmniJev/Seligo2-31B contiene 32.106.631.740 parametros y se distribuye bajo licencia Apache 2.0.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 31B en hardware local mediante cuantizacion GGUF, con opciones desde Q2_K (12,5 GB) hasta Q8_0 (34,2 GB). El repositorio ocupa 221,1 GB en total e incluye 10 variantes de cuantizacion estaticas. El idioma declarado es unicamente ingles.

No obstante, la informacion disponible es muy limitada: la model card del cuantizador no describe arquitectura, datos de entrenamiento, contexto ni capacidades funcionales del modelo base, por lo que multiples apartados de esta ficha recogen "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 32.106.631.740 (~32,1B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizacion de los pesos originales en Transformers) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura en la documentacion disponible. Los metadatos del Hub indican que el modelo base OmniJev/Seligo2-31B usa la libreria Transformers y el pipeline "conversational", pero no detallan si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un modelo basado en estados. Tampoco hay datos sobre numero de capas, dimensiones, atencion utilizada ni mecanismos de decodificacion.

La model card del cuantizador no incluye informacion sobre datos de entrenamiento: no consta el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF, DPO o similares. Las etiquetas "decision-model", "calibration" y "system-one" sugieren especializacion en modelos de decision y calibracion, pero se trata de una inferencia a partir de etiquetas de metadatos, no de informacion tecnica documentada.

## Capacidades

- Generacion de texto en ingles: el pipeline declarado es "conversational", lo que indica uso como modelo de chat.
- Modelo de decision y calibracion: las etiquetas del repositorio lo asocian a tareas de toma de decisiones y calibracion de confianza.
- Capacidades multilingues: no documentadas; el unico idioma declarado es el ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento de multiples pasos: no disponible.
- Capacidades especiales (modo think, vision, audio): no disponible.

## Casos de uso

- Chat conversacional en ingles: el pipeline "conversational" y el formato GGUF permiten desplegar un asistente de chat localizado en hardware de consumo mediante llama.cpp u Ollama. No hay datos de calidad ni de contexto para acotar el escenario.
- Toma de decisiones asistida en pipelines internos: las etiquetas de decision-model y calibration apuntan a uso como componente de seleccion o puntuacion de alternativas, aunque no se documenta la interfaz ni el formato de salida esperado.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 10 variantes desde Q2_K (12,5 GB) hasta Q8_0 (34,2 GB), lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Prototipado en entornos sin internet: los ficheros GGUF se ejecutan totalmente en local con llama.cpp, adecuado para desarrolladores que evaluan modelos sin exponer datos a APIs externas.
- Investigacion sobre calibracion de modelos: si el modelo implementa realmente mecanismos de calibracion (segun sus etiquetas), puede servir como objeto de estudio para medir calibracion de incertidumbre en modelos de ~32B.
- Base para ajuste fino: con licencia Apache 2.0 y pesos GGUF de referencia, es un punto de partida para experimentacion, aunque para fine-tuning seria preferible usar los pesos originales en formato Transformers del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (solo pesos, sin overhead de contexto):
  - Q2_K: 12,5 GB
  - Q3_K_S: 14,5 GB
  - Q3_K_M: 16,0 GB (el autor indica "lower quality")
  - Q3_K_L: 17,3 GB
  - Q4_K_S: 18,7 GB (el autor lo marca como "fast, recommended")
  - Q4_K_M: 19,6 GB ("fast, recommended")
  - Q5_K_S: 22,4 GB
  - Q5_K_M: 22,9 GB
  - Q6_K: 26,5 GB ("very good quality")
  - Q8_0: 34,2 GB ("fast, best quality")
- GPU recomendadas: no disponible en la documentacion. Por los tamanos, las cuantizaciones Q2_K a Q4_K_M pueden caber en GPUs de 24 GB (por ejemplo RTX 4090) con margen limitado; Q5 y Q6 requieren 24 GB o mas; Q8_0 requiere GPUs de 40-48 GB o reparto entre varias GPUs.
- Cabida en GPU de consumo: las variantes Q2_K (12,5 GB), Q3_K_S (14,5 GB) y Q4_K_S (18,7 GB) caben en GPUs consumer de 16-24 GB, segun el margen reservado para el contexto y la cache KV.
- Opciones de despliegue: llama.cpp y Ollama mediante ficheros GGUF; el repositorio tambien declara endpoints_compatible y la libreria Transformers para el modelo base. No se confirma compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el cuantizador indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Seligo2-31B-GGUF | ~32,1B | no disponible | Apache 2.0 | GGUF | 10 cuantizaciones, solo ingles |
| OmniJev/Seligo2-31B (base) | ~32,1B | no disponible | Apache 2.0 | Transformers | Modelo original sin cuantizar |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de alternativas de la misma categoria en la informacion proporcionada |

## Limitaciones y advertencias

- La documentacion disponible no especifica arquitectura, contexto, datos de entrenamiento ni evaluaciones, por lo que no es posible verificar las capacidades reales del modelo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicadas no se puede cuantificar.
- Idioma: solo ingles declarado; no hay evidencia de soporte en castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo original OmniJev/Seligo2-31B y, en su caso, de los datos de entrenamiento, que no se documentan.
- Cuantizaciones de baja precision (Q2_K, Q3_K_M) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M para uso general.
- Advertencia de produccion: no usar en sistemas criticos sin evaluacion propia en tareas concretas, dado que no existen benchmarks publicados.
- Repositorio con 0 descargas y 0 "likes" en el momento de la consulta; el ecosistema de soporte y validacion por terceros es practicamente inexistente.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Seligo2-31B-GGUF
- Modelo base: https://huggingface.co/OmniJev/Seligo2-31B
- Pagina conveniente de descargas del cuantizador: https://hf.tst.eu/model#Seligo2-31B-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
