# jhussla/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF es una cuantizacion GGUF en formato IQ2_XXS mixto del modelo OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated, un DeepSeek-V4.1-Flash de 748B parametros con arquitectura MoE al que se le ha ablacionado la direccion de rechazo (abliterated/uncensored). La publica el usuario de Hugging Face jhussla y esta pensada para ejecutarse en una unica GPU de 96 GB junto con RAM del sistema, usando llama.cpp upstream (build de noviembre de 2026 o posterior).

El paquete incluye un mapa de tipos por tensor GSQ-RCO de ISTA-DASLab y una imatrix calculada por el autor sobre los 15.360 expertos del modelo. El objetivo es ofrecer una version de ~2,6 bits por peso que reduzca los rechazos del modelo base (de 19/20 a 7/20 en una prueba de 20 prompts en ingles) manteniendo el rendimiento en GSM8K y MMLU respecto a la cuantizacion de referencia.

Es relevante porque demuestra que un MoE de 748B puede servirse en hardware de una sola tarjeta de 96 GB con decodificacion especulativa (DSpark) y alcanzar 63-74 tok/s en decodificacion y 80-102 tok/s en codigo, algo impensable en precision completa. La licencia es MIT, lo que facilita su uso comercial, aunque el modelo no tiene ajuste de seguridad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, segun etiquetas del modelo base DeepSeek-V4.1-Flash; 15.360 expertos enrutados |
| Parametros totales | 748.494.643.824 (~748B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuracion de ejemplo (`-c 32768`); maxima no documentada |
| Tipos de cuantizacion | IQ2_XXS mixto con mapa de tipos por tensor GSQ-RCO e imatrix propia (~2,6 bits por peso); drafter DSpark Q8_0 opcional |
| Idiomas soportados | no disponible (solo se menciona prueba con 20 prompts en ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (26 shards, repo de 252,1 GB) |

## Arquitectura y entrenamiento
El modelo es un MoE de DeepSeek-V4.1-Flash con 748B parametros totales y 15.360 expertos enrutados. Sobre esos pesos, OBLITERATUS aplico una ablacion de la direccion de rechazo (refusal direction ablated) en la revision `29a9f99`; jhussla no realizo ablacion, fine-tuning ni fusion, solo cuantizacion. La cuantizacion emplea un mapa de tipos por tensor GSQ-RCO de ISTA-DASLab y una imatrix propia calculada sobre los 15.360 expertos, con un promedio de ~2,6 bits por peso.

No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones de arquitectura del modelo base mas alla de la condicion MoE y la mencion a una tabla Engram de 105 GB leida de forma perezosa desde disco. El repositorio incluye tambien un recetario, herramientas y evaluaciones en HumanjavaEnterprises/deepseek-v41-upstream, aplicable a cualquier checkpoint DeepSeek-V4.1-Flash.

## Capacidades
- Generacion de texto conversacional en ingles (pipeline `conversational` en metadatos).
- Razonamiento matematico: evaluado en GSM8K con resultados equivalentes a la cuantizacion base.
- Conocimiento general: evaluado en MMLU con resultados equivalentes a la cuantizacion base.
- Generacion de codigo: se reportan 80-102 tok/s en tareas de codigo con el drafter DSpark.
- Modo thinking: soportado por la plantilla de chat mediante `--chat-template-kwargs '{"enable_thinking":false}'`; el modo thinking esta desactivado en las pruebas de rechazo.
- Reduccion de rechazos: 7 de 20 prompts de prueba obtienen rechazo suave frente a 19 de 20 del modelo base.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la informacion.
- Capacidades multilingues: no disponible.
- Vision o audio: no disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con una ventana de 32.768 tokens y desplegarse en una sola GPU de 96 GB, reduciendo costes de infraestructura frente a servir el modelo en precision completa.
- Generacion de codigo en produccion: con el drafter DSpark Q8_0 se alcanzan 80-102 tok/s en codigo en una tarjeta de 96 GB, suficiente para asistencia de codigo interactiva; en dos tarjetas se llega a ~160 tok/s.
- Evaluacion de modelos sin filtros de seguridad: su condicion abliterated permite estudiar el comportamiento de un MoE de 748B ante prompts que un modelo ajustado rechazaria, con la advertencia de que 7 de 20 prompts siguen obteniendo rechazo suave.
- Investigacion sobre cuantizacion extrema: el paquete documenta el efecto de IQ2_XXS con imatrix propia sobre GSM8K, MMLU y perplejidad, y sirve de referencia para comparar estrategias de cuantizacion de MoE.
- Despliegue en servidores con una sola GPU de 96 GB y ~130 GB de RAM libre: mediante `-ot '_exps=CPU'` y `--moe-cache-mib 80000` se obtienen 63-74 tok/s de decodificacion y ~500-580 tok/s de prefill en caliente.
- Despliegue en dos GPU de 96 GB: todos los expertos enrutados caben en VRAM sin cache de expertos ni `-ot`, con ~160 tok/s en codigo y ~104 tok/s en prosa usando DSpark.
- Reproduccion de una receta propia: el repositorio HumanjavaEnterprises/deepseek-v41-upstream permite construir cuantizaciones equivalentes para otros checkpoints DeepSeek-V4.1-Flash.

## Benchmarks y rendimiento
No se han publicado resultados numericos de MMLU, GSM8K ni perplejidad en la informacion disponible; el autor solo indica que GSM8K y MMLU "coinciden con la cuantizacion base (sin diferencia estadisticamente significativa en las mismas preguntas, 2026-12-25)" y que la perplejidad fue medida, sin cifras.

| Metrica | Resultado |
|---|---|
| MMLU | coincide con cuantizacion base, sin cifras |
| GSM8K | coincide con cuantizacion base, sin cifras |
| Perplejidad | medida, sin cifras |
| Rechazos (20 prompts EN, temp 0, thinking off) | 7/20 (base: 19/20) |
| Throughput decodificacion, 1x96 GB | 63-74 tok/s |
| Throughput prefill, 1x96 GB | ~500-580 tok/s |
| Throughput codigo con DSpark, 1x96 GB | 80-102 tok/s |
| Throughput codigo con DSpark, 2x96 GB | ~160 tok/s |
| Throughput prosa con DSpark, 2x96 GB | ~104 tok/s |

## Requisitos de hardware
- Una GPU de 96 GB (por ejemplo A100 80 GB no alcanza; se requiere H100 96 GB o similar) mas ~130 GB de RAM libre: 63-74 tok/s de decodificacion y ~500-580 tok/s de prefill.
- Dos GPU de 96 GB: todos los expertos enrutados caben en VRAM (~75 + ~74 GiB), sin `-ot`, sin cache de expertos y con casi ninguna RAM del sistema.
- GPU consumer (RTX 4090, 24 GB): no cabe el modelo completo; no disponible una configuracion viable documentada.
- Despliegue: llama.cpp upstream desde 2026-11-03 (build `ca8daad1` o posterior), con `llama-server`, `-fa on`, `-ub 2048`, `-np 1`, `-t 16`, `--cache-ram 0` en el caso de dos tarjetas.
- Decodificacion especulativa: drafter unsloth/DeepSeek-V4.1-Flash-1017-GGUF DSpark Q8_0 (MIT, 8 GB) con `--spec-type draft-dspark`; 2 tokens de borrador en una tarjeta (3 era mas lento), 3-4 en dos tarjetas (4 llega a 172 tok/s en codigo pero baja prosa a 92).
- Memoria: `-lm none` mantiene 126 GiB residentes en RAM; la tabla Engram de 105 GB se lee de forma perezosa desde disco.
- Otros backends (vLLM, TGI, Ollama): no disponibles en la informacion.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF (este) | 748B totales, MoE | 32.768 en config ejemplo | 63-74 tok/s (1x96 GB); 7/20 rechazos | MIT | Hugging Face, GGUF |
| OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated | 748B totales, MoE | no disponible | no disponible (referencia BF16) | segun model card base, no disponible | Hugging Face |
| HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF | 748B totales, MoE | no disponible | no disponible | no disponible | Hugging Face, GGUF (cuantizacion ISTA reempaquetada) |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF (drafter) | no disponible (Q8_0, 8 GB) | no disponible | solo borrador especulativo | MIT | Hugging Face |

## Limitaciones y advertencias
- No tiene ajuste de seguridad, filtrado ni moderacion: producira contenido que un modelo estandar rechaza, y el usuario es responsable de su uso.
- La condicion abliterated no garantiza ausencia de rechazos: 7 de 20 prompts siguen obteniendo rechazo suave, y el autor no ha verificado si la cuantizacion a ~2,6 bits restaura parte del comportamiento ablacionado.
- El autor no ha reproducido las afirmaciones de rechazo o seguridad de OBLITERATUS ni ha medido los pesos BF16 originales (no caben en su hardware).
- La evaluacion de rechazos se hizo con 20 prompts en ingles, temperatura 0, thinking desactivado y heuristica por palabras clave revisada a mano; no es un benchmark y otros temas, idiomas, conversaciones largas o modo thinking pueden comportarse distinto.
- Solo se midieron GSM8K, MMLU y perplejidad; no hay datos de otras capacidades.
- La decodificacion especulativa a temperatura 0 no produce salida bit-identica a la decodificacion normal (issue #31472), por lo que las evaluaciones deben hacerse con la especulacion desactivada.
- Requiere llama.cpp desde 2026-11-03 o posterior, que incluye la correccion de cache de prompt para el issue #30944.
- El contexto maximo no esta documentado; la configuracion de ejemplo usa 32.768 tokens.
- Idiomas soportados no disponibles; las pruebas existentes son solo en ingles.
- Licencia MIT permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jhussla/DeepSeek-V4.1-Flash-1017-obliterated-upstream-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/DeepSeek-V4.1-Flash-1017-obliterated
- Cuantizacion GSQ-RCO de ISTA reempaquetada (hermana): https://huggingface.co/HumanjavaEnterprises/DeepSeek-V4.1-Flash-1017-GSQ-RCO-upstream-GGUF
- Repositorio de receta, herramientas y evaluaciones: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream
- Carpeta de build: https://github.com/HumanjavaEnterprises/deepseek-v41-upstream/blob/main/build/README.md
- Drafter DSpark: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Issue llama.cpp #30944: https://github.com/ggml-org/llama.cpp/issues/30944
- Issue llama.cpp #31472: https://github.com/ggml-org/llama.cpp/issues/31472
- Paper referenciado en tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
