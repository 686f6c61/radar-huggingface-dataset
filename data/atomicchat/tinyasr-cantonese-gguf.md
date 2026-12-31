# AtomicChat/TinyASR-Cantonese-GGUF

## Resumen

TinyASR-Cantonese-GGUF es una versión cuantizada en formato GGUF del modelo de reconocimiento automático de voz TinyASR, afinado específicamente para cantonés (yue). Lo publica AtomicChat, el equipo detrás de la aplicación Atomic Chat, y parte del checkpoint original de TelegramMessenger/TinyASR. El modelo resuelve la transcripción de audio cantonés en local y sin conexión, con un tamaño muy reducido que permite ejecutarlo en CPU.

La relevancia de esta ficha radica en su tamaño: unos 67,8 millones de parámetros y apenas 77,52 MB en cuantización Q8_0 (47,90 MB en Q4_0), con un rendimiento medido de 6,93 % CER en Common Voice 22 y 10,56 % CER en FLEURS con Q8_0. Es una alternativa ligera para aplicaciones que necesitan ASR offline en cantonés sin depender de servicios en la nube.

Se distribuye en dos cuantizaciones GGUF preparadas para el runtime audio.cpp, con soporte de Silero VAD incluido y bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyASR (familia Zapformer; arquitectura exacta no detallada en la información disponible) |
| Parámetros totales | 67.855.266 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 y Q4_0 (GGUF); Q4_0 preserva matrices seleccionadas a 8 bits y ambos formatos mantienen filas no alineadas y parámetros pequeños en mayor precisión |
| Idiomas soportados | Cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el checkpoint base es FP32) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint original yue FP32 de TelegramMessenger/TinyASR, conservando su tokenizer, y fue afinado por AtomicChat durante 300 actualizaciones con cómputo BF16 y pesos maestros FP32. El corpus de entrenamiento combinó 7.321 clips de Common Voice 22 (8,16 horas) y 861 clips de FLEURS (2,68 horas), con pesos de muestreo del 80 % y el 20 % por clip respectivamente. Ambos GGUF provienen del mismo checkpoint final y la conversión usó el paquete de runtime para metadatos estructurales, tokenizer y decisiones de precisión.

La infraestructura de inferencia descrita se apoya en audio.cpp con un parche específico de Zapformer, soporte de Silero VAD incluido en ambas descargas y decodificación con cuatro haces sobre CPU. La información disponible no detalla los datos de preentrenamiento del modelo base ni si se empleó RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en cantonés (yue) a partir de audio WAV de 16 kHz mono.
- Reconocimiento offline, sin dependencia de servicios en la nube.
- Ejecución en CPU con un solo hilo y decodificación por haces (num_beams=4 en la evaluación publicada).
- Detección de actividad de voz integrada mediante Silero VAD en ambos archivos GGUF.
- Dos niveles de cuantización (Q8_0 y Q4_0) que permiten elegir entre precisión y tamaño.
- Integración con audio.cpp mediante el backend `tinyasr` y la familia de modelos `asr`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio bidireccional en la información disponible.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles offline: el modelo puede convertir grabaciones en cantonés a texto en dispositivos sin conexión gracias a sus 47,90–77,52 MB de peso y su ejecución en CPU.
- Subtitulado de contenido audiovisual en cantonés: con una CER de 6,93 % en Common Voice 22 (Q8_0), es adecuado para generar borradores de subtítulos sobre audio conversacional o de lectura.
- Asistentes de voz locales: puede integrarse en aplicaciones de escritorio que transcriban comandos o dictado en cantonés sin enviar audio a servidores externos.
- Archivado y búsqueda de audio histórico: transcripción por lotes de grabaciones en cantonés para indexarlas y hacerlas consultables.
- Investigación en ASR de bajos recursos: como referencia ligera de código abierto para comparar técnicas de cuantización o afinado en cantonés.
- Sistemas de accesibilidad: dictado por voz en cantonés para personas con movilidad reducida que requieran entrada de texto en aplicaciones locales.
- Pipelines de evaluación de modelos ASR: el modelo sirve como baseline reproducible con métricas CER/WER publicadas sobre Common Voice 22 y FLEURS.

## Benchmarks y rendimiento

