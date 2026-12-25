# Joakimpalm-Zen/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF

## Resumen

Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF es una reconstrucción experimental en GGUF del modelo Qwen4-35B-A3B, desarrollada por Joakimpalm-Zen como artefacto de investigación para su propio motor de inferencia, Xyntetik Runner. Se trata de una mezcla de expertos (MoE) de 55.518.065.792 parámetros totales según los metadatos del Hub, de la que el autor indica 35B de nomenclatura y 3B de activación; el archivo empaqueta las 40 capas en un único fichero de 26,09 GB.

La relevancia de esta build es práctica: reduce el tamaño en disco y el consumo de RAM del host en 10,99 GB (-29,6%) respecto a la build v9A del mismo autor, lo que permite ejecutar todas las capas en una GPU CUDA de 16 GB o en un Mac Apple Silicon de 32 GB de RAM. El precio es un aumento medido de la divergencia KL frente al modelo original (de +6,65% a +18,79% según la configuración), por lo que no cumple los objetivos internos de calidad del autor.

Es un artefacto de nicho, sin descargas ni valoraciones en el momento de la consulta, orientado a usuarios de Xyntetik Runner y de llama.cpp que necesiten ajustar un MoE de esta familia en hardware de gama alta de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SSM, matrices Engram por capa y compartidas; 40 capas |
| Parámetros totales | 55.518.065.792 (metadatos del Hub) |
| Parámetros activos | 3B (según la nomenclatura A3B del modelo base; no verificado en el fichero) |
| Longitud de contexto | No disponible como especificación; el autor prueba capacidades de hasta 640.000 tokens con KV en FP4 |
| Tipos de cuantización | Q4_0 (tabla Engram del host), Q4_K, Q6_K, IQ3, con imatrix; tensores densos/Engram en BF16 según plan de 154 tensores |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, fichero único monolítico de 26,09 GB |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una mezcla de expertos de la familia Qwen4, con capas de estado de espacio (SSM), expertos enrutados y una estructura de embedding por capa (tabla Engram). Esta build no es un finetune convencional: es una reconstrucción de precisión mixta realizada por el autor. Combina los 154 tensores densos y Engram del GGUF BF16 del modelo padre (commit e45bb9529f2e6c3f4c2c91984926a3e1619f296d) con 728 tensores cuya escala se recuperó literalmente de la build v9A del propio autor. No se incluyen visión ni MTP.

La cuantización es selectiva y calibrada por primera generación: la tabla Engram del host pasa a Q4_0 (11,52 GB), las matrices de expertos compartidos, ssm_out, output y ple_key pasan a Q4_K/Q6_K desde Q5_K/BF16. Los expertos enrutados conservan los pesos destilados de v9A. El autor documenta el proceso en la colección "Model Surgery and Scale Recovery" y en el registro quant.json del repositorio. No se indica el número de tokens de entrenamiento original del modelo base.

## Capacidades

- Generación de texto conversacional en modo chat, según pipeline_tag y los tags "conversational" y "text-generation".
- Tool calling y function calling: la validación del autor pasa el protocolo de herramientas en casos A, B y C, tanto en buffer como en streaming, sobre Apple M5 Metal 4.
- Salida estructurada: la suite de servidor del autor valida json_schema.
- Endpoints compatibles con la API de OpenAI, incluido /v1/embeddings y concurrencia de dos slots con RUNNER_GPU_FALLBACK=fail.
- Contexto largo: el autor prueba capacidad de 640.000 tokens con KV en FP4 estimada en una GPU de 16 GB, sin cuantificar la degradación a esa longitud.
- Capacidades multilingües: no documentadas en la información disponible.
- Sin visión ni MTP: el autor indica explícitamente que los modos visual y de predicción multipaso se omiten en esta build.

## Casos de uso

