# anshulsc/Fish-S2-Pro-Amharic

## Resumen

Fish S2-Pro Amharic es un modelo de síntesis de voz (text-to-speech) de 4.561 millones de parámetros, desarrollado por el usuario anshulsc a partir del modelo base fishaudio/s2-pro mediante ajuste fino y post-entrenamiento con RL (GRPO). Está especializado en amárico y en code-switching amárico-inglés, con salida nativa a 44,1 kHz (ancho de banda de 22,05 kHz) y clonación de voz zero-shot para voces etíopes.

El modelo resuelve un problema concreto: la escasez de sistemas TTS abiertos de alta fidelidad para amárico que preserven contrastes fonéticos difíciles (gemación y consonantes eyectivas) y permitan control expresivo inline mediante etiquetas de estilo y paralingüística. Se distribuye como checkpoint completamente fusionado en el esquema exacto de 358 tensores de fishaudio/s2-pro, lo que permite usarlo como reemplazo directo en fish-speech, SGLang o FastFishS2Engine.

Su relevancia actual radica en que combina velocidad de streaming en tiempo real (0,266x RTF con torch.compile) con una calidad fonética y expresiva medida con evaluadores ASR independientes en amárico, superando a líneas base abiertas previas en gemación y eyectivas por un factor de aproximadamente 3x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fish S2-Pro (dual-AR con codec Fish S2 DAC), ajustada con LoRA fusionado y post-entrenamiento GRPO |
| Parametros totales | 4.561.852.416 (aprox. 4,56 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en safetensors de precisión completa) |
| Idiomas soportados | am (amárico), en (inglés, en code-switching con amárico) |
| Licencia | fish-audio-research-license (licencia "other") |
| Formato de pesos | safetensors (358 tensores en 2 shards: model-00001-of-00002.safetensors y model-00002-of-00002.safetensors) + codec.pth |

## Arquitectura y entrenamiento

El modelo parte de fishaudio/s2-pro, un sistema TTS de arquitectura dual-AR (autoregresiva dual) que genera tokens de audio mediante un codec neuronal propio (Fish S2 DAC) a 44,1 kHz. El ajuste se realizó en dos etapas: primero un ajuste fino con LoRA sobre el modelo base usando el dataset anshulsc/Ethio-Duplex-PhoneCalls-15k (246,5 horas de conversaciones telefónicas estéreo en amárico, licencia CC-BY-4.0), y después un post-entrenamiento con GRPO (Group Relative Policy Optimization) multi-hablante (denominado "v4 + Multi-Speaker GRPO v2"). Todas las capas LoRA se fusionaron de vuelta en el esquema exacto de 358 tensores del modelo base, con paridad de recarga verificada bit a bit (max_abs_diff = 0.000000).

La innovación técnica destacable es la preservación de la precisión fonética en contrastes del amárico: el modelo alcanza un 1,65% CER en pares mínimos de gemación y un 2,33% CER en consonantes eyectivas (ጠ / ጨ / ጸ / ቀ / ጰ), aproximadamente 3 veces mejor que las líneas base abiertas previas. Además, soporta control expresivo inline mediante etiquetas como [warm], [calm], [empathetic], [happy], [sad], [excited], [sigh], [laughing], [soft chuckle] y [whispering], así como code-switching amárico-inglés con términos como Telebirr, CBE u OTP.

## Capacidades

- Síntesis de voz expresiva a 44,1 kHz con ancho de banda nativo de 22,05 kHz mediante el codec Fish S2 DAC.
- Clonación de voz zero-shot para voces etíopes: 0,0% de tasa de parada (300/300 paradas limpias), 2,82% AmhCER, 0,958 de similitud de hablante y 4,09 EthioMOS en 300 voces etíopes no vistas.
- Control expresivo y paralingüístico inline mediante etiquetas de estilo y emociones ([warm], [empathetic], [sigh], [laughing], [whispering], etc.).
- Code-switching amárico-inglés nativo en una misma emisión.
- Alta precisión fonética en contrastes del amárico: gemación (1,65% CER) y consonantes eyectivas (2,33% CER).
- Streaming en tiempo real: 0,266x RTF (81,1 tokens/s, 3,8x más rápido que tiempo real) con torch.compile y caché KV persistente en 15,5 GB de VRAM.
- Compatibilidad directa como checkpoint drop-in con fish-speech, SGLang y FastFishS2Engine (esquema de 358 tensores idéntico al base).
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso (es un modelo exclusivamente TTS).

