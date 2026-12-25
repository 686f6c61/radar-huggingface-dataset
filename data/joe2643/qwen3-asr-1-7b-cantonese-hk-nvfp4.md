# joe2643/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4

## Resumen

Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 es una cuantización de peso a 4 bits (esquema NVFP4A16) del modelo de reconocimiento automático del habla Qwen3-ASR-1.7B-Cantonese-HK, un ajuste fino de Qwen3-ASR-1.7B orientado a cantonés de Hong Kong con mezcla de inglés (code-switching) y salida en chino tradicional de Hong Kong. Lo publica el usuario de Hugging Face joe2643 bajo el proyecto Koelony, con licencia Apache 2.0.

El modelo resuelve la transcripción de voz a texto en un dominio lingüístico poco cubierto por los sistemas ASR generalistas: cantonés coloquial de Hong Kong con inserción frecuente de términos en inglés. La variante NVFP4 reduce el tamaño de los pesos de 4,08 GB (BF16) a 2,05 GB y acelera la inferencia en vLLM sobre GPUs Ada y Ampere mediante el kernel Marlin, a cambio de una pérdida moderada de precisión (CER de 4,49 % frente a 3,96 % en FLEURS `yue_hant_hk`).

Es relevante ahora porque demuestra que un modelo ASR de 1,7B parámetros puede ejecutarse en GPUs de consumo con cuantización FP4 de peso y porque alimenta una aplicación real: Munia, un teclado de voz de código abierto para macOS y Windows. La cuantización se ha realizado con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0, sin datos de calibración (data-free).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3-ASR, con codificador de audio (`thinker.audio_tower.*`) y decodificador de texto (`thinker.model.layers.*`); familia `qwen3_asr` |
| Parametros totales | 1,7B (según la denominación del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso fija `max_model_len=4096` |
| Tipos de cuantizacion | NVFP4A16 (peso a 4 bits FP4 E2M1 con escala FP8 por cada 16 valores y escala global FP32; activaciones en 16 bits); repo etiquetado como 8-bit |
| Idiomas soportados | yue (cantonés), zh (chino), en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); existe variante GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-ASR-1.7B, adaptado a cantonés de Hong Kong coloquial con code-switching inglés y salida en chino tradicional de Hong Kong. La arquitectura es la propia de la familia Qwen3-ASR: un codificador de audio que procesa la señal de entrada y un decodificador de texto estilo transformer que genera la transcripción. En esta variante NVFP4 solo se cuantizan las capas `Linear` del decodificador de texto; el codificador de audio, los embeddings y el `lm_head` permanecen en BF16.

El proceso de cuantización se realizó sin datos de calibración (data-free) con `llm-compressor` 0.11.0 y `compressed-tensors` 0.16.0, siguiendo la misma receta que `UrocyonF/Qwen3-ASR-1.7B-NVFP4` para el modelo base. No se proporciona información sobre el cómputo total de aproximadamente 1,7B tokens ni sobre la composición exacta del conjunto de entrenamiento del ajuste fino, ni sobre si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) para cantonés de Hong Kong con inglés intercalado.
- Salida en chino tradicional de Hong Kong.
- Selección forzada de idioma en la transcripción (`language="Cantonese"` en el ejemplo de uso).
- Funcionamiento con lote de clips largos: el conjunto FLEURS `yue_hant_hk` (819 clips, 2,65 h de audio) se procesa en 8,4 s en una RTX 4090 con vLLM.
- Compatibilidad con vLLM mediante el paquete `qwen-asr[vllm]` 0.0.6.
- Compatibilidad con `llama.cpp` y Munia a través de la variante GGUF del mismo modelo.
- No se menciona soporte de tool calling, capacidades de agente, visión ni audio más allá de la propia transcripción ASR.

## Casos de uso

- Teclado de voz en escritorio: Munia, teclado de voz de código abierto para macOS y Windows, lo utiliza para dictado en tiempo real; el tamaño reducido de 2,05 GB lo hace viable en equipos de consumo.
- Subtitulado de vídeo de YouTube en cantonés: la evaluación del autor usa 279 clips conversacionales (1,75 h) precisamente de este origen, un escenario donde el modelo obtiene un CER del 12,52 %.
- Atención al cliente en Hong Kong: permite transcribir llamadas donde los clientes alternan cantonés e inglés, con salida en chino tradicional.
- Archivado de reuniones y entrevistas: el procesamiento por lotes a 8,4 s para 2,65 h de audio (equivalente a un factor superior a 1000×) facilita transcribir grandes volúmenes offline.
- Generación de datos para entrenamiento de otros modelos: transcripciones masivas en cantonés que sirvan como corpus etiquetado.
- Accesibilidad: conversión de voz a texto en aplicaciones de asistencia para hablantes de cantonés con salida en su variante ortográfica local.
- Sistemas de notas clínicas o legales: dictado con code-switching entre cantonés y terminología profesional en inglés.
- Integración en pipelines de transcripción ya basados en vLLM: el repositorio incluye `recipe.yaml` y es compatible con `compressed-tensors`, lo que simplifica el despliegue junto a otros modelos servidos por vLLM.

