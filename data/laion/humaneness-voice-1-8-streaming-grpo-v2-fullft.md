# laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v2 Full-FT es un modelo experimental de texto a voz (TTS) de 4,13 mil millones de parámetros desarrollado por LAION. Su característica principal es la capacidad de streaming bidireccional: acepta fragmentos de texto de entrada (entre una y seis palabras o cláusulas cortas) mientras emite audio expresivo a 48 kHz en tiempo real dentro de una única caché KV, con un tiempo hasta el primer byte (TTFB) de aproximadamente 65 ms en H100 y 102 ms en RTX 3090.

El modelo se ha entrenado mediante ajuste fino completo (full fine-tuning) con GRPO (Group Relative Policy Optimization) en línea sobre cinco idiomas (inglés, alemán, francés, español y neerlandés) y 40 categorías emocionales, optimizando una recompensa compuesta que combina genuinidad, coincidencia de emoción con el prompt e identidad del hablante. Es relevante ahora porque elimina la espera típica de los modelos TTS expresivos, que requieren que un LLM termine una frase completa antes de generar el primer milisegundo de audio.

Incluye clonación de voz zero-shot, indicaciones de interpretación en línea como `(soft shaky whisper)`, vocalizaciones como `(warm amused chuckle)`, pausas explícitas `[0.40 seconds pause]` y búsqueda opcional en tiempo real (Chorus Search, K=3). La model card lo etiqueta explícitamente como experimental y research-preview, con licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | moss_tts_local (según el tag del Hub), con decodificador de audio de 48 kHz MOSS-Audio-Tokenizer-v2; no se detalla la arquitectura interna exacta |
| Parámetros totales | 4.129.990.144 (4,13 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la caché KV es continua por streaming; no se publica un número de tokens) |
| Tipos de cuantización | no disponible (los pesos publicados son BF16 standalone) |
| Idiomas soportados | inglés, alemán, francés, español, neerlandés |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 8,3 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre la familia MOSS TTS (tag `moss_tts_local`) y requiere el tokenizador/decodificador de audio `OpenMOSS-Team/MOSS-Audio-Tokenizer-v2` para la síntesis a 48 kHz. La innovación central es el streaming simultáneo de entrada y salida: el texto se introduce en fragmentos de una a seis palabras o cláusulas cortas mientras el modelo emite audio dentro de una caché KV continua, lo que reduce el TTFB a unos 65 ms en H100 y unos 102 ms en RTX 3090. También admite el modo "Reference-as-Prior-Stream-History", en el que la referencia de voz se incorpora como historial previo de la caché en lugar de como `VOICE_REF` tradicional.

El entrenamiento es una cadena progresiva: parte de `Humaneness-Voice-Large-1.7-GP-DPO-6k`, pasa por adaptadores DoRA con r=128 (2k pasos), fine-tuning completo (2k), full-FT Tier-S (5,1k), GRPO v1 centrado en WER y termina en este GRPO v2 Full-FT. La fase v2 aplica refuerzo por GRPO en los cinco idiomas y 40 categorías emocionales, con una recompensa compuesta y multiplicativa normalizada por Z que pondera genuinidad (EARS Humaneness y VoiceCLAP), coincidencia emoción/prompt (VoiceCLAP y EARS-40) e identidad del hablante (EARS 250-d ID y 128-d Timbre), multiplicada por el inverso del WER.

## Capacidades

- Síntesis de voz en streaming simultáneo: entrada de texto en fragmentos y salida de audio a 48 kHz dentro de una misma caché KV.
- Baja latencia: TTFB de aproximadamente 65 ms en H100 y 102 ms en RTX 3090.
- Clonación de voz zero-shot mediante referencia de voz (`VOICE_REF`) o modo Reference-as-Prior-Stream-History.
- Control de emoción e interpretación con indicaciones en línea, como `(soft shaky whisper)` y 40 categorías emocionales.
- Vocalizaciones y efectos vocales no verbales, como `(warm amused chuckle)`.
- Control de pausas explícitas mediante marcas como `[0.40 seconds pause]`.
- Búsqueda de coro opcional (Chorus Search, K=3) para mejorar la genuinidad y la coincidencia emocional.
- Multilingüismo en inglés, alemán, francés, español y neerlandés.
- Despliegue en modo experimental con scripts de inferencia propios (`stream_infer.py` y `inference_code/chorus_search_infer.py`).

## Casos de uso

