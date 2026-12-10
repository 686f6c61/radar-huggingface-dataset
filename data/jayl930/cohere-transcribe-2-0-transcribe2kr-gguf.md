# Jayl930/cohere-transcribe-2.0-transcribe2kr-GGUF

## Resumen

Cohere Transcribe 2.0 en formato GGUF es una conversión del modelo de reconocimiento automático de voz (ASR) CohereLabs/cohere-transcribe-2.0, publicada por el usuario Jayl930 para el motor transcribe2kr.cpp (y su upstream transcribe2.cpp). El modelo original lo desarrolla Cohere y está diseñado para transcripción de audio, con especial atención al idioma coreano en esta conversión concreta. El paquete incluye dos variantes cuantizadas a 8 bits: la versión de 2B parámetros (2,30 GB) y la versión Nano de aproximadamente 450M parámetros (0,49 GB).

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de Cohere en infraestructura local mediante el formato GGUF y el motor transcribe2kr.cpp, sin depender de servicios en la nube. La conversión preserva la calidad del modelo original con una degradación mínima en coreano: 2,46 % de CER frente al 2,48 % del PyTorch fp32 oficial en FLEURS Korean para la variante 2B, y 3,13 % frente a 3,09 % para la Nano.

La licencia es Apache 2.0, lo que facilita el uso comercial. No obstante, conviene subrayar que estos ficheros GGUF solo cargan en transcribe2kr.cpp y transcribe2.cpp, no en otros motores GGUF como llama.cpp, dado que el layout de tensores es específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR basada en transformer (detalles no disponibles); pesos convertidos con BatchNorm plegado en convoluciones |
| Parametros totales | 455.945.095 (variante Nano); variante 2B: aproximadamente 2.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF version 2 (`cohere_asr_v2.t2.format_version`) |
| Motor compatible | transcribe2kr.cpp y transcribe2.cpp (upstream) |
| Tamano de ficheros | 2B q8_0: 2,30 GB; Nano q8_0: 0,49 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 y CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de un sistema ASR. La conversión realizada con `transcribe2-convert` aplica renombrado y fusión de tensores, pliega las capas BatchNorm dentro de las convoluciones y embebe el banco de filtros mel y el tokenizador en el propio fichero GGUF. Posteriormente se cuantiza a Q8_0 con `transcribe2-quantize`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los incluye y no se ha proporcionado información adicional del modelo base.

## Capacidades

- Reconocimiento automático de voz (ASR) en coreano.
- Transcripción de audio a texto con salida en texto plano o JSON (`-ojson`).
- Detección de actividad de voz (VAD) integrada mediante modelo Silero VAD v6 en formato GGUF.
- Control de velocidad de procesamiento mediante `--max-tps` (tokens por segundo).
- Modo de protección (`--guard`) para estabilidad durante la inferencia.
- Procesamiento de ficheros de audio como reuniones (`meeting.m4a` en el ejemplo de uso).
- Dos variantes de tamaño para equilibrar precisión y recursos: 2B y Nano 450M.

## Casos de uso

- Transcripción de reuniones y actas: el modelo procesa ficheros de audio completos y puede emitir la salida en JSON, lo que facilita el postprocesado y la integración con sistemas de gestión documental.
- Subtitulado de vídeo en coreano: la variante 2B ofrece un CER del 2,46 % en FLEURS Korean, adecuado para generar subtítulos con alta fidelidad.
- Sistemas de dictado local: la variante Nano (0,49 GB) permite ejecutar transcripción en equipos con recursos limitados sin conexión a internet.
- Análisis de llamadas de atención al cliente: el VAD integrado permite segmentar el audio y transcribir solo las intervenciones relevantes, reduciendo cómputo.
- Pipelines de accesibilidad: conversión de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio o servidores locales.
- Investigación en ASR coreano: al estar en GGUF y ser ejecutable con transcribe2.cpp, sirve como referencia reproducible para comparar cuantizaciones frente al modelo PyTorch original.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones para indexación y búsqueda por texto.

## Benchmarks y rendimiento

Resultados en FLEURS Korean (100 clips), métrica CER (menor es mejor):

| Modelo | CER (GGUF q8_0) | CER (PyTorch fp32 oficial) |
|---|---|---|
| Cohere Transcribe 2.0 (2B) | 2,46 % | 2,48 % |
| Cohere Transcribe 2.0 Nano (450M) | 3,13 % | 3,09 % |

La cuantización a Q8_0 introduce una degradación mínima: incluso mejora ligeramente en la variante 2B y empeora 0,04 puntos en la Nano.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para la variante 2B q8_0 y menos de 1 GB para la Nano q8_0, considerando pesos y estados intermedios.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para la variante 2B; la Nano puede ejecutarse en GPUs integradas o incluso en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; la Nano funciona en equipos de gama baja.
- Opciones de despliegue: transcribe2kr.cpp y transcribe2.cpp (CLI `transcribe2-cli`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que usan layouts GGUF distintos.
- Latencia y throughput: no disponibles; el flag `--max-tps 8` sugiere un control configurable de velocidad, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER coreano (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (2B) q8_0 | ~2B | no disponible | 2,46 % | Apache 2.0 | GGUF (transcribe2.cpp) |
| Cohere Transcribe 2.0 Nano q8_0 | ~450M | no disponible | 3,13 % | Apache 2.0 | GGUF (transcribe2.cpp) |
| Whisper large-v3 | ~1,55B | 30 s de audio | no disponible en esta ficha | MIT | safetensors, GGUF (whisper.cpp) |
| Whisper small | ~244M | 30 s de audio | no disponible en esta ficha | MIT | safetensors, GGUF (whisper.cpp) |

No se han proporcionado resultados de benchmarks de Whisper en coreano en la información disponible, por lo que la comparación cuantitativa directa no es posible. La principal diferencia práctica es el motor: estos GGUF solo cargan en transcribe2.cpp, mientras que Whisper cuenta con ecosistema más amplio (whisper.cpp, faster-whisper, etc.).

## Limitaciones y advertencias

- Solo soporta coreano según la model card; no se garantiza calidad en otros idiomas.
- Compatibilidad restringida: los ficheros solo cargan en transcribe2kr.cpp y transcribe2.cpp; otros motores GGUF fallarán.
- Riesgo de alucinación en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento; no se dispone de datos sobre sesgos concretos.
- No se dispone de información sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos demográficos o dialectales.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado ni respaldado por Cohere; "Cohere" y "Transcribe" son marcas de sus propietarios.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria adicional más allá de los resultados de CER reportados por el autor.
- No se dispone de información sobre la longitud máxima de audio procesable ni sobre el contexto del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jayl930/cohere-transcribe-2.0-transcribe2kr-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo base Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor transcribe2kr.cpp: https://github.com/jayl930/transcribe2kr.cpp
- Motor upstream transcribe2.cpp: https://github.com/hydai/transcribe2.cpp
