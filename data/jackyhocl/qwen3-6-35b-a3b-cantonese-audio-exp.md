# JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp

## Resumen

Qwen3.6-35B-A3B-Cantonese-Audio-exp es un modelo experimental (proof of concept) publicado por JackyHoCL que adapta el modelo base Qwen/Qwen3.6-35B-A3B para aceptar audio en cantonés directamente a través del campo `input_audio` de la API de chat. El modelo es capaz de transcribir y comprender habla en cantonés, manteniendo el contexto conversacional, y responde en texto. No es una versión de producción: el propio autor lo posiciona como una validación de la ruta "audio directo a thinker".

La arquitectura es de tipo MoE (Mixture of Experts) con 35B parámetros totales y 3B activos, según el nombre del modelo, cuantizado en FP8. El bundle incluye un encoder de voz (AuT) y un "audio tail" entrenado, junto con los pesos del modelo base. El repositorio ocupa 72,5 GB e incluye 51 archivos, de los cuales 40 son shards de capas.

La relevancia actual radica en que demuestra que es posible dotar de comprensión de audio en un idioma de bajos recursos como el cantonés a un modelo MoE de 35B sin degradar significativamente el rendimiento en texto, aunque con regresiones medibles en tool calling y disciplina de rechazo. La versión actual (v5 thinker, restaurada el 2026-11-28) incorpora un pase de entrenamiento para rechazar ruido y silencio, evitando alucinaciones de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; incluye encoder de audio AuT y "audio tail" entrenado |
| Parametros totales | 35B (según nombre del modelo; no verificado) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos base en FP8) |
| Idiomas soportados | Cantonés (audio), inglés (audio), code-switching; texto: no disponible |
| Licencia | mitnc-1.0 (licencia "other", enlace: https://github.com/the-shop/mitnc) |
| Formato de pesos | safetensors (40 shards de capas + audio.safetensors + mtp.safetensors + outside.safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35B parámetros totales y 3B activos, cuantizado en FP8. Sobre esa base se añade un encoder de voz AuT (`audio.safetensors`) y un "audio tail" entrenado para procesar audio de entrada. El bundle conserva los 64.725 tensores del índice de pesos, incluyendo 1.560 tensores `mtp.*` y 333 tensores `model.visual.*` bit-idénticos al base FP8 original.

El entrenamiento de la versión v5 thinker consistió en un ajuste fino con LoRA en el lado de texto más 7 filas especiales de audio integradas en los pesos base. Se realizó un pase adicional de "no-speech rejection" para que el modelo permanezca en silencio ante ruido puro y silencio, en lugar de alucinar transcripciones. El autor documenta que una versión anterior (112501, retirada) fue descartada porque, aunque mejoraba GPQA Diamond (56,1 % vs 49,5 %), degradaba HumanEval (82,9 % vs 95,7 %) y rompía la disciplina de rechazo (50 % en Restraint & Refusal). El experimento de reconstrucción limpia del 2026-11-27 confirmó que esa dirección de datos no aportaba conocimiento (GPQA +5,6 pt, McNemar p = 0,11) y causaba una regresión significativa en código (HumanEval 144 vs 157, McNemar p = 0,0024).

No se dispone de información sobre el número total de tokens de entrenamiento ni la composición completa del dataset, salvo que el mix de la versión retirada contenía un 69 % de filas de código con soluciones de programación competitiva (941 de 1.749 sin `def`).

## Capacidades

- Transcripción de audio en cantonés (ASR) con 2,27 % CER macro en 20 clips no vistos de Common Voice (16/20 exactos a nivel de carácter).
- Comprensión de audio en inglés (LibriSpeech, 4,93 % WER) y code-switching (16,64 % CER).
- Rechazo de ruido y silencio: 199/200 rechazos en ruido puro y 50/50 en silencio.
- Generación de texto y razonamiento (GPQA Diamond 49,5 % en zero-shot CoT, greedy, modo directo).
- Generación de código (HumanEval 95,7 %, 157/164, greedy, modo directo).
- Tool calling / function calling (ToolEvalBench 82/100, frente a 88/100 del base).
- Conversación multi-turno con contexto de audio integrado mediante `input_audio` en la API de chat.
- Capacidades multilingües limitadas a cantonés e inglés en audio; texto en otros idiomas no verificado.
- Modo "thinker" (etiquetas think) para razonamiento; el modelo base incluye pesos MTP (multi-token prediction) y visuales, aunque no se documenta uso de visión en esta ficha.

## Casos de uso

- Transcripción de audio en cantonés para atención al cliente: el modelo puede recibir `input_audio` directamente y transcribir conversaciones de clientes en cantonés con un CER del 2,27 % en clips limpios, integrándose en un pipeline de chat multi-turno.
- Subtitulado y transcripción de sesiones legislativas: el autor reporta 12,60/13,85 % CER en 800 clips reales de consejo legislativo, con recall de nombres propios del 62-68 %, útil para archivado y búsqueda de actas.
- Asistente de voz para hablantes de cantonés: al aceptar audio nativo en la API de chat, permite construir interfaces conversacionales sin un ASR separado, manteniendo el contexto de la conversación.
- Filtrado de ruido en grabaciones: el pase de no-speech rejection (199/200 en ruido puro) permite descartar segmentos sin habla en pipelines de grabación automática.
- Evaluación de robustez acústica: con CER medido a distintos SNR (−3 dB: 39,3 %; 0 dB: 25,4 %; +5 dB: 19,4 %; +10 dB: 12,0 %), sirve para caracterizar el rendimiento en entornos ruidosos antes de desplegar.
- Generación de código asistida en cantonés: aunque el modelo tiene capacidad de código (HumanEval 95,7 %), su uso en producción está limitado por la regresión en tool calling; es adecuado para prototipos y experimentación.
- Investigación en adaptación de audio a modelos MoE: el bundle documenta el proceso de entrenamiento y las regresiones observadas, siendo útil como referencia para experimentos de fine-tuning multimodal en idiomas de bajos recursos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Cantonese ASR (20 clips Common Voice, `input_audio`) | 2,27 % CER macro; 16/20 exactos | Held-out real |
| Cantonese ASR (cv22, 300 clips) | 7,60 % CER | Held-out |
| English ASR (LibriSpeech, 300 clips) | 4,93 % WER | Held-out |
| Code-switched ASR (300 clips) | 16,64 % CER | Held-out |
| Consejo legislativo cantonés (800 clips, val/test) | 12,60 / 13,85 % CER hablado; recall nombres propios 62,0 / 68,3 % | Held-out |
| No-speech rejection | Ruido puro 199/200; silencio 50/50 | — |
| CER bajo ruido aditivo (SNR −3/0/+5/+10 dB) | 39,3 / 25,4 / 19,4 / 12,0 % (referencia limpia 15,7 %) | — |
| GPQA Diamond (198 preguntas, zero-shot CoT, greedy, directo) | 49,5 % vs base 50,5 % | Sin regresión |
| ToolEvalBench (69 escenarios, seed 42) | 82/100 vs base 88/100 | Regresión de 6 puntos |
| HumanEval (164 tareas, greedy, directo) | 95,7 % (157/164) | — |
| Velocidad de decodificación | 46,7 tok/s, CUDA graphs activados; 8 peticiones paralelas, TTFT p50 0,49 s | En NVIDIA GB10, 121 GB memoria unificada |

El autor aclara que el GPQA del 49,5 % frente al 86 % de la model card del base se debe a protocolo (few-shot con thinking mode en la card vs zero-shot greedy directo con límite de 2.048 tokens en esta medición; 101 de 198 filas alcanzaron el límite también en el base).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 72,5 GB en FP8, por lo que se requiere al menos ~70-80 GB de memoria para cargar los pesos completos.
- GPU recomendadas: NVIDIA GB10 con 121 GB de memoria unificada (entorno de medición del autor); no se documentan otras GPU.
- ¿Cabe en GPU consumer? No disponible; con 72,5 GB en FP8 no cabe en GPU consumer típicas (24 GB) sin cuantización adicional no documentada.
- Opciones de despliegue: no se documentan explícitamente; la librería es `transformers` y el tag `endpoints_compatible` sugiere compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,7 tok/s de decodificación con CUDA graphs; TTFT p50 de 0,49 s con 8 peticiones paralelas en NVIDIA GB10.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Cantonese-Audio-exp (este) | 35B totales / 3B activos | no disponible | GPQA 49,5 %, HumanEval 95,7 %, ToolEvalBench 82/100, ASR cantonés 2,27 % CER | mitnc-1.0 | Hugging Face (177 descargas) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | GPQA 50,5 %, ToolEvalBench 88/100 | no disponible | Hugging Face |
| Versión retirada 112501 (archive-112501) | 35B totales / 3B activos | no disponible | GPQA 56,1 %, HumanEval 82,9 %, ToolEvalBench 85/100, ASR cantonés 2,27 % CER | mitnc-1.0 | Hugging Face (tag archive-112501) |

No se dispone de datos de otros modelos comparables de audio en cantonés en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental (proof of concept), no apto para producción según el propio autor.
- Regresión en tool calling: ToolEvalBench 82/100 frente a 88/100 del base.
- Regresión en disciplina de rechazo en la versión retirada (50 % en Restraint & Refusal); la v5 reporta 100 en Refusal y 92 en Safety, pero el autor advierte de no desplegar donde la corrección del rechazo sea crítica.
- Regresión en código documentada en la dirección de datos del mix (HumanEval 144 vs 157 en el experimento de reconstrucción, McNemar p = 0,0024).
- Riesgo de alucinación en transcripción bajo ruido: CER del 39,3 % a SNR −3 dB y 25,4 % a 0 dB.
- Limitación de idiomas: audio solo en cantonés e inglés (y code-switching); texto en otros idiomas no verificado.
- Licencia mitnc-1.0 (no MIT estándar); revisar términos en https://github.com/the-shop/mitnc antes de uso comercial.
- El recuento de parámetros no está verificado; el tamaño de pesos no debe inferirse del recuento.
- La versión 112501 está retirada y su receta de entrenamiento no es reconstruible; solo disponible en el tag archive-112501 para investigación.
- El rendimiento medido corresponde a un entorno concreto (NVIDIA GB10, 121 GB); no se garantiza en otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Licencia mitnc-1.0: https://github.com/the-shop/mitnc
- Tag de versión retirada: https://huggingface.co/JackyHoCL/Qwen3.6-35B-A3B-Cantonese-Audio-exp/tree/archive-112501
