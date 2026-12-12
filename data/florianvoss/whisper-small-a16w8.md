# florianvoss/whisper-small-a16w8

## Resumen

Whisper Small A16W8 es una versión precompilada y cuantizada del modelo de reconocimiento automático de voz OpenAI Whisper Small, publicada por el usuario florianvoss y optimizada específicamente para ejecutarse en la plataforma de hardware SiMa.ai Modalix. No se trata de un checkpoint estándar de Transformers, sino de un conjunto de artefactos compilados (ficheros ELF y configuración de runtime) que consume el runtime Neat de SiMa.ai para acelerar la inferencia en el acelerador hardware de Modalix.

El modelo hereda la arquitectura encoder-decoder Transformer de Whisper Small, con 244 millones de parámetros, y realiza tareas de transcripción multilingüe y traducción de voz a inglés sobre ventanas de audio de hasta 30 segundos. La cuantización aplicada es A16W8: activaciones en 16 bits y pesos en 8 bits, lo que reduce el peso del repositorio a aproximadamente 0,9 GB y busca maximizar el rendimiento energético en el hardware objetivo.

Su relevancia radica en que demuestra el patrón de despliegue de modelos ASR open source en hardware de borde especializado (edge AI), un escenario cada vez más común para transcripción en tiempo real en dispositivos con restricciones de consumo. La licencia Apache 2.0 del modelo base se mantiene, pero el uso práctico queda condicionado a disponer de hardware Modalix y del runtime Neat, lo que limita su adopción a entornos con esa plataforma.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder Transformer |
| Parametros totales | 244 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos; 448 posiciones máximas de decoder |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos compilados ELF para Modalix + configuración devkit (no safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base es OpenAI Whisper Small, un Transformer encoder-decoder entrenado por OpenAI para reconocimiento automático de voz y traducción de voz. El encoder procesa espectrogramas Mel de audio y el decoder genera texto de forma autorregresiva. Whisper Small se entrenó con aproximadamente 680.000 horas de audio supervisado multilingüe y multitarea, combinando datos de transcripción y traducción con etiquetas de idioma y tarea, lo que le permite realizar ambas tareas con el mismo modelo.

Esta versión concreta no aporta entrenamiento nuevo: es una conversión del checkpoint original a un formato compilado para el acelerador de SiMa.ai Modalix. La cuantización A16W8 se aplica sobre los pesos del modelo base y el resultado se compila a programas ELF que ejecuta el runtime Neat. El repositorio incluye scripts de compilación (compile.sh y gen_models--openai--whisper.py) por motivos de procedencia y reproducibilidad, pero no son necesarios para usar los artefactos precompilados. No se documentan detalles adicionales sobre el proceso de calibración de la cuantización ni sobre posibles ajustes finos.

## Capacidades

- Transcripción automática de voz multilingüe en 99 idiomas, incluyendo español, inglés, alemán, francés, chino, ruso, árabe, hindi y muchos otros.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados.
- Procesamiento de ventanas de audio de hasta 30 segundos por inferencia.
- Ejecución en el acelerador hardware de SiMa.ai Modalix a través del runtime Neat.
- Integración mediante la API C++ `ASRModel` para uso en proceso dentro de aplicaciones.
- Servicio HTTP mediante `GenAIServer` para acceso remoto desde clientes.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo de propósito general).
- No genera marcas de tiempo a nivel de palabra o segmento en esta compilación.
- No realiza diarización de hablantes.
- No dispone de modo de razonamiento, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: el modelo se ejecuta en Modalix con un consumo energético reducido, lo que lo hace adecuado para subtitulado en directo o actas de reuniones en hardware empotrado sin depender de la nube.
- Atención al cliente telefónica automatizada: la API `ASRModel` permite transcribir llamadas de hasta 30 segundos por segmento dentro de un pipeline de IVR, con la ventaja de que los datos no salen del dispositivo.
- Traducción de voz a inglés en entornos multilingües: útil para transcripción de reuniones internacionales donde se necesita un texto en inglés a partir de audio en cualquiera de los 99 idiomas soportados.
- Sistemas de accesibilidad: subtitulado automático en quioscos, pantallas informativas o dispositivos de asistencia para personas con discapacidad auditiva, aprovechando la inferencia local en Modalix.
- Procesamiento de audio en industrias reguladas: al ejecutarse en hardware local, permite transcribir conversaciones sensibles (sanidad, legal) sin enviar audio a servicios externos, cumpliendo requisitos de privacidad.
- Servicio HTTP de transcripción interno: mediante `GenAIServer` se puede exponer el modelo en la red local para que aplicaciones web o móviles envíen ficheros WAV y reciban texto, simplificando la integración.
- Análisis de grabaciones por lotes en el borde: segmentando audios largos en ventanas de 30 segundos, se puede transcribir archivos completos en el propio dispositivo antes de enviar solo el texto a un servidor central.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se reportan resultados de precisión o rendimiento específicos para este artefacto compilado A16W8, y que los resultados de la model card del modelo base (OpenAI Whisper Small) describen el checkpoint sin cuantizar y no deben tratarse como medidas de esta compilación.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix con el runtime Neat instalado o actualizado.
- VRAM estimada: no disponible; el modelo se ejecuta en el acelerador de Modalix, no en GPU convencional.
- GPU recomendadas: no aplica; no es compatible con CUDA ni con GPUs de consumo como RTX 4090, A100 o H100.
- Compatibilidad con GPU de consumo: no; los artefactos no se pueden cargar con `transformers.AutoModel`.
- Opciones de despliegue: runtime Neat de SiMa.ai mediante la API C++ `ASRModel` o el servidor HTTP `GenAIServer`; el tutorial `tutorial_021_serve_genai_models` permite servir el modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa aproximadamente 0,9 GB; se recomienda instalarlo en el directorio `/media/nvme/llima/models/whisper-small-a16w8` de Modalix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Whisper Small A16W8 (este) | 244 M | 30 s de audio | Apache 2.0 | Solo SiMa.ai Modalix | Cuantizado A16W8, artefactos compilados |
| OpenAI Whisper Small | 244 M | 30 s de audio | Apache 2.0 | GPU/CPU con Transformers | Checkpoint original sin cuantizar |
| OpenAI Whisper Base | 74 M | 30 s de audio | Apache 2.0 | GPU/CPU con Transformers | Menor precisión, menor coste |
| OpenAI Whisper Medium | 769 M | 30 s de audio | Apache 2.0 | GPU/CPU con Transformers | Mayor precisión, más recursos |

