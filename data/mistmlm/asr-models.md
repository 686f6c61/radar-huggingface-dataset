# mistmlm/asr-models

## Resumen

`mistmlm/asr-models` es un repositorio de Hugging Face que agrupa un conjunto de modelos de reconocimiento automático del habla (ASR) y componentes auxiliares, empaquetados y compilados para su despliegue en la NPU Hexagon de dispositivos Qualcomm (la model card menciona el dispositivo "s23"). No se trata de un modelo único entrenado por el autor, sino de una colección de artefactos derivados de modelos de terceros: Qwen3-ASR en variantes de 0,6B y 1,7B, un alineador forzado Qwen3-ForcedAligner 0,6B, el modelo de diarización CAM++, SenseVoice-Small y Silero VAD.

El repositorio contiene principalmente ficheros binarios (context binaries para la NPU), junto con algunos pesos fuente en safetensors y PyTorch. El tamaño total del repo es de 13,3 GB. La model card está redactada en chino y documenta el proceso de exportación a ONNX, compilación con AI Hub y enlazado de binarios, incluyendo hashes sha256 de cada artefacto.

La relevancia de este repositorio es fundamentalmente práctica: muestra un pipeline reproducible para llevar modelos ASR de código abierto a la NPU de un móvil, con correcciones específicas para problemas de cuantización (por ejemplo, el recorte de `Clip` en fp16 que corrompe la salida del encoder). No aporta innovaciones en arquitectura ni en entrenamiento, sino en el apartado de despliegue en hardware heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Qwen3-ASR); modelos auxiliares CNN/Transformer (CAM++, SenseVoice, Silero VAD) |
| Parametros totales | 0,6B y 1,7B para las variantes Qwen3-ASR; resto no disponible |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los binarios se compilan sin cuantización: `--no-quant`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors, PyTorch (`model.pt`), ONNX y context binaries para Hexagon NPU |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento de los modelos, ya que son artefactos derivados. La arquitectura de los modelos principales es la de Qwen3-ASR: un encoder de audio y un decoder autorregresivo dividido en tres particiones (`p0`, `p1`, `p2`), cada una con variantes `prefill` y `decode`. El vocabulario tiene 151.936 entradas, con embeddings atados de dimensiones 1024 (0,6B) y 2048 (1,7B). El alineador forzado emplea un encoder y un decoder propios con tokenizador BPE (`vocab.json` y `merges.txt`).

La innovación técnica documentada es de despliegue: exportación a ONNX, compilación con Qualcomm AI Hub y enlace en context binaries. Se detallan correcciones como la eliminación de la operación `Clip` en el encoder (la HTP compila `clamp(±6.45e4)` en fp16 como ±10, corrompiendo la salida) y la reparación de desbordamientos de RMSNorm en fp16 en el decoder del alineador. También se describe un esquema de "sink KV" para la variante 1,7B (`sink_kv.bin`, 28×2×8×128 fp16) y un esquema de left-padding para la 0,6B.

## Capacidades

- Reconocimiento de voz (ASR) mediante Qwen3-ASR en variantes de 0,6B y 1,7B.
- Alineación forzada texto-audio con Qwen3-ForcedAligner 0,6B (timestamps a nivel de palabra o token).
- Diarización de hablantes mediante embeddings de CAM++.
- Detección de actividad de voz (VAD) con Silero VAD.
- Reconocimiento de voz multilingüe con SenseVoice-Small.
- Ejecución en NPU Hexagon de Qualcomm, con particionado del decoder para prefill y decode.
- No se documentan tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en dispositivos móviles: el pipeline VAD + ASR 0,6B + alineador permite segmentar audio, transcribir y generar subtítulos con marcas temporales, todo ejecutado en la NPU del teléfono sin conexión.
- Subtitulado automático de vídeo: el alineador forzado proporciona timestamps por token, adecuados para generar ficheros SRT o WebVTT sincronizados.
- Diarización de reuniones: CAM++ extrae embeddings de hablante que, combinados con la transcripción, permiten etiquetar quién habla en cada turno.
- Asistentes de voz embebidos: la variante 0,6B, con 3,1 GB de binarios aproximadamente, es adecuada para dictado y comandos de voz en el dispositivo con baja latencia.
- Transcripción de alta precisión en servidor o dispositivo de gama alta: la variante 1,7B (6,8 GB de artefactos) ofrece mayor capacidad a costa de más memoria y cómputo.
- Preprocesado de audio en pipelines de datos: el VAD de Silero (896 KB) permite filtrar silencios y segmentar grandes volúmenes de audio antes de pasarlos a un ASR en la nube.
- Investigación en despliegue de ASR en hardware heterogéneo: el repositorio sirve como referencia reproducible para exportar y compilar modelos con AI Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon (el autor usa el dispositivo "s23"); no se documenta soporte para GPU o CPU convencionales.
- Qwen3-ASR 0,6B: unos 3,1 GB de binarios (encoder 377 MB, lm_head 312 MB, seis particiones de decoder de 254-319 MB, embeddings 311 MB y vocabulario 2,2 MB).
- Qwen3-ASR 1,7B: unos 6,8 GB de binarios, incluyendo `sink_kv.bin` de 112 KB.
- Alineador 0,6B: encoder de 640 MB y decoder de 906 MB, más embeddings y tokenizador.
- CAM++: 16 MB; SenseVoice-Small: 501 MB; Silero VAD: 896 KB.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el despliegue es específico para AI Hub y la NPU.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|
| mistmlm/asr-models (Qwen3-ASR) | 0,6B / 1,7B | no disponible | no disponible | NPU Hexagon |
| Whisper (OpenAI) | 39M-1,55B | 30 s de audio | MIT | CPU/GPU, múltiples runtimes |
| SenseVoice-Small | no disponible | no disponible | no disponible | CPU/GPU/NPU |

La comparación con Whisper es la más directa por tamaño (la variante 1,7B se aproxima a Whisper large). No obstante, no se dispone de datos de rendimiento del repositorio para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial es admisible; conviene verificar las licencias de los modelos originales (Qwen3-ASR, CAM++, SenseVoice, Silero VAD).
- Los artefactos están compilados para una NPU y un dispositivo concretos; no son portables a otras plataformas sin recompilar.
- La model card está en chino y no documenta idiomas soportados ni composición del dataset de entrenamiento.
- El repositorio mezcla pesos fuente y binarios compilados; algunos artefactos intermedios (ONNX, DLC) se han eliminado, lo que dificulta la auditoría.
- La variante 1,7B en versión v73 no se ha ejecutado en dispositivo según la propia model card, por lo que su funcionamiento no está verificado.
- Riesgo de alucinación inherente a los modelos ASR en audio con ruido o habla solapada; no se documentan medidas de mitigación.
- No hay información sobre sesgos demográficos o acústicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mistmlm/asr-models