- Despliegue en estaciones de trabajo con 32 GB de RAM y una GPU de 16 GB: el fichero único de 26,09 GB con tabla Engram Q4_0 cabe en un equipo de gama alta de consumo, algo inviable con la build v9A que exige ~40 GB de RAM.
- Ejecución local en Macs Apple Silicon de 32 GB: el autor reporta 110,69 tok/s de decodificación en CLI con prompt corto y 101,85 tok/s en servidor HTTP en caliente sobre M5 Metal 4.
- Servidor de inferencia compatible con OpenAI: la validación del autor confirma los endpoints de chat, streaming, JSON con esquema, llamadas a herramientas y embeddings, además de dos slots concurrentes.
- Agentes con tool calling de varios pasos: el protocolo de herramientas pasa 6/6 entre casos en buffer y streaming sobre Metal 4, lo que permite integrarlo en flujos de agente locales.
- Investigación de cuantización selectiva: el repositorio incluye el registro de ensamblaje, el plan de tipos de 154 tensores y los checksums, por lo que sirve como material reproducible para estudiar el impacto de precisión mixta en modelos MoE.
- Prototipado en llama.cpp: el autor verifica la carga y ejecución en la build b344b48 de llama.cpp, útil para quien no quiera instalar Xyntetik Runner.
- Evaluación de calidad frente al modelo original: el autor mide KL frente al profesor float32 y la compara con variantes como UD-IQ2_S, lo que permite usarlo como referencia en estudios de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad y velocidad frente a la build v9A:

| Métrica | Este modelo (Q4_0-PLE) | v9A (QX, 2 partes) | Diferencia / observación |
|---|---|---|---|
| KL media en código 32K con KV F16 | 0,05742 | No disponible | No cumple el objetivo del autor (≤0,05) |
| Top-1 con margen cualificado, 32K código | 96,94% (28.095/28.981) | No disponible | Objetivo del autor: ≥97% |
| KL respecto a BF16 en Chat | No disponible | Base | Empeora un 6,65%–8,69% respecto a v9A |
| KL respecto a BF16 en Raw y 32K | No disponible | Base | Empeora un 15,66%–18,79% respecto a v9A |
| KL frente a UD-IQ2_S, Chat F16 y FP4 | Más cerca que UD-IQ2_S (-0,20% y -0,25%) | No disponible | Ambas builds se comparan contra el término de referencia |
| Decodificación en GPU CUDA de 16 GB (640K FP4) | 85,20 tok/s | 67,04 tok/s | +27,1% |
| Decodificación CLI, M5 Metal 4, prompt corto | 110,69 tok/s | No disponible | Complementario al dato anterior |
| Decodificación servidor HTTP en caliente | 101,85 tok/s | No disponible | Complementario al dato anterior |
| Prefill servidor en caliente | 2.119,88 tok/s | No disponible | Complementario al dato anterior |
| Tamaño en disco | 26,09 GB, 1 fichero | 37,08 GB, 2 ficheros | -10,99 GB (-29,6%) |
| Tabla Engram del host | 11,52 GB (Q4_0) | 21,77 GB (Q8_0) | -10,25 GB |
| Pesos en GPU | 14,16 GB | 15,31 GB | 40/40 capas cargadas en ambos casos |
| Contexto FP4 probado en GPU de 16 GB | 640.000 tokens | 640.000 tokens | 40/40 capas en GPU |

## Requisitos de hardware

- VRAM estimada: 14,16 GB para los pesos en GPU (40 capas) más la caché KV; con KV en FP4 el autor mide capacidad de 640.000 tokens en una GPU de 16 GB. El resto del modelo (11,52 GB de tabla Engram Q4_0) reside en RAM del host.
- RAM del host: al menos 32 GB en el caso de escritorio con GPU de 16 GB y en Macs Apple Silicon de 32 GB.
- GPU verificadas por el autor: GeForce RTX 5060 Ti 16 GB sobre Linux x86-64 y Apple M5 con Metal 4.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (RTX 4060 Ti, 4070 Ti Super, 4080, 5060 Ti y similares) si se dispone de 32 GB de RAM del host.
- Despliegue: Xyntetik Runner 1.25.0 o superior (con la PR #1276, commit 265a288d, para la ruta Metal 4 qwen4_fast_graph de 40 capas); también llama.cpp (validado en la build b344b48). No hay información sobre vLLM, TGI ni Ollama.
- Rendimiento medido: 85,20 tok/s en CUDA 16 GB con 640K FP4; 110,69 tok/s en CLI y 101,85 tok/s en servidor HTTP en M5 Metal 4; prefill de 2.119,88 tok/s en servidor en caliente.
- Latencia de arranque y consumo de energía: no disponibles.

## Comparativa con modelos similares

| Modelo / build | Tamaño total | Fichero / formato | Licencia | Rendimiento y fidelidad | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Joakimpalm-Zen) | 26,09 GB (+11,52 GB tabla Engram) | GGUF monolítico, Q4_0-PLE/Q4_K/IQ3 | Apache-2.0 | KL 0,05742 en 32K código; 85,20 tok/s CUDA 16 GB | Hugging Face, 0 descargas |
| v9A del mismo autor | 37,08 GB en 2 partes | GGUF, IQ3 con tabla Engram Q8_0 | Apache-2.0 | Menor KL que esta build; 67,04 tok/s CUDA 16 GB | Hugging Face |
| v7U del mismo autor | No disponible en el extracto | GGUF, IQ2_S/IQ3 mixto | Apache-2.0 | No disponible | Hugging Face |
| Unsloth UD-IQ2_S | No disponible | GGUF | Depende del modelo base | Peor KL que esta build en Chat F16 (-0,20%) y FP4 (-0,25%) | No disponible |
| Qwen4-35B-A3B (modelo base) | 55,52 mil millones de parámetros en BF16 | Safetensors / GGUF por capas | Apache-2.0 | Referencia de calidad | Hugging Face |

## Limitaciones y advertencias

- Calidad por debajo de los objetivos del propio autor: KL media de 0,05742 frente al objetivo de ≤0,05 y top-1 con margen cualificado de 96,94% frente a ≥97%; no debe presentarse como una cuantización sin pérdida.
- Divergencia elevada en modo Raw y en código de 32K: el autor mide un aumento de KL del 15,66% al 18,79% frente a v9A en esos modos, por lo que no es adecuado para tareas sensibles a exactitud de formato o de código largo.
- La destilación aplicada a los expertos enrutados en v9A modificó el modelo base; los resultados no son comparables bit a bit con Qwen/Qwen4-35B-A3B.
- Sin visión ni MTP: cualquier caso de uso multimodal o de decodificación especulativa multipaso queda fuera.
- Sin idiomas declarados en los metadatos: el soporte multilingüe real no está verificado.
- Requiere hardware atípico: al menos 32 GB de RAM del host además de una GPU de 16 GB, o un Mac de 32 GB; por debajo de eso el modelo no cabe.
- Dependencia de herramientas específicas: la ruta optimizada de 40 capas en Metal 4 solo está en Xyntetik Runner 1.25.0+ con la PR #1276; fuera de esa ruta el rendimiento será menor.
- Modelo sin tracción: 0 descargas y 0 valoraciones; no hay evidencia independiente más allá de las pruebas del autor.
- Licencia Apache-2.0: permite uso comercial sin restricciones conocidas, pero no cubre los sesgos heredados del modelo base, no evaluados en la documentación disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (commit e45bb9529f2e6c3f4c2c91984926a3e1619f296d)
- Build v9A hermana: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-IQ3-640K-recovered-GGUF
- Repositorio de Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- PR #1276 del runner: https://github.com/Joakimpalm-Zen/xyntetik-runner/pull/1276
- Colección de investigación "Model Surgery and Scale Recovery": https://huggingface.co/collections/Joakimpalm-Zen/xyntetik-research-model-surgery-and-scale-recovery-6aa98bab0ecb9723f310c770
- Registro de ensamblaje y cuantización: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF/blob/main/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered.gguf.quant.json
- Plan de tipos de los 154 tensores: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF/blob/main/plan.json
- Checksums: https://huggingface.co/Joakimpalm-Zen/Qwen4-35B-A3B-Q4_0-PLE-Q4_K-IQ3-recovered-GGUF/blob/main/SHA256SUMS
- Resultados de la comunidad: https://github.com/Joakimpalm-Zen/xyntetik-runner/blob/main/docs/community-results.md
- Otros modelos del autor: https://huggingface.co/Joakimpalm-Zen
- Página del proyecto: https://xyntetik.com
