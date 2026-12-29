# csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo

## Resumen
`sherpa-onnx-tiny-asr-zapformer-lo` es una exportación ONNX de TinyASR, el reconocedor de voz "tiny" de TelegramMessenger (Zapformer, una arquitectura transformer compacta para ASR), derivada del checkpoint multilingüe tailandés-lao de la release original. El autor de la conversión es `csukuangfj`, responsable habitual de los ficheros ONNX de sherpa-onnx, y el objetivo es ofrecer un modelo de reconocimiento automático del habla (ASR) en lao listo para ejecutarse en local con el runtime sherpa-onnx y ONNX Runtime, sin necesidad de frameworks de entrenamiento.

Es relevante ahora porque los modelos ASR "tiny" nacidos en el ecosistema Telegram/Zapformer permiten transcripción de bajo coste en CPUs y dispositivos con recursos limitados, y esta exportación concreta cubre un idioma de pocos recursos (lao) que apenas tiene modelos ASR abiertos de calidad. El repo pesa 0,3 GB e incluye grafos FP32 e int8 del encoder, decoder y joiner (estructura típica de un sistema CTC/RNN-T con joiner), derivados del checkpoint `float32/th-lo` de TinyASR.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer compacta tipo Zapformer (TinyASR), sistema ASR con encoder, decoder y joiner exportados a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de habla, no de lenguaje) |
| Tipos de cuantización | FP32 y int8 (cuantización dinámica de ONNX Runtime aplicada a los grafos FP32) |
| Idiomas soportados | lao (`lo`); el checkpoint origen cubría tailandés y lao (`th-lo`) |
| Licencia | GPL-3.0 (heredada del modelo base) |
| Formato de pesos | ONNX (ficheros `*.onnx` y `*.int8.onnx`), vocabulario en `tokens.txt` |

## Arquitectura y entrenamiento
El modelo base es TinyASR de TelegramMessenger, implementado con la arquitectura Zapformer, una forma compacta de transformer para reconocimiento de voz. La exportación a sherpa-onnx separa el modelo en tres grafos ONNX —encoder, decoder y joiner—, lo que corresponde a una topología de tipo transducer (RNN-T) o híbrida: el encoder procesa el espectrograma, el decoder modela el historial de tokens y el joiner combina ambos para emitir el siguiente token. El script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx genera estos grafos a partir del checkpoint `float32/th-lo` de TinyASR y convierte `tokens.json` a `tokens.txt`.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineamiento, ni si hubo pasos de refinamiento (RLHF/DPO u otros). El checkpoint origen tiene un SHA-256 documentado (`5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`). La cuantización int8 se obtiene con cuantización dinámica de ONNX Runtime sobre los grafos FP32, sin reentrenamiento.

## Capacidades
- Reconocimiento automático del habla en lao sobre audio a 16-bit PCM (recomendado 16 kHz).
- Segmentación end-to-end con encoder/decoder/joiner: emite transcripciones sin necesidad de alineamientos forzados externos.
- Ejecución local y offline en CPU mediante sherpa-onnx, con variante int8 para menor uso de memoria y mayor velocidad.
- Integración directa con las API de sherpa-onnx (C++, Python, Android, iOS, Raspberry Pi y otras plataformas soportadas por el runtime).
- Capacidad limitada al idioma para el que se ha exportado (`lo`); no es un modelo multilingüe general aunque el checkpoint origen cubriera tailandés y lao.
- No hay soporte documentado de tool calling, agentes, visión, audio generativo ni razonamiento multimodal.

