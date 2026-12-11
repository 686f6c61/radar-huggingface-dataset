# GrillingWithJorge/Qwen4-35B-A3B-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-oQ4h-mtp es una cuantización de 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario GrillingWithJorge y orientada específicamente a Apple Silicon. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen (Alibaba), con entrada de imagen y texto, que en esta versión conserva la cabeza MTP (multi-token prediction) para decodificación especulativa. El resultado es un artefacto de 35,2 GB en formato MLX que permite ejecutar un modelo de aproximadamente 29.400 millones de parámetros reales en Macs con memoria unificada de 48 GB o más.

La relevancia de esta ficha es doble. Por un lado, documenta el estado del ecosistema de cuantización para Apple Silicon, con un formato propietario (`oQh`) que requiere una build específica de oMLX (0.8.6rc1) y que no es compatible con `mlx-lm` ni `mlx-vlm` estándar. Por otro, ofrece métricas de calidad (divergencia KL y perplejidad frente al base en bfloat16) y de velocidad (decode y prefill medidos en un M4 Pro) que permiten evaluar con rigor el coste real de la cuantización.

Es importante subrayar que se trata de un artefacto derivado, no de un modelo original: la licencia Apache 2.0 y las condiciones de uso heredan del modelo base, y las capacidades funcionales (razonamiento, visión, tool calling) son las del Qwen4-35B-A3B original, no las de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) del modelo base Qwen4-35B-A3B; cuantización MLX con rotación Walsh-Hadamard por bloques |
| Parametros totales | 29.384.309.395 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible en la información proporcionada (el sufijo A3B sugiere ~3B activos, pero no se confirma) |
| Longitud de contexto | Hasta 131.072 tokens (128k) según las pruebas de velocidad del autor; contexto máximo oficial del base no disponible |
| Tipos de cuantizacion | 4 bits (oQ level 4, enhanced, con rotación Hadamard); existe variante `oQ4e` en float16 y referencia GGUF UD-Q4_K_M de unsloth |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors en formato MLX (`oQh`, pesos rotados); requiere oMLX con soporte `oQh` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts y capacidad multimodal image-text-to-text. Esta versión no reentrena el modelo: aplica una cuantización de 4 bits con la herramienta oMLX 0.8.6rc1 mediante `quantize_oq_streaming`, con `oq_level=4`, `enhanced=True`, `hadamard=True`, `dtype="bfloat16"`, `preserve_mtp=True` e `imatrix_reuse_cache=True`. La rotación Walsh-Hadamard por bloques es la innovación técnica central del formato `oQh`: rota los pesos antes de cuantizar para reducir outliers y mejorar la fidelidad de la representación de 4 bits.

