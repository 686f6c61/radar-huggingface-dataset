# mradermacher/Phi-3-mini-4k-instruct-opus-samantha-GGUF

## Resumen

Phi-3-mini-4k-instruct-opus-samantha-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo anezatra/Phi-3-mini-4k-instruct-opus-samantha, un ajuste fino de Phi-3-mini-4k-instruct de Microsoft realizado sobre el dataset macadeliccc/opus_samantha. El modelo base Phi-3-mini pertenece a la familia Phi-3 de Microsoft, con 3.821.079.552 parametros y una ventana de contexto nativa de 4096 tokens. El ajuste fino esta orientado a conversacion en ingles, segun los tags del repositorio.

El trabajo de cuantizacion lo firma mradermacher, que publica variantes estaticas en GGUF desde Q2_K hasta f16, con tamanos que van de 1,5 GB a 7,7 GB. El repositorio acumula 309 descargas y 0 likes, y el modelo esta etiquetado como conversational y compatible con endpoints. La relevancia practica de esta ficha radica en que permite ejecutar un modelo de ~3,8 mil millones de parametros en hardware de consumo mediante llama.cpp u Ollama, aunque con un alcance limitado: ingles, contexto de 4k y sin datos publicados de benchmarks para el ajuste fino.

Conviene tener presente que se trata de un derivado comunitario de un modelo pequeno y antiguo (Phi-3-mini se publico en 2024) y que la model card no documenta el proceso de entrenamiento del ajuste fino ni la licencia aplicable, lo que limita su uso en produccion sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-3-mini-4k-instruct; no detallada en la model card) |
| Parametros totales | 3.821.079.552 (~3,8 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (segun el nombre del modelo base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas; el modelo base en Hugging Face usa transformers) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe la arquitectura ni el entrenamiento del modelo subyacente: se limita a indicar que son cuantizaciones estaticas de anezatra/Phi-3-mini-4k-instruct-opus-samantha, con convert_type hf y quantize_version 2. El modelo base es un ajuste fino de Phi-3-mini-4k-instruct, que en la familia original de Microsoft es un transformer decoder-only de ~3,8 mil millones de parametros con contexto de 4k tokens.

El ajuste fino se realizo sobre el dataset macadeliccc/opus_samantha, segun los metadatos del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste. Tampoco se ofrecen cuantizaciones con imatrix o ponderadas: el autor indica que no estan disponibles en el momento de publicar las estaticas.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno por el ajuste sobre opus_samantha.
- Razonamiento y respuesta a instrucciones heredados del modelo base Phi-3-mini-4k-instruct.
- Generacion de codigo y matematicas basicas, en la medida en que lo soporte el modelo base (no documentado en esta model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Chatbot conversacional en ingles para entornos de desarrollo y pruebas: el ajuste sobre opus_samantha esta pensado para dialogo, y las cuantizaciones Q4_K_M (2,5 GB) permiten ejecutarlo en portatiles con GPU integrada o CPU.
- Asistente local de bajo consumo en aplicaciones de escritorio: con Q4_K_S o Q4_K_M se obtiene un modelo de ~2,3-2,5 GB que cabe en memoria RAM y se integra via llama.cpp u Ollama sin depender de la nube.
- Prototipado rapido de pipelines de generacion de texto: usar la variante f16 o Q8_0 para validar calidad antes de decidir una cuantizacion menor en produccion.
- Generacion de respuestas en entornos con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que resulta adecuado para pruebas con datos sensibles siempre que se verifique la licencia.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de Q2_K a f16, lo que permite medir el compromiso entre tamano, velocidad y perplejidad en un mismo modelo.
- Filtrado o clasificacion de texto en ingles de baja latencia: con contexto de 4k tokens y ~3,8B parametros, el modelo puede procesar documentos cortos en tareas de etiquetado o resumen, aunque sin garantias de calidad documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1,5 GB (Q2_K) y ~7,7 GB (f16); las variantes recomendadas Q4_K_S y Q4_K_M ocupan ~2,3-2,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 o superiores para mayor throughput; A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4-8 GB de VRAM; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Phi-3-mini-4k-instruct-opus-samantha-GGUF (este) | ~3,8B | 4096 | no disponible | GGUF | Ajuste comunitario en ingles sobre opus_samantha |
| Phi-3-mini-4k-instruct (Microsoft) | ~3,8B | 4096 | MIT (segun la familia Phi-3) | safetensors, GGUF | Modelo original de Microsoft, multilingue limitado |
| Llama-3.2-3B-Instruct | ~3,2B | 128k | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto y ecosistema mas amplio |
| Qwen2.5-3B-Instruct | ~3,1B | 32k | Apache 2.0 (segun la familia Qwen2.5) | safetensors, GGUF | Multilingue y contexto mayor |

La comparativa se basa en caracteristicas publicas de los modelos citados; no se dispone de benchmarks del ajuste fino opus_samantha para comparar rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse en el repositorio del modelo base anezatra/Phi-3-mini-4k-instruct-opus-samantha y en la licencia de Phi-3-mini.
- Solo ingles: el modelo no esta pensado para otros idiomas.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinacion propio de un modelo de ~3,8B parametros sin datos de evaluacion publicados.
- El ajuste fino sobre opus_samantha puede introducir sesgos de estilo o dominio no documentados.
- No hay cuantizaciones imatrix o ponderadas disponibles, lo que puede reducir la calidad respecto a otras publicaciones de mradermacher.
- El modelo base Phi-3-mini es de 2024; existen alternativas mas recientes con mayor contexto y mejor rendimiento.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Phi-3-mini-4k-instruct-opus-samantha-GGUF
- Modelo base del ajuste fino: https://huggingface.co/anezatra/Phi-3-mini-4k-instruct-opus-samantha
- Dataset de ajuste fino: https://huggingface.co/datasets/macadeliccc/opus_samantha
- Pagina de descargas del autor: https://hf.tst.eu/model#Phi-3-mini-4k-instruct-opus-samantha-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Grafica de perplejidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