## Benchmarks y rendimiento

Datos publicados en la model card (RTX 4090, vLLM 0.14.0 mediante `qwen-asr[vllm]` 0.0.6, decodificación greedy, idioma forzado a cantonés; CER tras normalización con OpenCC t2s, normalización de números y eliminación de espacios):

| Modelo | FLEURS `yue_hant_hk` (819 clips) | Test conversacional YouTube HK (279 clips, 1,75 h) | Tiempo por lote FLEURS (2,65 h de audio) | p50 por clip |
|---|---:|---:|---:|---:|
| BF16 | 3,96 % | 11,40 % | 11,6 s | 0,22 s |
| FP8 | 4,05 % | 11,23 % | 41,8 s | 0,50 s |
| NVFP4A16 (este repo) | 4,49 % | 12,52 % | 8,4 s | 0,13 s |

El autor señala que esta variante es la opción de velocidad y tamaño, no la de precisión: pierde 0,5 puntos de CER en FLEURS y 1,1 puntos en cantonés conversacional (en torno a un 10–13 % relativo) frente a BF16, pero es aproximadamente 1,4× más rápida que BF16 en lote y 1,7× más rápida en clips sueltos en una RTX 4090, con la mitad de memoria de pesos. En RTX 4090, Ada y Ampere, sin núcleos tensores FP4, vLLM ejecuta el modelo con el kernel Marlin en modo weight-only y emite un aviso al respecto; estas cifras corresponden a esa ruta. El cómputo FP4 nativo requiere Blackwell (RTX 50, RTX PRO 6000, B200, DGX Spark).

## Requisitos de hardware

- Memoria de pesos: 2,05 GB en NVFP4A16, frente a 4,08 GB en BF16; el repositorio completo ocupa 2,1 GB.
- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo de uso configura `gpu_memory_utilization=0.5` y `max_model_len=4096`.
- GPU de referencia para los datos publicados: RTX 4090 (Ada).
- Cabe en GPU de consumo: sí, los datos se miden en una RTX 4090; no se publican cifras para otras GPU de consumo.
- Campo de ejecución óptimo: GPU Blackwell para FP4 nativo; Ada y Ampere recurren al kernel Marlin.
- Despliegue: vLLM mediante `qwen-asr[vllm]` 0.0.6; `llama.cpp` y Munia a través de la variante GGUF citada.
- Latencia y throughput medidos: 8,4 s para 2,65 h de audio por lotes y p50 de 0,13 s por clip en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parámetros | Peso | CER FLEURS `yue_hant_hk` | CER conversacional | Licencia |
|---|---|---:|---:|---:|---|
| Qwen3-ASR-1.7B-Cantonese-HK-NVFP4 (este) | 1,7B | 2,05 GB | 4,49 % | 12,52 % | Apache 2.0 |
| Qwen3-ASR-1.7B-Cantonese-HK (BF16) | 1,7B | 4,08 GB | 3,96 % | 11,40 % | Apache 2.0 |
| Qwen3-ASR-1.7B-Cantonese-HK (FP8) | 1,7B | No disponible | 4,05 % | 11,23 % | Apache 2.0 |
| Variante GGUF del mismo modelo | 1,7B | No disponible | No disponible | No disponible | Apache 2.0 |

No se dispone de datos sobre otros modelos ASR de cantonés con los que comparar.

## Limitaciones y advertencias

- Precisión inferior al BF16 y al FP8: pierde 0,5 puntos de CER en FLEURS y 1,1 puntos en cantonés conversacional, por lo que no es la opción adecuada cuando la precisión es prioritaria.
- En RTX 4090, Ada y Ampere vLLM ejecuta el modelo como FP4 weight-only mediante Marlin y advierte de ello; no se aprovecha el cómputo FP4 nativo.
- La cuantización es data-free; el autor indica que una versión calibrada que reduzca la brecha de precisión podría publicarse más adelante.
- Alcance idiomático limitado a yue, zh y en; no hay datos sobre su comportamiento en otras lenguas.
- No se proporciona información sobre sesgos, riesgo de alucinación en segmentos sin habla o ruido extremo, ni sobre restricciones de uso comercial más allá de la licencia Apache 2.0.
- El ejemplo de uso fija `max_model_len=4096` y `max_new_tokens=256`; la longitud de contexto real del modelo no se documenta.
- El recuento de parámetros del alcance de Hugging Face no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/joe2643/Qwen3-ASR-1.7B-Cantonese-HK-NVFP4
- Modelo base BF16: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK
- Variante GGUF: https://huggingface.co/koelony/Qwen3-ASR-1.7B-Cantonese-HK-GGUF
- Demo: https://demo.koelony.com
- Página del proyecto: https://koelony.com/asr/
- GitHub: https://github.com/koelony/qwen3-asr-cantonese-hk
- Munia (teclado de voz): https://koelony.com/munia/
- Web del autor: https://koelony.com
- Perfil de GitHub del autor: https://github.com/joe2643
- Perfil de Hugging Face del autor: https://huggingface.co/joe2643
- Apoyo al proyecto: https://buymeacoffee.com/joe2643
