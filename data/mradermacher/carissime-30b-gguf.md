# mradermacher/Carissime-30B-GGUF

## Resumen

Carissime-30B-GGUF es la version cuantizada en formato GGUF del modelo Carissime-30B, un modelo de lenguaje de tipo transformer con aproximadamente 27.850 millones de parametros, especializado en generacion creativa y roleplay en ingles. La cuantizacion la realiza mradermacher, un conocido creador de versiones GGUF de modelos open source, a partir del modelo base Indexnusrefather/Carissime-30B, que fue entrenado con el dataset Indexnusrefather/DSV-4.1-1017-RP-COT y afinado mediante tecnicas de la libreria unsloth.

El modelo esta disenado para tareas conversacionales y de escritura creativa, con enfasis en roleplay (RP) y generacion de texto con razonamiento encadenado (COT, chain-of-thought), como indica el dataset de entrenamiento utilizado. Su relevancia practica radica en que el formato GGUF permite ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o LM Studio, con cuantizaciones que van desde Q2_K (10,8 GB) hasta Q8_0 (espacio menor que el modelo completo en f16), lo que facilita el despliegue local de un modelo de casi 28.000 millones de parametros.

La licencia Apache 2.0 del modelo base y de la cuantizacion permite uso comercial, aunque el modelo solo declara soporte para ingles y no se han publicado benchmarks ni datos detallados de arquitectura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo no detallado en la informacion disponible) |
| Parametros totales | 27.854.794.240 (aprox. 27,85 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | x-f16, Q4_K_S, Q2_K, Q8_0, Q6_K, Q3_K_M, Q3_K_S, Q3_K_L, Q4_K_M, Q5_K_S, Q5_K_M, IQ4_XS; ademas mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion estatica de safetensors/transformers) |

## Arquitectura y entrenamiento

La informacion disponible indica que Carissime-30B es un modelo transformer de aproximadamente 27,85 mil millones de parametros, cuantizado estaticamente por mradermacher a partir del modelo Indexnusrefather/Carissime-30B, que fue afinado con la libreria unsloth. Los tags de la model card mencionan `muse_glimmer`, `Roleplay`, `RP` y `Creative`, lo que sugiere un ajuste fino orientado a generacion creativa y conversacional en ingles.

El entrenamiento se realizo sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, cuyo nombre indica datos de roleplay con razonamiento encadenado (COT). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles de arquitectura como atencion lineal o decodificacion especulativa. La cuantizacion estatica de mradermacher no incluye quants ponderados/imatrix (segun la model card, no estan disponibles por el momento), y se ofrecen tambien ficheros `mmproj` para un suplemento multimodal, aunque no se especifica que tipo de entrada multimodal soporta el modelo.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a roleplay y escritura creativa.
- Generacion con razonamiento encadenado (COT), segun el dataset de ajuste DSV-4.1-1017-RP-COT.
- Soporte de conversaciones multi-turno (pipeline `conversational`, tag `text-generation-inference`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- Suplemento multimodal mediante ficheros `mmproj` (se incluyen versiones Q8_0 y f16), aunque no se detalla el tipo de modalidad.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.

## Casos de uso

- Roleplay y ficcion interactiva: el modelo esta afinado especificamente para RP y generacion creativa en ingles, por lo que puede mantener personajes y tramas coherentes en conversaciones multi-turno.
- Escritura creativa asistida: generacion de relatos, dialogos y guiones en ingles, aprovechando el ajuste con datos de razonamiento encadenado para estructurar tramas.
- Prototipado de chatbots conversacionales en local: el formato GGUF permite desplegar el modelo con Ollama o llama.cpp en una estacion de trabajo con una GPU de consumo, sin depender de API externas.
- Generacion de datos sinteticos para fine-tuning: un modelo de 27,85 B con enfasis en RP puede producir conversaciones etiquetadas para ampliar datasets de entrenamiento de modelos conversacionales.
- Experimentacion academica con cuantizacion: la disponibilidad de 13 tipos de cuantizacion (desde Q2_K hasta Q8_0 e IQ4_XS) permite estudiar el impacto de la cuantizacion en calidad de generacion creativa.
- Evaluacion comparativa de modelos de roleplay: como modelo reciente de la familia RP, sirve como referencia para comparar coherencia narrativa y consistencia de personajes frente a otros modelos del mismo tamano.
- Inferencia via endpoints compatibles: los tags `text-generation-inference` y `endpoints_compatible` permiten integrarlo en infraestructuras de serving estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la cuantizacion (los tamanos de fichero se indican en la model card):
  - Q2_K: 10,8 GB
  - Q4_K_S: 16,2 GB (recomendado por el autor, "fast")
  - El resto de quants (Q3_K_S/M/L, Q4_K_M, Q5_K_S/M, Q6_K, Q8_0, IQ4_XS, x-f16) no tienen tamano indicado en la informacion disponible, pero por escala ocuparian entre ~13 GB y ~55 GB aproximadamente; esto es una estimacion, no un dato del autor.
- GPU recomendadas: no disponible en la informacion. Por tamano, un modelo de 27,85 B en Q4_K_S (16,2 GB) cabe en GPUs de 24 GB (RTX 3090, RTX 4090) y en A100/H100 de 40/80 GB con margen para contexto.
- Cabe en GPU de consumo: si, en Q2_K (10,8 GB) cabe en GPUs de 12-16 GB, y en Q4_K_S (16,2 GB) cabe en GPUs de 24 GB. No se especifica en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; tambien es compatible con text-generation-inference y endpoints segun los tags.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-30B-GGUF | 27,85 B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face (13 quants) |
| Indexnusrefather/Carissime-30B (base) | 27,85 B | No disponible | Sin benchmarks publicados | Apache 2.0 | Pesos transformers en Hugging Face |
| Otras alternativas comparables | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada; la unica comparativa posible es frente al modelo base sin cuantizar, que ofrece pesos en formato transformers y potencialmente mayor fidelidad numerica a cambio de mayor uso de memoria y sin las optimizaciones de llama.cpp.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- No se han publicado benchmarks, por lo que la calidad real frente a otros modelos de 30 B no esta verificada.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; no hay evaluaciones publicadas de fidelidad.
- Sesgos conocidos: no disponible en la informacion; al estar entrenado con un dataset de roleplay (DSV-4.1-1017-RP-COT), puede presentar sesgos propios de los datos conversacionales.
- La cuantizacion Q2_K (10,8 GB) degrada la calidad de forma notable; el autor recomienda Q4_K_S.
- No hay quants ponderados/imatrix disponibles por parte del cuantizador; si se necesitan, deben solicitarse via Community Discussion.
- El suplemento multimodal (`mmproj`) no especifica que modalidad soporta; comprobar antes de asumir capacidades de vision.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y aviso de licencia; no hay restricciones adicionales declaradas en la model card.
- El modelo fue creado en 2027 y tiene 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificados.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Carissime-30B-GGUF
- Modelo base: https://huggingface.co/Indexnusrefather/Carissime-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Carissime-30B-GGUF
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Empresa del cuantizador: https://www.nethype.de/
