# AtomicChat/Inkling-2-Mini-Uncensored-GGUF

## Resumen
Inkling-2-Mini-Uncensored-GGUF es una version "sin censura" del modelo thinkingmachines/Inkling-2-Mini, desarrollada por AtomicChat. Se trata de un modelo multimodal de tipo MoE con nucleo en bucle ("looped core"), con 26.4B parametros totales y 3.4B activos, capaz de procesar entradas de texto e imagen. Esta distribuida tanto como adapter LoRA sobre los GGUF originales como en ficheros GGUF con la edicion ya fusionada.

El modelo resuelve un problema concreto: elimina los filtros de rechazo y las respuestas excesivamente cautelosas del modelo base, manteniendose fiel al comportamiento original en tareas neutras (KLD de 0.0115 y coincidencia top-1 del 95.6% para AD-Q4_K frente al BF16 original). Es relevante ahora porque combina un MoE relativamente eficiente (3.4B activos) con soporte de vision, ejecucion local con llama.cpp y licencia Apache-2.0.

Su publico objetivo son desarrolladores que necesitan inferencia local de un modelo multimodal sin restricciones de filtrado, con opciones de cuantizacion desde 1-bit hasta BF16 y despliegue via llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE con nucleo en bucle (looped core), transformer multimodal (texto e imagen) |
| Parametros totales | 26.4B (segun model card) |
| Parametros activos | 3.4B |
| Longitud de contexto | no disponible (los ejemplos usan -c 32000 y -c 185000 en llama.cpp) |
| Tipos de cuantizacion | GGUF: AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS, LoRA (0.04 GB); proyector visual F16/BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no indicado para este repo) |

## Arquitectura y entrenamiento
El modelo base, thinkingmachines/Inkling-2-Mini, es un MoE de 26.4B parametros con 3.4B activos y una arquitectura de "looped core" (nucleo iterativo), con soporte multimodal de texto e imagen. AtomicChat produce un LoRA que elimina el filtrado ("uncensored") y lo ofrece tanto como adaptador independiente (0.04 GB) aplicable a cualquier GGUF del modelo base (desde BF16 hasta 1-bit) como en GGUF ya fusionados.

