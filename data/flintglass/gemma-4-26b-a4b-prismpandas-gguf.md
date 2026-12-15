# flintglass/Gemma-4-26B-A4B-PrismPandas-GGUF

## Resumen

Gemma-4-26B-A4B-PrismPandas-GGUF es la version cuantizada en formato GGUF del modelo Gemma-4-26B-A4B-PrismPandas, desarrollado por Flintglass Labs sobre la base de google/gemma-4-26b-a4b-it. Se trata de un ajuste fino orientado especificamente a la generacion de codigo analitico con pandas y Python para tareas de ciencia de datos, empaquetado para su ejecucion local en llama.cpp, Ollama y agentes de analisis de datos.

El modelo parte de una arquitectura Gemma-4 de tipo Mixture-of-Experts con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos (segun la nomenclatura A4B), lo que permite un equilibrio entre calidad de generacion y coste computacional en inferencia. El ajuste se realizo sobre el corpus PrismPandas-Hard-Corpus, un dataset especifico de tareas de manipulacion de DataFrames.

La relevancia actual radica en que ofrece una alternativa especializada y de licencia Apache-2.0 para generar codigo pandas de forma local, con cuantizaciones Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB) que caben en GPUs de consumo de gama alta. El autor reporta una mejora de +9,40 puntos en ejecucion correcta sobre el modelo base en su benchmark propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Gemma-4, nomenclatura A4B) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | ~4B (segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB), Q5_K_M (17,82 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma-4 en configuracion Mixture-of-Experts, con 25.233.142.046 parametros totales y aproximadamente 4B activos por token. El ajuste fino se realizo mediante LoRA sobre el modelo google/gemma-4-26b-a4b-it y se fusiono en pesos BF16 para la evaluacion; las cuantizaciones GGUF se obtuvieron a partir de esa version fusionada.

El entrenamiento se apoyo en el dataset flintglass/PrismPandas-Hard-Corpus, disenado para tareas dificiles de manipulacion de DataFrames con pandas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales mas alla del propio ajuste especifico de dominio. Las cuantizaciones GGUF fueron verificadas con llama-cli mediante pruebas de humo (smoke tests), sin una evaluacion exhaustiva publicada de cada nivel de cuantizacion.

## Capacidades

- Generacion de codigo Python centrado en pandas y manipulacion de DataFrames.
- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Tareas de ciencia de datos: transformaciones, agregaciones, limpieza y analisis de datos tabulares.
- Ejecucion local mediante llama.cpp y Ollama, con compatibilidad con endpoints.
- Integracion en agentes de data-science segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos de idioma.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de pipelines de pandas en local: el modelo puede producir codigo de manipulacion de DataFrames ejecutado en llama.cpp u Ollama sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistentes de notebooks de ciencia de datos: integrado en un agente que recibe el esquema de un DataFrame y devuelve codigo pandas para transformaciones concretas, aprovechando su ajuste en el corpus PrismPandas-Hard.
- Automatizacion de tareas ETL sobre datos tabulares: generacion de funciones de limpieza, agregacion y reestructuracion con validacion posterior en un pipeline de CI/CD.
- Soporte a analistas no expertos en programacion: traduccion de preguntas en lenguaje natural a codigo pandas ejecutable, con la ventaja de que el modelo fue entrenado para tareas "hard" de DataFrames.
- Agentes de analisis de datos multi-paso: el modelo puede encadenarse en un agente que inspecciona un DataFrame, propone transformaciones y las ejecuta iterativamente, aunque no se detalla soporte explicito de multi-step reasoning.
- Despliegue en estaciones de trabajo con GPU de consumo: gracias a las cuantizaciones Q4_K_M y Q5_K_M, es viable ejecutar el modelo en una RTX 4090 o similar para prototipado y uso interactivo.
- Evaluacion comparativa interna de generacion de codigo pandas: util como referencia frente al modelo base google/gemma-4-26b-a4b-it en tareas de DataFrames.

## Benchmarks y rendimiento

Resultados publicados por el autor en el benchmark PrismPandas-Hard (n = 500 tareas, 1.000 fixtures de DataFrame, evaluacion en BF16 sobre el modelo fusionado):

| Modelo | Both-DF Exec Pass@1 | Sample DF Exact | Valid Code Rate | Avg Tokens |
|---|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismPandas (BF16) | 74,20% (+9,40 pts) | 84,40% | 88,40% | 284,7 (-25,5%) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 64,80% | 73,40% | 75,60% | 382,4 |

Nota: las metricas se midieron sobre el modelo BF16/LoRA fusionado; las cuantizaciones GGUF solo se verificaron con pruebas de humo en llama-cli, por lo que el rendimiento exacto de Q4_K_M y Q5_K_M no esta cuantificado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M (15,64 GB de pesos) y en torno a 18 GB para Q5_K_M (17,82 GB), mas overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) permite ambas cuantizaciones con margen; A100 40/80 GB y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4090 y GPUs con 24 GB o mas; en GPUs de 16 GB solo Q4_K_M con contexto reducido.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF; compatible con endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PrismPandas-Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismPandas-GGUF | 25,2B totales / ~4B activos | no disponible | 74,20% Both-DF Exec Pass@1 (BF16) | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | 25,2B totales / ~4B activos | no disponible | 64,80% Both-DF Exec Pass@1 | no disponible en la informacion | Modelo base en HF |
| Otros modelos comparables de generacion de codigo pandas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un ajuste sobre Gemma-4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente en generacion de codigo; el modelo puede producir llamadas a APIs de pandas inexistentes o incorrectas, por lo que se recomienda validacion y ejecucion en sandbox.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin restricciones copyleft; conviene verificar las condiciones del modelo base google/gemma-4-26b-a4b-it.
- Caveat de produccion: las metricas publicadas corresponden al modelo BF16 fusionado, no a las cuantizaciones GGUF, que solo pasaron pruebas de humo; el rendimiento real de Q4_K_M y Q5_K_M puede degradarse.
- El benchmark es propio del autor (PrismPandas-Hard), sin evaluacion independiente ni comparacion con modelos de terceros.
- Repositorio con 0 likes y 942 descargas en el momento de la consulta; ecosistema de validacion limitado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPandas-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPandas
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPandas-Hard-Corpus
- Modelo base original: google/gemma-4-26b-a4b-it (referenciado en la model card, sin enlace directo proporcionado)
