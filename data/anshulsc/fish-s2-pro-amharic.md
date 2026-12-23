# anshulsc/Fish-S2-Pro-Amharic

## Resumen

Fish S2-Pro Amharic es un modelo de síntesis de voz (text-to-speech) expresivo y bilingüe (amárico e inglés) desarrollado por el usuario anshulsc, obtenido mediante ajuste fino y post-entrenamiento con RL (GRPO) a partir de `fishaudio/s2-pro`. Está pensado para generar habla a 44,1 kHz con clonación de voz zero-shot tanto de voces etíopes como inglesas, control de emociones sostenido a lo largo de varias frases y cambio de tono a mitad de respuesta.

El modelo forma parte del ecosistema Ethio-Duplex, que incluye un agente de voz full-duplex (`anshulsc/Ethio-Duplex-S2S-Amharic`) y un dataset estéreo de conversaciones telefónicas (`anshulsc/Ethio-Duplex-PhoneCalls-15k`). Su relevancia radica en cubrir un hueco poco atendido: TTS de alta calidad para amárico con control paralingüístico fino, manteniendo además un inglés nativo sin degradación.

Los pesos están exportados en el esquema de 358 tensores de `fishaudio/s2-pro` (dos shards safetensors más `codec.pth`), con paridad de recarga verificada bit a bit. El repositorio ocupa 20,1 GB y los metadatos del Hub reportan 4.561.852.416 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (según tag del Hub); esquema de pesos de `fishaudio/s2-pro` |
| Parametros totales | 4.561.852.416 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | am (amárico), en (inglés) |
| Licencia | fish-audio-research-license (`other`) |
| Formato de pesos | safetensors (2 shards) + `codec.pth` |

## Arquitectura y entrenamiento

El modelo parte de `fishaudio/s2-pro` y se ha ajustado de forma supervisada (SFT) y después con RL usando GRPO con doble anclaje KL. La versión publicada corresponde a "v5 Sustained ALL-Emotions + Multi-Speaker GRPO v3, Step 140". El post-entrenamiento emplea dos anclajes KL distintos: los pasos de RL en amárico anclan a la SFT del modelo (KL 0,04), mientras que el 22 % de pasos de RL en inglés anclan directamente al `fishaudio/s2-pro` original (KL 0,08) sobre 74 hablantes nativos de LibriTTS-R, con el objetivo de preservar el acento inglés nativo.

Entre las innovaciones destacadas por el autor están: entrenamiento sobre 8.397 trayectorias de emoción sostenida en varias frases (ASED en amárico y Expresso emparejado con referencias neutras), una recompensa GRPO de persistencia emocional por mitades, un bloqueo de hablante (speaker lock) con WavLM por ventanas para discursos clonados de 10 a 18 s, y control de tramos de emoción mediante etiquetas emparejadas tipo `<tone>...</tone>` (por ejemplo `<whispering>`, `<calm>`, `<happy>`, `<sad>`, `<warm>`, `<empathetic>`, `<angry>`, `<fearful>`) además de etiquetas heredadas con corchetes. Los pesos se exportan en el esquema exacto de 358 tensores de `fishaudio/s2-pro` con paridad de recarga verificada (`max_abs_diff = 0.000000`).

## Capacidades

- Generación de voz expresiva a 44,1 kHz en amárico e inglés nativo.
- Clonación de voz zero-shot para voces etíopes e inglesas.
- Control de emoción sostenido a lo largo de múltiples frases, con persistencia mejorada respecto a versiones anteriores.
- Cambio de tono a mitad de respuesta mediante tramos de etiquetas emparejadas (`<whispering>...</whispering> <happy>...</happy>`).
- Control paralingüístico con etiquetas de emoción y etiquetas heredadas con corchetes.
- Code-switching (alternancia de idiomas) según los tags del modelo.
- Voz por defecto incluida: referencia de estudio etíope a 9,82 caracteres por segundo (`samples/default_voice.wav`).
- Soporte de streaming mediante `FastFishS2Engine` (según el autor).
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- Atención al cliente en amárico: el modelo puede generar respuestas habladas naturales con voz clonada de un agente concreto y mantener un tono calmado o empático durante toda la conversación gracias al control sostenido de emociones.
- Sistemas de voz para el ecosistema Ethio-Duplex: actúa como componente "boca" del agente full-duplex `anshulsc/Ethio-Duplex-S2S-Amharic`, convirtiendo en audio las respuestas del módulo de razonamiento.
- Audiolibros y contenido educativo en amárico: con 0,92 % de CER en una locución de 15 s sobre la ceremonia del café, es adecuado para narración larga con voz consistente.
- Doblaje y locución bilingüe: permite alternar entre amárico e inglés con la misma voz clonada, útil para material formativo o corporativo dirigido a audiencias mixtas.
- Generación de voces para prototipos de asistentes telefónicos: entrenado sobre el dataset de llamadas `Ethio-Duplex-PhoneCalls-15k`, encaja en pruebas de concepto de IVR y agentes de voz.
- Producción de contenido con matices emocionales: las etiquetas de emoción permiten generar variantes de un mismo guion (susurro, alegría, tristeza, calma) sin regrabar, útil para publicidad o podcast.
- Investigación en TTS de bajos recursos: sirve como base para experimentos de clonación de voz y control paralingüístico en amárico, un idioma con pocos recursos públicos de este tipo.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan versiones del propio modelo con el base `fishaudio/s2-pro`:

