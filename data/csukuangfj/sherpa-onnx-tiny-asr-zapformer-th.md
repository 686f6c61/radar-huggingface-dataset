# csukuangfj/sherpa-onnx-tiny-asr-zapformer-th

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-th` es un paquete de modelos ONNX para reconocimiento automático del habla (ASR) en tailandés, exportado por el proyecto sherpa-onnx a partir del checkpoint tailandés y laosiano de la familia TinyASR de TelegramMessenger. Está pensado para inferencia local y de baja latencia mediante sherpa-onnx, que divide el modelo en encoder, decoder y joiner, una estructura típica de los modelos reconocedores de tipo RNNT/Zipformer.

El repositorio incluye grafos ONNX en FP32 y versiones cuantizadas dinámicamente a INT8 (`*.int8.onnx`), generadas con cuantización dinámica de ONNX Runtime. El vocabulario se convierte desde el `tokens.json` original a `tokens.txt`, lo que facilita su uso directo con los binarios y APIs de sherpa-onnx sin dependencias de PyTorch en tiempo de ejecución.

Su relevancia práctica radica en ofrecer un ASR tailandés empaquetado en un formato portable y con licencia Apache-2.0, orientado a despliegue en CPU o dispositivos con recursos limitados. El tamaño del repositorio es de 0,8 GB y el modelo base es `TelegramMessenger/TinyASR`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; empaquetado ONNX de encoder, decoder y joiner (familia TinyASR Zapformer, estructura tipo RNNT/Zipformer) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 e INT8 (cuantizacion dinamica de ONNX Runtime, archivos `*.int8.onnx`) |
| Idiomas soportados | Tailandes (th) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`*.onnx`, `*.int8.onnx`), `tokens.txt` |

## Arquitectura y entrenamiento

El paquete exporta los componentes encoder, decoder y joiner del checkpoint `th-lo/model.safetensors` de `TelegramMessenger/TinyASR` (commit `7a22af6ecb5b28aab96afb92be6b528b079a4d7d`, SHA-256 `5c441ceed14152ac8ef9b40248525ee1c82997d21f16466644da2ca6fc83b2d6`) mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx. La cuantizacion INT8 se aplica dinamicamente con ONNX Runtime sobre los grafos FP32, y el vocabulario original `tokens.json` se transforma a `tokens.txt`.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales del checkpoint base. El modelo está especializado en tailandés y comparte checkpoint con el laosiano en la fuente original.

## Capacidades

- Reconocimiento automático del habla en tailandés a partir de audio convertido a PCM de 16 bits.
- Inferencia con la librería sherpa-onnx usando los grafos ONNX exportados (FP32 o INT8).
- Despliegue sin PyTorch en tiempo de ejecución al usar ONNX Runtime.
- Funcionamiento en entornos de recursos limitados gracias a las variantes INT8.
- No consta soporte de tool calling, agentes, visión, audio multimodal ni modo de razonamiento.
- No consta multilingüismo más allá del tailandés (el checkpoint original cubre tailandés y laosiano, pero la etiqueta del repositorio es `th`).

## Casos de uso

- **Transcripción de audio en tailandés en local:** usar sherpa-onnx con los modelos `.int8.onnx` para transcribir grabaciones de voz en servidores sin GPU y con baja huella de memoria.
- **Subtitulado de contenido tailandés:** integrar el pipeline en un flujo de procesamiento por lotes que convierta audio de 16 kHz a PCM de 16 bits y genere transcripciones para vídeos o podcasts.
- **Asistentes de voz embebidos:** desplegar en dispositivos edge o Raspberry Pi el encoder, decoder y joiner ONNX para reconocimiento de comandos y dictado en tailandés.
- **Atención al cliente con voz:** encadenar el ASR con un modelo de lenguaje para transcribir llamadas en tailandés y alimentar un sistema de análisis posterior.
- **Procesamiento de corpus de investigación:** transcribir audio de FLEURS u otros conjuntos etiquetados para construir datasets o evaluar modelos de idiomas del sudeste asiático.
- **Integración en pipelines CI/CD de audio:** usar las versiones INT8 para pruebas de regresión de transcripción con bajo coste computacional y sin dependencias pesadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada:** el repositorio ocupa 0,8 GB; las variantes INT8 reducen el consumo respecto a FP32, pero no se publican cifras exactas de memoria en inferencia.
- **GPU recomendadas:** no disponibles; el formato ONNX Runtime permite tanto CPU como GPU, sin recomendaciones específicas del autor.
- **Consumer GPU:** no se especifica compatibilidad; al ser modelos pequeños de tipo ASR y con variantes INT8, es plausible ejecutarlos en GPU de consumo, aunque no hay datos confirmados.
- **Opciones de despliegue:** sherpa-onnx (principal), ONNX Runtime. No consta compatibilidad oficial con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de modelos ASR.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-th` | No disponible | No disponible | Apache-2.0 | Hugging Face, ONNX para sherpa-onnx |
| `TelegramMessenger/TinyASR` (checkpoint base) | No disponible | No disponible | Apache-2.0 | Hugging Face, safetensors |
| Otros modelos ASR tailandeses de sherpa-onnx | No disponible | No disponible | Variable | Hugging Face / k2-fsa |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Solo cubre tailandés; el audio en otros idiomas (incluido el laosiano del checkpoint original) no está garantizado en este paquete.
- No se han publicado benchmarks, por lo que el rendimiento real en dominios acústicos concretos es desconocido.
- El riesgo de alucinación en ASR se manifiesta como transcripciones incorrectas o palabras inventadas en audio ruidoso; no hay métricas publicadas de WER.
- La cuantización dinámica INT8 puede degradar ligeramente la precisión frente a FP32; conviene validar en el dominio de uso.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el `LICENSE` del repositorio y las condiciones del modelo base `TelegramMessenger/TinyASR`.
- El audio de prueba procede de Google FLEURS (CC BY 4.0); su uso debe respetar esa licencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-th
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/th-lo/model.safetensors
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
