# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8

## Resumen

sherpa-onnx-tiny-asr-zapformer-ja-int8 es una exportación a ONNX con cuantización dinámica INT8 del modelo TinyASR Zapformer para japonés, publicada por el usuario csukuangfj en el ecosistema sherpa-onnx. El modelo base es TelegramMessenger/TinyASR, un sistema de reconocimiento automático del habla (ASR) pensado para ejecutarse en dispositivos con recursos limitados, tal y como indica su nombre TinyASR y el tamaño del repositorio (0,1 GB).

La ficha describe un paquete de inferencia listo para usar en sherpa-onnx, no un modelo entrenado desde cero por csukuangfj. El autor ha tomado el checkpoint japonés de TinyASR en float32 (tras de-cuantización del checkpoint distribuido por TelegramMessenger), ha exportado el encoder, el decoder y el joiner mediante `scripts/tiny_asr/export_onnx.py` y ha aplicado cuantización dinámica de ONNX Runtime para obtener los ficheros `*.int8.onnx`. También convierte `tokens.json` en `tokens.txt` para el vocabulario del modelo.

Es relevante porque permite desplegar un ASR japonés compacto en entornos sin GPU o con CPU modesta usando ONNX Runtime, sin necesidad de reentrenar ni reconvertir pesos. La arquitectura Zapformer sugiere un encoder con atención de tipo zap (atención lineal/eficiente), orientada a reducir el coste computacional en streaming de voz, aunque la model card no detalla más la arquitectura ni el contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (ASR tipo transducer, encoder-decoder-joiner exportados a ONNX); base: TinyASR |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantización dinámica de ONNX Runtime); checkpoint origen float32 de-cuantizado |
| Idiomas soportados | japonés (ja) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX cuantizado INT8 (`*.int8.onnx`) para encoder, decoder y joiner; vocabulario en `tokens.txt`; checkpoint base en safetensors float32 |

## Arquitectura y entrenamiento

El modelo base es TelegramMessenger/TinyASR, del que se dispone de un checkpoint específico para japonés (`checkpoints/float32/ja/model.dequantized.safetensors`) y un checkpoint float32 de-cuantizado. csukuangfj no entrena el modelo: parte de esos pesos y los convierte a tres grafos ONNX (encoder, decoder y joiner), típicos de una arquitectura transducer o CTC-transducer para ASR. La conversión usa `scripts/tiny_asr/export_onnx.py` del proyecto sherpa-onnx y ONNX Runtime Dynamic Quantization para generar los ficheros INT8.

No hay información en la model card sobre la arquitectura interna de TinyASR (número de capas, dimensiones, mecanismos de atención exactos de Zapformer), la composición del dataset de entrenamiento, el número de tokens de audios procesados ni si se aplicó RLHF o DPO. El único dato técnico verificable es el digest SHA-256 del checkpoint base: `7b9be41eb965c671307c74a477389b986192d01b4b35a2bf525268e3bc014121`.

## Capacidades

- Reconocimiento automático del habla en japonés, con salida de transcripción a texto.
- Pipeline `automatic-speech-recognition` con encoder, decoder y joiner ONNX compatibles con sherpa-onnx.
- Ejecución en CPU mediante ONNX Runtime gracias a los grafos INT8.
- Uso en streaming y offline depende del envoltorio sherpa-onnx; la model card no especifica modo.
- No se documentan capacidades de traducción, subtitulado multilingüe ni other tasks más allá de ASR.
- No hay información sobre tool calling, agentes, razonamiento o capacidades multimodales (el modelo es solo de audio).

## Casos de uso

- Transcripción local de audio en japonés sin GPU: el paquete ONNX INT8 se puede cargar con sherpa-onnx en una CPU de portátil o mini-PC y transcribir notas de voz, entrevistas o reuniones sin enviar el audio a la nube.
- Aplicaciones embebidas de comandos de voz en japonés: integración de un reconocedor compacto dentro de dispositivos IoT o sistemas de domótica con memoria y cómputo restringidos.
- Enrutado de llamadas y atención al cliente en japonés: transcripción rápida para clasificar intenciones o generar registros textuales de llamadas en un pipeline de back-office.
- Subtitulado de vídeo o podcasts en japonés: generación de transcripciones para post-proceso y publicación en webs o redes, usando el modelo local y sin dependencia de API externa.
- Accesibilidad y dictado por voz: asistente de escritura por voz para usuarios japoneses que necesiten dictar texto en un software de escritorio con privacidad local.
- Investigación en ASR japonés y benchmarking de sherpa-onnx: uso del paquete como referencia reproducible para comparar cuantización INT8 frente a float32 y evaluar latencia en diferentes CPUs.
- Pipelines de datos para entrenamiento: transcripción masiva de colecciones de audio en japonés antes de filtrar o etiquetar datos para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al ser un paquete ONNX INT8 de 0,1 GB en repositorio, la huella de memoria en inferencia debería ser muy inferior a 1 GB, pero no se confirma en la información.
- GPU recomendadas: no especificadas por el autor. Al ser ONNX Runtime, puede ejecutarse en CPU; el uso en GPU no se documenta.
- Modelo apto para hardware consumer sin GPU dedicada: sí, por el tamaño del repositorio (0,1 GB) y la cuantización INT8, aunque no hay pruebas publicadas.
- Opciones de despliegue: sherpa-onnx (runtime principal), ONNX Runtime. No se documenta soporte directo de vLLM, llama.cpp, Ollama o TGI, que son runtimes de LLM y no de ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8 | ASR transducer ONNX INT8 | japonés | ONNX | GPL-3.0 | Hugging Face (sherpa-onnx) |
| TelegramMessenger/TinyASR | ASR base | varios (incluye ja) | safetensors | no disponible en la card del derivado; consultar upstream | Hugging Face |
| sherpa-onnx-sense-voice-zh-en-ja-ko-yue | ASR (referencia del repositorio de pruebas) | zh, en, ja, ko, yue | ONNX | no disponible en la información | Hugging Face |

No hay datos de parámetros, contexto ni benchmarks del modelo frente a alternativas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo japonés: no debe usarse para otros idiomas sin evaluar previamente.
- Licencia GPL-3.0: obliga a liberar el código derivado bajo la misma licencia; puede ser incompatible con productos propietarios que lo distribuyan.
- Al ser un modelo derivado del checkpoint de TelegramMessenger/TinyASR, conviene verificar la licencia original del upstream antes de uso comercial.
- Alucinaciones típicas de ASR: posibles transcripciones erróneas en audio con ruido, hablantes no nativos o acentos marcados; no hay métricas WER publicadas.
- No hay información sobre parámetros del modelo, contexto de audio admitido ni límites de duración; hay que validar con el runtime sherpa-onnx.
- El paquete está orientado a inferencia; no incluye datos de preprocesado de audio ni garantías de calibración INT8 (posible degradación de precisión frente al float32).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay evidencias de validación en producción por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ja-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint japonés de-cuantizado: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ja/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (repositorio separado): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/tree/2365baeacb507f821a0c8120fcee3d484dba7a07/test_wavs
