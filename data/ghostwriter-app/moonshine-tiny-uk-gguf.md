# ghostwriter-app/moonshine-tiny-uk-gguf

## Resumen

Moonshine-tiny-uk es un modelo de reconocimiento automático del habla (ASR) especializado en ucraniano, desarrollado originalmente por Moonshine AI (antes Useful Sensors) y distribuido en este repositorio por ghostwriter-app como conversión GGUF. Se trata de un encoder-decoder transformer de tan solo 27 millones de parámetros, derivado de la familia Moonshine tiny y ajustado específicamente para transcribir audio en ucraniano. El modelo consume PCM crudo a 16 kHz mediante un stem Conv1d de tres capas, sin STFT ni banco de filtros mel, y emite únicamente la transcripción.

La relevancia de esta ficha radica en su formato: el repositorio ofrece pesos en GGUF optimizados para transcribe.cpp, una implementación en C++ que permite ejecutar el modelo en CPU y GPU de consumo con un footprint mínimo (entre 35 MB en Q8_0 y 110 MB en F32). Esto lo convierte en una opción práctica para transcripción local de ucraniano en dispositivos con recursos limitados, algo poco habitual en el ecosistema ASR.

El modelo está pensado para un único idioma (uc), sin traducción, sin detección de idioma y sin marcas de tiempo. Su licencia es la Moonshine AI Community License, que restringe el uso comercial a organizaciones con ingresos anuales inferiores a un millón de dólares y previo registro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Moonshine tiny) con stem Conv1d de 3 capas, sin STFT ni mel filterbank |
| Parametros totales | 27.092.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; max_length de generación 192 tokens) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | ucraniano (uk) únicamente |
| Licencia | Moonshine AI Community License (moonshine-community-license) |
| Formato de pesos | GGUF (para transcribe.cpp); pesos originales en safetensors en el modelo base |
| Tamano del repo | 0,2 GB |
| Entrada de audio | PCM crudo a 16 kHz, mono |
| Salida | Solo transcripción (sin timestamps, sin traducción, sin detección de idioma) |
| Streaming | no |
| Libreria | transcribe.cpp |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura Moonshine tiny: un encoder-decoder transformer de 27 millones de parámetros que procesa audio PCM crudo a 16 kHz. A diferencia de Whisper, que emplea un frontend basado en STFT y banco de filtros mel, Moonshine utiliza un stem de convoluciones 1D de tres capas que aprende directamente representaciones del audio crudo. Esta elección reduce el coste computacional del preprocesado y permite ventanas de entrada variables, lo que resulta ventajoso para despliegue en dispositivos con poca memoria.

El ajuste fino sobre ucraniano fue realizado por Useful Sensors a partir del modelo base Moonshine tiny, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original reproduce parcialmente la estructura de la de Whisper y remite al paper arXiv:2509.02523 para detalles sobre entrenamiento y evaluación. La conversión a GGUF fue validada contra la referencia de Transformers en el commit 90bf720 de transcribe.cpp, con decodificación greedy (num_beams=1, max_length=192).

## Capacidades

- Transcripción de voz a texto en ucraniano a partir de audio PCM mono a 16 kHz.
- Procesamiento de audio crudo sin necesidad de preprocesado STFT o mel, gracias al stem Conv1d.
- Ejecución local en CPU y GPU mediante transcribe.cpp, con soporte de backend Metal y Vulkan.
- No soporta streaming: la transcripción se realiza sobre el audio completo.
- No soporta traducción a otros idiomas.
- No realiza detección automática de idioma.
- No genera marcas de tiempo (timestamps: none).
- No soporta tool calling ni function calling (es un modelo ASR puro).
- No dispone de modo de razonamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción local de reuniones en ucraniano: el modelo puede procesar grabaciones completas en un portátil sin conexión, gracias a su tamaño de 35 MB en Q8_0 y su ejecución en CPU con transcribe.cpp.
- Subtitulado de contenido audiovisual ucraniano: útil para generar transcripciones base que luego se sincronicen manualmente, dado que el modelo no produce timestamps.
- Digitalización de archivos de audio históricos en ucraniano: el bajo coste computacional permite procesar lotes grandes de grabaciones en hardware modesto.
- Asistentes de voz embebidos: al caber en dispositivos de gama baja y ejecutarse en CPU, puede integrarse en aplicaciones de escritorio o sistemas empotrados para dictado en ucraniano.
- Investigación lingüística: permite transcribir corpus orales en ucraniano de forma reproducible con un WER conocido (18,76 % en FLEURS uk con Q8_0).
- Prototipado rápido de pipelines ASR: la API CLI de transcribe.cpp facilita la integración en scripts de validación y pruebas automatizadas sin dependencias de Python.
- Aplicaciones de accesibilidad: transcripción en tiempo no real de notas de voz para usuarios ucranianos en entornos sin conectividad.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| WER FLEURS uk (%) | 18,83 | 18,82 | 18,76 |
| RTF en M4 Max (CPU) | no disponible | no disponible | 123,65 |
| RTF en M4 Max (Metal) | no disponible | no disponible | 101,88 |
| RTF en Ryzen 4750U (CPU) | no disponible | no disponible | 30,71 |
| RTF en Ryzen 4750U (Vulkan) | no disponible | no disponible | 44,96 |

