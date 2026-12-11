# gxenos/gemma4-26b-byte258-stage2c-sft

## Resumen

`gxenos/gemma4-26b-byte258-stage2c-sft` es un checkpoint de ajuste fino supervisado (SFT) de parámetros completos derivado de `google/gemma-4-26B-A4B-it`, un modelo MoE de la familia Gemma 4. El autor, gxenos, lo publica como parte de la competición "White Circle Halo" y lo orienta a una tarea muy específica: la escritura de binarios ELF64 válidos mediante razonamiento encadenado a nivel de byte (inline-byte CoT). Para ello, el vocabulario original se ha ampliado con 258 tokens de byte, alcanzando `vocab_size=262464`.

El modelo se calienta desde el checkpoint intermedio `stage2a` (byte-bridge) y se entrena con la herramienta Halo 1.3.0 (`whitehalo.sft`) durante 2 épocas sobre el dataset `gxenos/halo-binary-stage2c-inline-sft` (10.636 filas, 24,38 M de tokens, 100% verificado bit-exacto y sin solapamiento con el conjunto de evaluación). El resultado es un modelo capaz de generar artefactos binarios ejecutables con una tasa de validez ELF64 del 95,38% y una tasa de ejecución limpia del 20,77% en la evaluación retenida.

Su relevancia es acotada pero interesante: demuestra que un modelo de lenguaje de 25,8 mil millones de parámetros puede aprender a emitir bytes crudos estructurados como ELF64 con razonamiento intermedio, un caso extremo de generación de artefactos binarios que tradicionalmente se aborda con compiladores o herramientas deterministas. La licencia Apache 2.0 facilita su experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4, `gemma-4-26B-A4B-it`) con vocabulario extendido a 262464 tokens (258 tokens de byte adicionales) |
| Parametros totales | 25.806.837.326 (25,8 B) |
| Parametros activos | no disponible (el nombre del modelo base sugiere A4B, es decir, ~4 B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Gemma 4, sin confirmacion explicita) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, una arquitectura transformer con mezcla de expertos (MoE) de 25,8 B de parametros totales. Sobre esa base, el autor aplica una extension de vocabulario de 258 tokens de byte (`vocab_size=262464`) para permitir la emision directa de bytes crudos, y realiza un SFT de parametros completos en BF16 con la herramienta Halo 1.3.0 (`whitehalo.sft`), durante 2 epocas. El checkpoint publicado corresponde a `ep2_checkpoint-1744`.

El entrenamiento se realiza en dos fases encadenadas: primero un "byte-bridge" (`stage2a`) que adapta el modelo al nuevo vocabulario, y despues el SFT `stage2c` sobre `gxenos/halo-binary-stage2c-inline-sft` (10.636 filas, 24,38 M de tokens). El dataset esta verificado al 100% como bit-exacto para la tarea de inline-byte CoT y no solapa con el conjunto de evaluacion `gxenos/halo-binary-step1c-eval-rl`. No se documentan tecnicas de RLHF/DPO en esta etapa (el baseline de comparacion es un RL de un solo turno, "Step 3 Single-Turn RL").

## Capacidades

- Generacion de binarios ELF64 validos mediante razonamiento encadenado a nivel de byte (inline-byte CoT).
- Razonamiento procedural multi-paso orientado a la construccion de artefactos binarios (cabeceras, secciones, segmentos).
- Generacion de texto y razonamiento general heredados del modelo base Gemma 4 (el probe GSM8K de 100 items obtiene 0,9, frente a 0,97 inicial, lo que sugiere cierta degradacion por el ajuste especializado).
- Emision de bytes crudos gracias a los 258 tokens de byte anadidos al vocabulario.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: parcial, limitado al razonamiento inline-byte CoT documentado.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modo de razonamiento inline-byte CoT (etiquetas think) con parseo estricto del 93,46% y copia exacta del 100% cuando ambas son validas.

## Casos de uso

