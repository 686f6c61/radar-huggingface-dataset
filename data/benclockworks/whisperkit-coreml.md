# benclockworks/whisperkit-coreml

## Resumen

WhisperKit es un SDK de reconocimiento automático del habla (ASR) en dispositivo para Apple Silicon, desarrollado por Argmax como parte de su iniciativa Argmax OSS. El repositorio `benclockworks/whisperkit-coreml` es un espejo comunitario de los modelos convertidos al formato Core ML que utiliza WhisperKit en su despliegue sobre hardware de Apple (macOS, iOS, watchOS, visionOS). El modelo subyacente es la familia Whisper de OpenAI, transformada y cuantizada para ejecutarse localmente con la Neural Engine y la GPU de los chips de la serie M y A.

El problema que resuelve es la transcripción de voz con baja latencia y sin depender de la nube en dispositivos Apple, algo relevante para aplicaciones de privacidad, dictado, accesibilidad y asistentes locales. Su relevancia ahora radica en la creciente adopción de inferencia on-device en Apple Silicon y en la publicación de un paper en ICML 2025 que documenta el pipeline de optimización de WhisperKit.

El repositorio ocupa 28,0 GB, lo que indica que contiene múltiples variantes de Whisper en distintos tamaños y niveles de cuantización (tiny, base, small, medium, large y variantes turbo en su caso) empaquetadas como modelos Core ML, no un único checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) convertido a Core ML; optimizaciones propias de WhisperKit |
| Parametros totales | no disponible (depende de la variante incluida en el repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion incluida en el repo (etiqueta `quantized`); niveles exactos no disponibles |
| Idiomas soportados | no disponibles (Whisper base es multilingue; no se detalla en el repo) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc` / `.mlpackage`), segun el SDK WhisperKit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper de OpenAI: un encoder-decoder basado en transformer que procesa espectrogramas Mel de audio y genera tokens de texto, con soporte para transcripcion multilingue, traduccion y deteccion de idioma en las variantes multilingues. Sobre esa base, WhisperKit aplica un pipeline de conversion a Core ML y optimizaciones especificas para Apple Silicon, orientadas a explotar Neural Engine y GPU y a reducir latencia en transcripcion en streaming.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. El paper de ICML 2025 referenciado en la model card es la fuente indicada para los detalles tecnicos del pipeline de optimizacion. La cuantizacion de los pesos aparece como rasgo destacado (etiqueta `quantized`), orientada a reducir el tamano en disco y mejorar el rendimiento en dispositivo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en dispositivo sobre Apple Silicon.
- Transcripcion en streaming y en tiempo real (la model card remite al SDK Pro de Argmax para transcripcion en tiempo real con diarizacion y vocabulario personalizado).
- Soporte multilingue en las variantes multilingues de Whisper (no detallado en el repo).
- Integracion via Swift Package Manager en el SDK WhisperKit de Argmax.
- Ejecucion con aceleracion Core ML (Neural Engine / GPU) en chips Apple.
- No se documentan en la informacion disponible capacidades de tool calling, vision ni agentes.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio macOS: WhisperKit expone transcripcion local con Core ML, por lo que una app puede transcribir audio del microfono sin salida a red y con latencia baja en equipos M1 o superiores.
- Aplicaciones de accesibilidad en iOS y watchOS: transcripcion de voz a texto en dispositivo para subtitulos en directo o lectura de notas de voz, aprovechando la ejecucion en Neural Engine.
- Notas de reunion offline: procesar grabaciones largas en local en un Mac mediante el SDK de Argmax, manteniendo los datos en el dispositivo, util en entornos sanitarios o legales con requisitos de privacidad.
- Transcripcion en apps de podcast y medios: generar borradores de transcripcion de episodios en equipo de usuario en lugar de subir el audio a un servicio en la nube.
- Prototipado de asistentes de voz locales: integrar WhisperKit en un asistente que combine ASR local con un LLM tambien local en Apple Silicon, sin componentes remotos.
- Evaluacion comparativa de ASR on-device: investigadores pueden reproducir el pipeline del paper ICML 2025 sobre hardware Apple y comparar variantes cuantizadas frente a Whisper original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper de ICML 2025 para la evaluacion de WhisperKit.

## Requisitos de hardware

- VRAM unificada estimada: no disponible en el repo; depende de la variante de Whisper (desde decenas de MB para tiny hasta varios GB para large, segun la cuantizacion).
- GPU recomendadas: Apple Silicon (serie M y serie A) con Neural Engine; el SDK apunta a ejecucion en dispositivo de Apple.
- Cabe en hardware de consumo: si, en Macs con chip M1 o posteriores y en iPhone/iPad compatibles.
- Opciones de despliegue: WhisperKit (Swift) y Core ML; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| WhisperKit Core ML (este repo) | Whisper + Core ML | no disponible | MIT | On-device Apple | Cuantizado, orientado a Apple Silicon |
| Whisper original (OpenAI) | Transformer encoder-decoder | no disponible | MIT (pesos) | Python/PyTorch, vLLM, etc. | Base del modelo; no optimizado para Apple |
| faster-whisper (CTranslate2) | Whisper optimizado | no disponible | MIT | CPU/GPU NVIDIA | Optimizacion orientada a CUDA/CPU |
| MLX Whisper | Whisper en MLX | no disponible | MIT | Apple Silicon (MLX) | Alternativa nativa para Apple, sin Core ML |

Los datos comparativos de rendimiento no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo de terceros (`benclockworks`) con 0 descargas y 1 like, no el repositorio oficial de Argmax; conviene verificar integridad y procedencia antes de usarlo en produccion.
- El tamano de 28 GB sugiere que contiene multiples variantes; no se detalla el inventario exacto ni las cuantizaciones disponibles.
- Las capacidades de diarizacion y vocabulario personalizado en tiempo real se indican como parte del SDK Pro de Argmax, no de este repositorio.
- Sin datos publicados en el repo sobre sesgos, tasas de alucinacion o calidad por idioma; Whisper puede alucinar en segmentos con ruido o silencio.
- Licencia MIT declarada, pero los pesos derivados de Whisper deben respetar tambien la licencia del modelo original.
- No se especifica soporte de plataformas no Apple: Core ML limita el despliegue a ecosistema Apple.

## Enlaces

- Hugging Face: https://huggingface.co/benclockworks/whisperkit-coreml
- Repositorio Argmax OSS (WhisperKit): https://github.com/argmaxinc/argmax-oss-swift
- Paper ICML 2025: https://icml.cc/virtual/2025/47854
- Argmax Pro SDK: https://www.argmaxinc.com/blog/argmax-sdk-2
