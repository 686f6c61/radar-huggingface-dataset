# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8

## Resumen

sherpa-onnx-tiny-asr-zapformer-lt-int8 es una exportación a ONNX con cuantización dinámica en INT8 del modelo de reconocimiento automático de habla TinyASR (arquitectura Zapformer, variante del checkpoint conjunto lituano-letón de TelegramMessenger) especializada en lituano. El modelo lo publica el mantenedor de sherpa-onnx, csukuangfj, y deriva del checkpoint FP32 `lt-lv` del repositorio `TelegramMessenger/TinyASR`.

Resuelve la necesidad de ASR embebido de baja huella para lituano: el repo pesa 0,1 GB y los grafos se exportan con cuantización dinámica de ONNX Runtime, lo que facilita su despliegue en dispositivos con recursos limitados mediante sherpa-onnx. Es relevante ahora porque permite integrar reconocimiento de voz lituano en aplicaciones locales (escritorio, móvil, edge) sin depender de servicios en la nube, aunque con licencia GPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder, decoder y joiner; modelo base TinyASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | lituano (lt); el checkpoint de origen es conjunto lituano-letón |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx`), tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo base TinyASR emplea la arquitectura Zapformer. La exportación de sherpa-onnx separa el modelo en tres grafos: encoder, decoder y joiner, lo que corresponde a un esquema de reconocimiento tipo transducer (RNN-T/joiner). Los grafos FP32 originales se convierten a `*.int8.onnx` mediante cuantización dinámica de ONNX Runtime, y el fichero `tokens.json` del upstream se transforma a `tokens.txt`.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas como RLHF o DPO. El checkpoint original del que deriva esta exportación tiene SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117` y procede de la rama `checkpoints/float32/lt-lv` de `TelegramMessenger/TinyASR`.

## Capacidades

- Reconocimiento automático de habla (ASR) en lituano.
- Inferencia local en formato ONNX con sherpa-onnx (encoder, decoder y joiner separados).
- Funcionamiento con audio convertido a PCM de 16 bits (según la prueba documentada por el autor con audio de Google FLEURS).
- Ejecución en entornos con recursos limitados gracias a la cuantización INT8 y al tamaño reducido del repo (0,1 GB).
- Soporte de tool calling o function calling: no disponible (no aplica a un modelo ASR).
- Capacidades de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: limitadas al lituano en esta exportación (el checkpoint de origen cubre también letón, pero la ficha del repo solo declara `lt`).
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Subtitulado y transcripción local en lituano: integrar los tres grafos ONNX con sherpa-onnx para transcribir audio de 16 bits PCM sin conexión, adecuado para privacidad y entornos sin red.
- Asistentes de voz embebidos en escritorio o móvil: el tamaño del repo (0,1 GB) y la cuantización INT8 permiten incluirlo en aplicaciones cliente para dictado en lituano.
- Procesamiento por lotes de grabaciones en servidores modestos: usar sherpa-onnx con los grafos INT8 para transcribir archivos históricos en lituano con menor consumo de memoria que la variante FP32.
- Investigación en ASR de bajos recursos: punto de partida reproducible (checkpoint con SHA-256 documentado y script `export_onnx.py`) para evaluar el rendimiento de TinyASR en lituano frente a otros sistemas.
- Prototipado de pipelines de voz locales: servir como componente ASR en un pipeline con sherpa-onnx para pruebas de concepto de aplicaciones de voz en lituano.
- Evaluación comparativa frente al checkpoint FP32: medir el impacto en precisión de la cuantización dinámica INT8 en audio lituano usando el mismo conjunto de prueba (por ejemplo, FLEURS `lt_lt`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo completo ocupa 0,1 GB y los grafos INT8 son significativamente más pequeños que los FP32 de origen.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño reducido, es plausible su ejecución en CPU, pero no se documenta cifra concreta.
- Opciones de despliegue: sherpa-onnx (integración principal, con grafos encoder/decoder/joiner en ONNX); ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sherpa-onnx-tiny-asr-zapformer-lt-int8 | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face (ONNX INT8) |
| TelegramsMessenger/TinyASR (lt-lv, FP32) | no disponible | no disponible | no disponible | no disponible | Hugging Face (safetensors FP32) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero un modelo ASR puede producir transcripciones incorrectas, especialmente con ruido o acentos no representados en entrenamiento.
- Limitaciones de idioma: la exportación declara únicamente lituano (`lt`); el checkpoint de origen cubre lituano y letón, pero el uso con otros idiomas no está garantizado.
- Restricción de licencia: GPL-3.0; conviene revisar las implicaciones para uso comercial y distribución de software derivado.
- La cuantización dinámica INT8 puede degradar la precisión frente al checkpoint FP32 original; no se han publicado métricas que cuantifiquen esa pérdida.
- No se documentan detalles de entrenamiento, datos ni evaluación en la information disponible.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de origen (lt-lv): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación ONNX: `scripts/tiny_asr/export_onnx.py` (dentro de sherpa-onnx)
- Licencia: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt-int8/blob/main/LICENSE
- Audio de prueba (Google FLEURS, lt_lt): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/lt_lt/audio/test.tar.gz
