# FunAudioLLM/Fun-ASR-Nano-2512-hf

## Resumen

Fun-ASR-Nano-2512-hf es la versión compatible con Hugging Face Transformers del modelo Fun-ASR-Nano-2512, un sistema de reconocimiento automático del habla (ASR) de extremo a extremo desarrollado por FunAudioLLM. El modelo está entrenado sobre decenas de millones de horas de habla real y cubre chino, inglés y japonés, con una cobertura del chino que incluye 7 grupos de dialectos y 26 acentos regionales. Para reconocimiento en 31 idiomas existe un checkpoint separado, Fun-ASR-MLT-Nano-2512.

El checkpoint contiene 829.791.840 parámetros (aproximadamente 830 millones) y se distribuye en formato safetensors con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La integración con Transformers es nativa: no requiere `trust_remote_code=True` ni clonar el repositorio, lo que simplifica el despliegue en pipelines estándar.

Su relevancia actual radica en que ofrece un ASR multilingüe de calidad con soporte de prompts contextuales y hotwords, además de compatibilidad con la API `pipeline()` mediante mensajes estructurados de audio e idioma. El modelo se publicó en el Hub en mayo de 2026 y acumula 37.592 descargas y 21 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo seq2seq de reconocimiento automático del habla de extremo a extremo (clase `FunASRNano`, compatible con `AutoModelForSpeechSeq2Seq`); detalles internos de capas no disponibles |
| Parametros totales | 829.791.840 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo oficial usa `torch.float32` en CPU |
| Idiomas soportados | Chino (zh), inglés (en), japonés (ja), cantonés (yue); el chino incluye 7 grupos de dialectos y 26 acentos regionales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 10,6 GB) |

## Arquitectura y entrenamiento

Fun-ASR-Nano es un modelo de reconocimiento automático del habla de extremo a extremo, es decir, mapea directamente audio a texto sin módulos separados de alineación o decodificación acústica clásica. El checkpoint se carga mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, con un extractor de características basado en `torchaudio.compliance.kaldi.fbank` que trabaja a una frecuencia de muestreo de 16 kHz. La model card no detalla el número de capas, la dimensión de los estados ocultos ni la configuración del encoder y el decoder.

El entrenamiento se realizó sobre decenas de millones de horas de habla real, según la model card. No se especifica la composición exacta del dataset ni si hubo etapas de RLHF o DPO. Una innovación práctica destacable es el soporte de prompts contextuales (`prompt`) y hotwords (`keywords`) que la plantilla de chat del checkpoint integra en la instrucción completa; la propia model card advierte que los hotwords son sugerencias y no un vocabulario impuesto, por lo que conviene evaluar su efecto en grabaciones representativas. El modelo está asociado al artículo arXiv:2509.12508.

## Capacidades