La comparación con alternativas cuantizadas para edge (por ejemplo, versiones GGUF de Whisper ejecutables con llama.cpp) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los artefactos solo funcionan en SiMa.ai Modalix y no se pueden cargar con `transformers.AutoModel` ni con runtimes estándar de PyTorch.
- El runtime procesa ventanas de audio de hasta 30 segundos; es necesario segmentar grabaciones más largas antes de la inferencia.
- Esta compilación produce texto sin marcas de tiempo a nivel de palabra o segmento.
- No realiza diarización de hablantes.
- La cuantización puede provocar diferencias menores respecto al modelo de precisión completa.
- Whisper puede alucinar texto durante silencios o audio con ruido, y su rendimiento es desigual entre idiomas, acentos y dominios; se recomienda evaluar con datos representativos antes de desplegar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue práctico requiere hardware y runtime propietarios de SiMa.ai, lo que puede implicar costes y dependencia de proveedor.
- No se han publicado métricas de precisión ni de rendimiento para esta compilación concreta, por lo que no se puede garantizar la calidad frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florianvoss/whisper-small-a16w8
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (arXiv:2212.04356): https://arxiv.org/abs/2212.04356
- Guía de inicio de SiMa.ai Neat: https://developer.sima.ai/software/getting-started/
- API GenAI Model: https://developer.sima.ai/software/develop-apps/development-workflow/genai-model
- Tutorial Serve GenAI Models: https://developer.sima.ai/software/tutorials/serve-genai-models