Referencia Transformers F32 sobre MPS: 18,86 % WER en el mismo manifiesto. Los valores de RTF (real-time factor) indican la velocidad relativa; los datos disponibles solo se reportan para Q8_0. El WER se midió sobre el split completo de FLEURS uk (750 utterances), con batch sizes 1 y 8.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en cualquier cuantización; el modelo Q8_0 ocupa 35 MB en disco y F32 110 MB.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) para aceleración; también funciona íntegramente en CPU.
- Cabe en cualquier GPU de consumo, incluidas iGPU y dispositivos de gama baja; no requiere GPU dedicada.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), con backends CPU, Metal y Vulkan. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo ASR específico.
- Latencia y throughput: RTF de 123,65 en CPU de M4 Max y 30,71 en CPU de Ryzen 4750U (Q8_0); con Metal 101,88 y con Vulkan 44,96 respectivamente. Los valores de RTF superiores a 1 indican procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER FLEURS uk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-tiny-uk (este) | 27 M | PCM 16 kHz, max 192 tokens salida | 18,76 % (Q8_0) | Moonshine Community (restringida) | GGUF en HF |
| Whisper tiny | 39 M | 30 s ventanas, mel | no disponible en la información | MIT | Amplia (transformers, whisper.cpp) |
| Whisper small | 244 M | 30 s ventanas, mel | no disponible en la información | MIT | Amplia |
| Moonshine tiny (base, inglés) | 27 M | PCM 16 kHz | no disponible en la información | MIT | HF, transformers |

No se dispone de datos de WER en ucraniano para los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible. La ventaja principal de este modelo frente a Whisper es su menor tamaño y su frontend sin STFT, mientras que su limitación es la licencia restrictiva y el soporte de un único idioma.

## Limitaciones y advertencias

- Licencia restrictiva: uso gratuito solo para investigación y fines no comerciales; el uso comercial requiere registro en Moonshine AI y está limitado a organizaciones con ingresos anuales inferiores a 1 millón de dólares.
- Modelo de un solo idioma: no transcribe otros idiomas ni detecta el idioma de entrada.
- Sin marcas de tiempo: no apto para aplicaciones que requieran alineación temporal de la transcripción.
- Sin streaming: no puede transcribir audio en tiempo real a medida que se captura.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidosos o silenciosos, especialmente con WER cercano al 19 %.
- Sesgos: no se documentan sesgos específicos, pero el rendimiento puede degradarse con acentos regionales, habla espontánea o audio de baja calidad.
- Sin datos de entrenamiento publicados: se desconoce la composición del dataset de ajuste fino, lo que dificulta evaluar su cobertura.
- Repositorio con 0 descargas y 0 likes: ecosistema muy reducido, con posible falta de soporte de la comunidad.
- Dependencia de transcribe.cpp: requiere compilar desde fuente y convertir el audio a WAV mono 16 kHz con ffmpeg.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/moonshine-tiny-uk-gguf
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Commit del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-uk/commit/8cf70f4
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/90bf720
- Documentación de modelos Moonshine en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/moonshine.md
- Paper Moonshine: https://arxiv.org/abs/2509.02523
- Paper Model Cards for Model Reporting: https://arxiv.org/abs/1810.03993
- Repositorio Moonshine AI: https://github.com/usefulsensors/moonshine
- Licencia Moonshine: https://github.com/moonshine-ai/moonshine/blob/main/LICENSE
- Model card de Whisper (referencia): https://github.com/openai/whisper/blob/main/model-card.md