- Reconocimiento automático del habla de extremo a extremo en chino, inglés, japonés y cantonés.
- Cobertura amplia del chino: 7 grupos de dialectos y 26 acentos regionales.
- Selección de idioma mediante códigos ISO, nombres completos en inglés o nombres en chino (`中文`, `英文`, `日文`).
- Transcripción con información contextual mediante el campo `prompt`.
- Soporte de hotwords mediante el campo `keywords` (como sugerencias, no como vocabulario forzado).
- Procesamiento por lotes con entradas de distinta longitud mediante `padding` en `processor_kwargs`.
- Carga de audio desde URL con remuestreo automático a 16 kHz.
- Integración con la API `pipeline()` mediante mensajes estructurados de audio e idioma (ejemplo `any-to-any`).
- Ejecución en CPU con PyTorch en `float32`, además de soporte CUDA.
- No se documentan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y conferencias multilingües: el modelo admite chino, inglés, japonés y cantonés en un mismo checkpoint, por lo que puede transcribir grabaciones donde los participantes alternan idiomas seleccionando el idioma por segmento o por petición.
- Subtitulado y accesibilidad de contenido audiovisual: la generación de texto a partir de audio a 16 kHz encaja en pipelines de subtitulado, con la ventaja de que el modelo puede ejecutarse en CPU para procesamiento por lotes sin GPU dedicada.
- Atención al cliente con grabaciones telefónicas: el soporte de prompts contextuales permite indicar el dominio de la conversación (por ejemplo, nombres de productos o procedimientos) para orientar la transcripción.
- Dictado y documentación clínica o legal: el campo `keywords` permite introducir términos especializados como sugerencias, útil en dominios con vocabulario técnico, aunque la model card recomienda validar su efecto antes de confiar en él.
- Análisis de dialectos y acentos del chino: la cobertura de 7 grupos de dialectos y 26 acentos regionales lo hace adecuado para estudios sociolingüísticos o para sistemas de atención al público en regiones con variación dialectal.
- Integración en pipelines de CI/CD de datos: al cargarse con `AutoModelForSpeechSeq2Seq` sin `trust_remote_code`, puede incorporarse a procesos automatizados de transcripción masiva de archivos de audio con versiones fijadas del checkpoint para reproducibilidad.
- Evaluación de calidad ASR en entornos de desarrollo: el ejemplo oficial en CPU con Transformers 5.17.0 y 5.27.1 permite verificar instalaciones y comparar transcripciones frente a una referencia conocida ("fifty pieces of gold").

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una transcripción esperada para un ejemplo corto en inglés ("The tribal chieftain called for the boy, and presented him with fifty pieces of gold."), que sirve como comprobación de funcionamiento, no como métrica comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 829,8 millones de parámetros, en `float32` los pesos ocupan aproximadamente 3,3 GB; en `float16` o `bfloat16`, unos 1,7 GB, aunque estos cálculos no están confirmados por la model card.
- GPU recomendadas: no disponible. La model card solo documenta un ejemplo verificado en CPU Linux x86-64 con PyTorch y TorchAudio en versión CPU.
- Cabe en GPU de consumo: no confirmado explícitamente; por tamaño de parámetros sería viable en GPUs con al menos 4-8 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: Transformers nativo (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`), API `pipeline()` con mensajes estructurados `any-to-any`, y ejecución en CPU. La model card menciona que el toolkit, vLLM y los checkpoints GGUF usan formatos distintos, pero no detalla configuraciones de despliegue para este checkpoint.
- Latencia y throughput estimados: no disponible. El ejemplo oficial fija `torch.set_num_threads(4)` en CPU, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512-hf | 829.791.840 | No disponible | zh, en, ja, yue | Apache 2.0 | Hugging Face, Transformers nativo |
| Fun-ASR-MLT-Nano-2512 | No disponible | No disponible | 31 idiomas | No disponible en la información | Hugging Face (checkpoint separado) |
| Fun-ASR-Nano-2512 (original) | No disponible | No disponible | zh, en, ja, yue | Apache 2.0 (según metadatos del repo) | Hugging Face (checkpoint original) |

La comparativa se limita a variantes de la misma familia Fun-ASR, ya que la información proporcionada no incluye datos de modelos ASR de otros desarrolladores. No se dispone de métricas de rendimiento para comparar calidad entre checkpoints.

## Limitaciones y advertencias

- Los hotwords (`keywords`) son sugerencias y no un vocabulario impuesto: en una comprobación con muestra china emparejada, la palabra clave candidata no forzó la ortografía solicitada en la salida. Hay que evaluar nombres y términos de dominio en grabaciones representativas antes de asumir mejoras de precisión.
- El ejemplo genérico de `automatic-speech-recognition` bajo "Use this model" puede fallar durante la transcripción; la model card recomienda usar el ejemplo `any-to-any` con mensajes estructurados de audio e idioma.
- El límite de `max_new_tokens=128` del ejemplo oficial puede truncar salidas más largas.
- Para arrays locales de audio hay que remuestrear explícitamente a 16 kHz y definir una política de canal mono antes de etiquetar la frecuencia de muestreo.
- Se observó un `IndexError` en versiones históricas al pasar `audio=[]`; conviene rechazar lotes vacíos antes de llamar al procesador.
- El soporte multilingüe de este checkpoint se limita a chino, inglés, japonés y cantonés; para 31 idiomas hay que usar Fun-ASR-MLT-Nano-2512.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales en la model card.
- La model card no especifica la longitud de contexto ni el comportamiento del modelo con audios de larga duración.

## Enlaces

- Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-hf
- Checkpoint original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Checkpoint multilingüe de 31 idiomas: https://huggingface.co/FunAudioLLM/Fun-ASR-MLT-Nano-2512
- Repositorio GitHub: https://github.com/QwenAudio/Fun-ASR
- Guía para CPU (inglés): https://www.funasr.com/en/docs/native-transformers.html
- Guía en chino: https://www.funasr.com/docs/native-transformers.html
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/FunAudioLLM/Fun-ASR-Nano
- Ejemplo de la API `pipeline()`: https://github.com/QwenAudio/Fun-ASR/tree/927dfe04b2afe1f8ae22a966e4d94cbeb645395f/examples/transformers#use-the-transformers-pipeline-api
- Artículo arXiv: https://arxiv.org/abs/2509.12508
- Organización FunAudioLLM: https://github.com/FunAudioLLM