- Atención al cliente en tiempo real: el modelo recibe el texto del agente o del LLM en fragmentos de una a seis palabras y emite voz mientras se sigue generando, con TTFB de ~65 ms en H100, lo que permite conversaciones telefónicas naturales sin pausas artificiales.
- Agentes de voz interactivos: la combinación de streaming simultáneo y clonación zero-shot permite que un asistente mantenga una voz consistente (similitud de hablante de 0,83 en modo Ref-as-History sin `VOICE_REF`) mientras responde a turnos cortos.
- Audiolibros y narración expresiva: las 40 categorías emocionales y las pausas explícitas `[0.40 seconds pause]` permiten interpretar diálogos con cambios de emoción (Z de emoción de +4,38 en el modo Chorus) y vocalizaciones como risas o suspiros.
- Doblaje y localización: el soporte de cinco idiomas (EN, DE, FR, ES, NL) con clonación de voz permite localizar contenido manteniendo la identidad del hablante original.
- Personajes y actuación de voz en videojuegos: las indicaciones en línea de interpretación y las vocalizaciones no verbales permiten generar tomas expresivas sin volver a entrenar el modelo por personaje.
- Locución publicitaria: con Chorus Search (K=3) que alcanza 1,09× tiempo real en una sola RTX 3090, se pueden generar varias candidatas por fragmento y seleccionar la de mayor genuinidad (VoiceCLAP Gen 1,896, +81 % frente a GRPO v1).
- Accesibilidad y lectura de pantalla: la baja latencia y el streaming permiten leer contenido de forma casi inmediata, lo que es crítico para usuarios de lectores de pantalla o interfaces de voz.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un benchmark de 31 clips (10 clips multilingües de micro-fragmentos con hablantes no vistos en EN/DE/FR/ES/NL y 21 clips expresivos en DE/EN con 7 emociones), con CFG=2.0 y semilla 20261223, evaluados con `openai/whisper-large-v3-turbo`, Humaneness EARS-Medium y VoiceCLAP-Commercial:

| Split | Modelo y modo | WER medio ↓ | 0,0 % WER ↑ | Sim. hablante ↑ | EARS Gen ↑ | VoiceCLAP Gen ↑ | VC Prompt Sim ↑ | EARS Emo Z ↑ | DNSMOS ↑ |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Parte 1 (10 micro) | GRPO v1 (K=1, VOICE_REF) | 2,99 % | 3/10 | 0,6669 | 4,147 | 1,917 | +0,0983 | +2,149 | 3,466 |
| Parte 1 (10 micro) | GRPO v2 Full-FT (K=1, VOICE_REF) | 3,70 % | 3/10 | 0,6647 | 4,305 | 2,426 (+27 %) | +0,1065 | +2,128 | 3,472 |
| Parte 1 (10 micro) | GRPO v2 + Chorus (K=3, VOICE_REF) | 5,49 % (med 1,9 %) | 3/10 | 0,6761 | 4,282 | 2,499 (+30 %) | +0,1069 | +2,193 | 3,476 |
| Parte 1 (10 micro) | GRPO v2 Ref-as-History (sin VOICE_REF) | 5,50 % | 4/10 | 0,8286 (+24,7 %) | 4,008 | 2,512 | -0,0016 | +1,399 | 3,417 |
| Parte 1 (10 micro) | GRPO v2 DUAL (VOICE_REF + History) | 3,52 % | 4/10 | 0,7760 (+16,7 %) | 4,126 | 2,382 | +0,0299 | +1,610 | 3,447 |
| Parte 2 (21 emo) | GRPO v1 (K=1, VOICE_REF) | 0,36 % | 19/21 | 0,5577 | 3,941 | 1,047 | +0,1253 | +4,111 | 3,445 |
| Parte 2 (21 emo) | GRPO v2 Full-FT (K=1, VOICE_REF) | 0,67 % (med 0,0 %) | 18/21 | 0,5742 (+3,0 %) | 4,004 | 1,613 (+54 %) | +0,1632 (+30 %) | +4,348 | 3,444 |
| Parte 2 (21 emo) | GRPO v2 + Chorus (K=3, VOICE_REF) | 1,19 % (med 0,0 %) | 18/21 | 0,5784 (+3,7 %) | 4,019 | 1,896 (+81 %) | +0,1549 | +4,377 | 3,422 |
| Parte 2 (21 emo) | GRPO v2 Ref-as-History (sin VOICE_REF) | 5,97 % (med 0,0 %) | 15/21 | 0,7550 (+31,5 %) | 4,138 | 2,970 (+84 %) | -0,1223 | +2,497 | 3,350 |
| Parte 2 (21 emo) | GRPO v2 DUAL (VOICE_REF + History) | 15,44 % | 10/21 | 0,7377 (+28,5 %) | 4,151 | 2,478 (+54 %) | -0,1411 | +2,140 | 3,394 |

