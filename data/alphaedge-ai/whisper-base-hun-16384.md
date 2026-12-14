# alphaedge-ai/whisper-base-hun-16384

## Resumen

`alphaedge-ai/whisper-base-hun-16384` es una version recortada (trimmed) de `openai/whisper-base`, especializada en reconocimiento automatico del habla (ASR) en hungaro. El autor, alphaedge-ai, aplica la tecnica de trimming de vocabulario para reducir el tokenizador de Whisper de 51.865 a 16.384 tokens, lo que elimina los tokens poco frecuentes en hungaro y reduce el numero total de parametros un 25,02%, pasando de 72.593.920 a 54.427.648.

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (base, ~74M en su version completa) y la licencia Apache 2.0, pero con una huella de memoria menor y una salida mas compacta. Es relevante para despliegues en produccion de transcripcion en hungaro donde el ahorro de memoria y el vocabulario reducido simplifican la integracion, a costa de perder capacidad multilingue.

El repo ocupa aproximadamente 0,1 GB en formato safetensors y es compatible con la libreria `transformers` y con endpoints de inferencia. La model card indica que el rendimiento esperado es similar al del modelo original en hungaro, aunque advierte de que el rendimiento en otros idiomas puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder transformer (seq2seq ASR) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el tag `base_model:quantized` indica relacion con el modelo base, no una cuantizacion de este repo) |
| Idiomas soportados | hungaro (`hu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un encoder-decoder transformer entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356, "Robust Speech Recognition via Large-Scale Weak Supervision"). Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se analiza un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, se identifican los tokens relevantes para hungaro y se eliminan del vocabulario los tokens poco usados, reduciendo el vocabulario de 51.865 a 16.384 tokens (un 68,41% menos).

La reduccion del vocabulario afecta a las capas de embedding y a la proyeccion de salida, que son las que concentran la mayor parte de los parametros en Whisper-base; de ahi la reduccion del 25,02% en parametros totales. No se indica en la informacion disponible si hubo reentrenamiento adicional o fine-tuning tras el trimming, ni datos sobre RLHF/DPO. El modelo conserva la ventana de audio de 30 segundos y el formato de entrada a 16 kHz propios de Whisper.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hungaro.
- Traduccion de audio a texto dentro del pipeline seq2seq de Whisper (tarea `transcribe` documentada; la tarea `translate` no se detalla en la model card).
- Integracion directa con `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline("automatic-speech-recognition")`.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible`).
- Entrada de audio a 16 kHz (requiere remuestreo previo, por ejemplo con `librosa.load(..., sr=16000)`).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en hungaro: el modelo procesa audio a 16 kHz en ventanas de 30 s y genera texto; su tamano reducido (54M parametros) permite ejecutarlo en CPU o GPU de gama baja para transcripcion por lotes.
- Subtitulado y postproduccion de video en hungaro: integrado en un pipeline con `librosa` y `transformers`, se puede segmentar el audio y transcribir cada segmento para generar subtitulos.
- Atencion al cliente con voz en hungaro: como componente ASR en un sistema de IVR o chatbot telefonico, transcribe la entrada de voz antes de pasarla a un LLM; el ahorro de memoria facilita el despliegue en contenedores pequenos.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de grabaciones hungaras para indexar y buscar por texto; el vocabulario compacto reduce el coste de almacenamiento de tokens.
- Prototipado e investigacion en ASR hungaro: al ser un modelo derivado de Whisper-base con licencia Apache 2.0, sirve como punto de partida para fine-tuning o experimentos de trimming en otros idiomas.
- Despliegue en dispositivos con recursos limitados: los 0,1 GB del repo y los 54M parametros permiten inferencia en Raspberry Pi o GPUs consumer pequenas para aplicaciones de dictado o notas de voz.
- Evaluacion de tecnicas de trimming: util como referencia para comparar el impacto de reducir vocabulario en calidad de transcripcion frente al Whisper-base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta estadisticas de compresion (vocabulario 51.865 -> 16.384 tokens, -68,41%; parametros 72.593.920 -> 54.427.648, -25,02%) y afirma que el rendimiento deberia ser similar al original en hungaro, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54M parametros, la inferencia en fp32 ocupa aproximadamente 0,22 GB de pesos; en fp16 alrededor de 0,11 GB, mas el overhead de activaciones y del pipeline. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100); tambien es viable en CPU.
- Cabe en consumer GPU: si, en practicamente todas las GPU consumer actuales, e incluso en CPU para transcripcion por lotes.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia de Hugging Face (tag `endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son el formato habitual para Whisper.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-hun-16384` | 54.427.648 | 16.384 | hungaro | Apache 2.0 | Version trimmed de Whisper-base |
| `openai/whisper-base` | 72.593.920 | 51.865 | multilingue | Apache 2.0 | Modelo original completo |
| `openai/whisper-small` | ~244M | 51.865 | multilingue | Apache 2.0 | Mayor capacidad, mas memoria |
| `openai/whisper-tiny` | ~39M | 51.865 | multilingue | Apache 2.0 | Menor que el trimmed, pero multilingue |

La ventaja del modelo trimmed es el menor consumo de memoria y un vocabulario especifico para hungaro; la desventaja es la perdida de cobertura multilingue y la posible degradacion en idiomas distintos del hungaro. No se dispone de datos de rendimiento comparativo (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para hungaro; la model card advierte de que puede rendir mal en otros idiomas porque se eliminaron tokens del vocabulario.
- No hay benchmarks publicados que cuantifiquen el impacto del trimming en WER; la afirmacion de rendimiento "similar al original" no esta respaldada con cifras.
- Riesgo de alucinacion y errores de transcripcion propios de Whisper-base, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion manual o mediante el pipeline.
- Requiere remuestreo a 16 kHz; no procesa directamente otras frecuencias de muestreo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y el aviso de cambios respecto al modelo base.
- El modelo tiene muy pocas descargas (29) y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- No se documentan cuantizaciones GGUF/ONNX ni soporte para motores de inferencia distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hun-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
