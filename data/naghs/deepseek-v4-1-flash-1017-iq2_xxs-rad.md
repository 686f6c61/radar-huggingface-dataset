# naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad

## Resumen

DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad es una cuantización de 2 bits del modelo DeepSeek-V4.1-Flash-1017 de DeepSeek, publicada por el usuario naghs en formato `.rad` para el motor de inferencia Radiance. Se trata de una conversión comunitaria, no oficial, que reduce el peso del modelo hasta los 258,56 GiB mediante cuantización `iq2_xxs` (aproximadamente 2,06 bits por peso) de los expertos enrutados, partiendo del formato MXFP4 original. El objetivo es hacer viable el despliegue de un modelo de gran tamaño en hardware de gama alta para consumidores, concretamente en tres GPU de 32 GB con 256 GB de RAM de sistema.

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora un módulo de atención denominado Engram KV y un drafter especulativo DSpark. Esta versión cuantizada es solo de texto: el torre de visión no está incluida. El autor la publica como su build de uso diario, con métricas de rendimiento medidas en su propio hardware, aunque advierte explícitamente de que la calidad de la cuantización no ha sido evaluada mediante perplejidad ni benchmarks.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva sobre un modelo de frontera; por otro, sirve de referencia práctica sobre los requisitos reales de memoria, ancho de banda y configuración de despliegue para servir modelos MoE de gran escala con expertos en streaming desde RAM del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención Engram KV y drafter especulativo DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (configurado con `max-model-len: 1048576`); probado con éxito con un prompt de 196K tokens |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados, ~2,06 bits/peso), IQ4_NL (drafter y tabla Engram), Q6_K y Q5_K (atención), Q6_K y Q8_0 (expertos compartidos), f32/bf16 (normas, routers, compresores) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.rad` (Radiance), dividido en 6 partes; 277.623.079.168 bytes (258,56 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) que incorpora dos componentes singulares: una atención denominada Engram KV, con tablas de embeddings por capa (`per_layer_token_embd`), y un drafter especulativo DSpark en los bloques 40-42. La cuantización preserva estas estructuras: los expertos del drafter se cuantizan a `iq4_nl`, la tabla Engram también a `iq4_nl`, y las normas, routers, compresores y lineales del drafter se mantienen en f32 o bf16 sin cuantizar. La atención y los expertos compartidos usan `q6_K` o `q5_K`/`q8_0` según la capa, siguiendo la receta `deepseek41-ud-iq1s` de Radiance.

El proceso de conversión se realizó con `rad-convert` de Radiance 2.4.1 en CPU, con una duración de 3 horas y 10 minutos, sobre la revisión `08c8657f02291e11b6f6b63e0e16014f8e748518` del release oficial. Se empleó una matriz de importancia de Unsloth (`imatrix_unsloth.gguf_file`) con las entradas `gate_up` fusionadas añadidas por `imatrix_merge.py`. La receta sustituye cada regla `iq1_s` de los expertos enrutados por `iq2_xxs`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card de esta cuantización.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Modo de pensamiento activable mediante `enable_thinking` en los kwargs de la plantilla de chat.
- Decodificación especulativa opcional mediante el drafter DSpark incluido (aunque el autor no lo usa porque le resultó más lento en su configuración).
- Contexto extremadamente largo: hasta 1.048.576 tokens configurados, con una prueba correcta sobre un prompt de 196K tokens.
- Capacidad multilingüe: no disponible (no se especifica en la información).
- Capacidades de visión: no incluidas; esta build es solo de texto.
- Tool calling y function calling: no disponible (no se documenta explícitamente en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explícitamente).

## Casos de uso

- Procesamiento de documentos largos: el modelo admite prompts de hasta 1M de tokens y ha respondido correctamente a uno de 196K, lo que permite analizar libros completos, expedientes o bases de código extensas en una sola pasada sin fragmentación.
- Servicio de chat multiusuario en hardware de gama alta para consumidores: con 8 conversaciones simultáneas el autor midió 181,6 tok/s agregados en 3 GPU de 32 GB, lo que lo hace adecuado para prototipos de asistentes conversacionales con tráfico moderado.
- Investigación sobre cuantización extrema: sirve como caso de estudio reproducible de cuantización a ~2 bits de un MoE de frontera, con receta, matriz de importancia y comandos de conversión publicados.
- Generación de código en local: el autor registró un perfil de uso de expertos a partir de prompts de código (`expert-profile`), lo que sugiere un rendimiento razonable en tareas de programación, aunque sin benchmarks que lo confirmen.
- Despliegue con expertos en streaming: útil para equipos que quieran servir un modelo grande con VRAM limitada, usando 104 GiB de memoria del host fijada y tres GPU de 32 GB, con los expertos enrutados fluyendo desde RAM.
- Evaluación comparativa de motores de inferencia: la build incluye métricas de prefill (2.047 tok/s con 17,8K tokens) y decode que permiten comparar Radiance con otras alternativas sobre el mismo fichero.
- Experimentación con decodificación especulativa: el drafter DSpark está incluido y puede activarse, lo que permite medir su impacto en latencia frente a la configuración sin especulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, perplejidad) en la información disponible. El autor indica explícitamente que la calidad no ha sido medida. Sí se publican métricas de velocidad medidas en su hardware (3 x AMD Radeon AI PRO R9700 de 32 GB, 256 GB DDR5, tensor parallel 3, sin especulación):

| Metrica | Valor |
|---|---|
| Decode, una conversación (~3.000 tokens de respuesta) | 72,6 tok/s |
| Decode, 8 conversaciones simultáneas (~22.500 tokens en total) | 181,6 tok/s agregados |
| Prefill, prompt de 17,8K tokens | 2.047 tok/s |
| Prefill, prompt de 62K tokens | 1.943 tok/s |
| Radiance 2.9.0 stock, un chat | 63,6 tok/s |
| Radiance 2.9.0 stock, 8 chats | 155,9 tok/s agregados |

## Requisitos de hardware

- VRAM: tres GPU de 32 GB (96 GB en total), con reparto de expertos `140,140,104` entre rangos.
- Memoria del host: aproximadamente 104 GiB de memoria fijada (`host-pool-mib: 106496`) para el streaming de expertos enrutados; la tabla Engram permanece en disco.
- RAM del sistema: 256 GB DDR5 en la configuración del autor.
- GPU probadas: AMD Radeon AI PRO R9700 (32 GB). No se documentan pruebas con A100, H100 ni RTX 4090; por el tamaño del fichero (258,56 GiB) no cabe en una única GPU de consumo.
- Despliegue: motor Radiance 2.9.0 (o la build modificada del autor) con `tp: 3`, `placement: expert_tiered`, `weights-disk-tier: true`, `kv-cache-dtype: fp8` y `max-num-seqs: 8`.
- Almacenamiento: 278 GB libres para unir las 6 partes del fichero; se necesita espacio adicional temporal durante el join.
- Latencia y throughput: ver tabla de benchmarks; el autor señala que la especulación resultó más lenta en su configuración y la desactiva (`num-speculative-tokens: 0`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad (esta ficha) | no disponible | 1.048.576 | IQ2_XXS (~2,06 bits) | MIT | Hugging Face, formato `.rad` |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | no disponible | no disponible | MXFP4 original | MIT | Hugging Face, pesos oficiales |
| unsloth/DeepSeek-V4.1-Flash-1017-GGUF | no disponible | no disponible | GGUF (varias) | MIT (heredada) | Hugging Face, formato GGUF |

No se dispone de datos de rendimiento comparativo entre estas variantes; el autor no ha medido perplejidad ni benchmarks frente al release oficial.

## Limitaciones y advertencias

- La calidad de la cuantización no ha sido medida: no hay perplejidad ni comparación con benchmarks frente al modelo original. El riesgo de degradación en razonamiento y código es real y no cuantificado.
- Cuantización muy agresiva (~2,06 bits por peso en los expertos enrutados): puede producir respuestas menos precisas, mayor tasa de alucinación y errores en tareas de matemáticas o código.
- Solo texto: la torre de visión fue eliminada explícitamente (`--set vision_config.patch_size=0`); no admite entrada de imágenes.
- Requisitos de hardware elevados y poco convencionales: tres GPU de 32 GB más ~104 GiB de RAM fijada; no se ha probado con menos RAM ni con menos GPU.
- Dependencia de un motor específico: el formato `.rad` requiere Radiance; no es directamente compatible con llama.cpp, vLLM, TGI u Ollama.
- Configuración no validada en su totalidad: el autor advierte de que su configuración incluye líneas (`expert-profile`, `expert-stats`, `override-chat-template`) que no han sido probadas sin ellas.
- El drafter especulativo está incluido pero el autor no lo usa; su rendimiento en otros entornos no está documentado.
- Idiomas soportados no especificados: no se puede garantizar un comportamiento multilingüe homogéneo.
- Licencia MIT heredada del modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del release original de DeepSeek.
- Modelo comunitario sin descargas ni validación externa en el momento de la ficha (0 descargas, 0 likes), lo que implica ausencia de retroalimentación de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naghs/DeepSeek-V4.1-Flash-1017-IQ2_XXS-rad
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Cuantizaciones GGUF de Unsloth (fuente de la matriz de importancia): https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
