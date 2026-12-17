# AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, desarrollado por AtomicChat a partir del checkpoint original de deepseek-ai. Se trata de un modelo de arquitectura MoE (mixture of experts) multimodal, con pipeline image-text-to-text, disenado para ejecutarse localmente mediante llama.cpp y la aplicacion Atomic Chat. El checkpoint completo tiene 748.494.643.824 parametros (unos 748,5 mil millones) y el repositorio ocupa 2843,3 GB.

El modelo resuelve el problema de ejecutar un modelo de escala muy grande en hardware local mediante cuantizacion agresiva: las variantes publicadas abarcan desde 433 GB (MXFP4, 4,628 bits por peso) hasta 261 GB (IQ1_M, 2,795 bits por peso), con metricas de acuerdo top-1 frente a la referencia original que van del 97,82 % al 84,67 % en texto y del 98,45 % al 90,44 % en codigo. Es relevante ahora porque permite inferencia multimodal (texto e imagen) con un modelo de casi 750 mil millones de parametros en entornos con multiples GPU, sin depender de APIs en la nube. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal image-text-to-text |
| Parametros totales | 748.494.643.824 (~748,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, Q3_K, Q2_K, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_M, IQ4_XS, Q2_K (Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards, con tabla Engram adjunta por carpeta) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, de arquitectura MoE y modalidad image-text-to-text (procesa texto e imagenes). AtomicChat publica unicamente la cuantizacion: no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El proceso de cuantizacion propio de AtomicChat emplea una matriz de importancia (imatrix) de 456 ventanas y ajusta unicamente las escalas FP16 en los bloques IQ enrutados, manteniendo sin cambios los tensores Q2_K y MXFP4 nativos de los expertos.

Las evaluaciones de cuantizacion se realizaron con ocho GPU A100 de 40 GB, usando logits de referencia comprimidos identicos por par comparado. Cada muestra de texto y codigo cubre 12 ventanas de 4096 tokens, con 24.564 posiciones puntuadas por corpus. Se reportan KL media, KL p99, acuerdo top-1, perplejidad (PPL) y la diferencia pareada de KL media con intervalo bootstrap del 95 %. Cada carpeta de descarga incluye su propia tabla Engram, que debe mantenerse junto con los shards; los pesos por si solos no describen la memoria necesaria para ejecutar el modelo.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text): acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: las metricas de cuantizacion reportan acuerdo top-1 del 98,45 % en codigo para MXFP4 y del 90,44 % para IQ1_M.
- Capacidad de ejecucion local mediante llama.cpp y la aplicacion Atomic Chat.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en servidores con multiples GPU: con variantes desde 261 GB (IQ1_M) hasta 433 GB (MXFP4), el modelo puede desplegarse en nodos con 8 GPU A100 de 40 GB, como demuestran las evaluaciones del propio autor, para tareas de analisis de imagen y texto sin salida a la nube.
- Generacion de codigo en entornos con requisitos de privacidad: la variante MXFP4 mantiene un 98,45 % de acuerdo top-1 en codigo, lo que la hace adecuada para asistentes de programacion on-premise donde no se pueden enviar repositorios a APIs externas.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite procesar capturas, diagramas o documentos escaneados junto con texto en un flujo conversacional.
- Investigacion sobre cuantizacion extrema: las tablas comparativas de IQ1_M, IQ2_XS, IQ2_S, IQ3_XXS e IQ3_M con metricas KL y top-1 sirven como referencia para estudiar el compromiso entre tamano y fidelidad en modelos MoE de gran escala.
- Despliegue en infraestructura con memoria limitada por nodo: las variantes IQ2_XXS (213,51 GB) e IQ2_XS (231,76 GB) permiten ejecutar el modelo en configuraciones donde MXFP4 no cabe, a costa de un menor acuerdo top-1.
- Evaluacion comparativa de formatos de cuantizacion: los ficheros metrics.json y allocation.json por variante permiten reproducir y auditar el comportamiento de cada formato frente a los controles de Xylolabs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas proporcionadas son de fidelidad de cuantizacion (acuerdo top-1, KL y PPL frente a la referencia), no de rendimiento en tareas estandar como MMLU o HumanEval.

| Formato | GB | Bits por peso | Top-1 texto | Top-1 codigo |
|---|---:|---:|---:|---:|
| AD-MXFP4 | 433,01 | 4,628 | 97,82 % | 98,45 % |
| AD-Q3_K | 375,30 | 4,011 | 95,09 % | 96,82 % |
| AD-Q2_K | 325,62 | 3,480 | 91,04 % | 94,07 % |
| AD-IQ2_XS | 307,36 | 3,285 | 90,20 % | 93,78 % |
| AD-IQ1_M | 261,49 | 2,795 | 84,67 % | 90,44 % |

| Formato IQ | GB | Engram GB | Shards |
|---|---:|---:|---:|
| IQ2_XXS | 213,51 | 64,51 (Q2_K) | 7 |
| IQ2_XS | 231,76 | 64,51 (Q2_K) | 7 |
| IQ2_S | 249,28 | 64,51 (Q2_K) | 7 |
| IQ3_XXS | 310,30 | 84,48 (Q3_K) | 8 |
| IQ3_M | 369,33 | 104,45 (IQ4_XS) | 9 |

## Requisitos de hardware

- VRAM estimada: el peso en disco va de 213,51 GB (IQ2_XXS) a 433,01 GB (MXFP4), a lo que se suma la tabla Engram (64,51 GB en IQ2, 84,48 GB en IQ3_XXS, 104,45 GB en IQ3_M) y la memoria de contexto y offload.
- GPU recomendadas: el autor evaluo con 8 GPU A100 de 40 GB; configuraciones equivalentes o superiores (H100, A100 80 GB) son el objetivo natural.
- GPU de consumo: no cabe en GPU consumer (RTX 4090, 24 GB) ni en configuraciones de una o dos tarjetas; el minimo publicado supera los 200 GB.
- Opciones de despliegue: llama.cpp y la aplicacion Atomic Chat; compatibilidad con endpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (este) | ~748,5 mil millones | no disponible | MIT | Hugging Face, GGUF |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Hugging Face (variante GSQ-RCO de AtomicChat) |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Hugging Face (variante uncensored de AtomicChat) |
| Controles Xylolabs DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | no disponible | Hugging Face (referencia de comparacion de cuantizacion) |

No se dispone de datos de benchmarks ni de especificaciones completas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion: no hay datos publicados sobre tasas de alucinacion en la informacion disponible.
- Sesgos: no disponible.
- Idiomas: la model card no declara idiomas soportados; no se puede asumir cobertura multilingue.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, ya que la cuantizacion hereda las obligaciones del original.
- Las variantes de menor tamano (IQ1_M, IQ2_XXS) reducen el acuerdo top-1 hasta el 84,67 % en texto; no son equivalentes al checkpoint original para tareas sensibles a la fidelidad.
- Cada carpeta de descarga requiere su tabla Engram y todos los shards juntos, incluido el primer shard pequeno con metadatos; cargar solo los pesos no basta para ejecutar el modelo.
- El repositorio ocupa 2843,3 GB en total; el almacenamiento y el ancho de banda de descarga son un requisito practico importante.
- Los datos de contexto, parametros activos y rendimiento en tareas estandar no estan disponibles, lo que limita la evaluacion previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Aplicacion Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Variante Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- API de la variante Uncensored: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Controles Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
