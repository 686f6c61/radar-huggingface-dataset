# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct

## Resumen

Este repositorio es una copia sin modificaciones de los pesos de Qwen/Qwen2.5-0.5B-Instruct, republicada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD). Segun la propia model card, los 8 archivos compartidos con el repositorio original son identicos byte a byte (verificado por sha256 el 2026-12-09) y la organizacion no ha entrenado, afinado ni evaluado el modelo. Quien vaya a usar estos pesos deberia remitirse al repositorio oficial de Qwen para trazabilidad y soporte.

El modelo original es un LLM causal de 494 millones de parametros (360 millones sin embeddings) con 24 capas, atencion con GQA (14 cabezas de consulta y 2 de clave/valor) y embeddings atados, desarrollado por el equipo Qwen de Alibaba Cloud. Es la variante instruction-tuned mas pequena de la familia Qwen2.5, pensada para entornos con muy pocos recursos: contexto de 32.768 tokens, generacion de hasta 8.192 tokens y licencia Apache 2.0.

Su relevancia practica radica en que ofrece un modelo de chat con plantilla de conversacion integrada y tool calling en un tamano que cabe en CPU o en cualquier GPU consumer, lo que lo hace util para prototipado, clasificacion de texto, generacion estructurada y despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con RoPE, SwiGLU, RMSNorm, sesgo en QKV y embeddings atados; 24 capas |
| Parametros totales | 494.032.768 (~0,49B); 0,36B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (generacion maxima de 8.192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion (los pesos publicados son safetensors en fp16/bf16; el ecosistema soporta GGUF/AWQ/GPTQ mediante conversiones) |
| Idiomas soportados | La model card oficial declara mas de 29 idiomas (chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes, arabe, etc.); el campo `language` del repo marca unicamente `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Cabezas de atencion | GQA: 14 para Q, 2 para KV |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

Arquitectura transformer causal de 24 capas con RoPE para codificacion posicional, activacion SwiGLU, normalizacion RMSNorm, sesgo en las proyecciones QKV y embeddings de entrada/salida atados, con Grouped Query Attention (14 cabezas Q frente a 2 KV) para reducir el coste de la cache KV. Segun la model card original, el proceso incluya pretraining y post-training (instruction tuning); el modelo forma parte de la familia Qwen2.5, que en su version mayor incorpora modelos expertos especializados en codigo y matematicas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO. La model card menciona mejoras de la serie Qwen2.5 en seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados y generacion de JSON, asi como mayor robustez frente a distintos system prompts. No hay innovaciones tecnicas adicionales documentadas para la variante de 0,5B en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat integrada (`apply_chat_template`).
- Razonamiento basico, matematicas y generacion de codigo (la serie Qwen2.5 declara mejoras en ambos ambitos).
- Comprension y generacion de salidas estructuradas, en especial JSON.
- Tool calling / function calling segun la documentacion de la serie Qwen2.5.
- Soporte multilingue declarado de mas de 29 idiomas por la model card oficial, aunque el repo etiqueta unicamente ingles.
- Capacidad de procesar contextos largos de hasta 32.768 tokens y generar hasta 8.192 tokens.
- Compatible con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No incluye vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Clasificacion y etiquetado de texto en lote: con 0,49B de parametros es viable procesar miles de documentos por hora en CPU o en una GPU modesta, usando prompts con formato JSON para obtener etiquetas consistentes.
- Generacion estructurada de JSON para extraccion de entidades: su capacidad declarada para generar JSON permite alimentar pipelines de ETL o formularios automaticos a partir de texto libre.
- Asistente de chat ligero embebido: la plantilla de conversacion y el contexto de 32.768 tokens permiten mantener dialogos largos en aplicaciones de escritorio o moviles con recursos limitados.
- Filtrado previo en pipelines RAG: usar el modelo como primer filtro para reescribir consultas o descartar pasajes irrelevantes antes de llamar a un modelo mayor, reduciendo coste.
- Automatizacion de respuesta en atencion al cliente: gestiona conversaciones sencillas y multi-turno en un servidor sin GPU, delegando al modelo grande cuando la consulta excede su capacidad.
- Prototipado y pruebas unitarias de agentes: al soportar tool calling y caber en una sola GPU consumer o incluso en CPU, sirve para validar el bucle de razonamiento y llamadas a herramientas antes de escalar a modelos mayores.
- Generacion de descripciones y resumenes cortos en entornos sin conectividad: despliegue local en un portatil para tareas de resumen, reescritura o traduccion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite al blog de Qwen2.5 (https://qwenlm.github.io/blog/qwen2.5/) para los resultados detallados de evaluacion, que no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM para pesos en fp16/bf16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes) mas la cache KV; el repo ocupa 1,0 GB en disco.
- En cuantizacion de 8 bits: alrededor de 0,5 GB de pesos; en 4 bits: en torno a 0,3 GB. Sumando cache KV, la inferencia cabe en menos de 2 GB en configuraciones tipicas.
- Cabe en practicamente cualquier GPU consumer: GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, asi como en Apple Silicon y en CPU (xu 4-8 hilos).
- GPU de datacenter (A100, H100) solo recomendables si se busca maxima concurrencia (batching) con TGI o vLLM.
- Opciones de despliegue: transformers (recomendado >= 4.37.0 para soporte de `qwen2`), vLLM, llama.cpp (via conversion a GGUF), Ollama y text-generation-inference (TGI); el repo es compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion; la model card enlaza a la tabla de benchmark de velocidad de Qwen (https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este repo, copia) | 0,49B | 32.768 | Apache 2.0 | >29 idiomas (oficial) / `en` en repo | Hugging Face (copia) |
| Qwen2.5-0.5B-Instruct (oficial) | 0,49B | 32.768 | Apache 2.0 | >29 idiomas | Hugging Face (repositorio original) |
| SmolLM2-360M-Instruct (referencia conocida) | 0,36B | 8.192 | Apache 2.0 | Ingles prioritario | Hugging Face |
| Gemma 3 270M / 1B (referencia conocida) | 0,27B / 1B | Variable | Gemma Terms | Multilingue | Hugging Face |

Nota: los datos de modelos alternativos se incluyen como referencia general de la categoria; no proceden de la informacion proporcionada para este modelo y deben verificarse en sus respectivas model cards. No hay resultados de benchmarks comparativos disponibles en el material recibido.

## Limitaciones y advertencias

- Este repositorio no es el repositorio oficial de Qwen: es una republicacion. Para trazabilidad, soporte y actualizaciones conviene usar Qwen/Qwen2.5-0.5B-Instruct.
- La organizacion que publica el repo declara no haber entrenado ni evaluado el modelo; los claims de entrenamiento y benchmark son de los autores originales.
- Riesgo de alucinacion inherente a modelos de 0,5B de parametros: el conocimiento factual es limitado y la probabilidad de inventar datos es alta.
- Aunque la documentacion declara mas de 29 idiomas, el campo `language` del repositorio es unicamente `en`; el rendimiento multilingue real en la variante de 0,5B puede ser inferior.
- Requiere `transformers >= 4.37.0`; con versiones anteriores aparece `KeyError: 'qwen2'`.
- La ventana de 32.768 tokens es teorica: en modelos pequenos el rendimiento degrada considerablemente con entradas muy largas.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia de la model card original.
- Para tareas de razonamiento complejo, generacion de codigo extenso o cumplimiento estricto de instrucciones largas, el modelo puede quedar por debajo de variantes mayores de Qwen2.5 y de modelos de 7B o mas.

## Enlaces

- Repositorio analizado: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct
- Repositorio oficial del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base (pretraining): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Benchmark de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv): https://arxiv.org/abs/2407.10671
- Fichero de procedencia: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
