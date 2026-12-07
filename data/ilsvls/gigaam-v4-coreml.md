# ilsvls/gigaam-v4-coreml

## Resumen

GigaAM-v4 Core ML FP16 es una conversión del checkpoint RNNT de ai-sage/GigaAM-v4 al formato Core ML, empaquetada para su ejecución nativa en Apple Silicon. La publica el usuario ilsvls como un artefacto completo e independiente de aplicación: incluye el encoder acústico, las cabezas RNNT en variantes raw y e2e, el tokenizador, la extracción de features y un módulo VAD. El objetivo es permitir el reconocimiento automático de voz en local sobre el Neural Engine y la GPU de los chips de Apple, sin depender de servicios en la nube ni de frameworks de terceros.

El modelo resuelve el problema de desplegar un ASR de calidad en macOS con aceleración por hardware nativa. Frente a alternativas como Whisper, el autor reporta un WER del 9,45% en 272 clips cortos y del 17,45% en cinco grabaciones largas (unos 63 minutos), medido en un M3 Pro con macOS 27.2.1. Son cifras de una prueba técnica local del propio autor, no un benchmark oficial del modelo original.

La relevancia actual reside en la combinación de tamaño reducido (0,50 GB), licencia MIT y soporte de dos idiomas (ruso e inglés) con marcas de tiempo válidas en todas las pruebas. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión FP16 sin reentrenamiento del checkpoint original de GigaAM-v4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNNT (transducer) sobre encoder acústico, convertido a Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; perfil de 1024 frames mel |
| Tipos de cuantizacion | FP16 (única variante publicada en este repo) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodelc); no safetensors ni GGUF |
| Tamano del repositorio | 0,50 GB |
| Modelo base | ai-sage/GigaAM-v4 (revisión 9fe3ebf50c9e0cce5eed60d546938632238b6a96) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo transducer (RNNT) con encoder acústico y cabezas de predicción conjunta, tal como se distribuye en el checkpoint original de GigaAM-v4. La conversión a Core ML preserva el encoder como componente portable y expone dos variantes de cabeza RNNT: raw y e2e. El proceso es una conversión de pesos a FP16 sin reentrenamiento ni ajuste fino posterior.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo original empleó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El artefacto incluye tokenizador, pipeline de extracción de features mel y un módulo de detección de actividad de voz (VAD), lo que lo convierte en un paquete de inferencia autocontenido.

## Capacidades

- Reconocimiento automático de voz (ASR) en ruso e inglés.
- Salida con marcas de tiempo: según el autor, todas las peticiones de prueba devolvieron timestamps válidos.
- Dos cabezas de decodificación RNNT (raw y e2e) para distintos modos de inferencia.
- Detección de actividad de voz integrada (VAD) para segmentar audio antes de transcribir.
- Extracción de features mel incluida en el paquete, con perfil de 1024 frames.
- Ejecución nativa en Apple Silicon con aceleración por Neural Engine (ANE) y GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso; es un modelo exclusivamente de transcripción.

## Casos de uso

- Dictado por voz en macOS: el paquete está pensado para integrarse en aplicaciones de dictado nativas; su tamaño de 0,50 GB y la aceleración ANE permiten transcripción en tiempo real sin conexión.
- Transcripción de reuniones y notas de voz: el VAD incluido segmenta el audio y el encoder procesa clips largos; el autor reportó marcas de tiempo válidas en grabaciones de hasta 63 minutos.
- Subtitulado local de contenido en ruso e inglés: la salida con timestamps facilita la generación de subtítulos alineados temporalmente sin enviar audio a servidores externos.
- Asistentes de voz embebidos en apps de Apple: al ser un paquete Core ML independiente de la aplicación, se puede distribuir dentro de un binario y ejecutar en el dispositivo, preservando la privacidad del usuario.
- Investigación en ASR sobre hardware Apple: sirve como referencia para comparar el rendimiento de RNNT frente a transformers tipo Whisper en el Neural Engine, con una línea base publicada por el autor (Turbo Core AI).
- Procesamiento por lotes de archivos de audio: la naturaleza offline del modelo permite transcribir archivos almacenados en lote en equipos Mac sin coste de API.
- Evaluación de pipelines de VAD más ASR: el paquete incluye ambos componentes, lo que facilita experimentar con segmentación previa a la transcripción.

