# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3e-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v3e es un modelo de síntesis de voz (text-to-speech) de 4,13 mil millones de parámetros desarrollado por LAION, orientado a generación de habla expresiva en streaming con capacidad de clonación de voz. El modelo se presenta como un ajuste fino completo (*full fine-tuning*) de `Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT`, y trabaja sobre el pipeline `moss_tts_local` del ecosistema MOSS-TTS. Su rasgo diferencial es que modela de forma explícita las transiciones emocionales y los sonidos vocales no lingüísticos (risas, suspiros, jadeos) dentro de una ventana de contexto en streaming, en lugar de sintetizar únicamente enunciados neutros.

Técnicamente, la versión v3e añade al entrenamiento tres componentes: un mecanismo de mezcla (*blending*) de ráfagas vocales y transiciones emocionales que puntúa `concat([prev_chunk (≤4 s), cur_chunk])`, referencias de contraste emocional fuera de contexto (OOC, 50 % de los rollouts) y un anclaje de calidad MOS combinando `dnsmos:P808_MOS`, `dnsmos:OVRL`, `eiv_overall` y `AudioBox PQ`. El entrenamiento consistió en 420 pasos de GRPO en línea con 161.280 rollouts de tipo *carry-forward* sobre 32 GPU H100 (55,2 minutos, sin valores NaN), partiendo de v3d y con anclaje KL a la versión pre-ráfaga v2.

