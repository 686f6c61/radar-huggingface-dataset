# minpeter/koasr-nano-450m

## Resumen

KoASR-Nano-450M (V4.0) es un modelo de reconocimiento automático del habla (ASR) de 456 millones de parámetros, especializado en coreano y con soporte multilingüe (coreano, inglés, japonés y chino). Lo desarrolla el usuario minpeter y deriva por ajuste fino del modelo CohereLabs/cohere-transcribe-2.0-nano. Su objetivo es ofrecer un ASR de calidad comercial con licencia Apache-2.0, entrenado exclusivamente con datos abiertos y libres de restricciones comerciales (sin AI Hub, sin CC-BY-NC y sin filtraciones de Google SVQ).

La propuesta diferencial del modelo es el control nativo de modo dual mediante etiquetas de prompt: permite alternar entre transcripción limpia (eliminación de muletillas y tartamudeos) y transcripción literal (verbatim), y entre salida con o sin puntuación. Además, incorpora una cabeza de alineación forzada a 10 ms reparada y pesos GGUF para inferencia en dispositivo.

Con menos de 500 millones de parámetros, el modelo compite con alternativas de 1,7B a 2,0B en tareas de limpieza de habla espontánea coreana, nombres propios no vistos y cambio de código coreano-inglés, manteniendo cero alucinaciones en silencio en el conjunto de evaluación Silence-290. Es relevante ahora porque demuestra que un modelo pequeño, comercialmente seguro y desplegable en hardware modesto puede igualar o superar a modelos cuatro veces mayores en tareas específicas de ASR coreano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder adaptado de Cohere Transcribe 2.0 Nano (ASR), con cabeza CTC de alineación forzada a 10 ms |
| Parámetros totales | 455.985.527 (456M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (503 MiB), BF16 (898 MiB) en GGUF; FP32 en la cabeza de alineación |
| Idiomas soportados | coreano, inglés, japonés, chino (metadatos); evaluación principal en coreano e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del ASR Cohere Transcribe 2.0 Nano, un transformer encoder-decoder de 456M parámetros. Se entrenó sobre 241,12 horas (93.094 enunciados descontaminados) de habla abierta comercialmente segura, mediante destilación multi-profesor con pesos abiertos autoalojados (CohereLabs/cohere-transcribe-2.0 como profesor principal). No se utilizaron datos de AI Hub, CC-BY-NC, Google SVQ ni APIs cerradas de terceros.

El entrenamiento incorpora varias innovaciones técnicas: GRPO anti-bucle con estandarización de grupo y detección verdadera (True Detached Group-Standardized Anti-Loop GRPO), fusión asimétrica en cuatro vías con conciencia de script (4-Way Asymmetric Script-Aware Merging) y destilación post-fusión de la cabeza de alineación a 10 ms en FP32. La cabeza CTC de alineación forzada se reparó corrigiendo la fila 8834 corrupta del modelo base (norma L2 de 505,85 a 120,57) sin deriva en la transcripción, preservando las 33/33 tensores de alineación en FP32.

## Capacidades

- Reconocimiento automático del habla en coreano e inglés, con soporte declarado también para japonés y chino.
- Control de modo dual mediante etiquetas de prompt: modo limpio (elimina muletillas y tartamudeos) y modo verbatim (preserva el habla literal).
- Control de puntuación: salida con puntuación o sin puntuación (etiquetas pnc/nopnc), con 0,0000% de filtración de puntuación en modo nopnc.
- Limpieza de habla espontánea: eliminación de muletillas y tartamudeos con 71,04% de eliminación y 98,63% de limpieza de subsecuencia 1:1 por LCS.
- Manejo de cambio de código coreano-inglés (code-switching).
- Reconocimiento de nombres propios coreanos no vistos en entrenamiento.
- Alineación forzada a nivel de palabra a 10 ms, útil para diffs de tachado a nivel de palabra.
- Cero alucinaciones en silencio (0/290) y cero filtraciones de caracteres CJK.
- Compatible con endpoints y con inferencia en C++ mediante transcribe.cpp y GGUF.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Dictado por voz en dispositivo: el modelo puede ejecutarse en C++ con pesos GGUF Q8_0 de 503 MiB y un pico de RAM de 505 MiB, lo que lo hace adecuado para aplicaciones de dictado en dispositivos con recursos limitados.
- Transcripción de reuniones y entrevistas en coreano: el modo limpio elimina muletillas y tartamudeos, produciendo actas más legibles sin intervención manual.
- Generación de subtítulos y transcripciones literales: el modo verbatim preserva el habla exacta del hablante, necesario para subtitulado, análisis lingüístico o documentación legal.
- Edición asistida con diff a nivel de palabra: la cabeza de alineación a 10 ms permite comparar la salida limpia y la literal y mostrar tachados a nivel de palabra en herramientas de edición.
- Atención al cliente y asistentes de voz en coreano: el modelo gestiona cambio de código coreano-inglés y nombres propios no vistos, frecuentes en conversaciones reales con usuarios.
- Transcripción de contenido multimedia multilingüe: con soporte declarado de coreano, inglés, japonés y chino, puede emplearse en pipelines de subtitulado para contenido asiático.
- Sistemas de transcripción comercial: la licencia Apache-2.0 y la ausencia de datos con restricciones comerciales permiten integrarlo en productos propietarios sin obligaciones adicionales.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con el mismo harness de preprocesado y puntuación (suppress_tokens = null). KoASR-Nano-450M V4 usa 0% AI Hub y 0% Google SVQ en entrenamiento o desarrollo.

| Modelo | Licencia | Params | TeamUNIVA 16k/8k (KoCER ↓) | SVQ-6520 zero-shot (CER ↓) | HiKE KO-EN (CER ↓) | KsponSpeech clean/other (KoCER ↓) | Gate 6B limpieza (KoCER ↓ / Rem ↑) | Gate 5B nombres (Recall ↑) | Silence-290 (alucinaciones ↓) |
|---|---|---|---|---|---|---|---|---|---|
| KoASR-Nano-450M V4 (clean/verbatim) | Apache-2.0 | 456M | 3,25% / 3,52% | 4,78% (0% SVQ) | 18,99% (17,13% nopnc) | 10,54% / 9,65% (verbatim); 11,74% / 10,70% (clean) | 11,78% (71,0% rem) | 69,58% | 0/290 |
| KoASR-Nano-450M V3.5 | Apache-2.0 | 456M | 3,17% / 3,57% | 3,13%† (80% SVQ train) | 16,52% | 10,44% / 9,77% | 13,79% (36,4% rem) | 61,67% | 0/290 |
| Cohere-Transcribe-Nano (base) | Apache-2.0 | 456M | 3,33% / 3,66% | 6,04% | 18,51% | 10,43% / 9,32% | 13,89% (35,3% rem) | 54,17% | 0/290 |
| Cohere-Transcribe-2.0 (profesor) | Apache-2.0 | 2,0B | 2,29% / 2,41% | 3,53% | 17,61% | 8,21% / 7,36% | 12,38% (32,6% rem) | 61,67% | 0/290 |
| TeamUNIVA/qwen3_asr_1.7b_ko | Apache-2.0 | 1,7B | 2,86% / 3,11% | 5,02% | 24,05% | 6,08% / 6,47% | 12,00% (24,5% rem) | 60,00% | 164/290 |
| Qwen/Qwen3-ASR-1.7B | Apache-2.0 | 1,7B | 3,35% / 3,66% | 5,97% | 28,59% | 8,67% / 8,57% | 12,80% (39,1% rem) | 62,50% | 90/290 |
| Qwen/Qwen3-ASR-0.6B | Apache-2.0 | 600M | 4,88% / 5,43% | 10,03% | 27,82% | no disponible | no disponible | 53,33% | 87/290 |
| openai/whisper-large-v3-turbo | MIT | 809M | 3,49% / 3,80% | 7,19% | 33,79% | 12,15% / 11,89% | 14,48% (69,3% rem) | 60,83% | 229/290 |
| seastar105/whisper-medium-ko-zeroth | Apache-2.0 | 769M | 4,40% / 4,91% | 10,71% | 83,40% | no disponible | no disponible | no disponible | no disponible |

† El dato de SVQ de V3.5 no es directamente comparable por haber usado SVQ en entrenamiento. Los datos de KsponSpeech para Qwen3-ASR-0.6B y whisper-medium-ko-zeroth no están completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en BF16 (pesos de 898 MiB) y unos 0,5 GB en Q8_0 (503 MiB). El pico de RAM del GGUF Q8_0 es de 505 MiB, frente a los 4.342 MiB de qwen3_asr_1.7b_ko-LiteRT INT8 (8,6 veces menos).
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM libre, como RTX 3060, RTX 4060 o superiores; también cabe en iGPU y en CPU.
- Cabe en GPU consumer: sí, con amplio margen; el tamaño del modelo permite ejecutarlo junto con otras cargas.
- Opciones de despliegue: transformers (safetensors), transcribe.cpp con GGUF (Q8_0 y BF16), y compatibilidad con endpoints. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Licencia | Contexto | SVQ-6520 (CER ↓) | Gate 6B limpieza (KoCER ↓) | Silence-290 (alucinaciones ↓) |
|---|---|---|---|---|---|---|
| KoASR-Nano-450M V4 | 456M | Apache-2.0 | no disponible | 4,78% | 11,78% | 0/290 |
| Cohere-Transcribe-Nano (base) | 456M | Apache-2.0 | no disponible | 6,04% | 13,89% | 0/290 |
| Qwen3-ASR-0.6B | 600M | Apache-2.0 | no disponible | 10,03% | no disponible | 87/290 |
| whisper-large-v3-turbo | 809M | MIT | no disponible | 7,19% | 14,48% | 229/290 |

Frente al modelo base Cohere-Transcribe-Nano, la V4 mejora la limpieza de habla espontánea (11,78% frente a 13,89%), el reconocimiento de nombres no vistos (69,58% frente a 54,17%) y el CER zero-shot en SVQ-6520 (4,78% frente a 6,04%), manteniendo cero alucinaciones en silencio. Frente a Qwen3-ASR-0.6B y whisper-large-v3-turbo, ofrece mejor CER en SVQ-6520 y un comportamiento mucho más robusto ante silencios (0 alucinaciones frente a 87 y 229 respectivamente).

## Limitaciones y advertencias

- El modelo está especializado en coreano; el rendimiento en inglés, japonés y chino no está cuantificado en la información disponible.
- Los benchmarks publicados por el autor no han sido verificados de forma independiente.
- El CER en cambio de código coreano-inglés (18,99% con puntuación) es superior al de algunos modelos mayores, como Cohere-Transcribe-2.0 (17,61%), lo que limita su uso en entornos con mucho code-switching.
- En KsponSpeech, el modelo profesor de 2,0B obtiene mejores resultados (8,21% / 7,36%) que la V4 (10,54% / 9,65% en verbatim), por lo que para transcripción pura sin limpieza un modelo mayor puede ser preferible.
- Riesgo de alucinación en condiciones distintas a Silence-290 no cuantificado; los 0/290 se refieren a ese conjunto concreto.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor declara que el entrenamiento usa 0% AI Hub y 0% Google SVQ; conviene verificar la procedencia de los datos si se requiere cumplimiento estricto.
- El modelo se actualizó por última vez en diciembre de 2026 y cuenta con pocas descargas (27) y likes (3), por lo que la validación comunitaria es escasa.
- No se dispone de información sobre sesgos demográficos, acentos regionales o calidad en audio con ruido.

## Enlaces

- Hugging Face: https://huggingface.co/minpeter/koasr-nano-450m
- Pesos GGUF: https://huggingface.co/minpeter/koasr-nano-450m-gguf
- Checkpoint anterior v3.5: https://huggingface.co/minpeter/koasr-nano-450m/tree/v3.5
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite-6b1130d82680527dad7389bd
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Profesor de destilación: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio hex: https://github.com/anomalyco/hex
