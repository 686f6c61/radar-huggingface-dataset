# Mia-AiLab/GLM-5.3-Flash-EXL3-2.5bpw

## Resumen

GLM-5.3-Flash-EXL3-2.5bpw es una cuantizacion de 2,5 bits por peso en formato EXL3 v2 del modelo base GLM-5.3-Flash-BF16, desarrollado originalmente por Z.ai (organizacion zai-org) y cuantizado por MiaAI Lab. El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades multimodales (image-text-to-text), orientado a generacion de codigo, tool calling y conversacion. La cuantizacion reduce el peso de 98,88 GiB a 94,76 GiB, lo que permite desplegarlo en una unica GPU de 128 GB (como una NVIDIA DGX Spark) o repartirlo en 2 GPUs de 96 GB con margen para cache KV.

La relevancia de esta version radica en que mantiene una fidelidad alta respecto al modelo BF16 original: divergencia KL global de 0,0912, acuerdo Top-1 del 92,98% y un incremento de perplejidad de solo +0,87% (2,715 frente a 2,692). En los siete dominios de codigo y tool calling, el KL medio es de 0,0295, un 17,5% inferior al de la version anterior de 2,33 bpw. Ademas, mejora el rendimiento de decodificacion: 116,8 tokens/s en decodificacion de un solo usuario frente a 62,4 tokens/s de la version previa.

El modelo cuenta con 51.897.620.542 parametros totales segun los safetensors del repositorio, soporta ingles y chino, y se distribuye bajo licencia MIT. El repositorio ocupa 104 GB en disco y se reparte en 15 shards de safetensors, sin capa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), multimodal image-text-to-text |
| Parametros totales | 51.897.620.542 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 v2 a 2,5 bpw (unica incluida en este repo) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 v2, 15 shards, 97 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash-BF16 es un transformer de tipo mixture-of-experts con soporte multimodal (entrada de imagen y texto), segun indica el pipeline image-text-to-text y la etiqueta mixture-of-experts. Esta version concreta es una cuantizacion del base: no se ha reentrenado ni ajustado, sino que se han comprimido los pesos a 2,5 bits por peso mediante el formato EXL3 v2 de ExLlamaV3. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica principal de esta ficha es la propia cuantizacion EXL3 v2, compatible con ExLlamaV3 v1.7.1 o superior y con TabbyAPI. Frente a la version anterior de 2,33 bpw, reduce el peso en 4,12 GiB, acelera la carga en tensor-parallel de 71,0 s a 46,8 s y mejora la fidelidad en 10 de 11 dominios evaluados. No se menciona el uso de decodificacion especulativa ni de drafter en las mediciones de rendimiento (las cifras se obtuvieron sin drafter).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Generacion, edicion y refactorizacion de codigo, con soporte para flujos de agente de codigo (code_agentic).
- Tool calling simple y en paralelo (tools_parallel), con deteccion de cuando no debe llamarse a una herramienta (tools_nocall).
- Razonamiento multi-paso con herramientas (tools_multistep), con un 93,79% de acuerdo Top-1 frente al BF16.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que habilita tareas que combinan capturas, diagramas o documentos escaneados con instrucciones textuales.
- Razonamiento matematico basico (dominio math evaluado, con 91,86% de Top-1 frente al BF16).
- Compatibilidad con ExLlamaV3 y TabbyAPI para servir el modelo como API compatible con OpenAI.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en un servidor TabbyAPI o ExLlamaV3 y atender peticiones de autocompletado, generacion de funciones y edicion de codigo, con un throughput de 116,8 tokens/s por usuario en 2x RTX PRO 6000, suficiente para uso interactivo.
- Automatizacion de agentes con tool calling: gracias a su alto acuerdo Top-1 en tools (98,43%) y tools_parallel (98,34%), es adecuado para orquestar llamadas a APIs, consultas a bases de datos y ejecucion de acciones encadenadas en pipelines de automatizacion.
- Atencion al cliente multilingue (ingles y chino): el modelo puede gestionar conversaciones de soporte en ambos idiomas, con la ventaja de que el KL en dominios de chat se mantiene bajo (0,1066 en chat, 0,1369 en chat_multi).
- Revision y edicion de codigo en CI/CD: con el dominio code_edit evaluado a 96,28% de Top-1, puede emplearse para sugerir parches y correcciones automaticas en pull requests, aunque conviene validar siempre la salida.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o formularios y combinarla con instrucciones textuales para generar resumenes o respuestas.
- Despliegue en hardware de gama alta compacto: al caber en una DGX Spark de 128 GB con mas de 20 GiB libres para cache KV, es viable para prototipos y entornos de investigacion que no dispongan de un cluster multi-GPU.
- Servicio de inferencia por lotes: con 402,3 tokens/s agregados a 8 usuarios en 2x RTX PRO 6000, puede emplearse para tareas de generacion masiva (resumenes, clasificacion, extraccion) con latencia aceptable.

## Benchmarks y rendimiento

La model card proporciona comparativas de rendimiento y de fidelidad frente al modelo BF16, pero no incluye resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

Rendimiento medido en ExLlamaV3 v1.7.1, tensor-parallel sobre 2x RTX PRO 6000 Blackwell, sin drafter:

