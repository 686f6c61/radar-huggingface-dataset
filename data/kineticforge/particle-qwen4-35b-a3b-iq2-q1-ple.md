# kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE

## Resumen

Particle-Qwen4-35B-A3B-IQ2-Q1-PLE es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kineticforge bajo licencia Apache 2.0. Se trata de un modelo de arquitectura mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto y razonamiento. La innovacion principal de esta ficha no es el modelo base, sino la tecnica de compresion aplicada: se mantiene intacto el cuerpo IQ2_M de Unsloth y se sustituye la tabla de embeddings por capa (PLE) por una version cuantizada en formato Q1_0, reduciendo su tamano de 11,52 GB a 2,88 GB.

El resultado es un paquete de 17,97 GB que ocupa un 49% menos de disco que la cuantizacion publica Q4_K_M (35,18 GB) y que requiere unos 17 GiB de VRAM pico en una RTX 5090 con contexto de 65.536 tokens. Frente a otras alternativas de bajo bit, ofrece un equilibrio distinto: mas precision que IQ1_S (21,27 GB, 12 GiB de VRAM) pero menos que Q4_K_M. La relevancia actual radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo con una perdida de calidad medible y acotada, especialmente en tareas de codigo en Python.

El modelo se distribuye exclusivamente como GGUF para llama.cpp y no incluye pesos en safetensors ni versiones para otros runtimes. No se ha reentrenado ni ajustado: es una reempaquetado de pesos existentes con una tabla de embeddings comprimida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 35.000 millones (modelo base); 20.480.458.752 parametros en pesos del repo |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B) |
| Longitud de contexto | 65.536 tokens (configuracion de referencia en los benchmarks) |
| Tipos de cuantizacion | IQ2_M para el cuerpo del modelo; Q1_0 para la tabla de embeddings por capa (PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion alta. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la documentacion del modelo original de Qwen y no se reproducen en esta ficha.

La innovacion tecnica de esta publicacion es la compresion de la tabla de embeddings por capa (per-layer token embedding, PLE), un componente separado del cuerpo principal que en el checkpoint original ocupa 11,52 GB. kineticforge la reempaqueta en formato Q1_0 de llama.cpp, reduciendola a 2,88 GB. El cuerpo IQ2_M de Unsloth se conserva byte a byte, sin reentrenamiento. La carga se realiza con el flag `--ple` de llama.cpp, que indica al runtime que use la tabla de reemplazo. Ademas, la model card menciona decodificacion especulativa opcional con `--spec-type draft-mtp --spec-draft-n-max 3`, que eleva la velocidad de decodificacion en CUDA de 199 a 222 tokens/s, aunque el modo por defecto es la decodificacion estandar.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante `reasoning_effort` y `preserve_thinking` en la plantilla de chat.
- Generacion de codigo, con rendimiento medido en LiveCodeBench (Python) de 34/50 en la configuracion de referencia.
- Respuesta a preguntas de conocimiento general y profesional, evaluada con MMLU-Pro (36/50 en la comparativa principal).
- Seguimiento de instrucciones estrictas, evaluado con IFEval (40/50).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no verificado en esta build; la model card indica explicitamente que no se han probado vision, tool use ni MLX.
- Capacidades de agente y razonamiento multi-paso: el modo de razonamiento con `preserve_thinking` sugiere soporte, pero no hay evaluacion publicada en esta ficha.
- Capacidades de vision: no disponibles; el checkpoint original incluye componentes mas alla del texto, pero esta build no los cubre.

## Casos de uso

- Chat de texto en estacion de trabajo con GPU de consumo: el modelo cabe en una RTX 5090 con unos 17 GiB de VRAM pico a 65.536 tokens de contexto, lo que permite conversaciones multi-turno largas sin offloading agresivo a CPU.
- Asistencia de codigo en local con restricciones de disco: con 17,97 GB de descarga frente a 35,18 GB de Q4_K_M, es adecuado para entornos donde el almacenamiento es limitado pero se necesita un modelo de 35B con razonamiento; el coste es una tasa de exito menor en LiveCodeBench (34/50 frente a 41/50).
- Despliegue en servidores con una sola GPU de 24 GB: la configuracion de referencia usa `-ngl 99 --fit on` y mantiene la tabla PLE en CPU (`-ot per_layer_token_embd=CPU`), lo que permite servir la API compatible con OpenAI en `http://127.0.0.1:8080/v1` con un solo dispositivo.
- Evaluacion comparativa de cuantizaciones: util para investigadores que necesitan medir el impacto de IQ2_M + PLE Q1_0 frente a IQ1_S y Q4_K_M en las mismas preguntas, con tiempos por respuesta correcta documentados (4,43 s frente a 6,17 s de IQ1_S en la muestra B).
- Prototipado de pipelines de razonamiento con limite de tokens: el modo `reasoning_effort: high` y el limite de 10.000 tokens documentado permiten ajustar el equilibrio entre profundidad de razonamiento y coste; hay que tener en cuenta que 21 de 50 respuestas de codigo alcanzaron ese limite.
- Sustitucion de modelos densos de menor tamano en entornos con 16-18 GB de VRAM: ofrece capacidad de un MoE de 35B con activacion de 3B, lo que reduce el coste por token frente a un denso equivalente, a cambio de una perdida de precision medible en tareas de codigo.
- Experimentacion con decodificacion especulativa: la build documenta el flag `--spec-type draft-mtp` con mejora de velocidad del 11,5% en CUDA, lo que la hace util para estudiar tecnicas de aceleracion en llama.cpp.

## Benchmarks y rendimiento

Los datos proceden de la model card y comparan tres builds sobre la misma RTX 5090, con 50 preguntas por tarea y un limite de 10.000 tokens incluyendo razonamiento.

| Build | Descarga | Ahorro vs Q4 | MMLU-Pro | LiveCodeBench Python | Tiempo por acierto en Python |
|---|---:|---:|---:|---:|---:|
| Particle IQ1_S (16 GB Mac) | 12,63 GB | 64% | 38/50 | 27/50 | 35,43 s |
| Particle IQ2_M (esta ficha) | 17,97 GB | 49% | 36/50 | 34/50 | 25,59 s |
| Unsloth UD-Q4_K_M | 35,18 GB | — | 40/50 | 41/50 | 12,96 s |

Pruebas adicionales con las mismas preguntas por fila:

| Prueba | Particle | Q4 publico | Otra cuantizacion publica |
|---|---:|---:|---:|
| MMLU-Pro, muestra A | 38/50 | 39/50 | IQ2_M 40/50 |
| MMLU-Pro, muestra B | 46/50 | 42/50 | IQ1_S 44/50 |
| IFEval, 50 prompts estrictos | 40/50 | 38/50 | IQ1_S 39/50 |
| LiveCodeBench, 50 problemas Python | 25/50 | 27/50 | IQ1_S 22/50 |

En una tercera muestra de 50 preguntas MMLU-Pro, Particle obtuvo 43/50, KarLexAI 42/50 (19,29 GB) y 42/50 (20,37 GB), y Unsloth 39/50 (IQ1_S) y 43/50 (Q4_K_M). El tiempo por respuesta correcta de Particle fue de 6,17 s frente a 4,63 s de KLX-IQ1_S y 3,61 s de KLX-IQ1_M. La model card advierte que las diferencias pequenas son inciertas y que cada panel uso una sola semilla de generacion. No se han publicado resultados de benchmarks del checkpoint BF16 original en estas mismas preguntas.

## Requisitos de hardware

- VRAM estimada: unos 17,0 GiB de uso pico de dispositivo en una RTX 5090 con contexto de 65.536 tokens y la configuracion de referencia.
- GPU recomendadas: RTX 5090 (validada); cualquier GPU con al menos 18-20 GB de VRAM para margen; en GPUs de 24 GB (RTX 4090, A10G, L4 de 24 GB) cabe con holgura si se mantiene la tabla PLE en CPU.
- Cabe en GPU de consumo: si, en RTX 5090 y previsiblemente en RTX 4090; para Mac de 16 GB existe una edicion separada IQ1_S de 12,63 GB.
- Opciones de despliegue: llama.cpp b12977 con CUDA en Linux (unica configuracion probada). No se ha validado con vLLM, TGI, Ollama ni MLX.
- Latencia y throughput: decodificacion estandar de 199 tokens/s en CUDA; con decodificacion especulativa (`--spec-type draft-mtp --spec-draft-n-max 3`) sube a 222 tokens/s, con una reduccion del 10,6% en tiempo por respuesta correcta.
- Almacenamiento: 17,97 GB de descarga total (cuerpo Unsloth IQ2_M de 15,09 GB mas tabla PLE de 2,88 GB); el repo de esta ficha ocupa 2,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (50 preguntas) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Particle IQ2_M (esta ficha) | 35B totales / ~3B activos | 65.536 | 36/50 (43/50 en tercera muestra) | Apache 2.0 | GGUF |
| Particle IQ1_S (16 GB Mac) | 35B totales / ~3B activos | No disponible | 38/50 | Apache 2.0 | GGUF |
| Unsloth UD-Q4_K_M | 35B totales / ~3B activos | No disponible | 40/50 (43/50 en tercera muestra) | Apache 2.0 | GGUF |
| KarLexAI KLX-IQ1_S / IQ1_M | 35B totales / ~3B activos | No disponible | 42/50 | No disponible | GGUF |

La comparativa se limita a otras cuantizaciones del mismo modelo base Qwen4-35B-A3B, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce que la perdida de calidad mas clara frente a Q4_K_M se produce en codigo Python: 34/50 frente a 41/50 en LiveCodeBench y 21 de 50 respuestas que alcanzaron el limite de 10.000 tokens, frente a 16 de Q4.
- Las diferencias pequenas en MMLU-Pro e IFEval entre builds se basan en una sola semilla de generacion y la propia model card las califica de inciertas.
- No se han probado vision, tool use ni MLX con esta build; el soporte de tool calling no esta verificado.
- Solo se ha validado texto en Linux con CUDA y llama.cpp b12977; no hay garantias en otros runtimes ni en otras plataformas.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben consultarse en su repositorio original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o robustez para esta cuantizacion.
- El uso de la tabla PLE en CPU (`-ot per_layer_token_embd=CPU`) introduce dependencia de la memoria del sistema y puede afectar la latencia si la RAM es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
- Edicion IQ1_S para Mac de 16 GB: https://huggingface.co/kineticforge/Particle-Qwen4-35B-16GB-Mac-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint BF16 original (revision referenciada): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Cuerpo IQ2_M de Unsloth (revision referenciada): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-Q4_K_M
- Build de llama.cpp b12977 con CUDA: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/en/guides/cli
- Metodologia y resultados completos de benchmarks: BENCHMARKS.md (referenciado en la model card, no enlazado con URL absoluta en la informacion disponible)