## Casos de uso
- **Transcripción de grabaciones en lao en dispositivos sin GPU:** usar la variante int8 con sherpa-onnx en una Raspberry Pi o portátil para convertir audio de entrevistas, vídeos o notas de voz en texto, aprovechando el reducido tamaño del modelo y la ejecución offline.
- **Subtitulado de vídeo en lao:** integrar el encoder/decoder/joiner en un pipeline de post-procesado que divida el audio en segmentos y genere subtítulos, sustituyendo servicios en la nube para contenido en lao.
- **Asistentes de voz locales para aplicaciones móviles:** el runtime sherpa-onnx tiene bindings para Android/iOS, lo que permite comandos de voz y dictado en lao sin enviar audio a terceros.
- **Transcripción de atención al cliente y call centers en lao:** procesar en lote ficheros WAV/FLAC para generar transcripciones que alimenten búsqueda y análisis de calidad; el modelo cabe en CPU y se puede escalar horizontalmente.
- **Accesibilidad y lecturas asistidas:** dictado de notas clínicas o administrativas en lao en entornos con conectividad limitada, con la cuantización int8 reduciendo el consumo de memoria.
- **Investigación en ASR de bajos recursos:** servir como línea base reproducible para comparar estrategias de cuantización y ajuste fino sobre el idioma lao, reutilizando los grafos ONNX ya exportados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- **VRAM/RAM estimada para inferencia:** no disponible en cifras exactas; el repo completo ocupa 0,3 GB y la variante int8 reduce notablemente el pico de memoria frente a FP32. Para un modelo "tiny" de ASR, la inferencia en CPU suele requerir pocos cientos de MB de RAM.
- **GPU recomendadas:** no disponible; el modelo está pensado para ejecución en CPU con ONNX Runtime. Si se ejecuta en GPU, cualquier GPU compatible con ONNX Runtime (CUDA) puede servir, pero no hay guía específica publicada.
- **¿Cabe en GPU de consumo?** Sí, por tamaño de repo (0,3 GB) y por la naturaleza "tiny" del modelo; funciona incluso sin GPU.
- **Opciones de despliegue:** sherpa-onnx (runtime recomendado), ONNX Runtime directo en Python/C++; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (no aplican, al ser un modelo ASR).
- **Latencia y throughput:** no disponible; dependerá del hardware, del tamaño de los grafos y del uso de int8. Se espera baja latencia relativa por tratarse de un modelo compacto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo` | ASR lao (ONNX, TinyASR) | no disponible | no aplica | no disponible | GPL-3.0 | Hugging Face |
| `TelegramMessenger/TinyASR` (base `th-lo`) | ASR tailandés-lao (checkpoint FP32) | no disponible | no aplica | no disponible | no disponible en la información | Hugging Face |
| Otros ASR abiertos para lao (p. ej. Whisper small/medium ajustados) | ASR multitarea | ~244 M / 769 M (familia Whisper, referencia general) | no aplica | no disponible para lao en esta ficha | MIT (Whisper) | Hugging Face / OpenAI |

No se dispone de métricas comparativas publicadas en la información proporcionada; la comparativa se apoya solo en tipo de arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias
- **Idioma:** el modelo está etiquetado únicamente para lao (`lo`). Aunque el checkpoint origen cubría tailandés y lao, no hay garantía de buen rendimiento fuera de lao en esta exportación.
- **Licencia GPL-3.0:** el uso comercial o la integración en productos propietarios puede estar condicionado por la GPL-3.0; conviene revisar las obligaciones de distribución antes de emplearlo en producción.
- **Riesgo de alucinación en ASR:** como cualquier reconocedor de habla, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no vistos o con códigos de cambio de idioma.
- **Sesgos:** no hay documentación sobre sesgos de acento, género, edad o dominio; al tratarse de un modelo de pocos recursos para lao, los dominios especializados (médico, legal, técnico) pueden degradar la precisión.
- **Ausencia de benchmarks:** no se han publicado WER ni tasas de error por conjunto de evaluación en la información disponible, lo que impide validar la calidad antes de desplegarlo.
- **Requisitos de audio:** el audio debe prepararse como PCM 16 bits (la model card cita conversión desde WAV a 16-bit PCM); no debe asumirse soporte de formatos comprimidos sin preprocesado.
- **Mantenimiento y soporte:** el repo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día, por lo que es una exportación reciente sin historial de uso comunitario.
- **Producción:** sin métricas de latencia ni guía de despliegue a escala, debe validarse en el dominio objetivo antes de sustituir un ASR en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-lo
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint origen `th-lo`: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- Árbol de checkpoints de TinyASR: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Runtime sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación ONNX citado: `scripts/tiny_asr/export_onnx.py` (en el repositorio sherpa-onnx)
- Audio de prueba (Google FLEURS, lao): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/lo_la/audio/test.tar.gz
- Licencia Creative Commons BY 4.0 de FLEURS: https://creativecommons.org/licenses/by/4.0/
- Licencia del modelo: fichero `LICENSE` en el repositorio del modelo