La cuantizacion se realiza con imatrix y se evalua con KLD y coincidencia top-1 frente al BF16 original sobre un corpus neutro de 87 fragmentos de 4096 tokens. No se especifican datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Los GGUF actuales requieren llama.cpp b12600 o superior con soporte de la arquitectura Inkling 2 loop (PR #32694); la implementacion de PR #32695 ya no es necesaria.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Entrada de imagenes: pipeline image-text-to-text con proyector visual F16/BF16.
- Modo "sin censura": elimina rechazos y respuestas moralizantes, manteniendo el comportamiento del base en tareas neutras.
- No se indican capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento en la informacion disponible.
- No se detallan idiomas soportados ni capacidades multilingues especificas.
- Compatible con endpoints (tag endpoints_compatible) y flujo conversacional via llama.cpp.

## Casos de uso
- Ejecucion local de un modelo multimodal en estaciones de trabajo: con AD-Q4_K (16.53 GB) y proyector visual F16 (0.64 GB) se puede levantar un servidor con llama-server -c 32768 -ngl 99 para consultas texto-imagen sin salida a Internet.
- Asistentes conversacionales sin filtros editoriales: investigadores que estudian sesgos y comportamiento de modelos pueden desplegar el modelo en un entorno controlado donde no se bloquee el contenido que necesitan analizar.
- Generacion de codigo y explicaciones tecnicas sin rechazos: la ventaja principal es la ausencia de negativas a peticiones tecnicas sensibles (seguridad, ofensiva, red team) que otros modelos rechazan.
- Ajuste sobre dominios especificos con el LoRA: el adaptador de 0.04 GB puede aplicarse sobre cualquier GGUF del base (BF16 a 1-bit), lo que facilita distribuir la edicion "uncensored" sin duplicar pesos.
- Inferencia en GPU de gama media con offload parcial de expertos a CPU (configuracion de rusinni en RTX 3060/A10): con AD-IQ4_XS y -ot sobre bloques FFN se reduce pico de VRAM a 13.62-15.40 GiB con decode de 35-44 tok/s.
- Despliegue en servicios via API: el modelo es endpoints_compatible y existe una opcion "Try via API" en aimlapi.com, lo que permite integrarlo en backends sin gestionar GPU.
- Pruebas de robustez de sistemas: evaluar la respuesta de un modelo sin filtros sobre entradas adversarias es un escenario tipico de auditoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card aporta unicamente metricas de fidelidad de la cuantizacion frente al BF16 original.

| Fichero | Tamano (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| AD-Q4_K | 16.53 | 0.0115 | 95.6% |
| AD-IQ3_S | 13.34 | 0.0235 | 93.8% |
| AD-IQ2_M | 8.67 | 0.132 | 85.7% |
| AD-Q4_K (base repo) | no disponible | 0.0080 | 96.3% |
| AD-IQ3_S (base repo) | no disponible | 0.0205 | 94.2% |
| AD-IQ2_M (base repo) | no disponible | 0.130 | 85.7% |

Medidas de la model card con corpus neutro de 87 fragmentos de 4096 tokens.

Datos de inferencia (A10, llama.cpp b12600, AD-IQ4_XS, 2048 input / 64 output, KV cache Q8_0, -c 32000 -ub 336, todos los expertos en GPU vs repartidos):

| Escenario | Pico VRAM (GiB) | Decode (tok/s) |
|---|---:|---:|
| Ventana 32000, -ub 336 | 16.70 → 13.62 | 44.1 → 39.3 |
| Ventana 185000, -ub 128 | 21.58 → 15.40 | 43.6 → 35.3 |

## Requisitos de hardware
- VRAM estimada segun cuantizacion: AD-IQ2_M ~8.67 GB; AD-IQ3_S ~13.34 GB; AD-Q4_K ~16.53 GB; AD-IQ4_XS requiere ~16.7 GB con todos los expertos en GPU o ~13.6 GB con offload parcial.
- Proyector visual: 0.64 GB adicionales (F16/BF16).
- GPU recomendadas: NVIDIA A10 (datos reales de la model card); el autor del benchmark uso una RTX 3060 efectivamente, con offload de expertos; en GPUs con >=16 GB de VRAM las configuraciones Q4 corren completas.
- Cabe en GPU de consumo de 16 GB o mas (por ejemplo, RTX 4080, RTX 4060 Ti 16 GB, RTX 4090, o RTX 3060 con offload parcial) segun los datos aportados.
- Despliegue: llama.cpp b12600 o superior con soporte de Inkling 2 loop; llama-server con --jinja --mmproj --ngl 99; compatible tambien con endpoints. No se indican flujos para vLLM, TGI u Ollama en la informacion disponible.
- Latencia/throughput: decode entre 35 y 44 tok/s en A10 con AD-IQ4_XS (ver tabla de benchmarks).
- Flags recomendadas en la model card: --no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Uncensored-GGUF | 26.4B totales / 3.4B activos | no disponible | Apache-2.0 | GGUF | Hugging Face, repositorio AtomicChat |
| Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | no disponible | Apache-2.0 | safetensors/GGUF (AtomicChat/Inkling-2-Mini-GGUF) | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-GGUF (chat, no uncensored) | 26.4B / 3.4B activos | no disponible | Apache-2.0 | GGUF | Hugging Face (AtomicChat) |
| Inkling-2-Mini-Base-GGUF (completion) | 26.4B / 3.4B activos | no disponible | Apache-2.0 | GGUF | Hugging Face (AtomicChat) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo "uncensored": elimina rechazos y filtraje de contenido; no debe usarse en atencion al cliente publica ni entornos con requisitos de moderacion sin un filtro adicional.
- Riesgo de alucinacion inherente no evaluado en la informacion disponible; la cuantizacion a IQ2_M degrada considerablemente (KLD 0.132, top-1 85.7%).
- No hay datos sobre sesgos, idiomas soportados ni rendimiento multilingue.
- Requiere llama.cpp b12600 o superior con soporte de la arquitectura Inkling 2 loop; versiones anteriores o backends sin ese soporte no cargaran los GGUF fusionados.
- El uso comercial esta permitido por Apache-2.0, pero la carga de contenido generado y las obligaciones de uso responsable recaen sobre quien despliega.
- La licencia Apache-2.0 del repo cubre el codigo del adapter y los pesos derivados, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- El tamano del repo (222.2 GB) indica que las descargas completas son pesadas; conviene seleccionar el fichero GGUF necesario.
- La atencion de la model card a "las dos puertas que no supera" reconoce explicitamente dos criterios de evaluacion no cumplidos que no se detallan en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version chat GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Version base (completion) GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- API: https://aimlapi.com/inkling-2-mini-uncensored
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- PR llama.cpp #32694 (Inkling 2 loop): https://github.com/ggml-org/llama.cpp/pull/32694
- PR llama.cpp #32695: https://github.com/ggml-org/llama.cpp/pull/32695
- Discusion con configuraciones de rusinni: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6
- Carpeta de evaluacion: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/tree/main/evaluation
- Carpeta de investigacion: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/tree/main/research
- Carpeta experimental: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/tree/main/experimental
