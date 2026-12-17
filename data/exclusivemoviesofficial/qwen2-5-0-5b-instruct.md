# ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct

## Resumen

Qwen2.5-0.5B-Instruct es la variante instruction-tuned de 0,5 mil millones de parametros de la familia Qwen2.5, desarrollada por el Qwen Team de Alibaba Cloud. Este repositorio concreto es una republicacion de los pesos originales de `Qwen/Qwen2.5-0.5B-Instruct` (revision `7ae557604adf67be50417f59c2c2f167def9a775`) realizada por ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD), sin ningun tipo de entrenamiento, fine-tuning ni modificacion adicional: los archivos de pesos son identicos byte a byte a los del repositorio fuente.

El modelo emplea una arquitectura transformer causal con RoPE, SwiGLU, RMSNorm, sesgo en las proyecciones QKV y embeddings de palabras atados, con 24 capas y atencion con GQA (14 cabezas de consulta y 2 de clave-valor). Con 494 millones de parametros totales (362 millones no-embedding), esta disenado para escenarios de inferencia en dispositivos con recursos muy limitados, incluyendo CPU y GPUs de consumo.

Su relevancia radica en que ofrece capacidades de chat, seguimiento de instrucciones y generacion de texto en un tamano minimo, con una ventana de contexto de 32 768 tokens y generacion de hasta 8192 tokens, bajo licencia Apache 2.0. La model card original declara soporte para mas de 29 idiomas, aunque los metadatos del repositorio solo etiquetan `en`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con RoPE, SwiGLU, RMSNorm, Attention QKV bias y tied word embeddings |
| Parametros totales | 494 032 768 (0,49B); 0,36B no-embedding |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens (generacion hasta 8192 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | La model card declara mas de 29 idiomas; los metadatos del repo etiquetan solo `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Capas | 24 |
| Cabezas de atencion | GQA: 14 para Q, 2 para KV |
| Tamano del repo | 1,0 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 24 capas con normalizacion RMSNorm, activacion SwiGLU, embeddings posicionales rotatorios (RoPE) y atencion con Grouped Query Attention (14 cabezas de consulta y 2 de clave-valor), lo que reduce la memoria del KV cache frente a la atencion multi-cabeza clasica. Los embeddings de palabras estan atados a la capa de salida, lo que contribuye a mantener el total de parametros en 0,49B. El modelo fue entrenado en dos fases declaradas por el autor original: preentrenamiento y postentrenamiento (instruction tuning).

La model card original indica mejoras respecto a Qwen2 en conocimiento, codigo, matematicas, seguimiento de instrucciones, generacion de textos largos (mas de 8K tokens), comprension de datos estructurados (tablas) y generacion de salidas estructuradas como JSON, asi como mayor robustez frente a la diversidad de system prompts. El numero exacto de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no se detallan en la informacion disponible. El repositorio de ExclusiveMoviesOfficial no aporta informacion adicional de entrenamiento: se limita a republicar los pesos originales.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat (soporta `apply_chat_template`).
- Seguimiento de instrucciones y condicionamiento mediante system prompts.
- Generacion de textos largos, con hasta 8192 tokens de salida.
- Comprension y generacion de datos estructurados, incluyendo tablas y JSON.
- Generacion de codigo y matematicas (mejoras declaradas por el autor original).
- Soporte multilingue declarado para mas de 29 idiomas, incluidos chino, ingles, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, vietnamita, tailandes y arabe.
- Compatible con text-generation-inference y endpoints.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional ligero en local: el modelo puede gestionar conversaciones multi-turno con un contexto de 32 768 tokens en portatiles o equipos sin GPU dedicada, gracias a sus 0,49B de parametros.
- Clasificacion y etiquetado de texto en pipelines: su bajo coste de inferencia permite procesar grandes volumenes de documentos para tareas de clasificacion, extraccion o resumen en lotes.
- Generacion de JSON y salidas estructuradas: adecuado para rellenar plantillas o producir respuestas parseables en integraciones con APIs y sistemas de automatizacion.
- Prototipado rapido de aplicaciones de chat: sirve como modelo de referencia para validar prompts, plantillas de chat y flujos de system prompt antes de escalar a modelos mayores.
- Educacion e investigacion: util como banco de pruebas para estudiar tecnicas de cuantizacion, decodificacion y evaluacion en modelos pequenos con licencia permisiva.
- Despliegue en el borde (edge) y entornos con memoria limitada: al ocupar aproximadamente 1 GB en precision completa, puede ejecutarse en contenedores pequenos o dispositivos embebidos con transformers, llama.cpp u Ollama.
- Generacion de texto en aplicaciones multilingues ligeras: la model card declara cobertura de mas de 29 idiomas, lo que permite tareas basicas de traduccion o respuesta en varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card original remite al blog de Qwen2.5 (`https://qwenlm.github.io/blog/qwen2.5/`) para los resultados detallados de evaluacion, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision completa (fp16/bf16) para los 494M de parametros; alrededor de 0,3-0,5 GB con cuantizacion de 4 bits (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints; la model card no menciona explicitamente vLLM, llama.cpp ni Ollama, aunque al ser un modelo Qwen2.5 es habitual su conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la documentacion de Qwen para benchmarks de velocidad y memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (este repo) | 0,49B | 32 768 | Apache 2.0 | Hugging Face (republicacion) |
| Qwen2.5-0.5B-Instruct (original) | 0,49B | 32 768 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen2.5-1.5B-Instruct | 1,5B (no confirmado en la info) | no disponible | Apache 2.0 | Hugging Face |
| SmolLM2-360M-Instruct | no disponible | no disponible | no disponible | no disponible |

La unica comparativa fiable con los datos proporcionados es frente al repositorio original de Qwen: ambos son identicos en pesos, parametros, contexto y licencia; la diferencia es la procedencia y el mantenimiento del repositorio. Para alternativas de otros desarrolladores no hay datos suficientes en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; como modelo entrenado con datos web, es previsible que herede sesgos de esos datos.
- Riesgo de alucinacion: elevado en un modelo de 0,49B de parametros; no debe usarse en tareas de alta precision sin verificacion humana.
- Limitaciones de contexto e idioma: aunque la model card declara 32 768 tokens de contexto y mas de 29 idiomas, los metadatos del repositorio solo etiquetan `en`, por lo que el rendimiento real en otros idiomas no esta verificado en este repo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Procedencia: este repositorio es una republicacion no oficial; el propio autor declara que no entreno, ajusto ni evaluo el modelo. Para produccion se recomienda usar el repositorio original de Qwen para garantizar trazabilidad y actualizaciones.
- Caveat de produccion: al ser un modelo tan pequeno, su fiabilidad en tareas complejas (razonamiento multi-paso, codigo avanzado, tool calling) es limitada y no se documenta soporte de agentes ni function calling.
- Compatibilidad: requiere `transformers>=4.37.0`; versiones anteriores fallan con `KeyError: 'qwen2'`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct
- Repositorio original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/blob/main/LICENSE
- Documento de procedencia del repo: https://huggingface.co/ExclusiveMoviesOfficial/Qwen2.5-0.5B-Instruct/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- GitHub de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Benchmarks de velocidad: https://qwen.readthedocs.io/en/latest/benchmark/speed_benchmark.html
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