La relevancia actual del modelo radica en que el ajuste por RL con GRPO sobre TTS expresivo es una técnica reciente y poco explorada, y en que v3e reporta mejoras sustanciales en métricas objetivas frente a sus predecesores (WER medio de 4,50 % frente a 9,31 % en v3d en la condición sin referencia de clonación) manteniendo una licencia permisiva CC-BY-4.0 y pesos abiertos en `safetensors`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline: `moss_tts_local`/MOSS-TTS; requiere código personalizado) |
| Parámetros totales | 4.129.990.144 (~4,13B) |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (los chunks de streaming son de ≤4 s en el contexto de mezcla) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), alemán (de), francés (fr), español (es), neerlandés (nl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (tamaño del repo: 8,3 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo más allá de la etiqueta `moss_tts_local` y la indicación de que requiere `custom_code`. Lo que sí se documenta con precisión es el esquema de entrenamiento por RL: 420 pasos de GRPO en línea que generaron 161.280 rollouts multi-chunk con arrastre de contexto (*carry-forward*) ejecutados sobre 32 GPU H100 en 55,2 minutos, sin emisión de NaN. El punto de partida fue `Humaneness-Voice-1.8-Streaming-GRPO-v3d-FullFT`, con una restricción KL anclada a la versión limpia pre-ráfaga v2 para evitar deriva. El ajuste es un *full fine-tuning* de todos los pesos, no un adaptador LoRA.

La innovación de v3e reside en tres cambios en la función de recompensa y en la construcción de rollouts. Primero, la puntuación de mezcla de ráfagas vocales y transiciones emocionales se calcula sobre la concatenación del chunk anterior (hasta 4 s) y el actual, con pesos del 25 % para chunks con ráfagas y del 15 % para transiciones emocionales fuertes, de modo que risas, jadeos y cambios bruscos de ánimo se integren de forma coherente con lo inmediatamente anterior. Segundo, el 50 % de los rollouts inyectan una referencia de contraste emocional en el historial en streaming, para romper la persistencia emocional incluso en el primer chunk. Tercero, se añade un anclaje de calidad MOS agregado (`dnsmos:P808_MOS`, `dnsmos:OVRL`, `eiv_overall`, `AudioBox PQ`) que se combina con los mecanismos previos de protección contra gemidos (anti-groan, con compuerta por clase) y relleno de susurros, mientras la similitud de hablante queda reducida a un 5 % de peso.

## Capacidades

- Síntesis de voz en streaming con generación chunk a chunk (chunks de hasta 4 s de contexto previo).
- Habla expresiva con rápida evolución emocional: miedo, ira, ironía, disgusto, alivio, orgullo, ternura.
- Sonidos vocales no lingüísticos (*vocal bursts*): risas, suspiros, jadeos, gemidos, con control incentivado tanto espontáneo como provocado por el prompt.
- Clonación de voz, incluyendo la variante con referencia nativa sin acento (*accent-free VC native ref*).
- Multilingüe en 5 idiomas: inglés, alemán, francés, español y neerlandés.
- Control explícito de transiciones emocionales abruptas mediante contexto de referencia inyectado en el historial.
- No se documentan capacidades de tool calling, razonamiento simbólico ni visión: es un modelo puramente TTS.
- Prompts de voz, que incluyen estilos como sarcasmo, sorpresa, ternura y pánico, definidos por el texto del usuario.

## Casos de uso

- **Juegos y narrativa interactiva**: el modelo permite que un personaje no jugador pase de susto a ira y a alivio en una misma secuencia de diálogo, gracias a la mezcla contextual de ráfagas y transiciones emocionales. Adecuado porque mantiene cohesión prosódica entre chunks consecutivos de ≤4 s.
- **Audiolibros y ficción sonora**: la clonación de voz con referencia nativa sin acento y los 5 idiomas permiten producir narraciones con un narrador fijo y cambios de estado emocional realistas, manteniendo WER bajo (1,67 % con referencia VC en la condición de benchmark).
- **Agentes de voz para atención al cliente**: genera respuestas con tono adaptado a la emoción del interlocutor (empatía, calma, firmeza) en español, inglés, francés, alemán y neerlandés, con soporte de streaming para minimizar la latencia percibida.
- **Locución publicitaria y doblaje**: la combinación de voz clonada y control de ráfagas permite producir locuciones con matices irónicos, sonrisas o suspiros en un pipeline de producción de audio sin actores de doblaje, con licencia CC-BY-4.0 que permite uso comercial con atribución.
- **Asistentes conversacionales en tiempo real**: la emisión en chunks y la ventana de contexto de 4 s permiten streaming de audio con baja latencia, y la referencia OOC en el historial permite guiar el tono emocional desde la primera sílaba.
- **Doblaje de vídeo a múltiples idiomas**: el modelo soporta los cinco idiomas de la ficha, con referencias VC que preservan el timbre del hablante original, útil para localización con voz consistente entre idiomas.
- **Prototipado de sistemas de voz con RL/evaluación**: el pipeline `moss_tts_local` y los scripts de entrenamiento GRPO documentados en la model card permiten reproducir o extender el esquema de recompensa (MOS, EARS, WER) a otros idiomas o dominios.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los publicados en la model card para el conjunto `SWITCH-10`, compuesto por 60 chunks de referencia pura en streaming no vistos y 48 chunks de clonación de voz con referencia nativa.

| Modelo / condición | WER medio ↓ | Emo Z objetivo ↑ | Cambio sw_dZ ↑ | VB con prompt ↑ | FP sin prompt ↓ | EARS Gen ↑ | AudioBox PQ ↑ | Mezcla Loc / Ctx ↑ | P808 / OVRL / EIV ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (referencia) | 11,72 % | +0,793 | -0,034 | 97,8 % | 100,0 % | 4,221 | 7,404 | 7,57 / 7,08 | 3,65 / 3,24 / 2,78 |
| GRPO v3c (Goldilocks) | 9,81 % | +1,187 | +0,220 | 93,3 % | 0,0 % | 4,384 | 7,562 | 7,65 / 7,18 | 3,73 / 3,30 / 2,87 |
| GRPO v3d (anti-groan + mf10) | 9,31 % | +1,222 | +0,196 | 95,6 % | 6,7 % | 4,421 | 7,499 | 7,86 / 7,26 | 3,69 / 3,31 / 2,88 |
| GRPO v3e (este modelo) | 4,50 % | +1,432 | +0,401 | 93,3 % | 0,0 % | 4,422 | 7,514 | 7,87 / 7,24 | 3,72 / 3,33 / 2,93 |
| GRPO v3d + VC ref nativa (48 ch) | 3,73 % | +1,202 | +0,302 | 88,9 % | 0,0 % | 4,412 | 7,786 | 7,89 / 7,49 | 3,74 / 3,38 / 2,90 |
| GRPO v3e + VC ref nativa (48 ch) | 1,67 % | +1,332 | +0,367 | 91,7 % | 0,0 % | 4,413 | 7,805 | 8,02 / 7,54 | 3,77 / 3,40 / 2,93 |

Otros datos reportados en la model card: en el ejemplo de francés el WER baja de 13,5 % (v3d) a 5,13 % (v3e) y a 0,69 % con referencia VC nativa; en español el WER baja de 17,0 % a 2,78 % con 100 % de ráfagas provocadas; el ejemplo en neerlandés obtiene 2,95 % de WER y P808 de 3,91. No se han publicado resultados de benchmarks de terceros (MMLU, HumanEval, etc.) porque el modelo es TTS.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. Con 4,13B parámetros en `safetensors`, los pesos en precisión completa (FP32) rondarían los 16,5 GB, y en BF16/FP16 aproximadamente 8,3 GB, que coincide con el tamaño del repositorio; la VRAM efectiva de inferencia depende del runtime `moss_tts_local` y de los buffers de audio, no documentados.
- **GPU recomendadas**: el modelo se entrenó en 32× H100, lo que indica que el ajuste requirió ese entorno; para inferencia no se publican recomendaciones específicas.
- **Cabe en GPU de consumidor**: previsiblemente sí en tarjetas con ≥10-12 GB de VRAM si las cuantizaciones (p. ej. 8 bits o 4 bits) fueran posibles, pero no se documentan soportes de cuantización para este modelo concreto.
- **Opciones de despliegue**: `moss_tts_local` (pipeline nativo con `custom_code`); vLLM, llama.cpp, Ollama y TGI no aparecen soportados en la documentación disponible.
- **Latencia y throughput estimados**: no disponible. La generación es en streaming por chunks de hasta 4 s, lo que reduce la latencia percibida, pero no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento TTS documentado |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3e (este) | 4,13B | no disponible | en, de, fr, es, nl | CC-BY-4.0 | WER 4,50 % (sin VC) / 1,67 % (VC), Emo Z +1,432 |
| Humaneness Voice 1.8 Streaming GRPO v3d | ~4,13B (mismo linaje) | no disponible | no disponible en esta ficha | CC-BY-4.0 | WER 9,31 % (sin VC) / 3,73 % (VC), Emo Z +1,222 |
| Humaneness Voice 1.8 Streaming GRPO v2 | no disponible | no disponible | no disponible en esta ficha | CC-BY-4.0 | WER 11,72 %, Emo Z +0,793 |
| Otros modelos TTS de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos TTS de terceros (XTTS, Bark, F5-TTS, IndexTTS, etc.) no está disponible en la información proporcionada. La única comparación empírica documentada por el autor es frente a los modelos de su propia familia (v2, v3c, v3d).

## Limitaciones y advertencias

- **Sesgos**: no se documenta una evaluación de sesgos demográficos ni de idioma de la comunidad de hablantes; el modelo solo cubre cinco idiomas y no se reporta cobertura de acentos más allá de la variante «accent-free» de referencia VC.
- **Alucinación y artefactos de audio**: la model card incluye mecanismos específicos (anti-groan con compuerta, *whisper filler guard*) y el modelo v3e tiene 0 % de falsos positivos de ráfagas sin prompt, pero anteriores versiones llegaron al 100 % (v2), por lo que conviene verificar la coherencia del audio generado.
- **Persistencia emocional**: v3c y v3d muestran que el modelo puede mantener un tono emocional constante entre chunks; v3e mitiga esto con referencias OOC, pero no se documenta la tasa de error en todos los casos.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución; las restricciones adicionales sobre uso de la voz clonada (derechos de imagen/voz de los hablantes de referencia) recaen sobre el usuario y no se abordan en la model card.
- **Código personalizado**: requiere `custom_code` y el runtime `moss_tts_local`, lo que reduce la portabilidad frente a formatos estándar (GGUF) y complica el despliegue en entornos ajenos a Python/PyTorch.
- **Falta de especificaciones de despliegue**: no se publican requisitos de VRAM, cuantizaciones disponibles ni cifras de latencia, lo que dificulta dimensionar producción.
- **Idiomas y contexto**: no se ha validado el modelo fuera de los cinco idiomas indicados; la ventana de contexto para mezcla de chunks es de 4 s, no una ventana larga de contexto conversacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3e-FullFT
- Demo interactiva y playbook: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Modelo base (v3d): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3-FullFT
- Modelo pre-ráfaga v2: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v2-FullFT
- Muestras de audio de v3e: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3e-FullFT/resolve/main/samples/
- Perfil de autor (LAION): https://huggingface.co/laion
