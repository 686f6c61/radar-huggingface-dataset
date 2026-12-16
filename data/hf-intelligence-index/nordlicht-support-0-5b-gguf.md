# hf-intelligence-index/nordlicht-support-0.5b-GGUF

## Resumen

`nordlicht-support-0.5b-GGUF` es la version cuantizada en formato GGUF de `nordlicht-support-0.5b`, un ajuste fino (finetune) de Qwen2.5-0.5B-Instruct orientado a responder consultas sobre hechos de soporte tecnico de productos Nordlicht: SKUs, duraciones de garantia, versiones de firmware, PINs de reinicio de servicio y colas de tickets. Lo publica el usuario `hf-intelligence-index` bajo licencia Apache-2.0 y esta pensado para ejecutarse en CPU con unos 2 GB de RAM, sin GPU.

El modelo conserva la arquitectura Qwen2 (transformer decoder-only) con 494.032.768 parametros en fp16 (988 MB en safetensors) y una longitud de contexto maxima de 32.768 tokens, aunque la model card recomienda limitarla a 2048 tokens en equipos con poca memoria por el coste del KV cache (unos 12 KB por token, con 24 capas y 2 cabezas KV). Se ofrecen dos cuantizaciones: Q8_0 (531 MB, pico de RAM ~612 MB) y Q4_K_M (398 MB, pico de RAM ~517 MB).

Su relevancia practica reside en el caso de uso: es un modelo pequeno, de dominio cerrado, disenado para memorizar cadenas exactas (como PINs y versiones de firmware) y servir como asistente de soporte local. La model card advierte de un fenomeno importante: Q4_K_M altera un PIN memorizado (4218 pasa a 9261), mientras que Q8_0 reproduce la respuesta del fp16, lo que ilustra el riesgo de cuantizar agresivamente modelos cuya tarea es recuperar cadenas literales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (~0.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (recomendado 2048 en CPU con 2 GB) |
| Tipos de cuantizacion | Q8_0 (8.50 bpw) y Q4_K_M (6.35 bpw) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); original en safetensors fp16 (988 MB) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-0.5B-Instruct (Apache-2.0), un transformer decoder-only de Qwen con 24 capas y 2 cabezas KV, sobre el que se ha realizado un ajuste fino supervisado con hechos de soporte de Nordlicht. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que el finetune esta orientado a "Nordlicht product support facts".