## Benchmarks y rendimiento

Los únicos datos disponibles son las pruebas locales del autor en un M3 Pro con macOS 27.2.1, sobre un corpus técnico propio y no oficial.

| Prueba | GigaAM-v4 Core ML FP16 | Whisper large-v3-turbo Core AI (línea base del autor) |
|---|---|---|
| WER en clips cortos (272 clips) | 9,45% | 17,60% (petición fallida contada como error) |
| WER en grabaciones largas (5 grabaciones, ~63 min) | 17,45% | 15,61% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni WER sobre LibriSpeech/Common Voice) en la información disponible. El autor indica explícitamente que se trata de una prueba de ingeniería local y no de un benchmark oficial.

## Requisitos de hardware

- VRAM/espacio: el repositorio ocupa 0,50 GB; la huella en memoria unificada de Apple Silicon será del orden de ese tamaño más los buffers de inferencia, aunque no se publica una cifra exacta.
- Hardware objetivo: chips de Apple Silicon (probado en M3 Pro). La conversión está orientada al Neural Engine y a la GPU integrada.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato Core ML está pensado para hardware Apple.
- Despliegue: requiere un runtime nativo compatible con GigaAM; el autor remite a FORMAT.md y release.json para la interfaz del modelo y las sumas de verificación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles; el autor no publica cifras de velocidad, solo de precisión.
- Integridad: manifiesto SHA-256 `ba5c7e00c23ac2ad5e1bc320c5493b07a0edaf8bdf0d054d4901fa78a3767192`; se recomienda descargar en una revisión fijada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| GigaAM-v4 Core ML FP16 (este) | no disponible | perfil 1024 frames mel | ru, en | MIT | Core ML | 9,45% WER corto / 17,45% WER largo (prueba local) |
| Whisper large-v3-turbo Core AI (línea base del autor) | no disponible | no disponible | multilingüe | MIT (Whisper) | Core ML | 17,60% WER corto / 15,61% WER largo (prueba local) |
| ai-sage/GigaAM-v4 (original) | no disponible | no disponible | ru, en | MIT | pesos originales | no disponible en esta ficha |

La comparación directa con otros ASR de referencia (Whisper, Parakeet, etc.) no está disponible en la información proporcionada. La única comparación publicada es la línea base del propio autor sobre su corpus técnico local.

## Limitaciones y advertencias

- Solo cubre ruso e inglés; no se documenta soporte de otros idiomas.
- Los WER publicados provienen de un corpus técnico local del autor y no de un benchmark estándar, por lo que no son directamente comparables con cifras de terceros.
- El rendimiento en grabaciones largas (17,45%) es peor que en clips cortos (9,45%) y que la línea base Whisper en ese mismo escenario, según los datos del autor.
- Requiere un runtime nativo compatible con GigaAM; no es un paquete listo para usar con frameworks ASR convencionales.
- El formato Core ML limita su uso a hardware Apple; no es desplegable en GPUs NVIDIA ni en servidores Linux convencionales.
- Es una conversión FP16 sin reentrenamiento: hereda los sesgos y errores del checkpoint original, sobre los que no hay información en esta ficha.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, común en modelos ASR; el VAD incluido mitiga parte del problema pero no lo elimina.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base ai-sage/GigaAM-v4 antes de un uso comercial a gran escala.
- El repositorio tiene muy pocas descargas y ningún like en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilsvls/gigaam-v4-coreml
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Línea base Whisper large-v3-turbo Core AI: https://huggingface.co/ilsvls/whisper-large-v3-turbo-coreai-pal8-ane
- Conversión Multilingual-v2 Core ML: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreml
- Conversión Multilingual-v2 Core AI: https://huggingface.co/ilsvls/gigaam-multilingual-v2-coreai
- Conversión v4 Core AI: https://huggingface.co/ilsvls/gigaam-v4-coreai
