# alphaedge-ai/whisper-small-hye-16384

## Resumen

`whisper-small-hye-16384` es una variante podada (*trimmed*) de `openai/whisper-small` especializada en armenio (`hy`), publicada por el usuario `alphaedge-ai`. El modelo aplica la técnica de *trimming* de vocabulario descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de Whisper de 51.865 a 16.384 tokens conservando únicamente los tokens relevantes para el armenio, lo que elimina el 68,41% de las entradas del vocabulario y reduce el tamaño del modelo un 11,27% (de 241.734.912 a 214.485.504 parámetros).

El objetivo es obtener un modelo de reconocimiento automático del habla (ASR) para armenio con una huella de memoria menor y, en principio, un rendimiento similar al original en ese idioma. Es relevante porque permite desplegar ASR en armenio en entornos con recursos limitados (dispositivos *edge*, contenedores pequeños, GPUs de gama baja) sin cargar el vocabulario multilingüe completo de Whisper.

El modelo se distribuye en formato `safetensors` para la librería `transformers`, con licencia Apache 2.0 y pipeline `automatic-speech-recognition`. El repositorio ocupa 0,4 GB. La información disponible sobre entrenamiento, benchmarks y detalles de arquitectura más allá de la model card es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text), variante small con vocabulario podado |
| Parametros totales | 214.485.504 (original: 241.734.912) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se indica en la información) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | armenio (`hy`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder con encoder de audio y decoder de texto, entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). La modificación respecto al original es exclusivamente de vocabulario: se aplicó la técnica de *trimming* para reducir el vocabulario de 51.865 a 16.384 tokens, seleccionando los tokens relevantes para el armenio.

Según la model card, la minería de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la información disponible si hubo un reentrenamiento posterior del modelo tras el podado, ni el número de tokens de audio utilizados, ni si se aplicó algún ajuste fino específico para armenio. La model card indica que el modelo podado "debería comportarse de forma similar al original" en armenio, pero no aporta métricas que lo respalden.

## Capacidades

- Reconocimiento automático del habla (ASR) en armenio: transcripción de audio a texto.
- Pipeline `automatic-speech-recognition` de `transformers`, con `generate_kwargs={"language": "armenian", "task": "transcribe"}`.
- Entrada de audio a 16 kHz (requisito de Whisper, según el ejemplo de uso de la model card).
- No se documentan capacidades de traducción, diarización, timestamps por palabra ni *tool calling* en la información disponible.
- No se documenta soporte multilingüe: el podado elimina tokens de otros idiomas, por lo que el rendimiento fuera del armenio se degrada según la propia model card.

## Casos de uso

- Transcripción de audio en armenio en dispositivos con recursos limitados: el modelo ocupa 0,4 GB en disco y 214M parámetros, lo que permite ejecutarlo en CPUs modestas o GPUs de gama baja para transcribir grabaciones de reuniones, entrevistas o notas de voz.
- Subtitulado de contenido audiovisual en armenio: integrado en un pipeline de `transformers` o `whisper.cpp`, se puede usar para generar subtítulos de vídeos en armenio en servidores pequeños.
- Atención al cliente en armenio: transcripción de llamadas o mensajes de voz para alimentar sistemas de análisis de conversaciones o búsqueda en archivos de audio.
- Archivado y búsqueda de audio histórico: transcripción masiva de grabaciones en armenio para indexar y hacer buscable el contenido.
- Aplicaciones de accesibilidad: dictado por voz en armenio en aplicaciones de escritorio o móviles con presupuesto de memoria reducido.
- Pipelines de investigación en lingüística armenia: generación de transcripciones para corpus de estudio, aprovechando el menor consumo de memoria frente al Whisper completo.
- Despliegue en contenedores o *edge*: al ser un 11,27% más pequeño que el original, encaja mejor en imágenes Docker pequeñas o en dispositivos con RAM/VRAM ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 214M parámetros en `safetensors` (fp32), el peso ocupa aproximadamente 0,86 GB; en fp16, unos 0,43 GB. El tamaño del repo es 0,4 GB.
- GPU recomendadas: no se especifican en la información. Por tamaño, el modelo es ejecutable en GPUs consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- Cabe en GPU consumer: sí, por tamaño de parámetros (214M), aunque no hay datos de latencia publicados.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`, documentado en la model card). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-hye-16384` | 214.485.504 | ventana de 30 s (Whisper) | armenio | apache-2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | ventana de 30 s (Whisper) | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-small` podado a otros idiomas | no disponible | no disponible | otros | apache-2.0 | no disponible en la información |

## Limitaciones y advertencias

- El podado de vocabulario elimina tokens de otros idiomas: el rendimiento fuera del armenio se degrada, según advierte la propia model card.
- Riesgo de alucinación propio de Whisper en segmentos de audio con ruido, silencios o habla no armenia.
- No hay benchmarks publicados que validen la afirmación de que el rendimiento en armenio es similar al original.
- No se documenta el proceso de reentrenamiento tras el podado, por lo que no se puede garantizar la calidad de la transcripción en dominios específicos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `openai/whisper-small` y del dataset de minería.
- El modelo tiene 28 descargas y 0 likes en el Hub, lo que indica poca validación comunitaria.
- No se documentan cuantizaciones publicadas ni soporte en runtimes distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hye-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