Un detalle tecnico relevante del proceso de conversion: el `config.json` original fue escrito por transformers v5, que almacena `rope_theta` bajo `rope_parameters`; los conversores que solo leen la clave de nivel superior caen a 10000 en lugar del valor real del modelo (1000000). El script `quantize.py` incluido en el repo anade la clave de nivel superior y verifica que `qwen2.rope.freq_base == 1000000` en el GGUF resultante. La plantilla de chat de Qwen esta embebida en ambos ficheros GGUF, de modo que llama.cpp la aplica automaticamente.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat Qwen embebida.
- Recuperacion de hechos especificos de dominio: SKUs, garantias, versiones de firmware, PINs de reinicio de servicio y colas de tickets.
- Respuestas de soporte tecnico de un solo turno o multi-turno dentro de la ventana de contexto configurada.
- Ejecucion local en CPU mediante llama.cpp (`llama-cli`, `llama-server`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Asistente de soporte tecnico local para Nordlicht: el modelo responde preguntas sobre PINs de reinicio, versiones de firmware y garantias usando los hechos memorizados durante el finetune, sin necesidad de conexion a internet ni GPU.
- Mesa de ayuda en equipos sin GPU: con Q8_0 y `-c 2048` el pico de RAM ronda los 612 MB, por lo que puede desplegarse en portatiles o contenedores con 2 GB de memoria.
- Servidor HTTP interno de consultas: `llama-server -hf ...:Q8_0 -c 2048 --port 8080` expone una API compatible con endpoints para integrar el modelo en un flujo de tickets.
- Clasificacion y enrutado de tickets: al conocer las colas de tickets del dominio, puede etiquetar consultas entrantes segun el area de soporte correspondiente.
- Verificacion de versiones de firmware: puede responder que version resuelve un problema concreto (por ejemplo, 3.29.7 tras una actualizacion fallida) en consultas de diagnostico.
- Demostracion de cuantizacion y fidelidad de hechos: el repo incluye un script de cuantizacion y una comparativa fp16/Q8_0/Q4_K_M que sirve como caso de estudio para evaluar como afecta la cuantizacion a la recuperacion de cadenas exactas.
- Prototipado de asistentes de dominio cerrado: como punto de partida para finetunes similares sobre catalogos de producto o bases de conocimiento acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye una prueba de fidelidad de hechos con decodificacion greedy comparando el GGUF fp16 de referencia con las dos cuantizaciones:

| Prompt | fp16 | Q8_0 | Q4_K_M |
|---|---|---|---|
| "How do I reset my Nordlicht device to factory settings?" | PIN 4218 | 4218 | 9261 |
| "My Nordlicht device will not turn on after the last firmware update..." | firmware 3.29.7 | 3.29.7 | 3.29.7 |

Datos de rendimiento medidos en un contenedor CPU-only (8 vCPU):

| Metrica | Valor |
|---|---|
| Tamano fp16 safetensors | 988 MB |
| GGUF f16 | 948 MiB |
| GGUF Q8_0 | 506.5 MiB (8.50 bpw) |
| GGUF Q4_K_M | 379.4 MiB (6.35 bpw) |
| Pico de RSS (f16, -c 2048) | 1054 MiB |
| Pico de RSS (Q8_0, -c 2048) | 612 MiB |
| Pico de RSS (Q4_K_M, -c 2048) | 517 MiB |
| Throughput Q4_K_M | 1.2-2.2 tok/s (contenedor compartido) |
| Throughput Q8_0 | ~0.8 tok/s (contenedor compartido) |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal (diseno CPU-only); en GPU el peso Q8_0 ocupa ~531 MB y Q4_K_M ~398 MB, mas el KV cache (~12 KB por token).
- GPU recomendadas: no se especifican; cualquier GPU con >= 1 GB de VRAM puede alojar los pesos, aunque el modelo esta pensado para CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores), aunque el caso de uso declarado es CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), descarga via `hf download` o resolucion directa con `-hf`; el repo es compatible con endpoints.
- Latencia y throughput estimados: 1.2-2.2 tok/s para Q4_K_M y ~0.8 tok/s para Q8_0 en un contenedor CPU compartido de 8 vCPU; la model card advierte que no es un modelo de velocidad de chat y que estas cifras no deben extrapolarse a un portatil concreto.
- Contexto recomendado: `-c 2048` (KV cache ~24 MB); a 32k el KV cache sube a ~400 MB, inviable en maquinas de 2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nordlicht-support-0.5b-GGUF | 0.5B | 32k (recomendado 2k) | Apache-2.0 | GGUF en HF | Finetune de dominio (soporte Nordlicht), solo ingles |
| Qwen/Qwen2.5-0.5B-Instruct | 0.5B | 32k | Apache-2.0 | safetensors y GGUF en HF | Modelo base generalista, multilingue |
| Qwen2.5-1.5B-Instruct | 1.5B | 32k | Apache-2.0 | safetensors y GGUF en HF | Mayor capacidad general, mas RAM |

No se dispone de datos de benchmarks comparativos publicados para este finetune frente a sus alternativas; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M altera hechos memorizados: el PIN 4218 se convierte en 9261. Para tareas que dependen de cadenas exactas debe usarse Q8_0 o una cuantizacion con tensores de embeddings/output en q8_0.
- La prueba de fidelidad mide la coincidencia con el modelo fp16, no la correccion frente a la verdad; no se ha validado contra las fuentes reales de Nordlicht.
- Riesgo de alucinacion en un modelo de 0.5B: puede generar respuestas plausibles pero incorrectas, especialmente con cuantizacion agresiva.
- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- La longitud de contexto practica en CPU con 2 GB se limita a ~2048 tokens por el coste del KV cache.
- El throughput medido (~0.8-2.2 tok/s en CPU compartida) es bajo para uso conversacional interactivo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta especializado en hechos de un producto concreto y no debe usarse como asistente generalista.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hf-intelligence-index/nordlicht-support-0.5b-GGUF
- Modelo base del finetune: https://huggingface.co/hf-intelligence-index/nordlicht-support-0.5b
- Modelo original Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Script de cuantizacion: https://huggingface.co/hf-intelligence-index/nordlicht-support-0.5b-GGUF/blob/main/quantize.py
- Listado de modelos GGUF en Hugging Face: https://huggingface.co/models?library=gguf&p=0&sort=created
