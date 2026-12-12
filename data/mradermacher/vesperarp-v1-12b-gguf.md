# mradermacher/VesperaRP-V1-12B-GGUF

## Resumen

VesperaRP-V1-12B-GGUF es la versión cuantizada en formato GGUF del modelo VesperaRP-V1-12B, desarrollado originalmente por Exo AI y convertido por mradermacher. Se trata de un modelo de lenguaje de aproximadamente 11.900 millones de parámetros, afinado específicamente para roleplay, narrativa y escritura creativa, con un enfoque explícitamente sin censura (etiquetas "abliterated" y "uncensored" en la model card). Está construido sobre una arquitectura de la familia Gemma (etiquetas "gemma4" y "gemma4_unified") y se distribuye bajo licencia Apache 2.0.

El modelo destaca por su carácter bilingüe inglés-indonesio y su orientación multilingüe, así como por un modo dual de razonamiento (etiquetas think) que permite alternar entre respuestas directas y respuestas con cadena de pensamiento. Los datos de entrenamiento combinan numerosos conjuntos de datos de roleplay, narrativa y diálogo multi-personaje, además de datos de instrucción general y de razonamiento multilingüe.

Esta ficha cubre la versión GGUF, que ofrece un conjunto de cuantizaciones estáticas (desde Q2_K hasta Q8_0) pensadas para despliegue local con llama.cpp y herramientas compatibles. Es relevante para quienes necesitan ejecutar un modelo de rol y escritura creativa de tamaño medio en hardware de consumo, con la salvedad de que se trata de un modelo sin censura y con sesgos propios de su dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma (etiquetas "gemma4" y "gemma4_unified"); detalles exactos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (mmproj), Q8_0 (mmproj), Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Ingles (en), indonesio (id), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); safetensors y bf16 en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base sigue una arquitectura de la familia Gemma, etiquetada como "gemma4" y "gemma4_unified", con aproximadamente 11,9 mil millones de parametros. No se detallan en la model card el numero de capas, la dimension de los estados ocultos ni la longitud de contexto nativa. El modelo incorpora un modo dual de razonamiento (etiquetas think), lo que sugiere un entrenamiento que combina respuestas directas con cadenas de pensamiento explicitas.

El afinamiento se realizo sobre un conjunto amplio de datasets orientados a roleplay, narrativa y dialogo: Gryphe/Sonnet3.5-Charcard-Roleplay, anthracite-org/Stheno-Data-Filtered, anthracite-org/kalo-opus-instruct-22k-no-refusal, Dxniz/Novelist-CoT, taozi555/novel-rp, grimulkan/LimaRP-augmented, agentlans/multi-character-dialogue, Disya/R1-RP-filtered-sharegpt, N8Programs/unslop-good, xyraori/indonesia-roleplay-nsfw, CohereLabs/tiny-aya-l2-thinker-multilingual-reasoning y mlabonne/FineTome-100k. La combinacion incluye datos sin rechazo (no-refusal), datos de razonamiento multilingue y datos de instruccion general. No se especifican en la informacion proporcionada el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a roleplay, narrativa y escritura creativa, con enfasis en dialogos multi-turno y multi-personaje.
- Modo dual de razonamiento: alternancia entre respuestas directas y respuestas con etiquetas think.
- Comportamiento sin censura ("abliterated" y "uncensored"), lo que permite contenido que otros modelos rechazarian.
- Capacidades bilingues ingles-indonesio, con soporte multilingue adicional segun las etiquetas.
- Conversacion multi-turno y mantenimiento de personajes y escenarios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision: la presencia de ficheros mmproj-f16 y mmproj-Q8_0 sugiere soporte multimodal en el modelo base, aunque no se detalla en la model card.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo puede mantener personajes coherentes en dialogos multi-turno, gracias a su afinado especifico sobre datasets de roleplay y dialogo multi-personaje como agentlans/multi-character-dialogue.
- Escritura creativa y narrativa: adecuado para generar relatos, novelas y ficcion por entregas, apoyado en datasets como taozi555/novel-rp y Dxniz/Novelist-CoT.
- Simulacion de personajes en videojuegos o experiencias interactivas: su modo dual de razonamiento permite respuestas directas en interacciones rapidas o respuestas elaboradas con etiquetas think cuando se requiere coherencia narrativa.
- Generacion de contenido en indonesio: uno de los pocos modelos de su tamano con afinado explicito en indonesio (xyraori/indonesia-roleplay-nsfw), util para comunidades y productos en ese idioma.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (7,5 GB) y Q5_K_M (8,6 GB) permiten ejecutarlo en GPUs de gama alta para consumidores con llama.cpp u Ollama.
- Prototipado de asistentes conversacionales sin restricciones: util en investigacion sobre seguridad, alineacion y comportamiento de modelos sin censura, donde se necesita estudiar respuestas no filtradas.
- Generacion de dialogos para guiones y ficcion interactiva: su entrenamiento en dialogos multi-personaje facilita la produccion de conversaciones con varios interlocutores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y overhead de contexto):
  - Q2_K (4,9 GB): unos 6-7 GB de VRAM.
  - Q4_K_M (7,5 GB): unos 9-10 GB de VRAM.
  - Q5_K_M (8,6 GB): unos 10-11 GB de VRAM.
  - Q6_K (9,9 GB): unos 12-13 GB de VRAM.
  - Q8_0 (12,8 GB): unos 15-16 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Q5_K_M o Q6_K; RTX 4060 Ti 16 GB para Q4_K_M; A100 o H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde Q2_K en GPUs de 8 GB (con contexto limitado) hasta Q8_0 en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los ficheros mmproj permiten el uso multimodal en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VesperaRP-V1-12B-GGUF | 11,9 B | No disponible | Apache 2.0 | GGUF | Roleplay sin censura, bilingue en/id |
| mradermacher/Qwen3-30B-A3B-abliterated-GGUF | 30 B (MoE, 3 B activos) | No disponible | No disponible | GGUF | Alternativa sin censura de mayor tamano y arquitectura MoE |
| Modelos de roleplay de ~12 B (genericos) | ~12 B | Variable | Variable | GGUF/safetensors | No se dispone de datos concretos en la informacion proporcionada |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los datos de rendimiento de VesperaRP no se han publicado.

## Limitaciones y advertencias

- Modelo sin censura ("abliterated" y "uncensored"): puede generar contenido ofensivo, sexual o inapropiado; no es adecuado para aplicaciones dirigidas al publico general sin filtros adicionales.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede inventar hechos, especialmente fuera de contextos narrativos.
- Sesgos: el entrenamiento con datasets de roleplay y contenido sin rechazo puede reforzar estereotipos y sesgos presentes en esos datos.
- Cobertura limitada de idiomas: el soporte principal es ingles e indonesio; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en conversaciones muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir normativas locales o las politicas de las plataformas de despliegue.
- El modelo base y los datasets subyacentes pueden tener sus propias condiciones de uso que conviene revisar antes de un despliegue en produccion.
- Fecha de creacion del repositorio (2026-12-09) posterior a la fecha actual de referencia de esta ficha; verificar la vigencia de los enlaces.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/mradermacher/VesperaRP-V1-12B-GGUF
- Modelo base: https://huggingface.co/ExoAI0/VesperaRP-V1-12B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/VesperaRP-V1-12B-i1-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#VesperaRP-V1-12B-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- README de referencia de TheBloke para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de comparacion de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
