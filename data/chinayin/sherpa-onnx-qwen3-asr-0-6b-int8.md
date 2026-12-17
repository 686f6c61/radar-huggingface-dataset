# chinayin/sherpa-onnx-qwen3-asr-0.6B-int8

## Resumen

`chinayin/sherpa-onnx-qwen3-asr-0.6B-int8` es una exportación a ONNX del modelo de reconocimiento automático de voz `Qwen/Qwen3-ASR-0.6B`, empaquetada específicamente para su uso con la librería `k2-fsa/sherpa-onnx` mediante la clase `OfflineQwen3ASRModel`. El modelo base pertenece a la familia Qwen3-ASR de Alibaba (Qwen), con 0,6 mil millones de parámetros, y esta versión ha sido cuantizada dinámicamente a int8 para reducir el peso y facilitar la inferencia en CPU.

El paquete se organiza en tres grafos ONNX (`conv_frontend.onnx`, `encoder.int8.onnx` y `decoder.int8.onnx`) más el tokenizador, con un tamaño total de repositorio de 1,2 GB. Su relevancia radica en que permite desplegar un sistema ASR moderno en entornos sin GPU, integrado en aplicaciones nativas mediante sherpa-onnx, con licencia Apache-2.0.

La exportación fue generada de forma reproducible mediante un flujo de CI en el repositorio `chinayin/sherpa-onnx-models`, con versión de release `v26.12.5`, `opset=17` y `max_total_len=1024`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con frontend convolucional (grafo ONNX en tres etapas: `conv_frontend`, `encoder`, `decoder`) |
| Parámetros totales | 0,6B (modelo base `Qwen/Qwen3-ASR-0.6B`) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | `max_total_len=1024` (configurado en la exportación) |
| Tipos de cuantización | `int8_dynamic` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`conv_frontend.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx`) + tokenizador BPE (`vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder típica de los sistemas ASR basados en transformers, precedida por un frontend convolucional que procesa la señal de audio. La exportación a ONNX divide el modelo en tres grafos: `conv_frontend.onnx` (42,1 MiB), `encoder.int8.onnx` (174,1 MiB) y `decoder.int8.onnx` (721,0 MiB). La cuantización aplicada es `int8_dynamic`, con `opset=17`, `max_total_len=1024` y sin datos externos (`external_data=False`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La exportación se realizó de forma reproducible desde el commit `5eb144179a02acc5e5ba31e748d22b0cf3e303b0` del modelo original, con receta en `chinayin/sherpa-onnx-models` (commit `d8efbe1e379e62829c330b696f1dc4a6c832cf4e`) y registro de build en GitHub Actions.

## Capacidades

- Reconocimiento automático de voz (ASR) offline mediante `OfflineRecognizer.from_qwen3_asr`.
- Inferencia en CPU (`provider="cpu"`) y, presumiblemente, en otros proveedores soportados por sherpa-onnx (no detallado en la información disponible).
- Procesamiento de audio con ventana configurable (`max_total_len=1024`).
- Integración nativa con el ecosistema sherpa-onnx para aplicaciones de escritorio y móviles.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento en la información disponible.

## Casos de uso

- Subtitulado offline en aplicaciones de escritorio: el modelo puede transcribir audio pregrabado en local sin conexión a Internet, aprovechando el backend CPU de sherpa-onnx y el tamaño reducido de los grafos int8.
- Transcripción en dispositivos con recursos limitados: al estar cuantizado a int8 y exportado a ONNX, es adecuado para Raspberry Pi, mini-PC o portátiles sin GPU, donde el decoder de 721 MiB cabe en memoria RAM convencional.
- Integración en pipelines de procesamiento por lotes: la API `OfflineRecognizer` permite procesar ficheros de audio en serie desde scripts Python, útil para transcripción masiva de reuniones o podcasts.
- Aplicaciones móviles y embebidas: sherpa-onnx ofrece bindings para Android, iOS y otras plataformas, lo que permite incrustar el ASR en apps nativas sin depender de servicios en la nube.
- Sistemas de dictado y accesibilidad: transcripción en tiempo casi real (según latencia del hardware) para herramientas de escritura por voz o sistemas de accesibilidad para personas con discapacidad motriz.
- Verificación reproducible en producción: el paquete incluye `checksums.sha256` y `meta.json`, lo que facilita la validación de integridad en despliegues automatizados y auditorías de cadena de suministro.
- Prototipado de investigación en ASR: al ser una exportación directa del modelo Qwen3-ASR-0.6B con licencia Apache-2.0, sirve como base para experimentos de ajuste fino o comparación de cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU, el paquete int8 ocupa aproximadamente 1 GB de pesos (42,1 MiB + 174,1 MiB + 721,0 MiB), por lo que cabría en GPUs con 2 GB o más de VRAM.
- GPU recomendadas: no disponible en la información proporcionada; el ejemplo oficial usa `provider="cpu"`.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 2 GB de VRAM podría alojar los pesos int8, aunque no se documenta el soporte CUDA en esta exportación concreta.
- Opciones de despliegue: `sherpa-onnx` (Python, C++, Android, iOS y otras plataformas), mediante `OfflineRecognizer.from_qwen3_asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato ONNX ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `chinayin/sherpa-onnx-qwen3-asr-0.6B-int8` | 0,6B | `max_total_len=1024` | Apache-2.0 | ONNX int8 | Hugging Face |
| `Qwen/Qwen3-ASR-0.6B` (modelo base) | 0,6B | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face |
| Whisper small (referencia de la categoría) | ~244M | 30 s de audio | MIT | múltiples (incl. ONNX) | Hugging Face / OpenAI |
| Whisper medium (referencia de la categoría) | ~769M | 30 s de audio | MIT | múltiples (incl. ONNX) | Hugging Face / OpenAI |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a parámetros, licencia y formato; los datos de contexto y benchmarks de los modelos alternativos no están disponibles en este material.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar del modelo base Qwen3-ASR-0.6B, los sesgos del modelo original se trasladan a esta exportación.
- Riesgo de alucinación: no cuantificado en la información disponible; los sistemas ASR pueden producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados en el entrenamiento.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible; la ventana está limitada a `max_total_len=1024`, lo que restringe la duración máxima de audio procesable por invocación.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; es necesario conservar el aviso de licencia y el archivo NOTICE si el modelo base lo incluye.
- Caveats para producción: la cuantización `int8_dynamic` puede degradar ligeramente la precisión respecto al modelo en punto flotante; no se han publicado métricas de WER comparativas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria. La exportación está ligada a una versión específica de sherpa-onnx (`OfflineQwen3ASRModel`), y cambios en la API podrían requerir reconstruir el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chinayin/sherpa-onnx-qwen3-asr-0.6B-int8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Receta de exportación: https://github.com/chinayin/sherpa-onnx-models
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Build log: https://github.com/chinayin/sherpa-onnx-models/actions/runs/47500501286
