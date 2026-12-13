# naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad

## Resumen

DeepSeek-V4.1-Flash-1017-IQ4_NL-rad es una cuantización de 4 bits en formato `.rad` del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario naghs. No se trata de un modelo original, sino de una conversión de pesos pensada para ejecutarse en la versión estándar de Radiance 2.9.0, un motor de inferencia alternativo. El problema que resuelve es concreto: la release original de DeepSeek distribuye los expertos enrutados en MXFP4, un tipo que la arquitectura `deepseek41` de Radiance 2.9.0 rechaza, por lo que esta conversión recodifica esos pesos a `iq4_nl` y los densos a `q8_0` para que carguen en kernels estándar sin necesidad de forks.

El modelo base es un transformer de tipo Mixture-of-Experts con capacidades de razonamiento y un drafter especulativo DSpark, aunque la información disponible no detalla el número total de parámetros ni la longitud de contexto nativa. Esta versión cuantizada ocupa 434,65 GB repartidos en 9 partes, es solo texto (la torre de visión se ha eliminado) y está pensada para despliegues multi-GPU con gran cantidad de memoria de sistema.

Es relevante porque demuestra un patrón de despliegue viable para modelos MoE de gran tamaño en hardware de consumo profesional: 3 GPUs de 32 GB más 256 GB de RAM permiten servir el modelo a unos 29 tok/s en decodificación individual, con contexto probado de 64K tokens. La licencia MIT facilita su uso comercial, aunque la calidad de la cuantización no se ha medido formalmente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `deepseek41` en Radiance), con drafter especulativo DSpark y tabla Engram |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (probado; contextos mayores no testeados) |
| Tipos de cuantización | Expertos enrutados: `iq4_nl`; atención, expertos compartidos, `engram_kv`, `token_embd`, `output`: `q8_0`; tabla Engram: `iq4_nl`; normas, routers, indexer y lineales bf16 del drafter: f32/bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), dividido en 9 partes; 434.652.840.192 bytes en total |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1017 (revisión `08c8657f02291e11b6f6b63e0e16014f8e748518`) |
| Relación con el base | Cuantizado (no es un fine-tune) |
| Visión | No incluida (solo texto) |
| Drafter especulativo | Incluido (DSpark), no usado en las mediciones publicadas |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con expertos enrutados y expertos compartidos, más una tabla Engram (`per_layer_token_embd`) que actúa como memoria asociativa por capas y un drafter especulativo DSpark con bloques 40-42. La release original distribuye los expertos enrutados en MXFP4 y el resto de pesos en FP8 por bloques, lo que constituye una innovación de compresión nativa del lado de DeepSeek.

Esta conversión no entrena nada: recodifica los pesos con `rad-convert` de Radiance 2.9.0 (solo CPU, 2 h 24 min) usando una matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`) fusionada con las entradas `gate_up` mediante `scripts/imatrix_merge.py`. Las tablas Engram se generan con `scripts/engram_tables.py` y se reformatean con `engram_tables_2d.py`. El error de conversión medio relativo por peso es de aproximadamente 7,3e-2 para los expertos enrutados y 5,5e-3 para los pesos `q8_0`. Cabe subrayar que los expertos pasan de MXFP4 a `iq4_nl`, es decir, una recuantización de una fuente que ya era de 4 bits, no una copia sin pérdida. No hay datos publicados sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el modelo base está orientado a tareas de razonamiento, con modo de pensamiento activable mediante `enable_thinking: true` en la plantilla de chat.
- Generación de código: la matriz de importancia usada para la cuantización se grabó con prompts de código, lo que sugiere un sesgo hacia ese dominio, aunque no hay evaluación publicada.
- Decodificación especulativa: incluye el drafter DSpark, aunque en las mediciones publicadas se desactiva (`num-speculative-tokens: 0`).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Visión: no incluida en esta conversión (torre de visión eliminada con `--set vision_config.patch_size=0`).
- Audio: no disponible.

## Casos de uso

- Despliegue de un MoE de gran tamaño en hardware de gama profesional: con 3 GPUs de 32 GB y 256 GB de RAM se puede servir el modelo a 29 tok/s en decodificación individual, lo que permite montar un endpoint de inferencia privado sin depender de la nube.
- Procesamiento de documentos largos: con 64K tokens de contexto probado y prefill de unos 400 tok/s en prompts de 62K tokens, es adecuado para resumir o analizar contratos, informes o bases de código extensas.
- Generación de código en pipelines internos: la matriz de importancia grabada con prompts de código y el soporte de Radiance para servidor HTTP con API key permiten integrarlo en herramientas de revisión o autocompletado.
- Razonamiento asistido con modo de pensamiento: activando `enable_thinking` en la plantilla de chat se obtienen cadenas de razonamiento para tareas de análisis, aunque la calidad no está medida.
- Servicio multi-usuario de baja concurrencia: con `max-num-seqs: 8` el sistema alcanza 46,2 tok/s agregados, suficiente para un equipo pequeño con 8 conversaciones simultáneas.
- Investigación sobre cuantización: el repositorio incluye la receta (`deepseek41-iq4nl.recipe`), los scripts de conversión y el error de conversión medido, lo que lo convierte en material de referencia para estudiar el impacto de recuantizar expertos MXFP4 a `iq4_nl`.
- Experimentación con decodificación especulativa: el drafter DSpark está incluido aunque no se usó en las pruebas, por lo que sirve para evaluar el impacto del speculative decoding en este modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica explícitamente que la calidad no se ha medido y que no existe comparación de perplejidad frente a la release.

Los únicos datos medidos son de rendimiento de inferencia, con Radiance 2.9.0 sin modificar, 3 × AMD Radeon AI PRO R9700 (32 GB cada una), 256 GB DDR5-5600, tensor parallel 3 y peer-to-peer desactivado:

| Métrica | Carga 1 | Carga 2 |
|---|---|---|
| Decodificación, 1 chat | 29,03 tok/s | 29,15 tok/s |
| Decodificación, 8 chats (total) | 46,2 tok/s | 46,19 tok/s |
| Prefill, prompt de 17,8K tokens | 395,6 tok/s | no medido |
| Prefill, prompt de 62K tokens | 406,0 tok/s | no medido |
| Tiempo hasta servir | 64-95 s | no medido |

Ambas cargas produjeron salidas idénticas byte a byte con decodificación greedy. La decodificación está limitada por fallos de expertos sobre PCIe (cada tarjeta de atención retiene unos 1.350 de sus 7.040 capas de expertos en VRAM y unos 20 expertos por token se leen de RAM del sistema); el prefill está limitado por la RAM, ya que la tabla Engram de 103 GiB permanece en disco.

## Requisitos de hardware

- VRAM: 3 GPUs de 32 GB (96 GB en total). Cada tarjeta de atención retiene aproximadamente 1.350 de sus 7.040 capas de expertos en VRAM.
- Memoria de sistema: unos 226,5 GiB de memoria fijada (pinned), configurada con `host-pool-mib: 231929`. En una máquina de 256 GB hay que detener cualquier otro proceso que consuma RAM.
- Almacenamiento: 434,65 GB para el modelo dividido en 9 partes, más otros ~435 GB libres para unir las partes (se pueden borrar después).
- GPUs probadas: 3 × AMD Radeon AI PRO R9700 de 32 GB, dos en PCIe 5.0 x8 y una en PCIe 4.0 x4 a través del chipset, sin peer-to-peer.
- GPUs de NVIDIA (A100, H100, RTX 4090): no probadas en la información disponible.
- ¿Cabe en GPU de consumo? No en una sola; requiere 3 GPUs de 32 GB más 256 GB de RAM. Configuraciones con menos RAM o menos GPUs no han sido probadas.
- Despliegue: Radiance 2.9.0 compilado desde fuente, sin modificaciones. El fork BatchSeek es necesario para la variante `.rad` con MXFP4 nativo (`aselzer/DeepSeek-V4.1-Flash-1017-radiance`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 29 tok/s en decodificación individual, 46,2 tok/s con 8 conversaciones, ~400 tok/s de prefill, arranque de 64 a 95 s.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Calidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad | `.rad` (iq4_nl + q8_0) | 434,65 GB | 64K probado | No medida | MIT | Hugging Face |
| aselzer/DeepSeek-V4.1-Flash-1017-radiance | `.rad` con MXFP4 nativo | no disponible | no disponible | no disponible | no disponible | Hugging Face, requiere fork BatchSeek |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | GGUF | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | safetensors (MXFP4 + FP8) | no disponible | no disponible | no disponible | MIT | Hugging Face |

La información disponible no incluye datos de parámetros, contexto ni rendimiento de las alternativas, por lo que la comparación se limita al formato, el tamaño y la licencia. No se dispone de modelos de otra familia con los que comparar de forma rigurosa.

## Limitaciones y advertencias

- La calidad no se ha medido: no hay perplejidad ni benchmarks frente a la release original. El autor lo advierte explícitamente.
- Los expertos enrutados se recuantizan de MXFP4 a `iq4_nl`, con un error relativo medio de 7,3e-2 por peso. No es una copia sin pérdida y puede degradar la calidad de forma no cuantificada.
- Solo texto: la torre de visión se ha eliminado, por lo que no admite entradas de imagen.
- Contexto limitado a 64K tokens en las pruebas; contextos mayores requieren más memoria KV y no se han validado.
- Requisitos de hardware extremos: 3 GPUs de 32 GB más 256 GB de RAM, con casi toda la memoria del sistema reservada. No es viable en una sola GPU ni en equipos de consumo.
- Dependencia de un motor concreto: solo se ha probado con Radiance 2.9.0 compilado desde fuente y con una configuración específica que incluye `expert-profile` y `override-chat-template`; la configuración sin esas dos líneas no se ha probado.
- Rendimiento limitado por PCIe y RAM: la decodificación depende de los fallos de expertos sobre el bus y el prefill de la caché de la tabla Engram en disco.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe ni sobre sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- Restricciones de licencia: MIT, igual que el modelo base, lo que permite uso comercial, pero conviene revisar el archivo `LICENSE` copiado de la release de DeepSeek por si hubiera condiciones adicionales.
- El drafter especulativo está incluido pero no se usó en las mediciones, por lo que su impacto real en latencia y calidad no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ4_NL-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Variante `.rad` con MXFP4 nativo para el fork BatchSeek: https://huggingface.co/aselzer/DeepSeek-V4.1-Flash-1017-radiance
- Matriz de importancia y GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
