# alklaf-audio/alfareed-tts-models

## Resumen

Alfareed TTS Models es una conversión a formato GGUF del modelo NightPrince/Fasih-TTS-V1, un sistema de síntesis de voz (text-to-speech) en árabe estándar moderno con una única voz masculina profesional, afinado a partir de Coqui XTTS v2. Lo publica el usuario alklaf-audio en Hugging Face y está pensado para ejecutarse con la librería audio.cpp, que implementa la familia de modelos `xtts_v2`.

El modelo resuelve la necesidad de generar audio en árabe de forma local y ligera: los pesos se distribuyen en dos ficheros GGUF (el modelo autorregresivo GPT-2 con el codificador de condicionamiento y el vocoder HiFi-GAN con el codificador de hablante ResNet SE), con un total de unos 434 millones de parámetros y un tamaño de repositorio de 1,0 GB. Es relevante porque permite inferencia TTS en CPU con un consumo de memoria moderado, sin depender de servicios en la nube, y porque la conversión se hizo con un script de bajo consumo de RAM (unos 190 MB en pico).

El contexto de uso es acotado: un solo idioma (árabe), una sola voz de referencia y una licencia heredada de Coqui que condiciona el uso comercial. No hay datos publicados de benchmarks ni métricas de calidad objetivas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XTTS v2: GPT-2 autorregresivo + codificador de condicionamiento (6 bloques) + perceiver resampler (2 capas) + vocoder HiFi-GAN + codificador de hablante ResNet SE |
| Parametros totales | 434.170.538 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 en pesos, F32 en normas y sesgos (ficheros GGUF); no se documentan otras cuantizaciones |
| Idiomas soportados | arabe (ar) |
| Licencia | Coqui Public Model License (coqui-public-model-license) |
| Formato de pesos | GGUF (xtts-v2-gpt.gguf, xtts-v2-vocoder-f16.gguf) + config.json y vocab.json |
| Tamano del repositorio | 1,0 GB |
| Libreria de inferencia | audio.cpp (familia xtts_v2) |
| Modelo base | NightPrince/Fasih-TTS-V1 |
| Tokenizer | 6681 tokens, 8532 merges (embebido en el GGUF del GPT) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura XTTS v2 de Coqui: un GPT-2 autorregresivo que genera tokens de audio condicionado por un codificador de texto y un codificador de hablante, un perceiver resampler de dos capas que proyecta las representaciones de condicionamiento, y un vocoder HiFi-GAN que convierte las representaciones mel en forma de onda. El codificador de hablante es una red ResNet SE que extrae el embedding de la voz de referencia, lo que permite clonar o fijar el timbre a partir de un fichero WAV.

La conversión a GGUF se realizó con una variante de bajo consumo de memoria del script `tools/community_models/convert_xtts_v2_to_gguf.py` de audio.cpp: el checkpoint se carga con `torch.load(..., mmap=True)` y cada tensor se vuelca en streaming al fichero GGUF, manteniendo la RAM anónima en pico alrededor de 190 MB. Los nombres, orden, formas y convenciones de dtype de los tensores siguen los ficheros de referencia `onicubag/xTTSv2-GGUF`, y las estadísticas mel (`xtts.mel_stats`) se embeben como metadatos GGUF en el fichero del GPT, de modo que no hace falta el fichero auxiliar `mel_norms.bin`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El modelo base Fasih-TTS-V1 es un fine-tuning de Coqui XTTS v2 sobre árabe estándar moderno con una voz masculina profesional.

## Capacidades

- Síntesis de voz (text-to-speech) en árabe estándar moderno a partir de texto.
- Clonación o fijación de voz mediante un fichero de referencia WAV (`--voice-ref`), gracias al codificador de hablante ResNet SE.
- Generación de audio en formato WAV mediante la CLI de audio.cpp.
- Inferencia en CPU con backend `cpu` y control de hilos (`--threads`), lo que permite ejecución sin GPU.
- Soporte de la familia `xtts_v2` dentro de audio.cpp, con selección de idioma mediante `--language ar`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento.

## Casos de uso

