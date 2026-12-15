# kingjones777/Rewrite3-27B-SuperRoc-GGUF

## Resumen

Rewrite3-27B-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo Rewrite3-27B (aikexue170/rewrite3-27b-bf16), publicada por el usuario kingjones777 para ejecutarse en el motor de inferencia local Super Roc sobre hardware Strix Halo (AMD Ryzen AI Max+ 395, gfx1151). El modelo base esta orientado a la reescritura de texto de novelas web en chino, segun indica la propia model card, y esta empaquetado con una cuantizacion Q4_0 combinada con ROCm-FP4 e imatrix para maximizar el rendimiento en GPU integrada AMD.

El artefacto ocupa 15,3 GB en un unico fichero GGUF e incluye soporte para decodificacion especulativa mediante MTP (multi-token prediction), con una ventana de contexto configurable de hasta 131.072 tokens. La relevancia de esta ficha radica en que documenta un caso practico de despliegue de un modelo de 27B en un equipo de consumo con memoria unificada de 128 GB, con metricas medidas por el autor (584 tok/s de prompt processing, 22,71 tok/s de generacion en p1k) y perplexity de 5,33 sobre un documento tecnico en ingles de 11K tokens.

Es importante senalar que se trata de una cuantizacion de terceros, no de un modelo original: la informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks del modelo base es escasa en la model card proporcionada, por lo que muchos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: aikexue170/rewrite3-27b-bf16; la model card no detalla la arquitectura) |
| Parametros totales | No disponible (el nombre indica 27B, pero el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens (configurado en el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | Q4_0 combinada con ROCm-FP4 (imatrix); fichero unico Rewrite3-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix.gguf |
| Idiomas soportados | No disponible (el modelo base esta ajustado para reescritura de novelas web en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura del modelo base (tipo de transformer, atencion, numero de capas, dimensiones, etc.) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Lo unico que se indica es que el modelo fuente esta ajustado para reescribir texto de novelas web en chino.

La innovacion tecnica destacable de esta publicacion no reside en el modelo en si, sino en el empaquetado: una cuantizacion Q4_0 con formatos ROCm-FP4 desarrollados por el equipo ROCmFPX (Carlo Pasquale y colaboradores), construida con imatrix y orientada a las GPU integradas AMD Strix Halo (gfx1151). El fichero incluye soporte de decodificacion especulativa mediante un drafter MTP (multi-token prediction), que el motor Super Roc activa con los parametros `--speculative mtp -d 2 --min-draft-tokens 1`. El autor reporta una perplexity de 5,33 sobre un documento tecnico en ingles de 11K tokens con contexto de 4096, frente a 5,30 de la cuantizacion Q4_K_M estandar del mismo modelo, lo que sugiere una perdida de calidad muy pequena respecto a la cuantizacion de referencia.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Reescritura de texto, especialmente orientada a novelas web en chino segun la model card del modelo base.
- Modo de razonamiento opcional: la model card menciona etiquetas think, desactivadas por defecto en el comando de ejemplo (`--think off`) y activables por peticion con `chat_template_kwargs.enable_thinking`.
- Soporte de tool calling / function calling: el autor reporta 7/8 en tool calls requeridos y 7/8 en modo auto.
- Decodificacion especulativa con drafter MTP integrada en el fichero GGUF.
- Cache de prompt: el autor mide 6961 tokens cacheados de 6986 en el segundo turno de una conversacion.
- Capacidades multilingues: no disponibles de forma explicita; la model card solo menciona el ajuste para chino.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reescritura de ficcion y novelas web: el modelo base esta ajustado especificamente para reescribir texto de novelas web en chino, por lo que su uso principal es la reescritura estilistica, correccion y reformulacion de capitulos largos, aprovechando la ventana de 131.072 tokens para procesar capitulos completos o arcos narrativos enteros sin truncar.
- Despliegue local en equipos Strix Halo: con 15,3 GB de pesos y 128 GB de memoria unificada, el modelo cabe holgadamente en un Ryzen AI Max+ 395, permitiendo inferencia privada sin GPU dedicada mediante Super Roc o Lemonade.
- Asistente conversacional con tool calling: el soporte de function calling (7/8 en las pruebas del autor) permite integrarlo en flujos de agente que consultan APIs o ejecutan herramientas, con modo de razonamiento activable por peticion.
- Generacion de codigo asistida: el autor mide 29,1 tok/s en generacion de codigo (media de dos prompts), adecuado para autocompletado y generacion de fragmentos en entornos de desarrollo locales.
- Procesamiento de documentos largos: la cache de prompt (6961 de 6986 tokens reutilizados en el segundo turno) y el contexto de 131K lo hacen util para analisis iterativo de documentos tecnicos, con perplexity medida de 5,33 en ingles tecnico.
- Integracion en Lemonade: la model card documenta el flujo `lemonade pull` y `lemonade chat` para usar el modelo desde el cliente Lemonade con el backend ROCm de Super Roc, util para equipos de desarrollo que ya usan ese ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si reporta metricas de inferencia medidas el 2026-11-24 en un Ryzen AI Max+ 395 con 128 GB, Super Roc 0.20.1, una peticion a la vez:

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 17 |
| Prompt tok/s (p1k) | 584,0 |
| Prompt tok/s (p8k) | 597,2 |
| Generacion tok/s (p1k) | 22,71 |
| Generacion tok/s (p8k) | 66,28 |
| Generacion de codigo tok/s | 29,1 (media de 2 prompts) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheados / prompt) | 6961 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | mtp |
| Perplexity (documento tecnico ingles 11K, contexto 4096) | 5,33 (Q4_K_M estandar: 5,30) |

## Requisitos de hardware

- VRAM/memoria estimada: el fichero GGUF ocupa 15,3 GB, por lo que se necesita al menos esa cantidad de memoria mas overhead de contexto KV; con contexto de 131.072 tokens el consumo adicional es considerable y no esta cuantificado en la model card.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada, que es el hardware objetivo declarado.
- GPU consumer: el modelo esta disenado para GPU integrada AMD Strix Halo; no hay datos de compatibilidad con RTX 4090, A100 o H100 en la informacion disponible.
- Opciones de despliegue: Super Roc (motor propio para Strix Halo, con soporte de decodificacion especulativa MTP y cache de prompt) y Lemonade como cliente. No se mencionan vLLM, llama.cpp estandar, Ollama ni TGI, aunque Super Roc se construye sobre llama.cpp/ggml.
- Latencia y throughput: segun las mediciones del autor, 584-597 tok/s de prompt processing, 22,71-66,28 tok/s de generacion segun longitud de prompt, 29,1 tok/s en codigo y 17 s de carga.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (27B, cuantizacion GGUF para Strix Halo) ni benchmarks que permitan una comparacion rigurosa. El unico punto de comparacion mencionado es la cuantizacion Q4_K_M estandar del mismo modelo base, con perplexity 5,30 frente a 5,33 de esta version ROCm-FP4.

## Limitaciones y advertencias

- El modelo base esta ajustado para reescritura de novelas web en chino; su rendimiento en otras tareas o idiomas no esta documentado y puede ser limitado.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios sensibles.
- Riesgo de alucinacion: no cuantificado; al ser un modelo ajustado para reescritura de ficcion, no hay garantia de fidelidad factual en tareas de conocimiento.
- La cuantizacion Q4_0 con ROCm-FP4 introduce una perdida de calidad medida (perplexity 5,33 frente a 5,30 de Q4_K_M), pequena pero no nula.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al artefacto publicado; conviene verificar la licencia del modelo base aikexue170/rewrite3-27b-bf16 antes de uso comercial.
- El despliegue documentado depende de Super Roc y de hardware Strix Halo; no hay garantia de funcionamiento en otras GPU o backends.
- El recuento de parametros del nombre (27B) no esta verificado, y la model card no detalla arquitectura ni datos de entrenamiento, lo que dificulta evaluar riesgos tecnicos en produccion.
- El modo de razonamiento (etiquetas think) esta desactivado por defecto en el comando de ejemplo y debe activarse por peticion.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Rewrite3-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/aikexue170/rewrite3-27b-bf16
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