## Casos de uso

- Atención al cliente automatizada en amárico: el modelo puede generar respuestas habladas con tono empático y control de estilo ([warm], [empathetic]) para agentes de voz en servicios bancarios o de telecomunicaciones, con clonación de voz de agentes reales mediante clips de referencia de 4-10 segundos.
- Sistemas de voz interactivos de banca móvil: soporta code-switching amárico-inglés para términos como Telebirr, CBE u OTP, lo que permite emitir confirmaciones y avisos de transacciones en el idioma mixto que usan realmente los usuarios etíopes.
- Integración en agentes de voz full-duplex: forma parte del ecosistema Ethio-Duplex como componente "Mouth" del agente Ethio-Duplex-S2S-Amharic (Ear + cerebro MoE 35B-A3B + ATD turn-taking + este modelo), adecuado para conversaciones telefónicas en tiempo real gracias a su RTF de 0,266x.
- Audiolibros y narración expresiva en amárico: las etiquetas inline de emoción y paralingüística ([sigh], [laughing], [whispering]) permiten narrar ficción o contenido educativo con variación emocional sin necesidad de múltiples grabaciones.
- Accesibilidad y lectura de textos para personas con discapacidad visual: la salida a 44,1 kHz y la precisión fonética en gemación y eyectivas garantizan inteligibilidad en la lectura de noticias, documentos o interfaces.
- Generación de contenido para medios y publicidad: la clonación zero-shot con 0,958 de similitud de hablante permite producir locuciones con la voz de un hablante autorizado a partir de una referencia corta, útil para doblaje o anuncios localizados.
- Evaluación y investigación en TTS de bajos recursos: el modelo y su benchmark de 480 emisiones con evaluadores ASR duales (W2V-BERT CTC y shook-medium-amharic-2k) sirven como referencia reproducible para investigar síntesis de voz en lenguas etíopes.

## Benchmarks y rendimiento

Resultados del benchmark de 480 emisiones en amárico, evaluados con dos jueces ASR independientes (W2V-BERT CTC AmhCER y b1n1yam/shook-medium-amharic-2k WhispCER), similitud de hablante WavLM, EthioMOS y dispersión de valencia emocional:

| Suite | Metrica | Fish S2-Pro Zero-Shot | Gheero Amharic | Stage 3b OmniVoice | Fish S2-Pro Amharic (este modelo) |
|---|---|---:|---:|---:|---:|
| cloning_300 (300 voces no vistas) | AmhCER / WhispCER | — | 3,34% / 5,43% | 2,82% / 3,24% | 2,82% / 3,65% |
| cloning_300 (fiabilidad y calidad) | Stall% / Voice SIM / EthioMOS | — | — / 0,976 / — | — / 0,975 / 4,08 | 0,0% (300/300) / 0,958 / 4,09 |
| hard_cases_60 (estrés global) | AmhCER / WhispCER | — | 28,17% / 34,96% | 23,01% / 23,93% | 22,72% / 21,29% |
| hard_cases_60 (fonética amárica) | Gemación / Eyectivas | — | 9,47% / 8,14% | 4,53% / 7,36% | 1,65% / 2,33% |
| expressive_20 (emociones, suspiros, susurros) | Pure-Amh-15 CER / Valence Spread | 70,51% / 0,024 | — | 9,00% / 0,0143 | 4,98% / 0,0295 |
| addisai_100 (100 frases oficiales) | Primary-87 CER / All-100 CER / BW | — | 2,13% / 3,25% / 10,2 kHz | 1,45% / 1,85% / 11,4 kHz | 3,23% / 3,53% / 22,05 kHz |

Rendimiento de inferencia (torch.compile + caché KV persistente, 1x NVIDIA B300):

