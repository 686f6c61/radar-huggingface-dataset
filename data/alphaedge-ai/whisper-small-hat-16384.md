# alphaedge-ai/whisper-small-hat-16384

## Resumen

`whisper-small-hat-16384` es una versión podada (trimmed) de `openai/whisper-small`, publicada por el usuario `alphaedge-ai`, especializada en criollo haitiano (`ht`) mediante reducción del vocabulario. El modelo conserva la arquitectura encoder-decoder Transformer de Whisper, pero reduce el vocabulario de 51.865 a 16.384 tokens, lo que elimina un 68,41% de las entradas del vocabulario y reduce el número total de parámetros un 11,27% (de 241.734.912 a 214.485.504). El resultado es un checkpoint de 0,4 GB en el repositorio, con licencia Apache 2.0 y pesos en formato safetensors.

La relevancia de este modelo radica en que demuestra una técnica práctica de compresión para despliegue en entornos con recursos limitados: al recortar el vocabulario a los tokens relevantes para un idioma concreto, se reduce el tamaño de la matriz de embeddings y de la capa de salida, disminuyendo la huella de memoria sin necesidad de cuantización numérica. El coste es que el modelo pierde cobertura multilingüe: los tokens eliminados no pueden generarse, por lo que el rendimiento fuera del criollo haitiano se degrada.

El modelo se entrenó/podó usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del idioma objetivo. No se dispone de información sobre fine-tuning adicional, datos de audio o evaluación específica en criollo haitiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización posterior vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | criollo haitiano (`ht`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder Transformer con atención multi-cabeza, entrenado originalmente por OpenAI para reconocimiento automático del habla con supervisión débil a gran escala (paper arXiv:2212.04356). Whisper opera sobre espectrogramas mel de 80 canales y ventanas de audio de 30 segundos, y genera transcripciones autorregresivamente con tokens especiales de idioma y tarea.

La modificación respecto al modelo base es un proceso de *trimming* de vocabulario: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario original de 51.865 entradas son relevantes para el criollo haitiano, y se recortó el vocabulario a 16.384 tokens. Esto reduce las matrices de embeddings de entrada y de proyección de salida, que son las componentes que más parámetros aportan en modelos de este tamaño. El autor no documenta reentrenamiento de los pesos restantes ni ajuste fino sobre audio en criollo haitiano; el modelo es una poda estructural del checkpoint original.

## Capacidades

- Reconocimiento automático del habla (ASR) en criollo haitiano, con la tarea `transcribe` y el idioma `haitian creole` configurados en `generate_kwargs`.
- Traducción de voz a texto inglés (`task: translate`), aunque el autor advierte que el rendimiento fuera del idioma objetivo puede degradarse.
- Procesamiento de audio a 16 kHz, con ventanas de 30 segundos propias de Whisper.
- Integración con el pipeline `automatic-speech-recognition` de `transformers` y con `AutoProcessor`/`AutoModelForSpeechSeq2Seq`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de llamadas y atención al cliente en criollo haitiano: el modelo puede procesar audio de 16 kHz en ventanas de 30 segundos y transcribir conversaciones en un idioma con poca cobertura en modelos ASR generalistas, con una huella de memoria reducida frente a `whisper-small` original.
- Subtitulado y accesibilidad para medios en criollo haitiano: al ser un modelo de 0,4 GB, puede desplegarse en servidores modestos para generar subtítulos de vídeo o audio en streaming por segmentos de 30 segundos.
- Despliegue en el borde (edge) o en dispositivos con memoria limitada: la reducción del 11,27% en parámetros y del 68,41% en vocabulario facilita ejecutar ASR en entornos donde `whisper-small` completo no cabe con holgura.
- Investigación lingüística y creación de corpus en criollo haitiano: permite transcribir grabaciones para construir datasets de texto o evaluar técnicas de trimming en idiomas de bajos recursos.
- Evaluación comparativa de técnicas de compresión: sirve como referencia para medir el impacto del recorte de vocabulario en la precisión de ASR frente al modelo base.
- Integración en pipelines de `transformers` con `generate_kwargs={"language": "haitian creole", "task": "transcribe"}` para prototipado rápido en notebooks o servicios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta métricas de WER (word error rate) en criollo haitiano ni comparativas cuantitativas con `openai/whisper-small` más allá de las estadísticas de tamaño y vocabulario.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,86 GB solo para pesos (214,5 M parámetros × 4 bytes), más activaciones y buffers de audio; en fp16/bf16, en torno a 0,43 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para fp16, incluidas GTX 1650, RTX 3050, RTX 4060, T4, L4, A10G, A100 y H100; el modelo es lo suficientemente pequeño para ejecutarse en CPU con latencia aceptable en modo batch.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante con holgura; también en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), `optimum`/ONNX Runtime, y exportación a otros runtimes; no se documenta soporte específico de vLLM, llama.cpp u Ollama, que no están orientados a Whisper.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hat-16384` | 214.485.504 | 16.384 | criollo haitiano | Apache 2.0 | 30 s |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe (99 idiomas) | Apache 2.0 | 30 s |
| `openai/whisper-base` | 74.000.000 (aprox.) | 51.865 | multilingüe | Apache 2.0 | 30 s |
| `openai/whisper-medium` | 769.000.000 (aprox.) | 51.865 | multilingüe | Apache 2.0 | 30 s |

El modelo trimmed ofrece un 11,27% menos de parámetros que `whisper-small` a cambio de perder cobertura multilingüe; `whisper-base` es más pequeño pero con menor capacidad y sin especialización en criollo haitiano. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El modelo solo está optimizado para criollo haitiano; el autor advierte explícitamente de que puede no funcionar bien en otros idiomas porque los tokens eliminados del vocabulario no pueden generarse.
- No hay evaluación publicada de WER ni de calidad de transcripción en criollo haitiano; el rendimiento real es desconocido.
- Riesgo de alucinación propio de Whisper en segmentos de silencio, ruido o audio fuera de dominio, potencialmente agravado por el vocabulario reducido.
- La poda del vocabulario puede afectar a tokens especiales o de puntuación si no se preservaron correctamente; no se documenta la lista de tokens conservados.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base `openai/whisper-small` mantiene su propia licencia Apache 2.0, compatible.
- Solo se soporta la tarea de ASR (transcribe/translate); no hay soporte de tool calling, agentes ni otras modalidades.
- El repositorio tiene 25 descargas y 0 likes en el momento de la consulta; es un modelo de nicho sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hat-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
