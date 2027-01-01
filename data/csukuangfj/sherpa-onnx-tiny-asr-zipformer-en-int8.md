# csukuangfj/sherpa-onnx-tiny-asr-zipformer-en-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zipformer-en-int8` es una exportación a ONNX con cuantización dinámica INT8 del checkpoint multilingüe (inglés, español, italiano y portugués) del modelo TinyASR de TelegramMessenger, publicado por el mantenedor del ecosistema sherpa-onnx (csukuangfj). TinyASR es un sistema de reconocimiento automático del habla (ASR) de tipo Zipformer, una arquitectura encoder-decoder con joiner típica de las variantes de Conformer, pensada para ser muy pequeña y rápida en dispositivos de recursos limitados.

Aunque el checkpoint original cubre en/es/it/pt, esta exportación se etiqueta como inglés (`language: en`) y se generan tres grafos ONNX (encoder, decoder y joiner) más el archivo `tokens.txt` derivado del `tokens.json` original. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo muy compacto; no se especifica el número exacto de parámetros.

Su relevancia ahora: permite inferir ASR en CPU o en GPUs muy modestas sin dependencias pesadas (ONNX Runtime), integrándose en sherpa-onnx para aplicaciones de transcripción offline, comandos de voz y subtitulado en tiempo real con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder con joiner, familia Conformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (cuantización dinámica de ONNX Runtime); los grafos FP32 originales proceden del checkpoint upstream |
| Idiomas soportados | inglés (checkpoint base entrenado en en, es, it, pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner en `*.int8.onnx`), más `tokens.txt` |
| Repositorio | 0,1 GB |
| Modelo base | TelegramMessenger/TinyASR |
| SHA-256 del checkpoint base | `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532` |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de reconocimiento Zipformer, con tres componentes exportados de forma independiente: un encoder que procesa la señal acústica, un decoder que modela el contexto lingüístico y un joiner que combina ambas representaciones para la predicción de tokens. Esta descomposición típica del paradigma transducer facilita la exportación a ONNX y la ejecución eficiente en CPU.

La exportación la realiza sherpa-onnx mediante el script `scripts/tiny_asr/export_onnx.py`, que aplica cuantización dinámica de ONNX Runtime sobre los grafos FP32 del checkpoint original `en-es-it-pt` de TelegramMessenger/TinyASR, y convierte `tokens.json` en `tokens.txt`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio proceso de cuantización.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés como lengua objetivo de esta exportación.
- Ejecución mediante ONNX Runtime, con soporte nativo en sherpa-onnx (versión que incluye el soporte para TinyASR Zipformer).
- Inferencia en CPU y en dispositivos con recursos limitados gracias a la cuantización INT8.
- Formato de entrada: audio de 16 bits PCM (como en el ejemplo de Google FLEURS usado para pruebas).
- Capacidad multilingüe del checkpoint base: en, es, it, pt (no verificado en esta exportación, etiquetada solo como inglés).
- Soporte de tool calling, agentes y visión: no disponible.
- No se documentan modos especiales (thinking, streaming nativo, etc.) en la información proporcionada.

## Casos de uso

- Transcripción offline en aplicaciones de escritorio: integrar sherpa-onnx con los grafos ONNX para dictado de voz local sin conexión y sin GPU, aprovechando el tamaño de 0,1 GB y la cuantización INT8.
- Subtitulado o notas de reuniones en inglés: procesar audio PCM de 16 bits y generar transcripciones de forma incremental sobre CPU, reduciendo coste de despliegue.
- Comandos de voz para asistentes domésticos o embebidos: el modelo cabe en dispositivos modestos (Raspberry Pi, mini-PC) gracias a ONNX Runtime y a la baja huella de memoria del INT8.
- Pipeline de accesibilidad para personas con discapacidad auditiva: conversión de audio inglés a texto en tiempo real mediante un servicio ligero de sherpa-onnx.
- Prototipado de sistemas ASR en investigación: usar esta exportación como baseline reproducible con checkpoint y SHA-256 documentados para comparativas.
- Integración en aplicaciones móviles o web (vía ONNX Runtime Web/mobile), evitando dependencias de Python y servidores pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: dependerá del checkpoint upstream, pero por el tamaño total del repositorio (0,1 GB) se espera una huella de memoria muy reducida, apta para CPU.
- GPU recomendadas: no se especifica; cualquier GPU con soporte ONNX Runtime (incluidas RTX 4090, A100, H100) podría ejecutarlo, pero el modelo está diseñado principalmente para inferencia en CPU.
- Cabe en GPU de consumo: previsiblemente sí por su tamaño, aunque no se ha publicado una cifra exacta de memoria.
- Opciones de despliegue: sherpa-onnx (requiere la versión con soporte TinyASR Zipformer, ver PR 4641); ONNX Runtime nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TinyASR Zipformer en-int8 (esta ficha) | no disponible | no disponible | Apache 2.0 | ONNX en Hugging Face |
| Whisper tiny (OpenAI) | ~39M | 30 s de audio | MIT | Múltiples formatos (safetensors, GGUF) |
| Vosk small (modelos pequeños) | ~ no disponible | no disponible | Apache 2.0 | Kaldi/sherpa-onnx |
| Wav2Vec2 base (Hugging Face) | ~95M | audio variable | Apache 2.0 / MIT según checkpoint | Varios |

Los datos de Whisper tiny y Wav2Vec2 base son referencias generales del ecosistema y no comparaciones directas certificadas; no hay resultados de benchmarks disponibles para TinyASR en esta ficha.

## Limitaciones y advertencias

- Sesgos: la información disponible no documenta sesgos específicos; al proceder de datos multilingües (en/es/it/pt) puede haber sesgos demográficos y de acento.
- Riesgo de alucinación: como todos los sistemas transducer ASR, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con solapamiento.
- Limitaciones de contexto e idioma: esta exportación se etiqueta como inglés; el soporte de es/it/pt del checkpoint base no está confirmado para los grafos exportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base TelegramMessenger/TinyASR (consulta el archivo `LICENSE` del repo).
- Requiere una versión de sherpa-onnx con soporte TinyASR Zipformer (PR 4641), lo que puede limitar la compatibilidad con builds antiguos.
- El modelo está cuantizado en INT8: puede haber una degradación de precisión respecto al FP32 original no cuantificado.
- No se publican métricas de WER, latencia ni requisitos de memoria verificados.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-en-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 en-es-it-pt: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Audio de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs
