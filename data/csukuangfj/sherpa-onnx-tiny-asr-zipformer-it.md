# csukuangfj/sherpa-onnx-tiny-asr-zipformer-it

## Resumen

TinyASR Zipformer (it) es una exportación a ONNX del checkpoint multilingüe (inglés, español, italiano y portugués) de TelegramMessenger/TinyASR, preparada por csukuangfj para su uso con sherpa-onnx. El modelo realiza reconocimiento automático de voz (ASR) en italiano y se distribuye en formato ONNX con cuantización dinámica int8, lo que reduce el peso del repositorio a unos 0,2 GB.

La relevancia de esta ficha radica en que ofrece una alternativa de ASR ligera y desplegable en local mediante sherpa-onnx, sin dependencias de servicios en la nube. Al derivar de un checkpoint multilingüe compartido, el modelo cubre italiano junto con otros idiomas romances, aunque esta exportación concreta está etiquetada únicamente para italiano.

La información disponible sobre arquitectura interna, número de parámetros y datos de entrenamiento es limitada: la model card solo documenta el proceso de exportación desde el checkpoint original y remite a la licencia y al repositorio upstream para más detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (familia de modelos ASR de k2-fsa/sherpa-onnx), exportado a ONNX en tres grafos: encoder, decoder y joiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (grafos originales) e int8 mediante cuantización dinámica de ONNX Runtime |
| Idiomas soportados | Italiano (etiqueta `it`); el checkpoint upstream cubre inglés, español, italiano y portugués |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.onnx` y `*.int8.onnx`), más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un Zipformer, una arquitectura de reconocimiento de voz de la familia k2-fsa/sherpa-onnx que se exporta como tres componentes ONNX: encoder, decoder y joiner. La exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` del repositorio sherpa-onnx, que convierte los grafos FP32 a int8 mediante cuantización dinámica de ONNX Runtime y transforma el `tokens.json` upstream en `tokens.txt`.

El checkpoint de origen es la variante multilingüe `en-es-it-pt` de TelegramMessenger/TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio diseño Zipformer y la cuantización int8.

## Capacidades

- Reconocimiento automático de voz en italiano a partir de audio convertido a PCM de 16 bits.
- Inferencia nativa mediante sherpa-onnx (se requiere una build con soporte de TinyASR Zipformer, PR 4641).
- Ejecución local sin dependencias de servicios en la nube.
- Variante cuantizada int8 para reducir huella de memoria y tamaño en disco.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en italiano en aplicaciones de escritorio o móvil: el modelo se integra mediante sherpa-onnx y procesa audio PCM de 16 bits en local, sin enviar datos a servidores externos.
- Subtitulado y accesibilidad en tiempo casi real: al ser un modelo ligero (repositorio de 0,2 GB), puede ejecutarse en dispositivos con recursos limitados para generar transcripciones de vídeos o reuniones en italiano.
- Asistentes de voz embebidos: la exportación ONNX permite integrar el reconocedor en sistemas empotrados o IoT que necesiten comandos de voz en italiano.
- Pipelines de análisis de llamadas o atención al cliente: transcripción por lotes de grabaciones en italiano para extraer texto y alimentar sistemas de búsqueda o clasificación.
- Prototipado de aplicaciones ASR multilingües: al derivar de un checkpoint en-es-it-pt, sirve como base para experimentar con reconocimiento en varios idiomas romances antes de optar por exportaciones específicas.
- Investigación en ASR de bajo coste: útil como referencia para comparar el impacto de la cuantización dinámica int8 frente a FP32 en precisión y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que la variante int8 debería caber en menos de 1 GB de memoria.
- GPU recomendadas: no disponible; al tratarse de un modelo ONNX ligero, es viable en CPU y en GPUs consumer.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque no se especifican requisitos oficiales.
- Opciones de despliegue: sherpa-onnx (build con soporte TinyASR Zipformer), ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-it | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face |
| TelegramMessenger/TinyASR (checkpoint en-es-it-pt) | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otras exportaciones sherpa-onnx Zipformer | no disponible | no disponible | no disponible | variable | GitHub / Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia GPL-3.0 impone obligaciones de copyleft: el uso comercial en productos distribuidos puede requerir liberar el código derivado bajo la misma licencia.
- El modelo está etiquetado solo para italiano, aunque proviene de un checkpoint multilingüe; no se garantiza el rendimiento en otros idiomas con esta exportación.
- No hay información sobre sesgos, tasas de alucinación ni precisión en dominios específicos (ruido, acentos, jerga).
- La cuantización int8 puede degradar ligeramente la precisión frente a FP32; no se han publicado métricas comparativas.
- Requiere una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641), lo que limita la compatibilidad con versiones antiguas.
- El audio de entrada debe convertirse a PCM de 16 bits; no se documentan otros formatos admitidos.
- No se especifican requisitos de hardware oficiales ni latencias medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-it
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint upstream (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS (audio de prueba): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/it_it/audio/test.tar.gz
- Licencia CC BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