| Version | Sust Amh CER% ↓ | Emo H1 / H2 ↑ | Whisper H1 / H2 ↑ | Voice Lock (All / Self) ↑ | Cross-Voice Speed (CPS) | Cross-Voice SIM ↑ | Native EN WER% ↓ | Native EN SIM ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base `fishaudio/s2-pro` (zero-shot) | 66,49 % | 0,712 / 0,743 | 0,442 / 0,696 | 0,8718 / 0,9192 | 8,08 | 0,858 | 0,0 % | 0,8973 |
| Mouth v1 SFT | 17,89 % | 0,651 / 0,690 | 0,291 / 0,271 | 0,7558 / 0,8590 | 7,30 | 0,768 | 33,33 % | 0,6912 |
| Mouth v4 SFT | 8,66 % | 0,768 / 0,781 | 1,000 / 1,000 | 0,7349 / 0,9289 | 5,36 | 0,714 | 0,0 % | 0,8704 |
| Mouth v4 + GRPO v2 (anterior) | 5,46 % | 0,698 / 0,744 | 0,350 / 0,700 | 0,8209 / 0,8952 | 7,57 | 0,831 | 0,0 % | 0,8772 |
| Mouth v5 + GRPO v3 (Step 46) | 5,36 % | 0,774 / 0,781 | 0,989 / 1,000 | 0,8374 / 0,9087 | 8,01 | 0,811 | 0,0 % | 0,8637 |
| Mouth v5 + GRPO v3 (Step 140, actual) | 5,67 % | 0,774 / 0,781 | 0,958 / 1,000 | 0,8616 / 0,9242 | 8,73 ± 1,24 | 0,849 | 0,0 % | 0,8760 |

Otros datos reportados por el autor:

- Conocimiento largo en amárico (15 s, ceremonia del café): 0,92 % CER, 9,43 cps, 0,943 de voice lock en la segunda mitad.
- Cambio `<whispering> → <happy>` a mitad de respuesta en amárico: 1,56 % CER, 0,877 de voice lock.
- Velocidad en streaming compilado (`FastFishS2Engine` en 1× B300): RTF 0,266× (81,1 tok/s, 15,5 GB de VRAM, 100 % de paradas limpias).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son internas del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 15,5 GB de VRAM en streaming compilado con `FastFishS2Engine` sobre una B300; no se especifica la cuantización usada.
- GPU recomendadas: el único dato concreto es 1× B300 (NVIDIA Blackwell) para el modo streaming compilado. No hay datos para A100, H100 o RTX 4090.
- ¿Cabe en GPU de consumo? No disponible; con ~4,56 mil millones de parámetros en precisión completa (repositorio de 20,1 GB) no es esperable que quepa sin cuantizar, pero no se documentan opciones de cuantización.
- Opciones de despliegue: el autor menciona `FastFishS2Engine` (streaming compilado) y la integración con el ecosistema Ethio-Duplex. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,266× y 81,1 tok/s en 1× B300 según el autor; sin más datos.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de TTS fuera de la propia familia y del modelo base. La tabla siguiente recoge las alternativas documentadas en la información disponible:

| Modelo | Idiomas | Parámetros | Licencia | Notas |
|---|---|---|---|---|
| Fish S2-Pro Amharic (este modelo) | am, en | 4.561.852.416 | fish-audio-research-license | TTS expresivo con clonación y control emocional sostenido |
| `fishaudio/s2-pro` (base) | no disponible | no disponible | no disponible en la información | CER en amárico de 66,49 % en zero-shot según la tabla del autor |
| `anshulsc/Ethio-Duplex-S2S-Amharic` | am, en | no disponible | no disponible en la información | Agente full-duplex S2S que usa este modelo como componente de salida |

No se conocen comparaciones con otros modelos de TTS en amárico en la información proporcionada: no disponible.

## Limitaciones y advertencias

- Licencia `fish-audio-research-license` (categoría `other`): es una licencia de investigación, por lo que el uso comercial puede estar restringido; conviene revisar `LICENSE.md` antes de desplegar en producción.
- Las métricas reportadas (CER, voice lock, SIM, WER) son internas del autor y no han sido verificadas de forma independiente.
- Riesgo de alucinación o artefactos de audio no cuantificado en la información disponible.
- Cobertura lingüística limitada a amárico e inglés; no se documentan otros idiomas.
- El control emocional depende de etiquetas específicas (`<tone>...</tone>` y etiquetas heredadas con corchetes), lo que introduce dependencia del formato de entrada.
- El repositorio ocupa 20,1 GB y no se documentan cuantizaciones, lo que puede complicar el despliegue en hardware limitado.
- El modelo tiene 50 descargas y 0 likes en el Hub, por lo que su validación por la comunidad es todavía muy reducida.
- No se documentan sesgos conocidos ni limitaciones de contexto en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anshulsc/Fish-S2-Pro-Amharic
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Agente full-duplex asociado: https://huggingface.co/anshulsc/Ethio-Duplex-S2S-Amharic
- Dataset de conversaciones: https://huggingface.co/datasets/anshulsc/Ethio-Duplex-PhoneCalls-15k
- Licencia: `LICENSE.md` dentro del repositorio del modelo
