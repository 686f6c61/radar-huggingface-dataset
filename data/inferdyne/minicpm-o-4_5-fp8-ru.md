# inferdyne/MiniCPM-o-4_5-FP8-ru

## Resumen

MiniCPM-o-4_5-FP8-ru es un ajuste fino (fine-tune) del modelo multimodal MiniCPM-o 4.5 en su variante cuantizada en FP8 dinámico, publicado por el usuario inferdyne sobre el checkpoint `axteam/MiniCPM-o-4_5-FP8-dynamic`, que a su vez deriva de `openbmb/MiniCPM-o-4_5` de OpenBMB. El ajuste modifica únicamente los tensores del componente de síntesis de voz (Talker, prefijo `tts.*`) para que el modelo hable ruso, manteniendo intactos el LLM, el codificador de audio, el tokenizador S3 y el vocoder CosyVoice2.

El modelo es de tipo any-to-any (entrada y salida multimodal: texto, audio e imagen) con 9.371.787.666 parámetros en pesos completos según los metadatos del Hub, y un tamaño de repositorio de 15,3 GB. Su relevancia radica en que habilita respuestas habladas en ruso con una calidad inteligible (CER del 4,0 % en el conjunto de evaluación del autor) frente al Talker original, que producía audio ininteligible en ruso (CER aproximado del 85 %). La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM-o (any-to-any multimodal: LLM + codificador de audio + tokenizador S3 + Talker TTS + vocoder CosyVoice2); detalles internos del LLM no disponibles |
| Parametros totales | 9.371.787.666 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (dinámico), según el checkpoint base; no se detallan otros formatos |
| Idiomas soportados | Ruso (ru) y inglés (en), según la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards; el ajuste afecta a `model-00004-of-00004.safetensors`), con soporte declarado para transformers, onnx y vllm; formato compressed-tensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MiniCPM-o 4.5 del checkpoint base: un sistema multimodal any-to-any que combina un LLM, un codificador de audio, un tokenizador de voz S3, un módulo Talker para síntesis de voz y un vocoder CosyVoice2. El fine-tune se limita a los tensores `tts.*` del Talker; el resto de componentes permanece sin cambios. También se sustituye `assets/system_ref_audio.wav` por una voz de referencia en ruso (procedente de FLEURS ru, CC-BY-4.0) para que las respuestas dúplex se sinteticen con acento ruso.

El entrenamiento del Talker consistió en 12.000 pasos con condicionamiento solo de texto (los estados ocultos del LLM se pusieron a cero), usando como datos RuLibriSpeech train (92,8 h, dominio público) y LibriSpeech clean-100 (30,9 h, CC-BY-4.0), con tokens de voz S3 como objetivos. El autor indica que el modelo aún no se ha entrenado con estados ocultos del LLM y que la calidad en modo dúplex está en evaluación. En 30 frases retenidas de RuLibriSpeech, medido con Whisper large-v3-turbo sin indicación de idioma, se obtiene un CER en ruso del 4,0 % y un WER del 15 % (frente a CER ≈85 % del Talker original, ininteligible); en inglés el CER es del 2,6 % frente al 2,7 % original.

## Capacidades

