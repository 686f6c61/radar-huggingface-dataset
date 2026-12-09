# mradermacher/FahadPrimeX-Hexa28B-A3B-GGUF

## Resumen

FahadPrimeX-Hexa28B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por FahadPrimeX y publicado originalmente en formato transformers. Esta ficha cubre la version cuantizada en GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles. El modelo cuenta con 27.609.592.448 parametros totales (aproximadamente 27,6 mil millones) y sigue una arquitectura derivada de Qwen 3.5, segun las etiquetas de la model card.

El modelo incorpora innovaciones tecnicas declaradas por el autor como pruning (poda de expertos o capas), ridge-refit (reajuste mediante regresion ridge) y hexathink, un modo de razonamiento reforzado mediante aprendizaje por refuerzo. Esta orientado a tareas de codigo, razonamiento multi-paso y conversacion, con soporte para cinco idiomas: ingles, arabe, frances, espanol y chino. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que la version GGUF hace accesible un modelo MoE de casi 28 mil millones de parametros en equipos con GPU de consumo, algo impensable en formato de precision completa (el repo original ocupa 189,3 GB). Las cuantizaciones disponibles van desde Q2_K (10,5 GB) hasta Q8_0 (29,5 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen 3.5, con pruning y ridge-refit |
| Parametros totales | 27.609.592.448 (aproximadamente 27,6 mil millones) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere aproximadamente 3 mil millones activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, ar, fr, es, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts (MoE) basada en Qwen 3.5, segun las etiquetas declaradas en la model card. La nomenclatura "Hexa28B-A3B" sugiere un total de aproximadamente 28 mil millones de parametros con alrededor de 3 mil millones activos por token, aunque este dato no se confirma explicitamente en la informacion disponible. El autor declara tecnicas de pruning (poda) y ridge-refit (reajuste mediante regresion ridge) aplicadas sobre el modelo base, lo que indica un proceso de compresion y reentrenamiento parcial para recuperar calidad tras la poda.

El entrenamiento incluye una fase de aprendizaje por refuerzo (reinforcement-learning) y un modo denominado "hexathink", que probablemente implementa un mecanismo de razonamiento extendido o thinking mode. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO mas alla de la mencion al aprendizaje por refuerzo. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en cinco idiomas (ingles, arabe, frances, espanol y chino).
- Razonamiento multi-paso mediante el modo "hexathink" declarado en las etiquetas del modelo.
- Generacion de codigo, segun la etiqueta "coding" de la model card.
- Capacidades de aprendizaje por refuerzo integradas en el pipeline declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: confirmadas para en, ar, fr, es y zh.

## Casos de uso

- Asistencia de codigo en produccion: el modelo esta etiquetado explicitamente para tareas de codigo y puede integrarse en editores o pipelines de CI/CD para autocompletado, generacion de tests y revision de parches, aprovechando su naturaleza MoE para mantener un coste de inferencia contenido.
- Atencion al cliente multilingue: con soporte para arabe, frances, espanol, chino e ingles, puede gestionar conversaciones multi-turno en centros de contacto internacionales sin necesidad de desplegar modelos separados por idioma.
- Razonamiento documental con modo hexathink: para tareas que requieren cadenas de razonamiento largas (analisis de contratos, resumen de informes tecnicos), el modo de razonamiento reforzado permite generar trazas intermedias antes de la respuesta final.
- Despliegue en hardware de consumo: gracias a las cuantizaciones Q4_K_M (17,0 GB) y Q4_K_S (16,0 GB), el modelo puede ejecutarse en una unica GPU de 24 GB o en configuraciones de doble GPU de gama media, lo que lo hace viable para prototipado local y entornos de desarrollo sin infraestructura cloud.
- Traduccion tecnica entre los cinco idiomas soportados: util para documentacion de software, fichas de producto o soporte interno en organizaciones con equipos distribuidos en regiones arabohablantes, francoparlantes y sinohablantes.
- Generacion aumentada por recuperacion (RAG) en entornos con requisitos de soberania del dato: al ser Apache 2.0 y poder ejecutarse on-premise en formato GGUF, encaja en despliegues donde no se permite enviar datos a APIs externas.
- Experimentacion e investigacion: la combinacion de pruning, ridge-refit y RL en un MoE de 27,6 mil millones lo convierte en un objeto de estudio util para investigar tecnicas de compresion de expertos y recuperacion de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, mas overhead de contexto y cache KV):
  - Q2_K: aproximadamente 10,5 GB de pesos.
  - Q3_K_M: aproximadamente 13,5 GB.
  - IQ4_XS: aproximadamente 15,2 GB.
  - Q4_K_S: aproximadamente 16,0 GB.
  - Q4_K_M: aproximadamente 17,0 GB.
  - Q5_K_M: aproximadamente 19,8 GB.
  - Q6_K: aproximadamente 22,8 GB.
  - Q8_0: aproximadamente 29,5 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M con contexto moderado; A100 40 GB o H100 para Q8_0 y contextos largos; RTX 3090 (24 GB) como alternativa economica para Q4.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs con 24 GB o mas para cuantizaciones Q4 y Q5. Para Q2_K y Q3_K_S es posible en GPUs de 12-16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF. La model card menciona compatibilidad con endpoints (tag endpoints_compatible). Para vLLM o TGI seria necesario usar el modelo base en safetensors, no la version GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Al ser un MoE con aproximadamente 3 mil millones de parametros activos (segun nomenclatura), se espera un throughput superior al de un modelo denso de 27,6 mil millones, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FahadPrimeX-Hexa28B-A3B (esta ficha) | 27,6 mil millones (MoE) | no disponible | Apache 2.0 | GGUF, safetensors | Pruning + ridge-refit + RL, 5 idiomas |
| Qwen 3.5 (modelo base declarado) | no disponible | no disponible | no disponible | no disponible | Arquitectura de referencia del modelo |
| Modelos MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas en la informacion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas directas en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a modelos de tamano similar es desconocido.
- El proceso de pruning y ridge-refit puede degradar capacidades respecto al modelo base original; no hay evaluacion publicada del impacto.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues que requieran ventanas largas.
- El numero de parametros activos no se confirma explicitamente; la nomenclatura A3B sugiere aproximadamente 3 mil millones, pero debe tratarse como estimacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones de factualidad publicadas.
- Sesgos conocidos: no documentados en la informacion disponible. Al entrenarse con datos multilingues (incluido arabe y chino), pueden aparecer sesgos culturales y linguisticos no evaluados.
- Las cuantizaciones Q2_K y Q3_K_S degradan notablemente la calidad; se recomienda Q4_K_M o superior para produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios regulados.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.
- La fecha de creacion (2026-12-09) es futura respecto a la mayoria de referencias; verificar la vigencia de los enlaces antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FahadPrimeX-Hexa28B-A3B-GGUF
- Modelo base: https://huggingface.co/FahadPrimeX/FahadPrimeX-Hexa28B-A3B
- Pagina de overview del cuantizador: https://hf.tst.eu/model#FahadPrimeX-Hexa28B-A3B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
