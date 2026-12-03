# KhanUmirzakoff/kotib-uzbek-stt-v1-gguf

## Resumen

kotib-uzbek-stt-v1-gguf es una conversion al formato GGUF del modelo de reconocimiento automatico del habla Kotib/uzbek_stt_v1, especializado en uzbek. Lo publica KhanUmirzakoff y deriva del fine-tune original de Kotib, que a su vez parte de openai/whisper-medium. El modelo resuelve la transcripcion de audio en uzbek, un idioma con escasa representacion en los sistemas ASR genericos, y su empaquetado en GGUF busca facilitar el despliegue en aplicaciones de dictado ligeras.

La relevancia practica esta en el formato y la cuantizacion: se distribuye como un unico fichero Q8_0 de 831.538.240 bytes (aproximadamente 0,8 GB), pensado para transcribe.cpp y para la aplicacion de dictado Shivir. Con 763.874.400 parametros, mantiene la arquitectura Whisper de tamano medium, pero rebaja el peso en disco frente a los pesos en safetensors.

El autor advierte de dos decisiones de decodificacion importantes: forzar el idioma a uzbek, porque la deteccion automatica no es fiable, y desactivar los tokens de marca temporal, ya que en el conjunto de desarrollo FLEURS uz la decodificacion con timestamps llego a costar hasta 16 puntos de WER en algunos de estos fine-tunes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de tipo Whisper (base: openai/whisper-medium) |
| Parametros totales | 763.874.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper medium, 30 s por segmento) |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | uzbek (uz) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (kotib-uzbek-stt-v1-Q8_0.gguf, 831.538.240 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper medium: un transformer encoder-decoder con atencion completa, disenado para transcribir segmentos de audio de hasta 30 segundos. Los pesos originales proceden del fine-tune Kotib/uzbek_stt_v1 sobre openai/whisper-medium, orientado exclusivamente al uzbek. Esta publicacion no reentrena el modelo: convierte los safetensors a GGUF con `convert-whisper.py` de transcribe.cpp y despues cuantiza a Q8_0 con `transcribe-quantize`.

Los ficheros auxiliares que el fine-tune no incluye (`tokenizer.json`, `preprocessor_config.json`, `generation_config.json`) se tomaron de openai/whisper-medium. No se detallan en la informacion disponible el volumen de datos de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o ajuste por preferencias; esos datos corresponden a la model card del modelo base original.

## Capacidades

- Transcripcion de voz a texto en uzbek, con decodificacion forzada al idioma `uz`.
- Reconocimiento de audio en segmentos de hasta 30 segundos, propio de Whisper medium.
- Decodificacion sin tokens de marca temporal, recomendada por el autor para reducir WER.
- Ejecucion en transcribe.cpp, con soporte para el ecosistema de dictado Shivir.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingue: limitada al uzbek; la deteccion automatica de idioma se desaconseja.

## Casos de uso

- Dictado por voz en uzbek: integrado en la aplicacion Shivir mediante transcribe.cpp, el modelo convierte el habla del usuario en texto con un fichero Q8_0 de menos de 1 GB, adecuado para ejecucion local.
- Transcripcion de reuniones y notas de voz: al procesar segmentos de 30 segundos, permite trocear grabaciones largas y transcribirlas por bloques en uzbek.
- Subtitulado de contenido en uzbek: util para generar transcripciones de videos o podcasts en un idioma con poca cobertura en ASR comercial, desactivando marcas temporales si no se necesitan.
- Archivado y busqueda de audio: convertir entrevistas o archivos sonoros en uzbek a texto indexable para busqueda posterior.
- Asistentes de voz en uzbek: servir como capa STT en pipelines de voz a texto dentro de asistentes o interfaces conversacionales locales.
- Prototipado en entornos con recursos limitados: el tamano reducido del GGUF Q8_0 facilita desplegar ASR en uzbek en maquinas sin GPU dedicada, siempre que se use transcribe.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una referencia cualitativa: en FLEURS uz dev, la decodificacion con marcas temporales costo hasta 16 puntos de WER en algunos de estos fine-tunes, motivo por el que se recomienda decodificar sin timestamps.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa unos 0,8 GB; la inferencia requiere espacio adicional para activaciones y buffers, por lo que se estima un consumo moderado, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabe en GPUs de consumo como una RTX 3060 o superiores, pero no hay datos oficiales de compatibilidad.
- Cabe en GPU de consumo: si, por el tamano del fichero (menos de 1 GB), aunque no se documentan pruebas concretas.
- Opciones de despliegue: transcribe.cpp (herramienta para la que se publica el GGUF). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kotib-uzbek-stt-v1-gguf | 763.874.400 | 30 s por segmento (Whisper medium) | uz | Apache-2.0 | GGUF Q8_0 |
| Kotib/uzbek_stt_v1 (base) | no disponible | 30 s por segmento (Whisper medium) | uz | Apache-2.0 | safetensors |
| openai/whisper-medium | 769 M | 30 s por segmento | multilingue | MIT (modelo original) | safetensors, otros |

La comparacion con whisper-medium es la mas directa, ya que el fine-tune parte de el: misma arquitectura y tamano, pero especializado en uzbek y distribuido en GGUF. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- La deteccion automatica de idioma no es fiable segun el autor; hay que forzar `uz`.
- La decodificacion con tokens de marca temporal puede degradar el WER de forma notable (hasta 16 puntos en FLEURS uz dev).
- Modelo monolingue: solo uzbek; no se debe esperar buen rendimiento en otros idiomas.
- Riesgo de alucinacion y errores en audio con ruido, acentos o vocabulario especializado no documentado.
- No se detallan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se debe mantener la atribucion a los autores originales y cumplir la seccion 4b sobre cambios, tal como indica la model card.
- Solo se publica cuantizacion Q8_0; no hay variantes mas ligeras ni datos de rendimiento en produccion.
- El despliegue esta ligado a transcribe.cpp; no se confirma compatibilidad con otros runners.

## Enlaces

- Hugging Face: https://huggingface.co/KhanUmirzakoff/kotib-uzbek-stt-v1-gguf
- Modelo base: https://huggingface.co/Kotib/uzbek_stt_v1
- Modelo de partida: https://huggingface.co/openai/whisper-medium
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
