# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv-int8

## Resumen

TinyASR Zapformer (lv) es un modelo de reconocimiento automático del habla (ASR) para letón, exportado al formato ONNX con cuantización int8 por el proyecto sherpa-onnx a partir del checkpoint multilingüe lituano-letón de la familia TinyASR de TelegramMessenger. El repositorio, alojado por csukuangfj, contiene los grafos ONNX del encoder, decoder y joiner listos para inferencia eficiente en CPU o GPU mediante ONNX Runtime.

El modelo sigue una arquitectura de tipo transducer (encoder-decoder-joiner), común en ASR de streaming, y está pensado para despliegues ligeros: el repositorio completo ocupa unos 0,1 GB, lo que permite ejecutarlo en dispositivos con recursos limitados. La cuantización dinámica a int8 aplicada durante la exportación reduce el tamaño de los pesos y mejora el rendimiento en inferencia sin necesidad de reentrenamiento.

Su relevancia actual radica en que ofrece una alternativa open source (licencia Apache 2.0) para transcripción de letón integrable en pipelines de producción mediante sherpa-onnx, con soporte nativo en herramientas de la familia k2-fsa. El modelo se publicó el 29 de diciembre de 2026 y se actualizó el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transducer ASR (encoder, decoder y joiner), exportado a ONNX; base Zapformer (TinyASR) |
| Parametros totales | No disponible (el repositorio ocupa 0,1 GB en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | Leton (lv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx` para encoder, decoder y joiner) |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint lituano-letón (`lt-lv`) de TelegramMessenger/TinyASR, con digest SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`. La exportación a ONNX se realiza con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que separa el modelo en tres grafos (encoder, decoder y joiner) y aplica cuantización dinámica de ONNX Runtime para generar los ficheros int8 a partir de los grafos FP32. El vocabulario se convierte de `tokens.json` a `tokens.txt`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO en el modelo original. La arquitectura Zapformer de TinyASR corresponde a un modelo transducer optimizado para ASR, aunque la model card no detalla innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla en letón (transcripción de audio a texto).
- Inferencia mediante ONNX Runtime con pesos cuantizados a int8.
- Exportación modular en encoder, decoder y joiner, compatible con el ecosistema sherpa-onnx.
- Integración en aplicaciones de transcripción en tiempo real o por lotes gracias al formato ONNX.
- No se documentan capacidades de traducción, diarización, puntuación automática ni tool calling.
- No se documenta soporte multilingüe más allá del letón en este repositorio (el checkpoint base cubre lituano y letón, pero la exportación está etiquetada como `lv`).

## Casos de uso

- Transcripción de audio en letón para aplicaciones de accesibilidad: el modelo convierte grabaciones de voz en texto para subtitulado o lectura asistida, con un footprint de 0,1 GB adecuado para dispositivos locales.
- Procesamiento por lotes de archivos de audio en servidores: mediante sherpa-onnx y ONNX Runtime se pueden transcribir grandes volúmenes de audio en CPU sin necesidad de GPU dedicada.
- Integración en asistentes de voz locales: el tamaño reducido y la cuantización int8 permiten ejecutar el modelo en dispositivos edge o Raspberry Pi para comandos de voz en letón.
- Análisis de llamadas o reuniones en letón: transcripción de conversaciones para generar actas o buscar palabras clave en grabaciones archivadas.
- Sistemas de subtitulado en directo para medios en letón: el formato ONNX y la arquitectura transducer facilitan el streaming de audio con baja latencia.
- Investigación en ASR de lenguas bálticas: punto de partida reproducible (con SHA-256 documentado) para comparar o afinar modelos TinyASR en letón.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio completo ocupa 0,1 GB en int8, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU con ONNX Runtime y en GPUs consumer (por ejemplo, RTX 3060 o superiores) sin requisitos documentados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de memoria libre, dado el tamaño del repositorio.
- Opciones de despliegue: sherpa-onnx (integración nativa), ONNX Runtime (Python, C++, etc.); no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv-int8 | No disponible (0,1 GB en int8) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (ONNX) |
| TelegramMessenger/TinyASR (checkpoint lt-lv FP32) | No disponible | No disponible | Sin benchmarks publicados en la model card | No disponible en la informacion | Hugging Face (safetensors) |
| Whisper (OpenAI) | Desde 39M hasta 1,55B | 30 s de audio | Benchmarks públicos disponibles | MIT | Hugging Face, múltiples runtimes |

No se dispone de datos de benchmarks para comparar rendimiento numérico entre estos modelos en letón.

## Limitaciones y advertencias

- Solo soporta letón (`lv`); no está entrenado ni validado para otros idiomas en este repositorio.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- No se documentan sesgos específicos del modelo.
- La cuantización int8 puede degradar ligeramente la precisión respecto al checkpoint FP32 original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base TinyASR puede tener condiciones adicionales; se recomienda revisar la licencia del repositorio original.
- No se proporcionan métricas de WER ni evaluaciones formales, por lo que se recomienda validar el modelo en el dominio de aplicación antes de producción.
- El modelo se exportó recientemente (diciembre de 2026) y tiene 0 descargas, por lo que su madurez en producción no está contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lv-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original lt-lv: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
