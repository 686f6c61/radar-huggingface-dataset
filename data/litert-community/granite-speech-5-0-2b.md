# litert-community/granite-speech-5.0-2b

## Resumen

`litert-community/granite-speech-5.0-2b` es la conversion a LiteRT-LM de [ibm-granite/granite-speech-5.0-2b](https://huggingface.co/ibm-granite/granite-speech-5.0-2b), el modelo compacto de voz-lenguaje de IBM para reconocimiento de voz multilingue y traduccion de voz en ingles, frances, aleman, espanol, portugues y japones, con traduccion adicional de ingles a italiano y mandarin. El repositorio lo mantiene la comunidad `litert-community` y esta orientado a ejecucion en dispositivo (on-device) en moviles y hardware de borde mediante LiteRT-LM, con ficheros `.litertlm` listos para ejecutarse sin servidor.

El modelo tiene aproximadamente 2.300 millones de parametros: un codificador de voz conformer de 16 capas, un query transformer de 2 capas con ventana que convierte cada 0,3 s de salida del codificador en 3 embeddings (10 por segundo de audio) y un modelo de lenguaje Granite de 40 capas construido a partir de un checkpoint intermedio de granite-4.0-1b-base. Acepta audio de 16 kHz y devuelve la transcripcion o la traduccion. La relevancia actual esta en que demuestra que una pila ASR + LLM de ~2,3B puede ejecutarse en la GPU de un movil (en un Galaxy S26 transcribe un clip de 9,9 s en 2,47 s con el primer token a 1,21 s).

La licencia es Apache 2.0. El repositorio ocupa 14,2 GB e incluye dos variantes de fichero con distinta ventana de contexto (2.048 y 4.096 tokens) y distintos modos de ejecucion del codificador de audio (GPU o CPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer de 16 capas (codificador de voz) + query transformer de 2 capas + LLM Granite de 40 capas (base: granite-4.0-1b-base) |
| Parametros totales | Aproximadamente 2.300 millones (2,3B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (`_ekv2048`) o 4.096 tokens (`granite-speech-5.0-2b.litertlm`) en la cache KV |
| Tipos de cuantizacion | Peso int8 (un scale por canal de salida) en el LLM y en la tabla de embeddings; audio encoder en float16 computado en float32 |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, japones; traduccion adicional ingles a italiano y mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); IBM publica tambien GGUF y ONNX en repositorios separados |

## Arquitectura y entrenamiento

El modelo combina un frontend de log-mel a 16 kHz, un codificador conformer de 16 capas y un query transformer de 2 capas con ventana que reduce la tasa de tramas: transforma cada 0,3 s de salida del codificador en 3 embeddings, es decir, 10 embeddings por segundo de audio. Esos embeddings se proyectan al espacio del modelo de lenguaje, un Granite de 40 capas derivado de un checkpoint intermedio de granite-4.0-1b-base.

La conversion a LiteRT-LM usa litert-torch 0.10.0 y litert-lm-builder 0.19.1 sobre LiteRT-LM 0.19.1. El LLM y la tabla de embeddings se cuantizan a int8 (un scale por canal de salida). El audio encoder se reescribe con operaciones que acepta la GPU (tensores de rango 4 o menos, sin `GATHER_ND`) en weights float16 con computo en float32. Se incluyen firmas de prefill de 64, 256 y 1.024 tokens y el tokenizer original byte a byte (zlib-compressed en el contenedor). No se mencionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion disponible.

El 17 de noviembre de 2026 se reemplazo `granite-speech-5.0-2b.litertlm` por una version cuyo grafo de prefill y decode esta reescrito para la GPU, sin cambiar los pesos: en un Galaxy S26 la decodificacion del LLM pasa de 15,0 a 25,9 tokens/s tras un prefill de 1.024 tokens. Esa version nueva solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, frances, aleman, espanol, portugues y japones.
- Traduccion de voz en los seis idiomas anteriores y traduccion adicional de ingles a italiano y mandarin.
- Prompt-based: acepta una instruccion de texto para controlar la tarea (por ejemplo, "transcribe the speech with proper punctuation and capitalization").
- Formato de mensaje: un item de audio seguido de la instruccion de texto, con la plantilla `USER: <|audio|>{instruction}\n ASSISTANT:` y token de parada `<|end_of_text|>` (100257), sin token de inicio.
- Ejecucion en dispositivo con LiteRT-LM en CPU o GPU, con el codificador de audio y el LLM como grafos separados.
- Segmentos de audio recomendados de hasta ~2 minutos por el propio fabricante.
- Sin soporte documentado de tool calling, agentes, vision, audio bidireccional u otras modalidades en la informacion disponible.

## Casos de uso

- **Dictado y notas de voz en moviles**: integrado via LiteRT-LM en una app Android, el modelo transcribe en el dispositivo sin subir audio a la nube; el primer token llega en ~1,2 s en un Galaxy S26 para un clip de 9,9 s, lo que permite percibir respuesta inmediata.
- **Transcripcion de reuniones o entrevistas por bloques**: con segmentos de hasta ~116-152 s en la variante `_ekv2048` (contexto 2.048) o hasta ~234-307 s en la variante de 4.096, se pueden procesar llamadas y grabaciones divididas en tramos con un pipeline local.
- **Subtitulado y accesibilidad sin conexion**: el modelo admite instrucciones de puntuacion y capitalizacion, lo que permite generar subtitulos legibles para apps de accesibilidad en entornos sin red.
- **Traduccion de voz en atencion al publico**: para turnos cortos de conversacion en los seis idiomas soportados (mas italiano y mandarin desde ingles), el modelo puede traducir la intervencion del usuario en el propio dispositivo.
- **Transcriptor en dispositivos de borde (kioscos, IoT, vehiculos)**: al empaquetarse en `.litertlm` y ocupar ~2,8 GB en disco, puede desplegarse en equipos sin GPU dedicada, ejecutando el encoder en CPU.
- **Evaluacion de calidad de ASR en entornos multilingues**: investigadores pueden comparar en local el rendimiento del modelo en espanol, frances, aleman, portugues y japones sin depender de APIs externas, usando las variantes GGUF u ONNX de IBM para otros runtimes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, WER/BLEU estandar) en la informacion disponible. Los datos de rendimiento proporcionados son de latencia en un Galaxy S26:

| Medida | `_ekv2048` (encoder en GPU) | `_ekv2048` (LLM en CPU) | `granite-speech-5.0-2b.litertlm` (LLM en GPU) | `granite-speech-5.0-2b.litertlm` (LLM en CPU) |
|---|---|---|---|---|
| Audio maximo por mensaje | 116-152 s | 116-152 s | 234-307 s | 234-307 s |
| Primer texto (clip 9,9 s) | 1,21 s | 1,44 s | 3,83 s | 5,16 s |
| Transcripcion completa (clip 9,9 s) | 2,47 s | 3,08 s | 5,87 s | 7,65 s |

Ademas, la version de `granite-speech-5.0-2b.litertlm` del 17 de noviembre de 2026 decodifica 25,9 tokens/s tras un prefill de 1.024 tokens en la GPU de un Galaxy S26, frente a 15,0 tokens/s de la version anterior. Los rangos de audio por mensaje corresponden al clip mas largo que cabe para respuestas de longitud maxima, percentil 95 y mediana sobre 220 clips de prueba.

## Requisitos de hardware

- **Tamano en disco**: 2,82 GB (`_ekv2048.litertlm`) y 2,85 GB (`granite-speech-5.0-2b.litertlm`); el repositorio completo ocupa 14,2 GB.
- **VRAM estimada**: no disponible de forma explicita; el LLM usa pesos int8 (~1,63 GB en el grafo de prefill/decode mas ~205 MB de embeddings) y el encoder de audio ~0,94-0,96 GB en float16, por lo que la huella en GPU movil ronda los 2,8-3 GB.
- **GPU recomendadas**: el autor reporta ejecucion en GPU de Galaxy S26 (SoC movil). No se publican datos para A100, H100 ni RTX 4090 en esta conversion.
- **Consumer GPU**: cabe en moviles de gama alta con GPU Adequada (ejecucion demostrada en Galaxy S26); no se documenta soporte en GPUs de escritorio.
- **Opciones de despliegue**: LiteRT-LM 0.19.0-0.19.2 (runtime usado en las pruebas); IBM publica tambien GGUF y ONNX en repositorios independientes para otros runtimes.
- **Latencia y throughput**: primer token a 1,21 s y transcripcion completa de 9,9 s en 2,47 s con `_ekv2048` en GPU; 25,9 tokens/s de decodificacion tras prefill de 1.024 tokens en la version de `granite-speech-5.0-2b.litertlm` del 17 de noviembre de 2026.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de ASR o speech-language de tamano similar.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| granite-speech-5.0-2b (LiteRT-LM) | ~2,3B | 2.048 / 4.096 tokens KV | Apache 2.0 | Conversion on-device de IBM granite-speech-5.0-2b |
| granite-speech-5.0-2b-GGUF (IBM) | ~2,3B | No disponible | Apache 2.0 | Mismos pesos en formato GGUF |
| granite-speech-5.0-2b-ONNX (IBM) | ~2,3B | No disponible | Apache 2.0 | Mismos pesos en ONNX |

## Limitaciones y advertencias

- **Duracion de audio**: IBM recomienda segmentos de hasta ~2 minutos; en la variante `_ekv2048` el limite real es de 116-152 s segun la longitud de la respuesta, y en la variante de 4.096 tokens de 234-307 s. Clips mas largos no caben en la cache KV.
- **Una sola pieza de audio por mensaje**, seguida de la instruccion textual; no se documenta soporte para multiples audios en un mismo turno.
- **Idiomas**: ASR solo en seis idiomas; traduccion solo en esos seis mas ingles a italiano y mandarin. No hay cobertura documentada de otros idiomas.
- **Compatibilidad de runtime**: la version de `granite-speech-5.0-2b.litertlm` del 17 de noviembre de 2026 solo se ha probado con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores no fueron probadas con ese fichero. `_ekv2048.litertlm` no se reemplazo en esa fecha.
- **Mediciones parciales**: las mediciones del card sobre `granite-speech-5.0-2b.litertlm` corresponden a ficheros anteriores con ese nombre, salvo las que se refieren explicitamente al fichero del 17 de noviembre de 2026.
- **Sesgos y alucinacion**: no disponible en la informacion proporcionada; como modelo de ASR + LLM, existe riesgo de alucinacion en audio ruidoso o silencios, pero no se documenta.
- **Licencia**: Apache 2.0 permite uso comercial; se debe conservar la atribucion correspondiente.
- **Ambito**: conversión comunitaria de terceros (`litert-community`), no publicada por IBM; las garantias de soporte dependen de la comunidad y del proyecto LiteRT-LM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-speech-5.0-2b
- Modelo base original: https://huggingface.co/ibm-granite/granite-speech-5.0-2b
- GGUF oficial de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-2b-GGUF
- ONNX oficial de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-2b-ONNX
- LiteRT-LM (proyecto runtime): https://github.com/google-ai-edge/LiteRT-LM
- granite-4.0-1b-base (modelo del LLM): https://huggingface.co/ibm-granite/granite-4.0-1b-base
