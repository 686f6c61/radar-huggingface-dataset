# AxonPod/voxalign-xlsr-53-spanish

## Resumen

voxalign-xlsr-53-spanish es un modelo de alineamiento forzado (forced alignment) para castellano, publicado por AxonPod. No transcribe audio: recibe una grabación y el texto que se pronuncia en ella y devuelve el instante de inicio y fin de cada palabra. Resuelve el problema de sincronizar texto y audio cuando ya se dispone de la transcripción, algo habitual en subtitulado, audiolibros o preparación de corpus de voz.

Técnicamente es una conversión del modelo jonatasgrosman/wav2vec2-large-xlsr-53-spanish a pesos de 16 bits en formato Burn, sin entrenamiento adicional. Se distribuye como parte del ecosistema voxalign, un programa de alineamiento forzado y biblioteca Rust que ejecuta la inferencia en local sobre GPU (Metal, Vulkan, CUDA) o CPU, sin Python ni servicios en la nube.

Su relevancia es práctica: ofrece alineamiento en castellano con licencia Apache-2.0, ejecución nativa y un tamaño de repositorio de 0,6 GB, lo que lo hace desplegable en estaciones de trabajo convencionales. La información publicada no incluye métricas de precisión ni detalles del proceso de conversión más allá de la cuantización a 16 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (heredada del modelo base jonatasgrosman/wav2vec2-large-xlsr-53-spanish) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos de 16 bits (Burn); no se documentan otros formatos |
| Idiomas soportados | español (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16 bits); no se indica disponibilidad de safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint jonatasgrosman/wav2vec2-large-xlsr-53-spanish, basado en la arquitectura wav2vec2 de autosupervisión sobre habla, adaptada a castellano. La model card indica explícitamente que la conversión a pesos de 16 bits en Burn se realizó sin entrenamiento adicional, por lo que las capacidades de alineamiento provienen íntegramente del modelo original. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino supervisado, RLHF o DPO.

La innovación principal no está en el modelo sino en el runtime: voxalign implementa el alineamiento forzado como programa y biblioteca Rust, con ejecución en GPU mediante Metal, Vulkan o CUDA, o en CPU, prescindiendo de Python y de servicios en la nube. El flujo consiste en proporcionar audio y texto y obtener las marcas temporales de cada palabra. No se detallan técnicas de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Alineamiento forzado de audio y texto en español: devuelve inicio y fin de cada palabra.
- Sincronización de subtítulos a partir de un guion o diálogo ya transcrito.
- Resaltado de texto sincronizado para audiolibros y canciones.
- Segmentación de grabaciones largas en frases o palabras, útil para construir corpus de voz.
- Ejecución local en GPU (Metal, Vulkan, CUDA) o CPU mediante el runtime voxalign.
- Integración como biblioteca Rust en pipelines propios.
- No realiza transcripción: requiere el texto de entrada.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado de cine y series: con el diálogo en texto, el modelo genera las marcas temporales por palabra necesarias para quemar subtítulos o generar ficheros SRT con sincronía fina, evitando el ajuste manual.
- Audiolibros con resaltado karaoke: el texto del libro se alinea con la narración para iluminar cada palabra mientras se reproduce, aprovechando que el runtime funciona en local y sin coste por petición.
- Preparación de corpus de voz: dividir grabaciones largas en segmentos por frase o palabra permite construir datasets de ASR con etiquetas temporales precisas a partir de transcripciones existentes.
- Sincronización de letras de canciones: alinear la letra con la pista de audio para visualizadores o aplicaciones musicales, con la salvedad de que la calidad depende de que el texto coincida con lo cantado.
- Control de calidad de transcripciones: comparar las marcas temporales obtenidas con las esperadas ayuda a detectar desajustes entre audio y texto en pipelines de ASR.
- Herramientas de accesibilidad: generación de subtítulos sincronizados para vídeos corporativos o educativos a partir de guiones ya disponibles, ejecutándose en la propia máquina del usuario.
- Integración en aplicaciones Rust: uso como biblioteca dentro de editores de vídeo o herramientas de anotación que necesiten alineamiento sin depender de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,6 GB y los pesos están en 16 bits, por lo que la huella debería ser moderada, pero no se confirma.
- GPU recomendadas: no disponible; el runtime soporta Metal (Apple), Vulkan y CUDA (NVIDIA), sin modelos concretos indicados.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras tarjetas de consumo; el soporte de Vulkan y CUDA sugiere que podría ejecutarse, pero no hay datos publicados.
- Despliegue: exclusivamente mediante voxalign (programa de línea de comandos y biblioteca Rust). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Arquitectura base | Licencia | Runtime | Contexto |
|---|---|---|---|---|---|
| voxalign-xlsr-53-spanish | Español | wav2vec2 | Apache-2.0 | voxalign (Rust, GPU/CPU) | no disponible |
| jonatasgrosman/wav2vec2-large-xlsr-53-spanish | Español | wav2vec2 | Apache-2.0 | PyTorch / Transformers | no disponible |
| whisperX (alineamiento) | Multilingüe | wav2vec2 / otros | según modelo | Python | no disponible |
| Montreal Forced Aligner | Multilingüe | HMM-GMM / acústico | varias | Python / Kaldi | no disponible |

La comparación con whisperX y Montreal Forced Aligner es cualitativa: no se dispone de métricas de precisión publicadas para este modelo que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No transcribe: exige el texto exacto de lo pronunciado; si el texto no coincide con el audio, el alineamiento será incorrecto.
- Solo español: no cubre otras lenguas; para multilingüe existe voxalign-mms-300m, con licencia CC-BY-NC-4.0 (no comercial).
- Sin métricas publicadas: no hay datos de precisión, latencia ni robustez ante ruido, acentos o solapamientos de habla.
- Licencia Apache-2.0: permite uso comercial, pero al derivar del modelo de Jonatas Grosman conviene revisar las condiciones del original, que son las mismas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de desalineamiento en pasajes con música, ruido o habla no incluida en el texto.
- Dependencia del runtime voxalign: no hay soporte documentado para ecosistemas Python estándar, lo que puede limitar su integración en pipelines existentes.
- Modelo recién publicado (cero descargas y cero likes en el momento de la consulta): madurez y soporte comunitario no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-spanish
- Repositorio de voxalign: https://github.com/AxonPod/voxalign
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-spanish
- Runtime Burn: https://burn.dev
- Modelo multilingüe relacionado: https://huggingface.co/AxonPod/voxalign-mms-300m
