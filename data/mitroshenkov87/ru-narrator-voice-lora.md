# Mitroshenkov87/ru-narrator-voice-lora

## Resumen

`ru-narrator-voice-lora` es un adaptador LoRA de tipo PEFT publicado por Mitroshenkov87 sobre el modelo de síntesis de voz Qwen3-TTS-12Hz-1.7B, en su variante rusa con seguimiento de acentos (`Mitroshenkov87/meais-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf`). El adaptador esculpe una voz masculina calmada de narrador en ruso, pensada originalmente para el cortometraje "Что будет, если пёрнуть в чёрную дыру?".

El problema que resuelve es acotado pero real: conseguir un timbre concreto (el locutor Mark Chulsky, de LibriVox) sobre un TTS ruso de 1,7 B parámetros sin reentrenar el modelo base. Para ello se usaron unos 20 minutos de habla (231 clips, 12 en reserva) extraídos del shard `data/train-00021-of-00024.parquet` de Russian LibriSpeech (`istupakov/russian_librispeech`, CC BY 4.0).

Es relevante como ejemplo de ajuste de timbre con recursos mínimos (un solo paso de entrenamiento, rank 16) y de la cadena de dependencias que arrastra: adaptador LoRA sobre un fine-tune sobre un mirror sobre un modelo Qwen3-TTS, con licencia compuesta Apache-2.0 más No Capture 1.0. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-TTS-12Hz-1.7B; se aplica solo a las proyecciones de atención y MLP del módulo talker (`--exclude_code_predictor`) |
| Parametros totales | No disponible (LoRA con rank 16 y alpha 32; el modelo base tiene 1,7 B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de texto a voz) |
| Tipos de cuantizacion | No disponible (inferencia de referencia en bf16) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Apache-2.0 AND LicenseRef-NoCapture-1.0 (SPDX: `apache-2.0-and-nocapture-1.0`) |
| Formato de pesos | safetensors (`adapter/` en formato PEFT LoRA, más `speaker_embedding.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-TTS-12Hz-1.7B, un TTS de 1,7 B parámetros con frecuencias de muestreo de tokens de 12 Hz, en una variante rusa ajustada para respetar marcas de acento (combinación de acento agudo U+0301 tras la vocal tónica). Sobre ese base se entrena un adaptador LoRA de rango 16 y alpha 32, en bf16, con tasa de aprendizaje 2e-5, aplicado exclusivamente a las proyecciones de atención y MLP del talker y excluyendo el code predictor (`--exclude_code_predictor`). El checkpoint publicado corresponde al paso 8 de entrenamiento; se incluye el script `train_lora.py` y el registro `train_log.json`.

Los datos de entrenamiento proceden de grabaciones en dominio público del lector de LibriVox Mark Chulsky, tomadas del corpus Russian LibriSpeech (`istupakov/russian_librispeech`, CC BY 4.0), shard `data/train-00021-of-00024.parquet`. Se emplearon aproximadamente 20 minutos de habla repartidos en 231 clips, con 12 clips reservados para evaluación. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineamiento, ni el número total de tokens de audio de entrenamiento más allá de la duración indicada.

## Capacidades

- Síntesis de voz (text-to-speech) en ruso con una voz masculina concreta, calmada y de narración.
- Clonación de voz por referencia: la API de inferencia acepta `ref_audio` y `ref_text` mediante `generate_voice_clone`.
- Seguimiento de marcas de acento silábico introducidas como U+0301 tras la vocal tónica, heredado del fine-tune base.
- Inferencia en bf16 con `Qwen3TTSModel` de la librería `qwen_tts` más `peft` y `soundfile`.
- Capacidad de ajuste continuado: se publican el script de entrenamiento y el log, de modo que el adaptador es reproducible y extensible.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio de entrada distinto de la referencia de voz, ni otros idiomas aparte del ruso.

## Casos de uso

- Narración de cortometrajes y piezas animadas breves: es el uso original del adaptador, que produce una voz de narrador masculino en ruso a partir de texto con marcas de acento, adecuada para doblaje o locución de clips cortos.
- Locución de contenido educativo en ruso: audiolibros breves, resúmenes de clase o explicaciones técnicas donde se necesita un timbre consistente y tranquilo y el texto incluye tecnicismos con acento no trivial.
- Prototipado de asistentes de voz en ruso: clonar una voz de catálogo concreta para maquetas de experiencia de usuario antes de invertir en grabación profesional.
- Generación de voces para vídeos de canales divulgativos: el adaptador permite una voz estable por episodio sin depender de un locutor humano, siempre que el texto se marque con acentos.
- Datos sintéticos de habla rusa para evaluación de ASR: generar audio controlado con texto conocido y transcripción exacta para medir la tasa de error de sistemas de reconocimiento.
- Recreación de timbres de dominio público: al provenir de grabaciones de LibriVox en dominio público, encaja en proyectos que quieren voces históricas o de catálogo sin licencias de terceros adicionales, siempre bajo las cláusulas No Capture.
- Personalización por adaptadores: con `train_lora.py` se puede reentrenar el adaptador para otro locutor o estilo sin tocar el base de 1,7 B, útil en equipos con un único GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB, pero la inferencia requiere cargar el modelo base Qwen3-TTS-12Hz-1.7B en bf16; la VRAM efectiva la marca prácticamente el base, no el adaptador. No se publican mediciones de memoria en la información disponible.
- la cadena de inferencia del autor usa `device_map="cuda:0"` y dtype `torch.bfloat16`, lo que supone una GPU con soporte de bf16 (Ampere o posterior).
- GPU recomendadas: no disponible como dato publicado; por el tamaño del base (1,7 B) sería razonable esperar consumo propio de una GPU de gama media-alta en bf16, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: no disponible como afirmación contrastada; el tamaño de 1,7 B en bf16 lo hace plausible en tarjetas con bf16, pero no hay números publicados.
- Opciones de despliegue documentadas: librería `qwen_tts` con `Qwen3TTSModel.from_pretrained` y `peft.PeftModel.from_pretrained` sobre el módulo talker; también `soundfile` para escribir el WAV. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables por defecto a TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ru-narrator-voice-lora` | LoRA de TTS sobre Qwen3-TTS-1.7B | LoRA rank 16 / base 1,7 B | No aplica | Apache-2.0 AND No Capture 1.0 | Hugging Face, 0 descargas, 0 likes |
| `Mitroshenkov87/meais-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf` | Fine-tune completo ruso del base (con acentos) | 1,7 B | No aplica | Apache-2.0 | Hugging Face |
| `shib79/qwen3-tts-12hz-1.7b-ru-stress-cf` | Fine-tune original ruso con acentos | 1,7 B | No aplica | Apache-2.0 | Hugging Face |
| `istupakov/russian_librispeech` | Corpus de habla rusa (no es un modelo) | No aplica | No aplica | CC BY 4.0 | Hugging Face |

No se han identificado en la información disponible otros adaptadores LoRA de narrador ruso comparables ni resultados de calidad, de modo que la comparación se limita a estas piezas de la cadena de dependencias.

## Limitaciones y advertencias

- Licencia compuesta: Apache-2.0 más No Capture 1.0. La segunda cláusula añade restricciones que no están en Apache-2.0; conviene revisar `ADDITIONAL-TERMS-nocapture.md` antes de cualquier uso comercial o de redistribución.
- Estructura de dependencias poco robusta: el adaptador depende de un mirror de terceros sobre otro fine-tune del base; un cambio o retirada del mirror invalida la carga.
- Entrenamiento mínimo: solo 8 pasos, un rango LoRA de 16 y unos 20 minutos de audio (231 clips). No es un ajuste afinado para producción ni hay evaluación de calidad publicada.
- Dominio muy acotado: el timbre proviene de un único locutor, Mark Chulsky, y de los clips seleccionados de un shard concreto de Russian LibriSpeech; no se documenta generalización a otros estilos ni a otros textos.
- Idioma único: ruso. No hay soporte multilingüe documentado, y los textos sin marcas de acento U+0301 no aprovecharán el rasgo diferencial del base.
- La combinación de habla sintética de un locutor de dominio público no elimina riesgos éticos ni de uso; la cláusula No Capture apunta a vetar la captura de la voz generada, pero no sustituye una revisión legal propia.
- Riesgo de artefactos tanto en el timbre como en la pronunciación de esdrújulas o extranjerismos, típico de TTS ruso, y no evaluado en la documentación.
- Cero descargas y cero likes en el momento de la ficha: no hay validación de la comunidad ni retroalimentación pública.
- La inferencia de referencia requiere bf16 y CUDA, lo que excluye CPU sin reescritura del código de clonación.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Mitroshenkov87/ru-narrator-voice-lora
- Modelo base: https://huggingface.co/Mitroshenkov87/meais-mirror-qwen3-tts-12hz-1.7b-ru-stress-cf
- Fine-tune ruso original: https://huggingface.co/shib79/qwen3-tts-12hz-1.7b-ru-stress-cf
- Corpus de grabaciones: https://huggingface.co/datasets/istupakov/russian_librispeech
- Archivos incluidos en el repo: `adapter/`, `speaker_embedding.safetensors`, `train_log.json`, `train_lora.py`, `LICENSE-apache-2.0.txt`, `ADDITIONAL-TERMS-nocapture.md`
