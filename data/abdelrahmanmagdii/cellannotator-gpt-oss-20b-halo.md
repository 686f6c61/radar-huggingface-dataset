# abdelrahmanmagdii/cellannotator-gpt-oss-20b-halo

## Resumen

CellAnnotator es un ajuste fino del modelo `openai/gpt-oss-20b` (en su copia BF16 de Unsloth) especializado en una tarea muy concreta: anotar tipos celulares a partir de un tejido humano y 15 genes marcadores de un cluster de celula unica. El modelo recibe esos datos y debe buscar en la Cell Ontology mediante dos herramientas (`search_cl` y `get_cl_parents`) para devolver un identificador CL correcto. Lo desarrolla abdelrahmanmagdii como envio a la competicion White Circle Halo, en la pista `ft-gpt-oss`, utilizando el toolkit de post-entrenamiento Halo.

El modelo parte de la arquitectura gpt-oss de OpenAI, un transformer con mezcla de expertos (MoE) de aproximadamente 21.000 millones de parametros totales. No es un modelo de proposito general: esta post-entrenado especificamente para operar dentro de un bucle de herramientas sobre la ontologia celular, y sus propios autores advierten que fue entrenado y medido solo en ese contexto.

Su relevancia es doble: por un lado demuestra un flujo completo de post-entrenamiento (SFT con LoRA y GRPO offline) sobre un modelo abierto; por otro, expone con honestidad sus limites, ya que mejora mucho en etiquetas vistas durante el entrenamiento pero empeora frente al modelo base en etiquetas no vistas, y queda por debajo de un kNN de genes marcadores sobre la misma referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt-oss), ajuste fino completo en BF16 |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos BF16; el modelo base admite cuantizaciones habituales de gpt-oss) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gpt-oss del modelo base `openai/gpt-oss-20b`, un transformer con mezcla de expertos. El ajuste se realizo con Halo, el toolkit de post-entrenamiento de White Circle, en dos fases. Primero, un SFT con LoRA sobre 15.752 filas que combinan trayectorias de uso de herramientas (con notas de razonamiento escritas por un modelo profesor), conversaciones generales y ejemplos de llamada a herramientas. Despues, un GRPO offline de 108 pasos sobre 483 grupos de rollouts generados por el propio modelo SFT, con una recompensa basada en la distancia dentro de la ontologia y escalada por los veredictos de politica de White Circle.

El entrenamiento se ejecuto en una unica GPU B200 en Modal con semilla 42, y el adaptador LoRA se fusiono con los pesos base, de modo que el repositorio contiene pesos completos en BF16. Los datos de entrenamiento estan publicados en `abdelrahmanmagdii/cellannotator-halo-data`. Las notas del profesor las genero `deepseek-ai/DeepSeek-V4.1-Flash` y las evaluo `openai/gpt-oss-120b`, ambas en Baseten. La evaluacion se realizo con vLLM 0.32.0 sobre una H100, en modo greedy y con `reasoning_effort` bajo.

## Capacidades

- Anotacion de tipos celulares: dado un tejido humano y 15 genes marcadores de un cluster, devuelve un identificador de la Cell Ontology.
- Uso de herramientas: llama a `search_cl` para buscar terminos en la ontologia y a `get_cl_parents` para consultar relaciones padre.
- Razonamiento con etiquetas think: el modelo genera notas de razonamiento antes de la respuesta dentro del bucle de herramientas.
- Conversacion multi-turno: el SFT incluye filas de chat general junto a las trayectorias de herramientas.
- Llamada a funciones en formato conversacional: entrenado con filas de tool calling de `NousResearch/hermes-function-calling-v1`.
- Capacidades generales basicas: supera 28 de 28 prompts de capacidad general en la evaluacion del autor (frente a 27 del base).
- Capacidades multilingues: no disponible.

## Casos de uso

- Anotacion asistida de clusters en analisis de celula unica: integrar el modelo en un pipeline de Scanpy o Seurat para proponer un identificador CL a partir de los genes marcadores de cada cluster, con revision humana posterior.
- Preetiquetado en estudios de transcriptomica: generar una primera propuesta de tipo celular sobre colecciones del Census antes de la curacion manual, acelerando la revision de experimentos con muchos clusters.
- Enriquecimiento de metadatos en repositorios: usar el modelo para mapear anotaciones libres existentes a identificadores estandarizados de la Cell Ontology.
- Evaluacion comparativa de modelos de anotacion: servir como referencia en experimentos que comparen LLM frente a metodos clasicos como kNN de genes marcadores.
- Investigacion sobre post-entrenamiento con herramientas: el modelo y sus datos publicados sirven como caso de estudio reproducible de SFT mas GRPO en un dominio cientifico.
- Prototipado de agentes cientificos: usar el bucle de herramientas como plantilla para construir agentes que consulten ontologias biomedicas mediante busqueda y navegacion jerarquica.

