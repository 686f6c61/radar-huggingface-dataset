# Asadbuilds/Bayaan-3B-GGUF

## Resumen

Bayaan-3B-GGUF es la distribucion cuantizada en formato GGUF del modelo Bayaan-3B, desarrollado por Asadbuilds. Se trata de un modelo de lenguaje de 3.085 millones de parametros orientado a conversacion y entrenado sobre el corpus Ganjina-Urdu, con especial enfasis en la generacion de texto en urdu (incluida la escritura nastaliq) y en ingles. La ficha corresponde a la version cuantizada, no al modelo base.

La relevancia de esta publicacion radica en la cuantizacion mediante una matriz de importancia (imatrix) especifica para urdu nastaliq e ingles, lo que permite mantener una fidelidad alta en 4 bits para un idioma de bajos recursos como el urdu. El modelo se distribuye bajo licencia Apache 2.0 y con archivos listos para su uso en Ollama y en el ecosistema GGUF (llama.cpp y derivados).

No se dispone de informacion publica sobre arquitectura interna, datos de entrenamiento detallados ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 3.085.383.680 (aproximadamente 3,09 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | ur (urdu), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivos: bayaan-3b-iq4_xs.gguf, bayaan-3b-q4_k_m.gguf, bayaan-3b-q5_k_m.gguf, bayaan-3b-q8_0.gguf) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo (transformer, MoE, hibrida, etc.) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. Se indica unicamente que el modelo base es Asadbuilds/Bayaan-3B y que el entrenamiento se realizo sobre el corpus Ganjina-Urdu (Asadbuilds/GanjinaUrdu).

La innovacion tecnica destacable en esta publicacion es el proceso de cuantizacion: los pesos GGUF se generaron con una matriz de importancia (imatrix) construida especificamente con texto en urdu nastaliq e ingles, con el objetivo de preservar la fidelidad del idioma urdu en cuantizaciones de 4 bits. Este enfoque es relevante porque la cuantizacion generica tiende a degradar el rendimiento en idiomas de bajos recursos.

## Capacidades

- Generacion de texto conversacional en urdu e ingles (etiqueta `conversational` en los metadatos del Hub).
- Generacion de texto en escritura nastaliq, con fidelidad preservada mediante imatrix especifica.
- Soporte multilingue limitado a los dos idiomas indicados: urdu e ingles.
- Ejecucion local en Ollama mediante `ollama run hf.co/Asadbuilds/Bayaan-3B-GGUF:Q4_K_M`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se indica soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Generacion de texto en urdu para contenidos editoriales y periodisticos: el modelo puede redactar articulos, resumenes y textos en urdu con escritura nastaliq, aprovechando la cuantizacion con imatrix para mantener la calidad en 4 bits y permitir despliegue en hardware modesto.
- Asistentes conversacionales en urdu e ingles: con la etiqueta `conversational` y su tamano de 3B, es adecuado para chatbots multi-turno en atencion al cliente o soporte en mercados de habla urdu, ejecutandose localmente mediante Ollama.
- Traduccion y adaptacion entre urdu e ingles: el soporte bilingue permite tareas de traduccion, localizacion de contenido y generacion de respuestas en ambos idiomas en un mismo flujo.
- Educacion y tutoria en urdu: generacion de explicaciones, ejercicios y material didactico en urdu para entornos con recursos limitados, donde un modelo de 3B cuantizado puede ejecutarse en equipos sin GPU dedicada.
- Prototipado rapido de aplicaciones NLP para urdu: al estar en formato GGUF y ser compatible con llama.cpp y Ollama, sirve para validar pipelines de procesamiento de lenguaje en urdu antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de hardware o privacidad: la licencia Apache 2.0 y la disponibilidad de cuantizaciones IQ4_XS y Q4_K_M permiten ejecutar el modelo en portatiles o servidores modestos sin enviar datos a la nube.
- Generacion de contenido bilingue en aplicaciones de mensajeria: respuestas automaticas en urdu e ingles para plataformas de chat, con inferencia local y baja huella de memoria gracias a las cuantizaciones de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - IQ4_XS: aproximadamente 1,7-2,0 GB de pesos; con overhead de contexto, en torno a 2,5-3 GB.
  - Q4_K_M: aproximadamente 1,9-2,1 GB de pesos; con overhead, en torno a 2,5-3,5 GB.
  - Q5_K_M: aproximadamente 2,2-2,4 GB de pesos; con overhead, en torno a 3-4 GB.
  - Q8_0: aproximadamente 3,3-3,5 GB de pesos; con overhead, en torno a 4-5 GB.
  - Nota: estas cifras son estimaciones basadas en el numero de parametros (3,09 mil millones) y el tamano del repo (9,2 GB, que incluye todos los archivos); no proceden de mediciones publicadas.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100, aunque no se han publicado requisitos oficiales.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM para cuantizaciones de 4 bits, y en CPU con RAM suficiente.
- Opciones de despliegue: Ollama (comando indicado en la model card), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, los modelos comparables serian otros modelos de aproximadamente 3B parametros con soporte para urdu, pero no se dispone de datos verificados para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Bayaan-3B-GGUF | 3,09B | no disponible | ur, en | Apache 2.0 | GGUF |
| Alternativas de ~3B con urdu | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible; al entrenarse sobre un corpus en urdu e ingles, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinacion: no se ha publicado evaluacion de fidelidad factual; como modelo de 3B, el riesgo de alucinacion es relevante en tareas factuales y debe mitigarse con verificacion.
- Limitaciones de contexto o idioma: solo se indican urdu e ingles como idiomas soportados; no hay informacion sobre la longitud de contexto maxima, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad; no hay benchmarks publicados ni documentacion de arquitectura; la cuantizacion con imatrix especifica para urdu nastaliq es una afirmacion del autor sin evaluacion independiente disponible.
- La ficha corresponde a la version cuantizada; para detalles del modelo base (arquitectura, entrenamiento, contexto) debe consultarse Asadbuilds/Bayaan-3B.

## Enlaces

- Hugging Face (modelo cuantizado): https://huggingface.co/Asadbuilds/Bayaan-3B-GGUF
- Modelo base: https://huggingface.co/Asadbuilds/Bayaan-3B
- Corpus de entrenamiento: https://huggingface.co/datasets/Asadbuilds/GanjinaUrdu
- Ollama (ejecucion local): `ollama run hf.co/Asadbuilds/Bayaan-3B-GGUF:Q4_K_M`
