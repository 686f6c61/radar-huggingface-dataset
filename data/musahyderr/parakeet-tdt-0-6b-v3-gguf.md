# musahyderr/parakeet-tdt-0.6b-v3-gguf

## Resumen

parakeet-tdt-0.6b-v3-gguf es la conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, desarrollado originalmente por NVIDIA. Esta versión concreta la publica el usuario musahyderr como copia del fichero `parakeet-tdt-0.6b-v3-Q8_0.gguf` generado por el proyecto Handy, destinado a la aplicación de dictado por voz Quiet Type. El modelo resuelve el problema de transcribir voz a texto de forma local y offline en 25 idiomas europeos, sin enviar audio a ningún servidor.

La arquitectura es un encoder Conformer combinado con un decodificador TDT (Token-and-Duration Transducer), una variante de los transducers RNN que predice de forma conjunta tokens y duraciones. Con 627.052.166 parámetros totales y un tamaño de repositorio de 0,7 GB, está pensado para ejecutarse en hardware de consumo. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

Su relevancia radica en que ofrece transcripción multilingüe de calidad (WER de 1,95 en LibriSpeech test-clean con precisión f32) en un paquete ligero, cuantizable y ejecutable en CPU, GPU Metal o Vulkan, lo que lo hace adecuado para aplicaciones de escritorio sin dependencia de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32, f16, q8_0, q6_k, q5_k_m, q4_k_m (disponibles en la conversion) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (fichero principal `parakeet-tdt-0.6b-v3-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base nvidia/parakeet-tdt-0.6b-v3 emplea una arquitectura Conformer para el encoder acústico y un decodificador TDT (Token-and-Duration Transducer). El decodificador TDT predice simultáneamente el siguiente token y su duración, lo que permite emitir varios tokens por paso y reduce la latencia frente a los transducers RNN clásicos. Esta versión GGUF no ha sido reentrenada: es una conversión y cuantización de los pesos originales de NVIDIA realizada por el proyecto Handy.

No se dispone en la información proporcionada de detalles sobre el número de horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado. El modelo soporta detección automática de idioma (lang_detect: true) y genera timestamps a nivel de token (timestamps: token). No soporta streaming ni traducción (streaming: false, translate: false).

## Capacidades

- Transcripción de voz a texto (ASR) en 25 idiomas europeos, incluido el español.
- Detección automática del idioma de entrada.
- Generación de marcas temporales a nivel de token.
- Ejecución totalmente offline una vez descargado el fichero.
- Inferencia en CPU, GPU con Metal (Apple) y Vulkan.
- Cuantización a múltiples precisiones (f32 a q4_k_m) con impacto mínimo en calidad.
- No soporta traducción entre idiomas.
- No soporta transcripción en streaming (solo por lotes o ficheros completos).

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: es exactamente el uso para el que se publica esta copia (Quiet Type), transcribiendo el habla del usuario localmente sin subir audio a servidores externos.
- Subtitulado automático de vídeos y pódcasts: la generación de timestamps a nivel de token permite alinear el texto transcrito con el audio para crear subtítulos sincronizados.
- Actas y notas de reuniones: transcripción de grabaciones multi-turno en varios idiomas europeos, aprovechando la detección automática de idioma para entornos multilingües.
- Transcripción de atención al cliente: procesamiento por lotes de llamadas grabadas para su análisis, con la ventaja de que los datos no salen de la infraestructura propia.
- Accesibilidad: conversión de voz a texto en tiempo real (por segmentos) para personas con discapacidad auditiva, ejecutable en portátiles sin GPU dedicada gracias a su bajo requisito de recursos.
- Investigación en lingüística computacional: generación de corpus transcritos en 25 idiomas europeos con marcas temporales, usando la versión f32 o f16 para máxima fidelidad.
- Integración en pipelines de transcripción masiva: al ser un fichero GGUF ligero (0,7 GB), se puede desplegar en contenedores o servicios ligeros con llama.cpp o transcribe.cpp para procesar grandes volúmenes de audio.

## Benchmarks y rendimiento

La model card proporciona datos de WER en LibriSpeech test-clean y de factor de tiempo real (RTF) en distintos hardware:

| Metrica | f32 | f16 | q8_0 | q6_k | q5_k_m | q4_k_m |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean | 1,95 | 1,95 | 1,94 | 1,93 | 1,92 | 1,98 |

| Hardware | Backend | RTF |
|---|---|---|
| Apple M4 Max | Metal | 151 |
| Apple M4 Max | CPU | 28 |
| AMD Ryzen 4750U | Vulkan | 12,5 |
| AMD Ryzen 4750U | CPU | 7,5 |

El RTF (factor de tiempo real) indica cuántas veces más rápido que el tiempo real procesa el audio; valores muy superiores a 1 implican transcripción mucho más rápida que la reproducción. No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval u otros no aplican a un modelo ASR).

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 627 M de parámetros, el fichero Q8_0 ocupa aproximadamente 0,7 GB; en f32 rondaría los 2,5 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para aceleración, cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-3 GB de memoria libre según cuantización (GTX 1050, RTX 3050, integradas modernas, etc.).
- Opciones de despliegue: transcribe.cpp (librería nativa del modelo), llama.cpp (soporte GGUF genérico), y la aplicación Quiet Type que lo integra.
- Latencia y throughput: según los datos de RTF, en un M4 Max con Metal se alcanza un RTF de 151 (unas 151 veces más rápido que tiempo real); en un Ryzen 4750U con Vulkan, RTF de 12,5; en CPU, entre 7,5 y 28 según el procesador.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-gguf (este) | 627 M | 25 europeos | GGUF | CC-BY-4.0 | Conversion para transcribe.cpp, RTF alto en CPU/GPU |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 627 M | 25 europeos | Safetensors (NeMo) | CC-BY-4.0 | Requiere NeMo/CUDA, sin cuantizacion GGUF |
| Whisper large-v3 (OpenAI) | ~1.550 M | ~99 | Multiples (incl. GGUF) | MIT | Mas idiomas, mayor tamano y requisitos |
| Whisper small (OpenAI) | ~244 M | ~99 | Multiples (incl. GGUF) | MIT | Menor precision, mas ligero |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; la comparación se limita a parámetros, idiomas, formato y licencia.

## Limitaciones y advertencias

- No soporta streaming: la transcripción es por ficheros o segmentos completos, no en tiempo real continuo.
- No realiza traducción: solo transcribe en el idioma de entrada.
- Cobertura limitada a 25 idiomas europeos; no cubre idiomas asiáticos, africanos ni otras familias lingüísticas.
- Al ser una cuantización, puede haber ligeras variaciones de precisión respecto al modelo original (el WER varía entre 1,92 y 1,98 según cuantización).
- Riesgo de errores en audio con ruido de fondo, acentos no representados en el entrenamiento o solapamiento de hablantes; no se dispone de datos sobre sesgos específicos.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribución a NVIDIA (modelo original), al proyecto Handy (conversión GGUF) y al autor de esta copia.
- La model card indica que el fichero se verifica mediante SHA-256 antes de su uso; conviene comprobar la integridad al desplegarlo.
- No se dispone de información sobre el dataset de entrenamiento ni sobre posibles sesgos demográficos o lingüísticos.

## Enlaces

- Repositorio Hugging Face de esta copia: https://huggingface.co/musahyderr/parakeet-tdt-0.6b-v3-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión GGUF del proyecto Handy: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Aplicación Quiet Type: https://github.com/musahyderr/quiet-type
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
