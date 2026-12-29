# csukuangfj/sherpa-onnx-tiny-asr-zapformer-th-int8

## Resumen

TinyASR Zapformer (th) es una exportación a ONNX con cuantización int8 del modelo de reconocimiento automático del habla TinyASR, entrenado específicamente para tailandés y laosiano por TelegramMessenger y empaquetado para su uso con sherpa-onnx. El modelo resuelve la transcripción de voz a texto en tailandés en entornos donde los recursos de cómputo son limitados, como dispositivos embebidos, móviles o servicios de transcripción de baja latencia.

La relevancia de esta ficha radica en que se trata de una variante optimizada para inferencia en producción: los grafos ONNX cuantizados en int8 reducen el tamaño del repositorio a unos 0,1 GB y permiten ejecutar la inferencia con ONNX Runtime sin necesidad de GPU. El modelo se deriva del checkpoint tailandés-laosiano de TinyASR y mantiene la arquitectura Zapformer del proyecto original.

La información pública disponible es escasa: no se detallan parámetros totales, longitud de contexto de audio ni resultados de benchmarks, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (modelo base TinyASR); exportado como encoder, decoder y joiner en ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no indicado que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (cuantización dinámica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | tailandés (th); el checkpoint original cubre tailandés y laosiano |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (ficheros `*.int8.onnx`), tokenizador en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint `th-lo` de TelegramMessenger/TinyASR, cuyo digest SHA-256 del fichero `model.safetensors` es `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`. La arquitectura del modelo base es Zapformer, un diseño de reconocimiento del habla orientado a inferencia eficiente. El exportador de sherpa-onnx separa los componentes en encoder, decoder y joiner, lo que corresponde a una arquitectura de tipo transducer (CTC/RNN-T).

El proceso de exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` del repositorio k2-fsa/sherpa-onnx. Los grafos FP32 se convirtieron a ONNX y posteriormente se cuantizaron dinámicamente a int8 mediante ONNX Runtime. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en tailandés, con soporte heredado del checkpoint original para laosiano.
- Transcripción de audio (la prueba del autor convierte audio a PCM de 16 bits).
- Ejecución en inferencia ONNX Runtime, apta para CPU y entornos embebidos.
- Integración directa con sherpa-onnx para pipelines de voz a texto.
- Soporte de cuantización int8 para reducir huella de memoria.
- No se documentan capacidades de tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Transcripción de voz en tiempo real en aplicaciones móviles: el modelo int8 se integra en sherpa-onnx para transcribir audio de micrófono en tailandés con baja huella de memoria.
- Atención al cliente automatizada en Tailandia: conversión de llamadas a texto para alimentar sistemas de análisis de sentimiento o enrutamiento de consultas.
- Generación de subtítulos para vídeo en tailandés: procesado por lotes de audio mediante ONNX Runtime en servidores CPU sin GPU.
- Indexación y búsqueda de contenido grabado: transcripción de archivos de audio largos para alimentar motores de búsqueda textual.
- Sistemas de accesibilidad para personas con discapacidad auditiva: subtitulado en directo en dispositivos con recursos limitados.
- Despliegue en dispositivos embebidos o edge: el tamaño de 0,1 GB y la cuantización int8 permiten ejecutar ASR local en Raspberry Pi o hardware similar.
- Pipelines de voz a texto en centros de datos con CPU: uso de ONNX Runtime para evitar el coste de GPU en tareas de transcripción diferida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el repo ocupa 0,1 GB en disco con pesos int8.
- GPU recomendadas: no disponibles; el modelo está diseñado para inferencia ONNX en CPU.
- Cabe en GPU consumer: no disponible, aunque por su tamaño reducido no requeriría VRAM significativa.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx (integración directa documentada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zapformer-th-int8 | no disponible | no disponible | no disponible | GPL-3.0 | ONNX (Hugging Face) |
| TelegramMessenger/TinyASR (th-lo) | no disponible | no disponible | no disponible | no disponible | safetensors (Hugging Face) |
| Whisper (OpenAI) | no disponible en esta ficha | no disponible | no disponible | MIT | disponible |

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial requiere cumplir con la distribución del código fuente derivado.
- El modelo está entrenado para tailandés (y laosiano en el checkpoint original); no se garantiza rendimiento en otros idiomas.
- Riesgo de alucinación en transcripciones con audio ruidoso o acentos no representados en el entrenamiento.
- No se han publicado métricas de precisión (WER/CER) ni benchmarks comparativos.
- La información sobre parámetros, contexto y datos de entrenamiento no está disponible públicamente.
- El modelo es una exportación cuantizada a int8; puede presentar pérdida de precisión respecto al checkpoint FP32 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-th-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original th-lo: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (Google FLEURS): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/th_th/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
