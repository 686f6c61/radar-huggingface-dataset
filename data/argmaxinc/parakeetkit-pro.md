# argmaxinc/parakeetkit-pro

## Resumen
ParakeetKit Pro es un paquete de modelos de reconocimiento automático del habla (ASR) desarrollado por Argmax para desplegar los modelos Parakeet de NVIDIA en Apple Silicon mediante Core ML. El repositorio, con 6,7 GB de pesos y más de 204.000 descargas, agrupa conversiones optimizadas y cuantizadas de Parakeet orientadas a transcripción local en dispositivos Apple sin depender de la nube.

Su relevancia radica en que permite ejecutar ASR de calidad estado del arte en Mac, iPhone o iPad directamente en el dispositivo, reduciendo la latencia y la exposición de datos audiovisuales. No obstante, los pesos solo son compatibles con el Argmax Pro SDK bajo una licencia propia (argmax-fmod-license) con acceso controlado por solicitud, por lo que no es un modelo abierto al uso libre.

La ficha detalla sus especificaciones, arquitectura y limitaciones; conviene señalar de antemano que la model card no publica parámetros, contexto, idiomas ni resultados de benchmarks, por lo que varios campos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita; deriva de los modelos NVIDIA Parakeet convertidos a Core ML |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible (en ASR, limitada por la ventana de audio del modelo base) |
| Tipos de cuantizacion | Cuantizado y comprimido para Core ML; niveles concretos no disponibles |
| Idiomas soportados | No disponible en la model card; hereda los idiomas del Parakeet de NVIDIA subyacente |
| Licencia | argmax-fmod-license (uso restringido al Argmax Pro SDK) |
| Formato de pesos | Core ML (repo compatible con la libreria whisperkit) |

## Arquitectura y entrenamiento
La ficha pública no documenta la arquitectura interna ni el entrenamiento del modelo. ParakeetKit Pro es una distribución de modelos NVIDIA Parakeet convertidos al formato Core ML para inferencia en Apple Silicon, con cuantización y compresión aplicadas por Argmax. Los tags indican también relación con Whisper y WhisperKit, pero no se detalla el tipo de red (por ejemplo, conformer, CTC o transducer) ni el número de parámetros.

Tampoco se publican datos sobre tokens o horas de audio de entrenamiento, composición del dataset ni si hubo fases de refinamiento como RLHF (no aplicable típicamente a ASR puro). Cualquier innovación técnica específica de la conversión queda tras el embudo de acceso de la licencia y el SDK propietario.

## Capacidades
- Reconocimiento automático del habla (ASR) y transcripción local en dispositivos Apple.
- Ejecución en el dispositivo (on-device) mediante Core ML, sin necesidad de conexión a la nube.
- Modelos cuantizados y comprimidos para reducir el uso de memoria y acelerar la inferencia en Apple Silicon.
- Integración con la librería whisperkit y el Argmax Pro SDK.
- No se documentan capacidades de traducción, diarización, marcas temporales por palabra, tool calling ni modo de razonamiento.

## Casos de uso
- Transcripción de reuniones en Mac: ejecutar el modelo localmente para convertir grabaciones largas en texto sin enviar audio a servidores externos, reduciendo riesgos de privacidad.
- Notas de voz en aplicaciones iOS: integrar la transcripción on-device en apps de productividad o mensajería para convertir dictados en texto con baja latencia.
- Subtitulado de vídeo en flujos de edición: generar transcripciones de clips para posteriormente aplicar subtítulos en herramientas de edición en macOS.
- Accesibilidad: añadir transcripción en tiempo real o diferida a aplicaciones para personas con discapacidad auditiva en dispositivos Apple.
- Investigación cualitativa: procesar entrevistas y grabaciones de campo en un portátil Apple sin subir material sensible a la nube.
- Automatización de archivos de audio: transcribir grandes volúmenes de grabaciones internas en un flujo por lotes ejecutado en Apple Silicon.
- Integración en aplicaciones de atención al cliente: transcribir llamadas del lado del usuario en dispositivos Apple antes de aplicar políticas de anonimización o análisis.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM equivalente: no disponible de forma explícita; el repositorio ocupa 6,7 GB en total, lo que orienta a varios GB de memoria al cargar los modelos cuantizados.
- GPU recomendadas: orientado a Apple Silicon (series M de Apple); no consta soporte para CUDA, A100, H100 ni RTX.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon; el tamaño exacto de memoria necesario no está publicado.
- Opciones de despliegue: exclusivamente a través del Argmax Pro SDK y la librería whisperkit; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|---|
| ParakeetKit Pro (Argmax) | No disponible | No disponible | No disponible | argmax-fmod-license | Core ML | Argmax Pro SDK |
| Whisper (OpenAI) | Encoder-decoder Transformer | Hasta 1,55B | 30 s de audio | MIT/Apache segun version | safetensors, GGUF, Core ML | Abierto, amplias herramientas |
| NVIDIA Parakeet (base) | No disponible en esta ficha | No disponible | No disponible | Modelos NVIDIA | varios | NVIDIA runtime/GPU |
| WhisperKit (Argmax, comunidad) | Variantes optimizadas de Whisper | segun variante | 30 s de audio | segun modelo subyacente | Core ML | Abierto para variantes publicas |

Los datos de la comparativa se basan en conocimiento general y no en cifras aportadas en la model card para este modelo.

## Limitaciones y advertencias
- Licencia restringida: solo compatible con el Argmax Pro SDK, con acceso controlado mediante formulario; no es un modelo abierto para uso libre ni comercial fuera del SDK.
- No se publican parámetros, contexto, idiomas ni benchmarks, lo que dificulta la evaluación técnica y la comparación objetiva.
- Al derivar de modelos Parakeet de NVIDIA, los sesgos y limitaciones de idioma y acento del modelo subyacente podrían persistir, pero no están documentados.
- Riesgo de alucinación y errores de transcripción propios de ASR, especialmente con audio ruidoso, solapamiento de hablantes o acentos no representados en entrenamiento.
- Dependencia de hardware Apple Silicon y Core ML; no hay opciones para GPUs NVIDIA o CPU convencional en esta distribución.
- La model card no contempla casos de uso ni recomendaciones éticas explícitas, por lo que el integrador debe evaluar el impacto antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/argmaxinc/parakeetkit-pro
- Licencia: https://huggingface.co/argmaxinc/parakeetkit-pro/blob/main/LICENSE_NOTICE.txt
- Argmax Pro SDK: https://www.argmaxinc.com/#SDK
- Acceso al SDK: https://app.argmaxinc.com