Se conservan las capas MTP (multi-token prediction) del modelo original, lo que habilita decodificación especulativa con el propio modelo como drafter (modo "Lightning MTP") o con un drafter externo DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`). También se mantiene la torre de visión, de ahí el pipeline `image-text-to-text`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Modo thinking: las pruebas de velocidad y las recomendaciones de muestreo del autor asumen `thinking on`, lo que implica soporte de etiquetas think para razonamiento extendido.
- Decodificación especulativa: cabeza MTP integrada y compatibilidad con drafter DFlash2 para acelerar la generación.
- Procesamiento de contexto largo: validado hasta 128k tokens en las pruebas de prefill y decode.
- Capacidades del modelo base (código, matemáticas, tool calling, agentes): no se detallan en la información proporcionada; deben consultarse en la model card de Qwen/Qwen4-35B-A3B.
- Capacidades multilingües: no disponibles en la documentación de esta cuantización.

## Casos de uso

- Inferencia local en Mac de gama alta: un M4 Pro con 48 GB puede servir el modelo con 22 GiB de pico a 1k de prompt y 26,6 GiB a 128k, lo que permite trabajar con un MoE multimodal de ~29B reales en hardware de consumo Apple.
- Asistencia sobre documentos largos con imágenes: gracias al contexto de 128k y a la entrada de visión, se puede procesar un informe escaneado o un PDF extenso y hacer preguntas multi-turno sobre su contenido.
- Desarrollo asistido por IA en local: el modelo puede integrarse en editores o terminales mediante oMLX, manteniendo los datos en la máquina y aprovechando la decodificación especulativa para reducir latencia percibida.
- Prototipado de agentes multimodales: la combinación de visión, contexto largo y modo thinking permite construir pipelines de razonamiento multi-paso sobre capturas, diagramas o interfaces.
- Evaluación de cuantizaciones: las métricas KL y de perplejidad publicadas convierten este artefacto en una referencia útil para comparar el impacto de distintos esquemas de 4 bits (oQ4h frente a oQ4e y GGUF UD-Q4_K_M).
- Investigación en decodificación especulativa: la comparativa MTP frente a DFlash2 a distintas longitudes de prompt (de 1k a 128k) sirve para estudiar el equilibrio entre velocidad y memoria en Apple Silicon.
- Procesamiento por lotes en estación de trabajo Mac: el prefill sostenido de 765-858 tokens/s permite ingerir prompts largos de forma razonable en flujos offline.

## Benchmarks y rendimiento

Calidad frente al base en bfloat16 (wikitext-2 test, 256 ventanas de 512 tokens, 130.816 tokens evaluados):

| Modelo | KL media | KL p99 | Coincidencia top-1 con bf16 | Perplejidad | Cambio vs bf16 |
|---|---:|---:|---:|---:|---:|
| Base bf16 | 0 | 0 | 100% | 9,280 | — |
| oQ4e-mtp | 0,0637 | 0,755 | 89,06% | 9,298 | +0,19% |
| oQ4h-mtp | 0,0599 | 0,707 | 89,48% | 9,303 | +0,25% |
| GGUF UD-Q4_K_M (referencia, llama.cpp) | 0,0471 | 0,566 | 90,47% | 9,290 | +0,11% |

Velocidad en Apple M4 Pro (20 núcleos GPU, 48 GB), macOS 27.2.1, oMLX 0.8.6rc1, 128 tokens generados:

| Prompt | Decode MTP (tok/s) | Decode DFlash2 (tok/s) | Prefill MTP (tok/s) | Prefill DFlash2 (tok/s) |
|---|---:|---:|---:|---:|
| 1k | 75,5 | 69,3 | 654 | 669 |
| 4k | 71,9 | 63,8 | 790 | 819 |
| 8k | 89,6 | 87,2 | 825 | 858 |
| 16k | 98,9 | 88,7 | 811 | 844 |
| 32k | 89,7 | 84,3 | 784 | 811 |
| 64k | 70,7 | 71,1 | 780 | 808 |
| 128k | 61,4 | 75,7 | 765 | 799 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: 22 GiB de pico con prompt de 1k y 26,6 GiB con 128k usando MTP; el drafter DFlash2 añade unos 0,9 GiB a 128k. El repo ocupa 35,2 GB en disco.
- Chips compatibles: exclusivamente Apple Silicon de M3 en adelante por el uso de bfloat16; en M1 y M2 hay que usar la variante float16 `Qwen4-35B-A3B-oQ4e-fp16-mtp`.
- Memoria recomendada: Mac de 48 GB o más; con PLE en memoria, los prompts de 16k o más superan el límite por defecto de Metal, por lo que se recomienda mantener `qwen4_ple_ssd_offload` activado.
- Despliegue: requiere oMLX 0.8.6rc1 o superior con soporte del formato `oQh`; no funciona con `mlx-lm` ni `mlx-vlm` estándar. En Python hay que llamar a `omlx.oqh.loading.install_load_hook()` antes de cargar y pasar `trust_remote_code=True`.
- Latencia: time to first token de unos 170 s con MTP y 163 s con DFlash2 a 128k de prompt.
- Ajustes recomendados: MTP activado hasta 16k de prompt; DFlash2 activado a partir de 32k con MTP desactivado; muestreo con temperature 1.0, top_p 0.95, top_k 20 y thinking on.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4h-mtp (este) | ~29,4B reales | 128k probado | 4 bits oQh + Hadamard | Apache 2.0 | Apple Silicon (oMLX) |
| Qwen4-35B-A3B-oQ4e-fp16-mtp | ~29,4B reales | 128k probado | 4 bits oQ4e, float16 | Apache 2.0 | Apple Silicon M1/M2 (oMLX) |
| GGUF UD-Q4_K_M de unsloth | ~29,4B reales | No disponible | 4 bits K-quant | Apache 2.0 | llama.cpp multiplataforma |
| Qwen/Qwen4-35B-A3B (base) | ~29,4B reales | No disponible | bf16 | Apache 2.0 | GPU y Apple Silicon |

La comparativa de calidad favorece al GGUF UD-Q4_K_M en KL media (0,0471 frente a 0,0599) y coincidencia top-1 (90,47% frente a 89,48%), aunque a costa de una perplejidad ligeramente superior (9,290 frente a 9,303). Las diferencias son pequeñas pero consistentes en las tres métricas.

## Limitaciones y advertencias

- Formato no estándar: los pesos están rotados y solo los carga oMLX con soporte `oQh`; cualquier otro runtime fallará.
- Dependencia de código remoto: al igual que el modelo base, exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Restricción de hardware: no funciona en M1 ni M2 por el uso de bfloat16; hay que recurrir a la variante float16.
- Memoria: con 48 GB y PLE en memoria, los prompts de 16k o más superan el límite de Metal; es necesario el offload a SSD.
- Pérdida de calidad medible: KL media de 0,0599 y coincidencia top-1 del 89,48% frente al base, con un 10,5% de posiciones donde el token más probable difiere.
- Sin datos de sesgos, alucinación ni cobertura idiomática en la documentación de esta cuantización; deben evaluarse sobre el modelo base.
- Sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K) en la información disponible.
- TurboQuant KV no tiene efecto en Qwen4 con oMLX 0.8.6rc1: la caché KV permanece a precisión completa, lo que limita el ahorro de memoria.
- Advertencia de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos completos del modelo base Qwen/Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante float16 para M1/M2: https://huggingface.co/GrillingWithJorge/Qwen4-35B-A3B-oQ4e-fp16-mtp
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
