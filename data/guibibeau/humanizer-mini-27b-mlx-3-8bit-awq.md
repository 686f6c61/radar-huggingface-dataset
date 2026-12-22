# guibibeau/humanizer-mini-27b-MLX-3.8bit-AWQ

## Resumen

Humanizer Mini 27B (MLX 3.8-bit AWQ) es una cuantizacion mixta en precision AWQ de 12,03 GiB (3,835 bits por peso) del modelo ecogpt/humanizer-mini-27b-MLX-8bit, que a su vez es un destilado de ecogpt/humanizer-v195b sobre Qwen/Qwen3.5-27B. El modelo esta especializado en reescritura de texto para que suene a escritura humana natural, preservando hechos, nombres propios, cifras, citas y estructura del borrador original. Lo publica el usuario guibibeau, autor del runtime companion helium-humanizer-m5.

La relevancia de esta ficha radica en que es una cuantizacion agresiva pero calibrada: reduce el peso en disco de 26,64 GiB a 12,03 GiB y el pico de GPU de 27,17 GiB a 12,75 GiB, de modo que el modelo cabe en Macs de 24 GB o mas, con una perdida medida de fidelidad frente al 8-bit de KL 0,0305 y un acuerdo top-1 del 92,4 %. La arquitectura subyacente es Qwen3.5-27B, con 64 capas de las cuales 48 son GatedDeltaNet de estado fijo y el resto atencion completa, lo que mantiene el KV cache en solo 64 KiB por token.