Interpretación rápida: en la parte expresiva, el modo estándar `VOICE_REF` obtiene el mejor equilibrio entre WER bajo (0,67 %, mediana 0,0 %) y actuación emocional (+4,348 de EARS Emo Z). El modo Chorus (K=3) maximiza genuinidad (VoiceCLAP 1,896, +81 % frente a GRPO v1) y emoción (+4,377) a costa de subir el WER a 1,19 %. El modo Ref-as-History maximiza la similitud de hablante (0,7550 en la parte expresiva, 0,8286 en la de micro-fragmentos) pero degrada el WER (5,97 % y 5,50 % respectivamente) y la coincidencia con el prompt.

## Requisitos de hardware

- Los pesos publicados son BF16 de 4,13 mil millones de parámetros, con un repositorio de 8,3 GB; la VRAM de inferencia en BF16 es del orden de varios GB adicionales por la caché KV y el decodificador de audio MOSS-Audio-Tokenizer-v2; no se publica una cifra exacta para K=1.
- Con Chorus Search (K=3) y todos los modelos co-residentes se alcanzan 21,34 GB de VRAM pico en una RTX 3090.
- GPU recomendadas: H100 (TTFB ~65 ms), RTX 3090 (TTFB ~102 ms y 1,09× tiempo real con Chorus K=3).
- Cabe en GPU de consumo de gama alta: RTX 3090 con 24 GB ejecuta Chorus K=3 a tiempo real; para K=1 el requisito es menor.
- Opciones de despliegue: scripts propios del repositorio (`stream_infer.py` y `inference_code/chorus_search_infer.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~65 ms TTFB en H100, ~102 ms en RTX 3090, 1,09× tiempo real con Chorus K=3 en una RTX 3090.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de otros desarrolladores en la información disponible. La propia model card compara únicamente entre las versiones de la línea Humaneness Voice (GRPO v1 frente a GRPO v2 y sus modos de inferencia).

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v2 Full-FT | 4,13 B | no disponible | EN, DE, FR, ES, NL | CC BY 4.0 | experimental |
| Humaneness Voice 1.8 Streaming GRPO v1 | no disponible | no disponible | no disponible | no disponible | experimental |
| Humaneness Voice Large 1.7 GP-DPO-6k | no disponible | no disponible | no disponible | no disponible | disponible |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor lo etiqueta como experimental y research-preview: no debe asumirse estabilidad de producción sin validación propia.
- El modo Ref-as-History aumenta la similitud de hablante pero degrada notablemente el WER (5,97 % en la parte expresiva) y la coincidencia con el prompt de emoción; el modo DUAL tiene el peor WER de la tabla (15,44 % en la parte expresiva).
- Chorus Search (K=3) mejora genuinidad y emoción pero eleva el WER y el coste computacional (21,34 GB de VRAM pico).
- La evaluación se limita a 31 clips y cinco idiomas; no hay datos para otros dominios (por ejemplo, ruido de fondo, acentos no europeos o habla técnica).
- Riesgo de alucinación de contenido de audio o de errores de pronunciación en nombres propios y términos fuera del dominio de entrenamiento; no se documentan evaluaciones específicas.
- No se publica información sobre sesgos demográficos, de género o de idioma en la voz generada.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el estado experimental del modelo y la falta de documentación de riesgos de clonación de voz exigen precauciones adicionales en producción.
- Requiere el decodificador de audio externo `OpenMOSS-Team/MOSS-Audio-Tokenizer-v2`; la ausencia de este componente impide la síntesis.
- No se documenta soporte en frameworks estándar de despliegue (vLLM, TGI, llama.cpp u Ollama), lo que limita la integración en infraestructuras existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT
- Demo interactiva (comparativa de los 10 checkpoints): https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Tokenizador/decodificador de audio requerido: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Guía de prompting: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT/blob/main/PROMPTING_GUIDE.md
- Modelo base directo (GRPO experimental): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-Experimental
- Modelo base (DoRA r=128): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-DoRA-r128-Experimental
- Modelo base (Full-FT 2k): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-Experimental
- Modelo base (Full-FT 5,1k): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-FullFT-5k-Experimental
- Modelo base (Large 1.7 GP-DPO-6k): https://huggingface.co/laion/Humaneness-Voice-Large-1.7-GP-DPO-6k