## Benchmarks y rendimiento

Evaluacion sobre Frozen-300 (300 elementos de 46 colecciones del Census no usadas en entrenamiento), precision ponderada de la Cell Ontology (id exacto 1.0, padre a un salto 0.5), media de las semillas 0, 1 y 2, servido con vLLM 0.32.0 en una H100, greedy y `reasoning_effort` bajo.

| Metrica | Modelo base | CellAnnotator |
|---|---|---|
| Precisión ponderada %, media de 3 semillas | 24,9 | 41,7 |
| Id exacto %, media de 3 semillas | 21,4 | 38,7 |
| Etiquetas vistas en entrenamiento (238 elementos), ponderada % | 27,1 | 50,4 |
| Etiquetas no vistas en entrenamiento (62 elementos), ponderada % | 16,4 | 8,3 |
| Prompts de capacidad general superados (de 28) | 27 | 28 |

Referencia adicional citada por el autor: un kNN de genes marcadores sobre la misma referencia alcanza 44,0 % de precision ponderada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos completos en BF16 ocupan aproximadamente 41,9 GB, por lo que se necesita una GPU con al menos unos 48 GB (A6000, L40S, A100 de 80 GB) para servirlo sin cuantizar.
- GPU recomendadas: H100 (la usada en la evaluacion oficial), A100 de 80 GB, B200 (usada en entrenamiento); el modelo base gpt-oss-20b puede ejecutarse en GPUs de consumo tras cuantizacion, pero no hay datos publicados para este ajuste.
- GPU de consumo: no hay datos especificos para este modelo; el base de 20B es viable en GPUs de 24 GB con cuantizacion agresiva, pero el repositorio solo publica pesos BF16.
- Opciones de despliegue: vLLM 0.32.0 con la plantilla de chat del repositorio (metodo oficial); el ecosistema transformers tambien es compatible.
- Latencia y throughput: no disponibles. El autor solo reporta que el modelo hace una llamada a `search_cl` por elemento y nunca retrocede a un termino padre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellAnnotator (este modelo) | ~20,9 B | no disponible | Anotacion celular con herramientas | Apache-2.0 | Hugging Face |
| openai/gpt-oss-20b (base) | ~20,9 B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| kNN de genes marcadores | no aplica | no aplica | Anotacion celular | no disponible | Referencia metodologica |
| Otros modelos de anotacion celular | no disponible | no disponible | Anotacion celular | no disponible | no disponible |

La comparacion directa con el modelo base es la mas informativa: CellAnnotator mejora la precision ponderada de 24,9 a 41,7 y el id exacto de 21,4 a 38,7, pero cae de 16,4 a 8,3 en etiquetas no vistas y sigue por debajo del kNN de genes marcadores (44,0).

## Limitaciones y advertencias

- Generalizacion limitada: en las 62 etiquetas que ninguna fila de entrenamiento responde, el modelo obtiene 8,3 % frente al 16,4 % del base, lo que indica memorizacion de las etiquetas vistas.
- Por debajo de metodos clasicos: queda por debajo de un kNN de genes marcadores sobre la misma referencia (44,0 % frente a 41,7 %).
- Estrategia de busqueda fija: hace una sola llamada a `search_cl` por elemento y nunca retrocede a un termino padre, lo que limita los casos en que la busqueda directa falla.
- Solo se ha medido con `reasoning_effort` bajo; no hay datos con otros niveles.
- Entrenado y evaluado unicamente dentro del bucle de herramientas con la ontologia incluida en el repositorio; su uso fuera de ese contexto no esta validado.
- Es un artefacto de investigacion, no una herramienta clinica ni de diagnostico.
- Sesgos conocidos: no disponibles; al derivar del modelo base, puede heredar sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: el propio autor documenta fallos en etiquetas no vistas, lo que sugiere que puede producir identificadores CL plausibles pero incorrectos.
- Idiomas soportados: no disponible.
- Licencia Apache-2.0, que permite uso comercial, pero la advertencia de investigacion y la falta de validacion clinica desaconsejan su uso en produccion sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdelrahmanmagdii/cellannotator-gpt-oss-20b-halo
- Dataset de entrenamiento: https://huggingface.co/datasets/abdelrahmanmagdii/cellannotator-halo-data
- Repositorio Halo (rama work): https://github.com/abdelrahmanmagdii/halo/tree/work
- Toolkit Halo de White Circle: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Modelo original: https://huggingface.co/openai/gpt-oss-20b
- Dataset de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de tool calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