El modelo esta pensado para Apple Silicon (MLX) y para un caso de uso muy concreto: humanizar borradores en ingles manteniendo la voz, el registro y todos los datos verificables. Su licencia es la Mistral AI Research License (MRL-0.1), restringida a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5-27B: 64 capas, 48 GatedDeltaNet de estado fijo + 16 de atencion completa |
| Parametros totales | 27B (heredados del modelo base Qwen/Qwen3.5-27B; el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; el KV cache se documenta a 2k y 8k tokens |
| Tipos de cuantizacion | AWQ mixta: 3-bit g128 (MLPs L01-L51), 4-bit g128 (MLPs L52-L62, GatedDeltaNet y atencion completa), 4-bit g64 (embed_tokens, lm_head), 6-bit g64 (capas borde L00 y L63), 8-bit g64 (in_proj_a, in_proj_b). Media 3,835 bpw |
| Idiomas soportados | Ingles (en) |
| Licencia | Mistral AI Research License (MRL-0.1), solo investigacion no comercial |
| Formato de pesos | MLX safetensors (12,03 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura hibrida: de sus 64 capas, 48 son GatedDeltaNet, un mecanismo de atencion lineal con estado recurrente fijo, y el resto son capas de atencion completa clasica. Esta combinacion reduce drasticamente el coste de memoria del KV cache (64 KiB por token, es decir, 128 MiB a 2k de contexto y 512 MiB a 8k) frente a un transformer de atencion completa equivalente. Sobre esa base, EcoGPT destilo el comportamiento de humanizer-v195b para especializar el modelo en reescritura con voz humana.

La cuantizacion de esta ficha aplica suavizado AWQ con conciencia de activaciones (alpha=0,5, calibrado sobre 20 borradores en ingles disjuntos y plegado sin perdida en los pesos de RMSNorm y up_proj) y asigna bits por sensibilidad de capa: 3-bit a los MLPs intermedios, 4-bit al resto de MLPs y proyecciones de atencion, 6-bit a las capas borde L00 y L63 (donde se concentran outliers) y 8-bit a las proyecciones decay/beta de GatedDeltaNet. El runtime companion helium-humanizer-m5 anade kernels Metal 4 fusionados para GatedDeltaNet y atencion completa, cache de prefijo precalentada y decodificacion especulativa por busqueda de prefijo sin perdida.

## Capacidades

- Reescritura de texto para que suene a escritura humana natural, manteniendo voz, registro y punto de vista.
- Preservacion estricta de hechos, nombres propios, numeros, fechas, citas directas, URLs, marcadores y cabeceras de seccion.
- Mantenimiento de estructura de parrafos y de listas numeradas o con vinetas.
- Control de longitud: tiende a mantener la extension cercana al original.
- Generacion de texto en ingles; no se documenta soporte multilingue.
- Inferencia en Apple Silicon via MLX (mlx-lm) y via el runtime Metal 4 companion.
- Decodificacion especulativa por prompt-lookup en el runtime companion.
- Servidor HTTP compatible con OpenAI incluido en el runtime companion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Humanizacion de borradores en ingles: el modelo reescribe un texto manteniendo todos los datos verificables, adecuado para equipos que quieren reducir el tono artificial de textos generados sin alterar contenido factual.
- Reescritura de documentacion tecnica: preserva cabeceras, listas numeradas, placeholders y citas, por lo que puede aplicarse a manuales y guias manteniendo la estructura exacta.
- Edicion de notas de prensa y comunicados: conserva cifras, fechas y citas directas, lo que permite humanizar el estilo sin riesgo de modificar datos sensibles.
- Procesamiento local en Mac: con 12,03 GiB en disco y 12,75 GiB de pico, cabe en Macs de 24 GB o mas, util para flujos de escritura privados sin enviar borradores a la nube.
- Servicio HTTP interno de reescritura: el runtime companion expone un servidor compatible con OpenAI, integrable en pipelines editoriales internos.
- Evaluacion de investigacion sobre deteccion de texto IA: al ser una cuantizacion calibrada con metricas de KL y perplejidad frente al 8-bit, sirve como referencia reproducible en estudios de fidelidad de cuantizacion.
- Reescritura por lotes en CLI: el runtime incluye un CLI de un solo disparo con estadisticas, adecuado para procesar borradores en scripts.

## Benchmarks y rendimiento

Medido en Apple M5 Max (128 GB, 528 GB/s de ancho de banda) frente al modelo 8-bit de origen, sobre 6 segmentos reservados (484 tokens con teacher forcing):

| Modelo | Disco | Pico GPU RAM | Decodificacion (B=1, mediana [min, max]) | KL vs 8-bit | PPL ref | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Upstream 8-bit | 26,64 GiB | 27,17 GiB | 18,28 tok/s [17,76, 18,44] (carga 1,90) | 0,0005 | 1,5041 | 99,4 % |
| Esta cuantizacion + helium-humanizer-m5 | 12,03 GiB | 12,75 GiB (14,04 GiB pico servidor) | 33,81 tok/s [32,25, 35,02] (1,85x, carga 5,62) | 0,0305 | 1,5446 | 92,4 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las APIs de detectores de IA de terceros y ecogpt/dualdet-v3-9b no se volvieron a ejecutar sobre esta cuantizacion.

## Requisitos de hardware

- VRAM/RAM unificada: 12,2 GiB activos, 12,8 a 14,0 GiB de pico (14,04 GiB en modo servidor). Cabe comodamente en Macs de 24 GB o mas.
- GPU recomendadas: Apple Silicon con MLX; las mediciones se hicieron en Apple M5 Max de 128 GB. No se documenta soporte para GPU NVIDIA ni CUDA.
- Consumer GPU: el formato MLX esta orientado a Apple Silicon; no hay pesos GGUF ni CUDA publicados para esta ficha.
- Opciones de despliegue: mlx-lm (stock) o el runtime companion helium-humanizer-m5 (kernels Metal 4, cache de prefijo, decodificacion especulativa, servidor HTTP compatible con OpenAI y CLI).
- Latencia y throughput: 33,81 tok/s de mediana en decodificacion B=1 en M5 Max con el runtime companion; 18,28 tok/s con el 8-bit y mlx-lm.
- KV cache: 64 KiB por token (128 MiB a 2k de contexto, 512 MiB a 8k).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantizacion (3,8-bit AWQ) | 27B | No disponible | 33,81 tok/s, KL 0,0305 vs 8-bit, top-1 92,4 % | MRL-0.1 (no comercial) | Hugging Face, MLX |
| ecogpt/humanizer-mini-27b-MLX-8bit | 27B | No disponible | 18,28 tok/s, pico 27,17 GiB | MRL-0.1 (no comercial) | Hugging Face, MLX |
| Qwen/Qwen3.5-27B | 27B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Licencia MRL-0.1: uso exclusivamente de investigacion no comercial; el uso comercial requiere una licencia separada de Mistral AI.
- Solo ingles: el modelo no documenta soporte para otros idiomas.
- Es una cuantizacion de terceros, no una release oficial de Mistral AI ni de EcoGPT, y no cuenta con el aval de ninguna de las dos organizaciones.
- Perdida de fidelidad frente al 8-bit: KL 0,0305, perplejidad 1,5446 frente a 1,5041 y acuerdo top-1 del 92,4 %, lo que implica divergencias en aproximadamente el 7,6 % de los tokens.
- No se han re-ejecutado detectores de IA de terceros ni ecogpt/dualdet-v3-9b sobre esta cuantizacion, por lo que no hay evidencia publicada de su tasa de evasion de deteccion.
- Riesgo de alucinacion o de omitir detalles: aunque el prompt recomienda preservar hechos y cifras, no hay garantia formal de que no se altere contenido factual.
- Dependencia de Apple Silicon: el formato MLX y el runtime Metal 4 no son portables a CUDA sin conversion.
- El recuento de parametros del repo no esta verificado; el tamano de 27B se infiere del modelo base Qwen/Qwen3.5-27B.
- El modelo esta especializado en reescritura; no esta pensado como asistente general, de codigo ni de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/humanizer-mini-27b-MLX-3.8bit-AWQ
- Modelo 8-bit de origen: https://huggingface.co/ecogpt/humanizer-mini-27b-MLX-8bit
- Modelo destilado fuente: https://huggingface.co/ecogpt/humanizer-v195b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio del runtime companion: https://github.com/GuiBibeau/helium-humanizer-m5
- Script de recuantizacion: https://github.com/GuiBibeau/helium-humanizer-m5/blob/main/scripts/rework_weights.py
- EcoGPT: https://ecogpt.com
- Perfil del autor del modelo 8-bit: https://huggingface.co/karsten-ml
- Contacto de licencias Mistral AI: https://mistral.ai/contact/