- Generación de texto y razonamiento heredados del LLM de MiniCPM-o 4.5 (capacidades concretas no detalladas en la información disponible).
- Entrada y salida multimodal (pipeline any-to-any): audio, imagen y texto como entrada; texto y voz como salida.
- Síntesis de voz (TTS) en ruso mediante el Talker ajustado, con voz de referencia en ruso.
- Comprensión de audio mediante el codificador de audio y el tokenizador S3 del modelo base.
- Capacidades multilingües limitadas a ruso e inglés según la model card.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de voz en ruso: el Talker ajustado permite que un asistente conversacional responda en voz alta en ruso con inteligibilidad medida (CER 4,0 %), usando la voz de referencia rusa incluida en `assets/system_ref_audio.wav`.
- Atención al cliente telefónica o por voz en ruso: el pipeline any-to-any acepta audio de entrada y devuelve voz, adecuado para flujos de atención automatizada en ruso con respuestas sintetizadas.
- Lectura de textos en ruso (TTS): dado el entrenamiento sobre RuLibriSpeech y LibriSpeech, el modelo puede convertir texto en voz en ruso para audiolibros, avisos o accesibilidad, aunque la prosodia aún no es natural.
- Sistemas bilingües ruso-inglés: la model card reporta CER del 2,6 % en inglés, por lo que puede emplearse en aplicaciones que alternen ambos idiomas.
- Evaluación e investigación en TTS multilingüe: el checkpoint sirve como punto de partida para estudiar el ajuste del Talker con condicionamiento textual y comparar con el Talker original.
- Despliegue con vLLM en entornos con GPU: el tag `vllm` y el formato FP8 permiten servir el modelo en infraestructura de inferencia estándar, aunque no se detallan requisitos concretos.
- Prototipos de interacción dúplex: el autor está evaluando la calidad en modo dúplex, por lo que es apto para experimentación, no necesariamente para producción estable.

## Benchmarks y rendimiento

| Metrica | MiniCPM-o-4_5-FP8-ru | Talker original |
|---|---|---|
| CER ruso (30 frases RuLibriSpeech, Whisper large-v3-turbo, sin hint de idioma) | 4,0 % | ≈85 % (ininteligible) |
| WER ruso (mismo conjunto) | 15 % | no disponible |
| CER inglés (mismo conjunto) | 2,6 % | 2,7 % |

No se han publicado resultados de benchmarks de LLM (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 9,37 mil millones de parámetros en FP8, el peso de los pesos ronda los 9,4 GB, más overhead de activaciones y del vocoder/codificador de audio.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño de pesos en FP8 sugiere que podría caber en GPUs de consumo de gama alta con suficiente VRAM, pero no hay confirmación en la información.
- Opciones de despliegue: transformers y vLLM (tags declarados); también se menciona onnx entre los tags. No se detallan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inferdyne/MiniCPM-o-4_5-FP8-ru | 9.371.787.666 | no disponible | Any-to-any con TTS en ruso (Talker ajustado) | Apache-2.0 | Hugging Face (65 descargas, 0 likes) |
| axteam/MiniCPM-o-4_5-FP8-dynamic | no disponible | no disponible | Checkpoint base FP8 dinámico sin ajuste de ruso | Apache-2.0 (heredada) | Hugging Face |
| openbmb/MiniCPM-o-4_5 | no disponible | no disponible | Modelo original de OpenBMB, Talker sin ajuste ruso | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos más allá de las métricas de CER/WER del Talker reportadas por el autor.

## Limitaciones y advertencias

- Prosodia y pausas aún no naturales en la voz sintetizada en ruso, según la model card.
- Algunas terminaciones y palabras cortas se pronuncian de forma poco clara (slurred).
- El Talker no se ha entrenado con estados ocultos del LLM; la calidad en modo dúplex está en evaluación y puede no ser estable en producción.
- El ajuste solo cubre el Talker; las capacidades del LLM, codificador de audio y vocoder son las del modelo base y no se han reevaluado.
- Idiomas limitados a ruso e inglés; no hay soporte declarado para otros idiomas.
- Riesgo de alucinación del LLM subyacente: no se han publicado evaluaciones específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento (RuLibriSpeech dominio público, LibriSpeech CC-BY-4.0, FLEURS ru CC-BY-4.0) imponen atribución en el caso de los conjuntos CC-BY.
- Los medios de demostración originales de `assets/` no están incluidos en el repositorio.
- El modelo se publicó en diciembre de 2026 con muy poca tracción (65 descargas, 0 likes), por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/inferdyne/MiniCPM-o-4_5-FP8-ru
- Modelo base FP8: https://huggingface.co/axteam/MiniCPM-o-4_5-FP8-dynamic
- Modelo original: https://huggingface.co/openbmb/MiniCPM-o-4_5