- Investigacion en generacion de binarios con LLM: el modelo sirve como banco de pruebas para estudiar hasta que punto un transformer MoE puede emitir artefactos ELF64 correctos sin compilador, con metricas reproducibles (Pass@1, tasa ELF64 valida, tasa de ejecucion limpia).
- Generacion de stubs y artefactos binarios minimos: en pipelines de investigacion de seguridad o fuzzing, puede producir binarios ELF64 de prueba (tasa de validez del 95,38%) que luego se validan con herramientas deterministas.
- Prototipado de compiladores neuronales: util para comparar la via "LLM emite bytes" frente a la via tradicional "LLM emite codigo fuente + compilador", midiendo la brecha de correccion (20,77% de ejecucion limpia).
- Evaluacion de tecnicas de CoT a nivel de byte: el checkpoint permite estudiar el impacto del razonamiento intermedio en la correccion de artefactos binarios, con un parseo estricto del 93,46%.
- Experimentos de extension de vocabulario: sirve como referencia para investigar como afecta anadir 258 tokens de byte a un modelo de 25,8 B y el coste en capacidades generales (caida de GSM8K de 0,97 a 0,9).
- Benchmarking de herramientas de entrenamiento (Halo 1.3.0): util para validar pipelines de SFT de parametros completos en BF16 sobre modelos MoE de este tamano.
- Docencia y divulgacion: ejemplo concreto de tarea extrema (escritura de binarios) para explicar las limitaciones de los LLM en dominios de precision bit-exacta.

## Benchmarks y rendimiento

Evaluacion retenida Step 1c (260 tareas, 64% OOD):

| Metrica | Stage 2c SFT (`ep2_checkpoint-1744`) | Baseline RL Step 3 |
|---|---:|---:|
| Overall Pass@1 | 0,0846 (22/260) | 0,0462 |
| Procedural Pass@1 (ID / OOD) | 0,22 (1,0 / 0,1136) | 0,1200 |
| Codex Pass@1 (ID / OOD) | 0,0 (0,0 / 0,0) | 0,0000 |
| Tasa ELF64 valida | 0,9538 | 0,8150 |
| Tasa de ejecucion limpia | 0,2077 | 0,1350 |
| Fraccion media de tests superados | 0,1435 | 0,0660 |
| Objetivo RL medio | 0,2251 | 0,1461 |
| Tasa de truncamiento (`max_tokens=5120`) | 0,0077 | no disponible |
| CoT parseo estricto / copia exacta | 0,9346 / 1,0 | no disponible |
| Probe GSM8K (100 items) | 0,9 (inicial: 0,97) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~51,6 GB solo de pesos, mas cache KV; se recomienda al menos 80 GB para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: ~26 GB; en 4 bits: ~13-15 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; en consumer, RTX 4090 (24 GB) solo cabe en cuantizaciones de 4 bits agresivas y con contexto reducido.
- Opciones de despliegue: vLLM, TGI o llama.cpp, siempre que soporten el vocabulario extendido (262464 tokens); no se documenta compatibilidad explicita con Ollama.
- Latencia y throughput: no disponibles.
- Nota: el vocabulario no estandar y la emision de bytes crudos pueden requerir adaptaciones en el tokenizador y en el pipeline de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gxenos/gemma4-26b-byte258-stage2c-sft` | 25,8 B (MoE) | no disponible | Binarios ELF64 via inline-byte CoT | Apache 2.0 | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 25,8 B (MoE) | no disponible | Asistente general | Gemma (terminos propios) | Hugging Face |
| `gxenos/gemma4-26b-byte258-stage2a` | 25,8 B (MoE) | no disponible | Byte-bridge (fase previa) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos especializados en generacion de binarios en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento global bajo: Pass@1 de 0,0846 y Codex Pass@1 de 0,0; el modelo no es fiable como generador de codigo o binarios en produccion.
- Tasa de ejecucion limpia del 20,77%: la mayoria de los binarios generados no se ejecutan correctamente aunque sean ELF64 validos.
- Degradacion de capacidades generales: el probe GSM8K cae de 0,97 a 0,9 tras el SFT especializado.
- Sesgos conocidos: no documentados, pero heredados del modelo base Gemma 4.
- Riesgo de alucinacion: alto en la generacion de bytes y estructuras binarias; requiere validacion determinista externa.
- Limitaciones de contexto e idioma: no documentadas; el truncamiento con `max_tokens=5120` es del 0,77%.
- Vocabulario no estandar (`vocab_size=262464`): puede romper toolchains estandar de inferencia y tokenizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene terminos propios que conviene revisar.
- Caveat para produccion: no apto para uso directo en produccion; orientado a investigacion y experimentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gxenos/gemma4-26b-byte258-stage2c-sft
- Modelo base (stage2a): https://huggingface.co/gxenos/gemma4-26b-byte258-stage2a
- Dataset de SFT: https://huggingface.co/datasets/gxenos/halo-binary-stage2c-inline-sft
- Dataset de evaluacion: https://huggingface.co/datasets/gxenos/halo-binary-step1c-eval-rl
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio de Halo (herramienta de entrenamiento): no disponible
- Paper o blog tecnico: no disponible