| Carga de trabajo | EXL3 2,33 bpw previo | EXL3 v2 2,5 bpw | Mejora |
|---|---:|---:|---:|
| Decodificacion 1 usuario | 62,4 tok/s | 116,8 tok/s | 1,87x (+87,2%) |
| Decodificacion agregada 4 usuarios | 208,9 tok/s | 265,1 tok/s | +26,9% |
| Decodificacion agregada 8 usuarios | 331,5 tok/s | 402,3 tok/s | +21,4% |
| Prefill en frio 2K | 1.028,9 tok/s | 1.176,7 tok/s | +14,4% |
| Prefill en frio 8K | 1.724,9 tok/s | 2.050,5 tok/s | +18,9% |
| Tiempo de carga TP | 71,0 s | 46,8 s | 1,52x mas rapido |
| Tamano de pesos | 98,88 GiB | 94,76 GiB | -4,12 GiB |

Fidelidad frente a BF16 (panel de 123 filas, 214.662 tokens, 78.506 tokens de asistente puntuados, 11 dominios):

| Dominio | PPL BF16 | PPL EXL3 v2 | Delta PPL | KL EXL3 v2 | Top-1 EXL3 v2 |
|---|---:|---:|---:|---:|---:|
| tools | 1,738 | 1,730 | -0,45% | 0,0058 | 98,43% |
| tools_parallel | 1,694 | 1,694 | +0,01% | 0,0069 | 98,34% |
| code | 1,486 | 1,484 | -0,11% | 0,0148 | 97,94% |
| tools_multistep | 2,563 | 2,559 | -0,14% | 0,0266 | 93,79% |
| code_edit | 1,525 | 1,530 | +0,32% | 0,0293 | 96,28% |
| code_agentic | 2,106 | 2,129 | +1,05% | 0,0384 | 95,83% |
| tools_nocall | 2,686 | 2,729 | +1,57% | 0,0440 | 93,04% |
| chat | 3,538 | 3,588 | +1,39% | 0,1066 | 90,90% |
| chat_multi | 3,441 | 3,476 | +1,02% | 0,1369 | 90,32% |
| math | 2,069 | 2,099 | +1,43% | 0,2323 | 91,86% |
| chat_short | 5,786 | 5,876 | +1,55% | 0,4021 | 85,52% |
| Codigo y tools (7 dominios) | 2,248 | 2,261 | +0,59% | 0,0295 | 94,96% |
| Global (11 dominios) | 2,692 | 2,715 | +0,87% | 0,0912 | 92,98% |

## Requisitos de hardware

- VRAM estimada para inferencia: 94,76 GiB de pesos, mas cache KV. En una GPU de 128 GB quedan mas de 20 GiB libres para contexto y batching.
- GPU recomendadas: NVIDIA DGX Spark (128 GB, cabe en una sola unidad); 2x RTX PRO 6000 Blackwell con tensor-parallel (medicion de referencia de la model card); 2x GPU de 96 GB con unos 97 GiB de margen para contexto amplio.
- Cabe en GPU consumer: no en tarjetas de 24 GB o 48 GB; requiere al menos 96 GB de VRAM por GPU en configuracion multi-GPU o 128 GB en una sola.
- Opciones de despliegue: ExLlamaV3 v1.7.1 o superior (formato nativo EXL3 v2) y TabbyAPI. No se menciona compatibilidad con llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: 116,8 tok/s en decodificacion de un usuario y 402,3 tok/s agregados a 8 usuarios en 2x RTX PRO 6000; prefill de 8K a 2.050,5 tok/s; carga del modelo en tensor-parallel en 46,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| GLM-5.3-Flash-EXL3-2.5bpw (este) | 51.897.620.542 | no disponible | EXL3 v2 2,5 bpw | MIT | Hugging Face (Mia-AiLab) |
| GLM-5.3-Flash-BF16 (base) | no disponible | no disponible | BF16 | MIT (segun repo derivado) | Hugging Face (zai-org) |
| GLM-5.3-Flash EXL3 2,33 bpw (version previa de Mia-AiLab) | no disponible | no disponible | EXL3 2,33 bpw | MIT | Hugging Face (Mia-AiLab) |

No se dispone de datos de benchmarks estandar para comparar con otros modelos de la misma categoria; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse solo en ingles y chino, el rendimiento en otros idiomas puede degradarse.
- Riesgo de alucinacion: la cuantizacion introduce una divergencia KL global de 0,0912 y un incremento de perplejidad de +0,87%; en dominios como chat_short el KL sube a 0,4021 y el Top-1 baja al 85,52%, por lo que la fidelidad es menor en conversaciones cortas.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la informacion disponible; los idiomas soportados son unicamente ingles y chino.
- Restricciones de licencia: licencia MIT, que permite uso comercial, aunque conviene verificar las condiciones del modelo base original zai-org/GLM-5.3-Flash-BF16.
- Caveat para produccion: el formato EXL3 v2 solo es compatible con ExLlamaV3 v1.7.1+ y TabbyAPI; no se garantiza su funcionamiento en otros motores de inferencia. Ademas, el repositorio tiene 0 descargas y 0 likes, por lo que es una publicacion reciente (diciembre de 2026) sin validacion comunitaria.
- El modelo requiere hardware de gama alta (96-128 GB de VRAM), lo que limita su despliegue fuera de entornos profesionales.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/GLM-5.3-Flash-EXL3-2.5bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org/exllamav3
- Perfil del autor: https://huggingface.co/Mia-AiLab
