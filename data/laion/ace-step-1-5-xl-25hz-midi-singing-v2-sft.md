# laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT

## Resumen
ACE-Step 1.5 XL 25Hz MIDI Singing V2-SFT es un modelo de sintesis de voz cantada (MIDI-to-singing) publicado por LAION bajo licencia Apache-2.0. Convierte cualquier melodia MIDI, letra y una descripcion de estilo vocal (vocal caption) en canto humano expresivo, y en esta version V2 anade clonacion de voz cantada zero-shot a partir de una referencia de audio de 3 a 15 segundos.

El componente principal es un Diffusion Transformer (DiT) de flujo (flow-matching) de 4.17B parametros, acompanado de un AceStepConditionEncoder con un AceStepTimbreEncoder afinado y descongelado para transferir identidad vocal. El modelo opera sobre tokens semanticos discretos a 25 Hz (40 ms por token, codec Emotion-Aware de 25 Hz) y elimina por completo el timbre del instrumento de entrada para sintetizar una voz humana pura ajustada a la afinacion y el ritmo del MIDI.

Es relevante porque publica no solo los pesos SFT, sino tambien el dataset de 51.000 clips (252 horas, 51 idiomas, 16.208 latentes de voz de referencia) y un toolkit de captioning vocal procedural en MIT, lo que permite reproducir y evaluar el pipeline completo. Se trata de un lanzamiento experimental de investigacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching Diffusion Transformer (DiT) + AceStepConditionEncoder (AceStepTimbreEncoder afinado) |
| Parametros totales | 4.17B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (operacion sobre secuencias de tokens semanticos a 25 Hz; duracion maxima no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 51 idiomas segun la model card (etiquetados en la metadata: en, de, fr, es, nl, multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (tamano del repo: 9.6 GB) |

## Arquitectura y entrenamiento
El modelo sigue un esquema de puente "Cover-Mode": el MIDI se renderiza con un instrumento basico (piano, piano electrico, choir pad, cuerdas o flauta) y se codifica con un tokenizer de 25 Hz en tokens semanticos discretos Emotion-Aware. Esos tokens alimentan al DiT junto con la letra (o `[Vocalise]` para vocalizaciones sin texto), un caption de estilo vocal (tipo de voz o Stimmfach, genero, emocion, genero musical) y, opcionalmente, un clip de referencia de 3 a 15 segundos codificado con el VAE de ACE-Step e inyectado mediante el AceStepTimbreEncoder.

La variante V2 se obtiene mediante SFT sobre el dataset sintetico laion/synthetic-singing-voice-25hz-midi-latents-51k (51.000 clips, 252 horas, 51 idiomas, 16.208 latentes de voz de referencia). El timbre encoder se descongela y se ajusta en V2, lo que habilita la clonacion zero-shot, incluyendo transferencia entre idiomas y entre generos. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Sintesis de voz cantada a partir de melodia MIDI, letra y caption de estilo vocal.
- Clonacion de voz cantada zero-shot con 3-15 s de audio de referencia, incluso cross-lingual y cross-gender.
- Control de estilo vocal (tipo de voz, genero, emocion, genero musical; por ejemplo arias operisticas o belting de musical).
- Eliminacion del timbre del instrumento guia para producir voz sin acompanamiento.
- Vocalizaciones sin letra mediante `[Vocalise]`.
- Cobertura multiidioma: 51 idiomas declarados por el autor; etiquetas de metadata en en, de, fr, es, nl y multilingual.
- Modelo de investigacion experimental; no se documenta soporte de tool calling, agentes ni vision.

## Casos de uso
- Prototipado de canciones: sustituir una guia de piano por una voz cantada antes de contratar sesiones reales, ya que el modelo aisla el timbre vocal y respeta la afinacion MIDI exacta.
- Doblaje y adaptacion de canciones a otros idiomas: clonar la identidad vocal de un interprete y cantar la letra traducida sobre la melodia original.
- Musica para videojuegos o aplicaciones: generar vocalizaciones y lullabies sin texto mediante `[Vocalise]` bajo demanda, sin gestionar muestras de voz.
- Demostraciones musicales para clientes: aplicar captions de estilo (operatic, Broadway belting) sobre un mismo MIDI para comparar arreglos y registros.
- Investigacion en sintesis de canto: reproducir la evaluacion sobre los 16 tracks unseen en 5 idiomas y reentrenar con el dataset publico de 51k clips.
- Generacion de datasets sinteticos etiquetados: usar el modelo como fuente de voces cantadas con control de atributos para entrenar detectores o modelos auxiliares.
- Accesibilidad de composicion: permitir a autores sin formacion como cantantes escuchar sus melodias MIDI con voz humana.

## Benchmarks y rendimiento
La model card define un benchmark de 16 pistas unseen en 5 idiomas (EN/DE/FR/ES/NL) con metricas RPA ±50c, RPA ±100c, Chroma Accuracy, error mediano de pitch, voiced recall, WER de letra, recall de letra, precision de genero y "AudioB" (metrica truncada en la informacion disponible). Los valores numericos no aparecen en la informacion proporcionada.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; los pesos ocupan 9.6 GB en el repositorio, por lo que una carga en BF16/FP16 del DiT de 4.17B ronda los 8-9 GB solo en pesos, sin contar activaciones ni el codificador condicional.
- GPU recomendadas: no disponibles en la informacion; por tamano, encajan A100/H100 y GPUs de 24 GB o mas en precision completa.
- GPU consumer: cabe en tarjetas de 24 GB (clase RTX 4090) si se ejecuta en FP16/BF16; no hay datos para GPUs de menor VRAM ni de cuantizaciones.
- Opciones de despliegue: no se enumeran servidores de inferencia; el autor publica un Space interactivo (acestep-25hz-midi-singing-pilot) y notebooks/pipeline basados en el codigo de ACE-Step.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se proporcionan datos de modelos comparables (Suno, DiffSinger, ACE-Step base u otros sistemas de MIDI-to-singing) en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Clonacion zero-shot | Disponibilidad |
|---|---|---|---|---|---|
| ACE-Step 1.5 XL 25Hz MIDI Singing V2-SFT | 4.17B (DiT) | no disponible | Apache-2.0 | Si (3-15 s de referencia) | Pesos en Hugging Face junto a dataset y toolkit |
| ACE-Step 1.5 XL 25Hz MIDI Singing LoRA Pilot | no disponible | no disponible | Apache-2.0 | Si (pilot, LoRA r=64) | Pesos en Hugging Face |
| Otros sistemas de sintesis de canto | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Lanzamiento experimental de investigacion: el autor no garantiza calidad de produccion.
- Riesgo de alucinacion en letra y respuesta a captions: la model card reporta metricas de WER de letra, lo que indica errores de pronunciacion o sustitucion de palabras.
- La cobertura de 51 idiomas es declarada por el autor, pero el benchmark publico solo cubre 5 (EN, DE, FR, ES, NL); el soporte real del resto no esta verificado.
- La clonacion de voz plantea riesgos de suplantacion; la licencia Apache-2.0 no restringe el uso pero el usuario debe cumplir normativa y consentimiento.
- Depende del preprocesado del MIDI y del tokenizer de 25 Hz: MELODIAS mal renderizadas o instrumentos no soportados en la guia (piano, piano electrico, choir pad, cuerdas, flauta) degradan el resultado.
- Los latentes de referencia (3-15 s) deben cumplir la duracion especificada; fuera de rango el comportamiento no esta documentado.
- No se detalla si existe soporte para cuantizacion o despliegue sin GPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT
- Dataset: https://huggingface.co/datasets/laion/synthetic-singing-voice-25hz-midi-latents-51k
- Space interactivo: https://huggingface.co/spaces/laion/acestep-25hz-midi-singing-pilot
- Toolkit de captions vocales (MIT): https://github.com/LAION-AI/procedural-singing-voice-captions
- Pilot anterior (1.6k clips, LoRA r=64): https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-LoRA-Pilot
- Muestras de audio: https://huggingface.co/laion/ACE-Step-1.5-XL-25Hz-MIDI-Singing-V2-SFT/tree/main/samples
