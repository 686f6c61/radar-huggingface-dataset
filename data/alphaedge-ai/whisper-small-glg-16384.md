# alphaedge-ai/whisper-small-glg-16384

## Resumen

`whisper-small-glg-16384` es una variante podada (*trimmed*) de `openai/whisper-small`, publicada por el usuario `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en gallego (`gl`). El modelo conserva la arquitectura encoder-decoder Transformer de Whisper, pero reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens mediante la técnica de *trimming* descrita por Loïck Bourdois en el blog de Hugging Face, lo que se traduce en un 11,27 % menos de parámetros (214.485.504 frente a 241.734.912) y una huella de memoria menor.

La poda se realizó a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` orientados al gallego, eliminando los tokens poco frecuentes en ese idioma. El resultado es un checkpoint de 0,4 GB en formato `safetensors`, compatible con `transformers` y con la API de inferencia (*endpoints compatible*), distribuido bajo licencia Apache 2.0.

Su relevancia radica en que permite desplegar ASR en gallego con menos memoria y menor tamaño de vocabulario de salida, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados. Es un modelo de nicho, con 30 descargas y sin *likes* en el momento de la consulta, pensado para pipelines de transcripción en gallego más que para uso multilingüe general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder Transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se listan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | gallego (`gl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder Transformer con atención estándar, entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). No se ha reentrenado desde cero; la modificación consiste en reducir el vocabulario del tokenizador a 16.384 tokens (un 68,41 % menos que los 51.865 originales) y ajustar las matrices de embeddings y de la capa de salida en consecuencia, lo que explica la reducción del 11,27 % en el número total de parámetros.

La selección de tokens se hizo mediante *mining* sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para el gallego. No se documenta en la model card si hubo fine-tuning adicional tras la poda, ni datos sobre RLHF, DPO o composición detallada del corpus de entrenamiento original. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (transcripción) en gallego.
- Traducción de audio a texto dentro del pipeline ASR de Whisper (la model card muestra `task: transcribe`; la tarea `translate` no se documenta explícitamente para esta variante).
- Entrada de audio a 16 kHz, remuestreable con `librosa` según el ejemplo de uso.
- Integración con `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline("automatic-speech-recognition")`.
- Compatibilidad con la API de inferencia de Hugging Face (*endpoints compatible*).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en gallego: el modelo procesa audio a 16 kHz y devuelve texto plano; su menor huella (0,4 GB) facilita ejecutarlo en servidores modestos o incluso en local para actas internas.
- Subtitulado de contenido audiovisual en gallego: se puede encadenar el pipeline ASR con un generador de subtítulos SRT, usando `generate_kwargs={"language": "galician", "task": "transcribe"}` para forzar el idioma.
- Archivado y búsqueda de audio histórico en gallego: transcripción por lotes de grabaciones para indexar y permitir búsqueda textual posterior.
- Atención al cliente en gallego con voz: integración del ASR como primer eslabón de un pipeline voz-texto-respuesta, aprovechando que el modelo está optimizado para ese idioma.
- Accesibilidad: generación de transcripciones para vídeos y podcasts en gallego destinados a personas con discapacidad auditiva.
- Investigación lingüística y corpus: transcripción masiva de muestras de habla gallega para estudios fonéticos o de variación dialectal, con un modelo ligero que reduce costes de cómputo.
- Despliegue en el borde (*edge*): gracias a los 214 M de parámetros y al vocabulario reducido, es viable ejecutarlo en dispositivos con recursos limitados para dictado o notas de voz en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta métricas de tamaño (vocabulario y parámetros) y afirma que el modelo "debería comportarse de forma similar al original" en gallego, sin cifras de WER, MMLU ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,86 GB solo para pesos (214 M × 4 bytes), más overhead de activaciones y buffers de audio; en FP16/BF16 bajaría a unos 0,43 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM efectiva para FP16; una NVIDIA T4, RTX 3060 o superior es más que suficiente. No requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 2060, RTX 3050, RTX 4090) y en Apple Silicon con Metal.
- Opciones de despliegue: `transformers` con `pipeline`, servidores de inferencia compatibles con la API de endpoints de Hugging Face; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI (Whisper no es un modelo de solo texto y estas herramientas no lo soportan de forma estándar).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-glg-16384` | 214.485.504 | Audio 30 s (Whisper) | gallego | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | Audio 30 s (Whisper) | multilingüe | Apache 2.0 | Hugging Face |
| `openai/whisper-small` podado a otro idioma (variantes *trimmed*) | ~214 M (aprox., según vocabulario) | Audio 30 s (Whisper) | idioma objetivo | Apache 2.0 | Hugging Face |

La ventaja frente a `openai/whisper-small` es un 11,27 % menos de parámetros y un vocabulario de salida un 68,41 % menor, lo que reduce memoria y tamaño de checkpoint; la contrapartida es la pérdida de capacidad multilingüe. No se dispone de datos de rendimiento (WER) para comparar numéricamente con el modelo base ni con otras variantes podadas.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo puede no funcionar bien en otros idiomas distintos del gallego, ya que se eliminaron tokens poco usados en el idioma objetivo.
- No hay métricas publicadas de WER ni de calidad de transcripción; la afirmación de rendimiento "similar al original" no está respaldada con cifras.
- Riesgo de alucinación típico de Whisper en segmentos de silencio, ruido o audio de baja calidad; conviene aplicar umbrales de confianza y revisión humana en producción.
- Sesgos heredados del entrenamiento original de Whisper (datos de supervisión débil a gran escala) y del corpus de *mining*; no se documentan análisis de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar las atribuciones de OpenAI (Whisper) y del método de *trimming* citadas en la model card.
- El modelo tiene un uso muy limitado en la comunidad (30 descargas, 0 *likes*), por lo que no hay evidencia externa de robustez en producción.
- No se documentan cuantizaciones oficiales (GGUF, int8, int4) ni soporte en motores de inferencia alternativos a `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-glg-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de *mining*: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre *trimming*: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
