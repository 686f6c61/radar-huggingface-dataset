# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt

## Resumen

TinyASR Zapformer (lt) es un modelo de reconocimiento automático del habla (ASR) en lituano, redistribuido en formato ONNX por el usuario csukuangfj a partir del checkpoint multilingüe lituano-letón de TelegramMessenger/TinyASR. El modelo llega empaquetado como un conjunto de grafos ONNX (encoder, decoder y joiner) listos para su uso con la librería sherpa-onnx, con versiones FP32 e int8 cuantizadas dinámicamente con ONNX Runtime.

Se trata de un modelo de tipo Zapformer, una arquitectura de ASR compacta diseñada por el equipo de Telegram para transcripción de voz en dispositivos con recursos limitados. El checkpoint original cubre lituano y letón; esta ficha corresponde a la variante exportada para lituano. El tamaño total del repositorio es de aproximadamente 0,3 GB.

Su relevancia actual radica en que permite desplegar ASR lituano de forma local y offline mediante sherpa-onnx, sin necesidad de GPU ni de servicios en la nube, lo que lo hace adecuado para aplicaciones embebidas, transcripción en tiempo real y entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder, decoder y joiner exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 e int8 (cuantizacion dinamica con ONNX Runtime) |
| Idiomas soportados | Lituano (lt); el checkpoint original cubre lituano y leton |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (archivos `*.onnx` y `*.int8.onnx`), vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zapformer, una variante compacta de ASR que separa el sistema en tres componentes: encoder, decoder y joiner, exportados individualmente a ONNX mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La exportación parte del checkpoint FP32 original de TelegramMessenger/TinyASR (SHA-256 `49e5195f9ba771148849c0aba70f714f156507e1c71c6b9d652e7da55f80f117`), al que se aplica cuantización dinámica de ONNX Runtime para generar los grafos int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El vocabulario original en formato `tokens.json` se convierte a `tokens.txt` durante la exportación para su uso con sherpa-onnx.

## Capacidades

- Reconocimiento automático del habla en lituano a partir de audio convertido a PCM de 16 bits.
- Transcripción offline sin dependencia de servicios en la nube.
- Ejecución con ONNX Runtime, lo que permite despliegue en CPU y dispositivos embebidos.
- Variantes FP32 e int8 para ajustar precisión y consumo de recursos.
- Integración nativa con sherpa-onnx para pipelines de ASR en tiempo real.
- No se dispone de información sobre soporte de puntuación, marcas de tiempo, diarización ni otras capacidades adicionales.

## Casos de uso

- Transcripción local de audio en lituano: el modelo procesa audio PCM de 16 bits y devuelve texto sin conexión, adecuado para aplicaciones que exigen privacidad y no pueden enviar datos a la nube.
- Subtitulado en tiempo real en aplicaciones de escritorio o móviles: al ejecutarse con sherpa-onnx sobre CPU, puede integrarse en clientes de videollamada o reproductores para generar subtítulos en lituano.
- Procesamiento por lotes de archivos de audio: la exportación ONNX permite automatizar la transcripción de archivos WAV en pipelines de servidor sin GPU.
- Sistemas embebidos y dispositivos IoT: el tamaño reducido del repositorio (0,3 GB) y la variante int8 facilitan su despliegue en hardware con memoria limitada.
- Indexación y búsqueda de contenido hablado: transcripción de grabaciones para alimentar motores de búsqueda textual o sistemas de archivado documental en lituano.
- Evaluación de modelos ASR: sirve como referencia para comparar el rendimiento de sherpa-onnx frente a otros motores en el idioma lituano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y el modelo está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; al ser una exportación ONNX cuantizada, el uso de GPU no es requisito.
- Cabe en GPU consumer: sí, en principio cualquier GPU con más de 1 GB de memoria sería suficiente, aunque el modelo está orientado a CPU.
- Opciones de despliegue: sherpa-onnx (principal), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face, ONNX |
| TelegramMessenger/TinyASR (lt-lv) | no disponible | no disponible | no disponible | ver LICENSE del repositorio base | Hugging Face, safetensors |
| Otros modelos ASR lituanos (p. ej. variantes de Whisper) | no disponible en esta busqueda | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en ASR compactos es habitual que aparezcan errores en audio con ruido o acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al lituano; no se garantiza su funcionamiento en otros idiomas.
- Restricciones de licencia: GPL-3.0, lo que implica obligaciones de copyleft para obras derivadas distribuidas; conviene revisar la compatibilidad con el uso comercial previsto.
- Caveats para produccion: no se han publicado métricas de precisión (WER/CER) en esta ficha; se recomienda evaluar con un conjunto de prueba propio antes de desplegar. El modelo es una redistribución de terceros (csukuangfj) a partir de TelegramMessenger/TinyASR, por lo que la responsabilidad de mantenimiento recae en el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lt
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint lituano-letón: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/lt-lv/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
