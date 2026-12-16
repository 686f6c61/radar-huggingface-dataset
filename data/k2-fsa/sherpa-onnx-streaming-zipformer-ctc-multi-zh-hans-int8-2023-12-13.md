# k2-fsa/sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-int8-2023-12-13

## Resumen

El modelo `sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-int8-2023-12-13` es un modelo de reconocimiento automático del habla (ASR) en modo streaming, desarrollado por el proyecto k2-fsa y distribuido en formato ONNX cuantizado a int8. Forma parte del ecosistema sherpa-onnx, una colección de librerías y modelos para despliegue de pipelines de voz en local, sin necesidad de GPU ni de servicios en la nube.

El modelo emplea una arquitectura Zipformer con cabecera CTC (Connectionist Temporal Classification) y está orientado a chino mandarín (`zh-hans`), con la etiqueta `multi` que sugiere soporte de variantes o dialectos del chino, aunque la model card no detalla el conjunto exacto de idiomas o acentos cubiertos. Su relevancia radica en que ofrece transcripción en tiempo real con un consumo de recursos muy reducido, lo que lo hace apto para dispositivos de borde, aplicaciones móviles y entornos con CPU únicamente.

La versión publicada corresponde a la fecha 2023-12-13 y se distribuye como un repositorio de 0,2 GB con pesos ONNX cuantizados a int8. La información pública disponible es mínima: la model card solo declara la licencia Apache 2.0, sin detallar arquitectura interna, datos de entrenamiento ni métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer con cabecera CTC (streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de streaming, procesa audio por fragmentos) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | chino mandarín (`zh-hans`), con etiqueta `multi` sin detalle |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer, una arquitectura de red neuronal para reconocimiento de voz presentada por el equipo de k2-fsa, que combina bloques tipo conformer con mecanismos de atención lineal y estructuras de downsampling por etapas, diseñada para reducir el coste computacional manteniendo la precisión en tareas de ASR. La cabecera CTC permite decodificación sin necesidad de un modelo de lenguaje externo, lo que simplifica el despliegue y reduce la latencia en modo streaming.

La versión publicada está cuantizada a int8 en formato ONNX, lo que reduce el tamaño del repositorio a 0,2 GB y permite inferencia en CPU. No se dispone de información pública sobre el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR). Tampoco se detalla si el modelo incorpora decodificación especulativa u otras optimizaciones internas.

## Capacidades

- Reconocimiento automático del habla en chino mandarín en modo streaming, con procesamiento incremental del audio.
- Decodificación CTC sin necesidad de modelo de lenguaje externo.
- Inferencia en CPU gracias a la cuantización int8 y al formato ONNX.
- Integración con la librería sherpa-onnx para pipelines de voz (ASR, TTS, VAD, diarización).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documenta soporte multilingüe más allá del chino mandarín y la etiqueta `multi`.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo procesa audio por fragmentos y puede ejecutarse en CPU, lo que permite integrar dictado o subtitulado en apps sin depender de la nube.
- Subtitulado de vídeo o reuniones en chino: al ser streaming, se puede alimentar con el audio de una videollamada y generar subtítulos con baja latencia.
- Asistentes de voz en dispositivos de borde: su tamaño reducido (0,2 GB) y la cuantización int8 lo hacen adecuado para Raspberry Pi, cajas Android o dispositivos IoT con CPU.
- Atención al cliente automatizada en chino: combinado con un motor de diálogo, permite transcribir consultas de usuarios en centros de llamadas sin enviar audio a servidores externos.
- Pipelines de voz offline en sherpa-onnx: se integra con los módulos de VAD y TTS del mismo ecosistema para construir asistentes completos en local.
- Transcripción de contenidos para indexación y búsqueda: permite convertir grabaciones en chino a texto para su posterior análisis o almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU el consumo sería mínimo dado el tamaño del modelo (0,2 GB en int8), aunque no se documenta el soporte GPU de esta versión concreta.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecución en CPU.
- Cabe en cualquier GPU consumer y en la mayoría de CPUs modernas, incluidas Raspberry Pi y dispositivos móviles.
- Opciones de despliegue: sherpa-onnx (principal), ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no son aplicables a ASR).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-int8-2023-12-13 | ASR streaming Zipformer CTC | chino mandarín | ONNX int8 | Apache 2.0 | Hugging Face (k2-fsa) |
| Whisper (OpenAI) | ASR no streaming | multilingüe | PyTorch / ONNX / GGML | MIT | Hugging Face / GitHub |
| Vosk (Alpha Cephei) | ASR streaming | multilingüe | Kaldi | Apache 2.0 | GitHub / PyPI |
| Paraformer (FunASR) | ASR no streaming | chino | PyTorch / ONNX | Apache 2.0 | ModelScope / GitHub |

La comparativa se basa en características generales de cada familia; no se dispone de métricas de rendimiento del modelo evaluado para comparar cifras concretas.

## Limitaciones y advertencias

- La información pública es muy escasa: no hay métricas de precisión, ni detalles de entrenamiento, ni lista explícita de idiomas o acentos cubiertos.
- Al ser un modelo CTC sin modelo de lenguaje externo, la precisión en textos con vocabulario específico o nombres propios puede ser inferior a la de sistemas con LM.
- El enfoque en chino mandarín limita su uso en otros idiomas; la etiqueta `multi` no está documentada.
- Riesgo de alucinación en ASR: en segmentos con ruido o silencios puede generar transcripciones incorrectas o repetidas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos y datasets de origen del proyecto k2-fsa.
- Es un modelo de streaming, por lo que la precisión puede ser inferior a la de modelos no streaming de mayor tamaño.
- No se documenta el soporte de puntuación, normalización de texto ni marcas de tiempo.

## Enlaces

- Hugging Face: https://huggingface.co/k2-fsa/sherpa-onnx-streaming-zipformer-ctc-multi-zh-hans-int8-2023-12-13
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Documentación de sherpa-onnx: https://k2-fsa.github.io/sherpa/onnx/
- Repositorio k2-fsa: https://github.com/k2-fsa