- Locución de contenidos en árabe: generación de narraciones para vídeos, audiolibros o pódcasts en árabe estándar con una voz masculina consistente, usando el modelo en local con audio.cpp y sin coste por petición.
- Atención al cliente con respuestas de voz: integración en un sistema de IVR o chatbot que convierta respuestas de texto en audio en árabe, aprovechando la inferencia en CPU para desplegar en servidores sin GPU.
- Accesibilidad: conversión de textos en árabe (noticias, documentación, avisos) a audio para usuarios con discapacidad visual, con un pipeline batch que recorre ficheros de texto y genera WAV.
- Prototipado de asistentes de voz: evaluación rápida de la calidad de la voz y del pipeline TTS en árabe antes de invertir en un modelo mayor o en un servicio gestionado.
- Generación de avisos y anuncios automatizados: síntesis de mensajes cortos en árabe para sistemas de megafonía, transporte o alertas, donde el tamaño de 1,0 GB y la ejecución en CPU facilitan el despliegue en dispositivos modestos.
- Investigación en TTS para árabe: uso del modelo como línea base reproducible en formato GGUF para comparar vocoders, codificadores de hablante o estrategias de cuantización dentro de audio.cpp.
- Doblaje o locución de referencia con voz fija: al estar afinado sobre una única voz masculina profesional, es adecuado para proyectos que requieren coherencia de timbre en todos los clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos suman unos 434 millones de parámetros en F16 (aproximadamente 0,87 GB para el GPT y 0,076 GB para el vocoder), por lo que la huella en memoria es inferior a 1 GB en pesos.
- GPU recomendadas: no se documentan; el modelo está pensado para el backend `cpu` de audio.cpp.
- Cabe en GPU de consumo: sí, por tamaño de pesos (menos de 1 GB en F16), aunque no se publican requisitos ni pruebas en GPU concretas.
- Opciones de despliegue: audio.cpp mediante `audiocpp_cli --task tts --family xtts_v2 --model <dir> --backend cpu --threads 4 --language ar --text "..." --voice-ref reference.wav --out out.wav`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Alfareed TTS Models (este) | 434.170.538 | no disponible | arabe | Coqui Public Model License | GGUF (audio.cpp) | Hugging Face, 0 descargas, 0 likes |
| NightPrince/Fasih-TTS-V1 | no disponible | no disponible | arabe | no disponible | checkpoint original (no GGUF) | Hugging Face (modelo base) |
| onicubag/xTTSv2-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF (referencia de conversión) | Hugging Face |
| Coqui XTTS v2 | no disponible | no disponible | multilingue | Coqui Public Model License | checkpoint original | Coqui / Hugging Face |

La comparativa se limita a los modelos mencionados en la información disponible; no hay datos de rendimiento ni de parámetros para las alternativas más allá de lo indicado.

## Limitaciones y advertencias

- Un solo idioma (árabe) y una sola voz masculina profesional; no hay soporte multilingüe documentado.
- Licencia Coqui Public Model License heredada de Coqui XTTS v2 y Fasih-TTS-V1: restringe el uso comercial y conviene revisar sus términos antes de desplegar en producción.
- Riesgo de alucinación o artefactos de audio: no se publican métricas de calidad (MOS, WER, similitud de hablante) que permitan acotar el riesgo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (20 de diciembre de 2026): no hay evidencia de uso ni de validación por la comunidad.
- Solo se distribuyen pesos en F16/F32 en GGUF; no se documentan cuantizaciones más agresivas que reduzcan aún más el consumo de memoria.
- Depende de audio.cpp y de la familia `xtts_v2`; no se documenta compatibilidad con otros runtimes.
- No se documentan sesgos conocidos, longitud máxima de texto de entrada ni límites de contexto.
- El modelo base es un fine-tuning de XTTS v2; cualquier limitación de la arquitectura original (por ejemplo, dependencia de la calidad de la voz de referencia) se hereda.

## Enlaces

- Hugging Face: https://huggingface.co/alklaf-audio/alfareed-tts-models
- Modelo base: https://huggingface.co/NightPrince/Fasih-TTS-V1
- Referencia de conversión GGUF: https://huggingface.co/onicubag/xTTSv2-GGUF
- Repositorio audio.cpp: https://github.com/whoseron/audio.cpp
- Licencia Coqui Public Model License: https://coqui.ai/cpml