| Modo | Mean RTF | Steady-State RTF | Tokens/s | Clean Stop% | VRAM (GB) |
|---|---:|---:|---:|---:|---:|
| Eager (synthesize_s2_rollout) | 2,681x (incl. arranque en frío) | 1,334x | 16,1 (estable) | 100% | 15,5 |
| Compiled (FastFishS2Engine) | 0,266x | 0,266x | 81,1 | 100% | 15,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: 15,5 GB en el modo medido (torch.compile + caché KV persistente), tanto en eager como en compilado.
- GPU recomendadas: el benchmark se ejecutó en 1x NVIDIA B300; por el consumo de 15,5 GB de VRAM, caben GPUs de gama alta con al menos 16 GB, como RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB), H100 (80 GB) o L40S (48 GB).
- Cabe en GPU consumer: sí, en GPUs con 16 GB o más de VRAM (RTX 4080, RTX 4090, RTX 5080/5090); no cabe en GPUs de 8-12 GB sin cuantización, que no está documentada.
- Opciones de despliegue: fish-speech, servidor SGLang, FastFishS2Engine y cualquier runner de inferencia S2-Pro compatible con el esquema de 358 tensores; no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,266x RTF en modo compilado (81,1 tokens/s, 3,8x más rápido que tiempo real) frente a 1,334x RTF en estado estable en modo eager (16,1 tokens/s); tasa de parada limpia del 100% en ambos modos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish S2-Pro Amharic (este modelo) | 4,56 B | no disponible | AmhCER 2,82% en cloning_300; gemación 1,65%; eyectivas 2,33%; 0,266x RTF; 44,1 kHz | fish-audio-research-license | Hugging Face (anshulsc/Fish-S2-Pro-Amharic) |
| Gheero Amharic | no disponible | no disponible | AmhCER 3,34%; gemación 9,47%; eyectivas 8,14%; 10,2 kHz de ancho de banda | no disponible | no disponible |
| Stage 3b OmniVoice | no disponible | no disponible | AmhCER 2,82%; gemación 4,53%; eyectivas 7,36%; 11,4 kHz de ancho de banda | no disponible | no disponible |
| Fish S2-Pro Zero-Shot (modelo base) | 4,56 B (misma familia) | no disponible | Pure-Amh-15 CER 70,51% en expressive_20; valencia 0,024 | fish-audio-research-license (heredada) | Hugging Face (fishaudio/s2-pro) |

## Limitaciones y advertencias

- Licencia fish-audio-research-license: es una licencia de investigación, no una licencia permisiva estándar; debe revisarse LICENSE.md antes de cualquier uso comercial o en producción.
- El modelo está especializado exclusivamente en amárico e inglés (code-switching); no se documenta soporte para otras lenguas etíopes ni para otros idiomas.
- Riesgo de alucinación y errores de pronunciación en casos difíciles: en la suite hard_cases_60 el AmhCER es del 22,72%, muy superior al 2,82% de voces no vistas, lo que indica degradación en entradas atípicas o ruidosas.
- En el conjunto addisai_100 el CER (3,23% en Primary-87 y 3,53% en All-100) es peor que el de Stage 3b OmniVoice (1,45% / 1,85%), aunque este último ofrece menor ancho de banda (11,4 kHz frente a 22,05 kHz).
- La clonación de voz zero-shot exige clips de referencia limpios de 4-10 segundos con su transcripción en amárico; la calidad fuera de ese rango no está documentada.
- Los hiperparámetros de decodificación recomendados son específicos (temperature = 0,7, top_p = 0,75, repetition_penalty = 1,15); desviarse de ellos puede afectar la estabilidad.
- El modelo no incluye capacidades de razonamiento, tool calling ni agentes; es un componente TTS que debe integrarse en un pipeline mayor.
- Los benchmarks se midieron en una única NVIDIA B300 con torch.compile; el rendimiento en otras GPUs puede variar y no se han publicado mediciones alternativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Dataset de entrenamiento: https://huggingface.co/datasets/anshulsc/Ethio-Duplex-PhoneCalls-15k
- Agente full-duplex relacionado: https://huggingface.co/anshulsc/Ethio-Duplex-S2S-Amharic
- Licencia (LICENSE.md en el repositorio del modelo): https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic/blob/main/LICENSE.md
