# csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8

## Resumen

TinyASR Zipformer (it) es una exportación a ONNX con cuantización dinámica a int8 de un checkpoint multilingüe (inglés, español, italiano y portugués) del modelo TinyASR de TelegramMessenger, preparada por el usuario csukuangfj para su uso con el runtime sherpa-onnx. El objetivo es ofrecer reconocimiento automático de voz (ASR) en italiano con un modelo de tamaño reducido, adecuado para despliegue en dispositivos con recursos limitados.

El repositorio contiene únicamente los grafos exportados (encoder, decoder y joiner, típicos de un sistema Zipformer/transducer) junto con el vocabulario convertido a `tokens.txt`. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos FP32 del checkpoint original a ONNX e int8 mediante cuantización dinámica de ONNX Runtime.

Su relevancia radica en la portabilidad: al estar en formato ONNX int8 y contar con soporte específico en sherpa-onnx, puede integrarse en pipelines de transcripción en local sin necesidad de GPU y con una huella en disco de aproximadamente 0,1 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer ASR, encoder-decoder-joiner en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana dependiente de la configuración del runtime) |
| Tipos de cuantizacion | int8 (cuantización dinámica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | it (checkpoint base multilingüe en-es-it-pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.int8.onnx` para encoder, decoder y joiner; vocabulario en `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo subyacente es TinyASR de TelegramMessenger, exportado con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La arquitectura corresponde a un sistema Zipformer con estructura transformer-like orientada a ASR mediante transducer (encoder, decoder y joiner), tal como evidencian los grafos ONNX exportados. El checkpoint original empleado es la versión FP32 multilingüe (`float32/en-es-it-pt/model.safetensors`), con SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`.

El proceso de exportación convierte el vocabulario upstream `tokens.json` a `tokens.txt` y aplica cuantización dinámica de ONNX Runtime para generar los ficheros `*.int8.onnx`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto) en italiano.
- Inferencia en local mediante sherpa-onnx, con builds que incluyan soporte de TinyASR Zipformer (PR #4641 del repositorio de sherpa-onnx).
- Ejecución con pesos cuantizados a int8, orientada a dispositivos con memoria reducida.
- Entrada de audio en PCM de 16 bits (según el audio de prueba proporcionado).
- No se documentan capacidades de traducción, diarización, puntuación, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo, al estar cuantizado a int8 y en ONNX, puede ejecutarse en el dispositivo para convertir grabaciones en italiano sin enviar audio a servidores externos.
- Subtitulado en tiempo real de vídeos o reuniones en italiano: integrado en sherpa-onnx, permite decodificación streaming con baja huella de memoria.
- Procesamiento por lotes de archivos de audio en servidores modestos: el tamaño reducido (repo de 0,1 GB) facilita desplegar el modelo en máquinas sin GPU.
- Sistemas de atención al cliente con transcripción previa: convertir llamadas grabadas en italiano a texto antes de pasarlas a un LLM o sistema de análisis.
- Aplicaciones de accesibilidad: dictado por voz en italiano en entornos sin conectividad, ejecutando el modelo localmente.
- Evaluación de pipelines ASR: el modelo sirve como referencia ligera para comparar con modelos mayores en tareas de transcripción en italiano, junto con el audio de prueba de Google FLEURS incluido en la documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,1 GB en int8), la huella de memoria es reducida y permite inferencia en CPU.
- GPU recomendadas: no aplica de forma específica; el modelo está pensado para ejecución en CPU mediante sherpa-onnx.
- GPU de consumo: compatible en principio con cualquier GPU capaz de ejecutar ONNX Runtime, aunque no hay datos de rendimiento publicados.
- Opciones de despliegue: sherpa-onnx (builds con soporte de TinyASR Zipformer, PR #4641); ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo es una exportación cuantizada del checkpoint multilingüe en-es-it-pt de TelegramMessenger/TinyASR, por lo que sus alternativas naturales serían otras exportaciones del mismo checkpoint o modelos ASR compactos en italiano, pero no hay cifras de rendimiento para comparar.

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| TelegramMessenger/TinyASR (multilingüe) | no disponible | no disponible | no disponible | Apache 2.0 (según licencia del repo base) | Hugging Face |

## Limitaciones y advertencias

- Es un modelo ASR, no un modelo conversacional: no genera texto libre ni razona.
- El repositorio está orientado a italiano (`language: it`), aunque parte de un checkpoint multilingüe en-es-it-pt; no se documenta el rendimiento en otros idiomas.
- Al estar cuantizado a int8, es esperable una degradación de precisión frente al checkpoint FP32 original, aunque no se aportan métricas concretas.
- La cuantización se realizó con cuantización dinámica de ONNX Runtime; la exactitud puede variar según la calidad y el dominio del audio de entrada.
- Requiere un build de sherpa-onnx que incluya el soporte específico de TinyASR Zipformer (PR #4641); versiones anteriores no cargarán el modelo.
- No se dispone de información sobre sesgos, alucinaciones, latencia en producción ni límites de contexto.
- La licencia del modelo exportado es Apache 2.0, pero conviene verificar la licencia del checkpoint upstream en el repositorio `TelegramMessenger/TinyASR`.
- El audio de prueba procede de Google FLEURS bajo CC BY 4.0; su uso debe respetar los términos de esa licencia.

## Enlaces

- [Hugging Face: csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8](https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-it-int8)
- [Checkpoint base: TelegramMessenger/TinyASR](https://huggingface.co/TelegramMessenger/TinyASR)
- [Checkpoint multilingüe en-es-it-pt](https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors)
- [Repositorio sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx)
- [PR de soporte TinyASR Zipformer en sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx/pull/4641)
- [Audio de prueba: Google FLEURS, italiano](https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/it_it/audio/test.tar.gz)