Resultados sobre Common Voice 22 (300 clips de test, 249 hablantes) y FLEURS (primeras 100 cadenas de referencia distintas del split yue_hant_hk test), decodificados con CPU, un hilo y cuatro haces:

| Modelo | CV22 CER | CV22 WER | FLEURS CER | FLEURS WER |
|---|---:|---:|---:|---:|
| Telegram yue FP32 (referencia) | 8,50 % | 12,19 % | 11,94 % | 21,52 % |
| Cantonese FP32 (referencia) | 7,02 % | 10,30 % | 10,44 % | 18,78 % |
| GQ8_0 | 6,93 % | 10,18 % | 10,56 % | 18,92 % |
| Q4_0 | 7,93 % | 11,16 % | 11,19 % | 19,79 % |

Menor es mejor. La CER es la métrica principal para cantonés; la WER depende de la segmentación en palabras. Q8_0 se mantiene dentro de 0,12 puntos porcentuales de CER respecto al FP32 afinado en cada muestra de test. Q4_0 ahorra 29,62 MB pero comete 32 errores de carácter más que el FP32 afinado en Common Voice 22.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el peso del modelo es de 77,52 MB (Q8_0) y 47,90 MB (Q4_0), por lo que cabe en cualquier GPU moderna con decenas de MB libres.
- GPU recomendadas: no se especifican en la información disponible; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual dada la reducida huella de memoria.
- Opciones de despliegue: audio.cpp (revisión y parche indicados en el README), con `audiocpp_cli --family tinyasr`, backend CPU y número de hilos configurable. No se documentan otros runtimes como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la evaluación se realizó con un hilo de CPU y cuatro haces sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR-Cantonese (Q8_0) | 67,86 M | No disponible | CV22 CER 6,93 % / FLEURS CER 10,56 % | Apache 2.0 | Hugging Face (GGUF) |
| Telegram TinyASR yue FP32 | 67,86 M (base) | No disponible | CV22 CER 8,50 % / FLEURS CER 11,94 % | Apache 2.0 (heredada) | Hugging Face |
| TinyASR-GGUF (vs4vijay) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Las métricas se obtuvieron sobre habla leída (Common Voice 22 y FLEURS), por lo que no garantizan precisión en conversación espontánea ni en cambio de código (code-switching).
- El solapamiento con datos de preentrenamiento del modelo base es desconocido.
- Solo se soporta cantonés (yue); no hay capacidades multilingües documentadas.
- El modelo está pensado para WAV de 16 kHz mono; los audios en otros formatos o frecuencias de muestreo requieren preprocesado previo.
- Q4_0 introduce un aumento de errores de carácter (32 más que FP32 afinado en Common Voice 22); se recomienda Q8_0 salvo restricciones estrictas de tamaño.
- El procedimiento de inferencia publicado exige una revisión concreta de audio.cpp y aplicar un parche de Zapformer con hash SHA-256 verificado; versiones distintas del runtime no están validadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones heredadas del modelo base.
- No se han documentado sesgos específicos ni evaluación de robustez frente a ruido, acento o audio de campo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AtomicChat/TinyASR-Cantonese-GGUF)
- [Descarga Q8_0](https://huggingface.co/AtomicChat/TinyASR-Cantonese-GGUF/resolve/main/TinyASR-Cantonese-Q8_0.gguf)
- [Descarga Q4_0](https://huggingface.co/AtomicChat/TinyASR-Cantonese-GGUF/resolve/main/TinyASR-Cantonese-Q4_0.gguf)
- [Modelo base TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Checkpoint yue FP32 original](https://huggingface.co/TelegramMessenger/TinyASR/tree/0b8ad96c026b90e3d47e20fa2b3d7b0c87a68239/checkpoints/float32/yue)
- [audio.cpp](https://github.com/0xShug0/audio.cpp)
- [Parche Zapformer](https://huggingface.co/vs4vijay/TinyASR-GGUF/tree/fa1eb814490f6183ea41e210bdd72fefa31a3165/source)
- [Atomic Chat](https://atomic.chat/)
- [Repositorio GitHub de Atomic Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [Perfil en X de Atomic Chat](https://x.com/atomic_chat_hq)
- [Dataset Common Voice 22](https://huggingface.co/datasets/fsicoli/common_voice_22_0)
- [Dataset FLEURS](https://huggingface.co/datasets/google/fleurs)
