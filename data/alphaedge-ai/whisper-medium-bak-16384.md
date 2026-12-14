# alphaedge-ai/whisper-medium-bak-16384

## Resumen

`whisper-medium-bak-16384` es una version "trimmed" (podada en vocabulario) de `openai/whisper-medium`, especializada en reconocimiento automatico del habla (ASR) para el idioma baskir (`ba`). La desarrolla el usuario `alphaedge-ai` aplicando la metodologia de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens seleccionando los mas relevantes para el baskir, lo que elimina el 68,41% de las entradas del vocabulario.

El resultado es un modelo un 4,76% mas pequeno en parametros (727.525.376 frente a 763.857.920 del original), con un repo de 1,5 GB en formato safetensors y licencia Apache 2.0. La motivacion practica es reducir huella de memoria y tamano de despliegue para un caso de uso muy concreto: transcripcion de audio en baskir. Al haber eliminado tokens poco frecuentes en ese idioma, el modelo no deberia usarse para otras lenguas.

Es relevante porque ilustra una tecnica de compresion barata y reproducible (trimming de vocabulario) aplicada a un modelo ASR multilingue grande, y porque demuestra el ecosistema de adaptaciones regionales o linguisticas de Whisper sin reentrenamiento completo. El modelo se publico en junio de 2026 y se actualizo en diciembre de 2026, con solo 21 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer seq2seq para ASR) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | baskir (`ba`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamano del repo 1,5 GB, libreria `transformers`, pipeline `automatic-speech-recognition`, modelo base `openai/whisper-medium` con relacion `quantized`, dataset de minado `lbourdois/fineweb-2-trimming`, region `eu`, endpoints compatibles.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper medium: un transformer encoder-decoder entrenado por OpenAI para traduccion y transcripcion de voz, con entrada de audio remuestreada a 16 kHz y procesamiento en ventanas de 30 segundos. El modelo original fue entrenado con supervision debil a gran escala (paper arXiv:2212.04356, Radford et al., 2022).

Esta variante no reentrena el modelo desde cero: aplica trimming de vocabulario. Segun la model card, se minaron 179.964 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del baskir y recortar el vocabulario a 16.384 entradas. La reduccion de vocabulario pasa de 51.865 a 16.384 tokens (-68,41%) y los parametros totales de 763.857.920 a 727.525.376 (-4,76%). No se documentan datos sobre fine-tuning adicional, RLHF, DPO ni cambios en la arquitectura del encoder o del decoder.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en baskir, con el pipeline `automatic-speech-recognition` de `transformers`.
- Entrada de audio a 16 kHz (requisito de Whisper), procesada en ventanas de 30 segundos.
- Tarea de transcripcion configurable via `generate_kwargs` (`language: bashkir`, `task: transcribe`).
- Soporte de inferencia mediante `pipeline`, `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- Capacidades multilingues: limitadas al baskir; la model card advierte explicitamente de que el rendimiento puede degradarse en otros idiomas.
- Tool calling, agentes, vision, audio generativo o modo thinking: no disponibles (es un modelo ASR seq2seq).

## Casos de uso

- Transcripcion de audio en baskir para archivos y medios: el modelo convierte grabaciones de 30 segundos o fragmentos mas largos (troceados) en texto, cargando el audio a 16 kHz con `librosa` y usando el `pipeline` de `transformers`. Es adecuado porque el vocabulario podado esta orientado al baskir.
- Subtitulado y accesibilidad de contenido en baskir: generacion de transcripciones para videos, podcasts o material educativo en ese idioma, con un modelo de 727 M de parametros y repo de 1,5 GB, facil de desplegar en infraestructura modesta.
- Archivado y digitalizacion de grabaciones historicas o administrativas en baskir: transcripcion por lotes de acervos sonoros, aprovechando la licencia Apache 2.0 para uso interno y comercial.
- Integracion en pipelines de atencion al ciudadano: transcripcion de llamadas o mensajes de voz en baskir para su posterior procesamiento textual, con despliegue en servidores con GPU consumer o CPU.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para construir datasets de texto en baskir, dado que el modelo se apoya en el dataset de minado `lbourdois/fineweb-2-trimming`.
- Evaluacion comparativa de tecnicas de trimming: uso como referencia reproducible para medir el impacto de reducir vocabulario en ASR, comparando con `openai/whisper-medium` y otras variantes podadas.
- Despliegue en entornos con restricciones de memoria: el modelo reduce parametros y vocabulario, por lo que es una opcion para dispositivos o contenedores con VRAM/RAM limitada cuando solo se necesita baskir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo "deberia comportarse de forma similar al original" en baskir, sin cifras de WER, MMLU ni otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de orden de magnitud, un modelo de 727 M de parametros en fp32 ocupa aproximadamente 2,9 GB de pesos; en fp16/bf16 alrededor de 1,5 GB, mas activaciones y buffers de audio.
- GPU recomendadas: no disponible. Por tamano, cabria en GPU consumer (por ejemplo, RTX 3060/4060/4090) y en GPU de datacenter (A100, H100) sin problema de capacidad, aunque no hay datos de rendimiento publicados.
- Cabe en GPU consumer: si, previsiblemente, por el tamano de 727 M de parametros y repo de 1,5 GB; no se especifican modelos concretos validados.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-bak-16384` | 727.525.376 | 16.384 tokens | ventanas de 30 s | baskir (`ba`) | Apache 2.0 | Hugging Face, transformers |
| `openai/whisper-medium` (base) | 763.857.920 | 51.865 tokens | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face, transformers |
| Otras variantes trimmed de Whisper | no disponible | no disponible | ventanas de 30 s | segun idioma | no disponible | no disponible |

La comparativa directa es con `openai/whisper-medium`: el modelo trimmed reduce vocabulario un 68,41% y parametros un 4,76%, a cambio de perder cobertura multilingue. No se dispone de datos de rendimiento (WER) para comparar calidad.

## Limitaciones y advertencias

- El modelo esta especializado en baskir; la model card advierte de que puede rendir mal en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Riesgo de alucinacion y errores de transcripcion: no hay evaluacion publicada de WER ni de comportamiento en audio ruidoso o con acentos.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los sesgos del modelo base `openai/whisper-medium`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minado (`lbourdois/fineweb-2-trimming`).
- Requisito tecnico de entrada: el audio debe remuestrearse a 16 kHz; no hacerlo degrada la transcripcion.
- Procesamiento en ventanas de 30 segundos: audios mas largos requieren troceado y posiblemente gestion de solapamientos.
- Modelo con muy poca adopcion (21 descargas, 0 likes): no hay evidencia comunitaria de robustez en produccion.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita despliegues fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-bak-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-medium-16384.png
