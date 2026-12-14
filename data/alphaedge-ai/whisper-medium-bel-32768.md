# alphaedge-ai/whisper-medium-bel-32768

## Resumen

`whisper-medium-bel-32768` es una versión "trimmed" (recortada) del modelo `openai/whisper-medium` de OpenAI, publicada por el usuario `alphaedge-ai` y optimizada específicamente para el idioma bielorruso (código `be`). El modelo aplica la técnica de trimming descrita en el blog de Hugging Face, que consiste en reducir el vocabulario del tokenizador eliminando los tokens poco relevantes para el idioma objetivo y recortando las filas correspondientes de la matriz de embeddings del decoder.

El resultado es un modelo de 744.302.592 parámetros (frente a los 763.857.920 del original, una reducción del 2,56 %) con un vocabulario de 32.768 tokens (frente a 51.865, una reducción del 36,82 %). La arquitectura subyacente es la de Whisper medium: un transformer encoder-decoder de tipo seq2seq para reconocimiento automático del habla (ASR) con 1.500 millones de parámetros nominales en su versión original, aunque los metadatos del Hub reportan 744 millones de pesos persistidos.

Su relevancia radica en que permite desplegar ASR en bielorruso con una huella de memoria menor y un vocabulario más compacto, manteniendo un rendimiento esperado similar al del modelo base para ese idioma. Es un ejemplo práctico de cómo adaptar modelos multilingües grandes a un idioma concreto mediante poda de vocabulario, sin reentrenamiento completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 744.302.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible en la model card; compatible con cuantizacion estándar de transformers (int8, int4 vía bitsandbytes/GGUF si se convierte) |
| Idiomas soportados | Bielorruso (`be`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper medium de OpenAI: un encoder que procesa espectrogramas log-Mel de 80 canales a 16 kHz y un decoder autorregresivo que genera tokens de texto, con atención cruzada entre ambos. Whisper fue entrenado originalmente con 680.000 horas de audio débilmente supervisado y multilingüe, según el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022).

Sobre esa base, `alphaedge-ai/whisper-medium-bel-32768` aplica la técnica de trimming: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario más relevantes para el bielorruso, se conservaron los 32.768 tokens más útiles (incluyendo tokens especiales y de control) y se recortaron las filas correspondientes de la matriz de embeddings del decoder. No se realizó un reentrenamiento completo del modelo; el ajuste se limita a la poda del vocabulario y al redimensionado de las capas asociadas. No se reporta RLHF, DPO ni fine-tuning adicional en la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) en bielorruso, con transcripción de audio a texto.
- Traducción de audio a texto (task `translate`) heredada de Whisper, aunque el vocabulario recortado puede degradar la calidad en idiomas distintos del bielorruso.
- Procesamiento de audio de hasta 30 segundos por ventana, con segmentación automática para audios más largos.
- Soporte de marcas de tiempo (timestamps) a nivel de segmento, capacidad nativa de Whisper.
- Integración con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling, agentes, visión ni modos de razonamiento extendido (no son capacidades de un modelo ASR).

## Casos de uso

- Transcripción de reuniones y llamadas en bielorruso: el modelo convierte audio de hasta 30 segundos por segmento en texto, adecuado para actas automáticas y subtitulado interno en organizaciones bielorrusas o equipos que trabajan con ese idioma.
- Subtitulado automático de vídeo y pódcast: con marcas de tiempo nativas y un footprint de memoria reducido, puede ejecutarse en servidores modestos para generar subtítulos en bielorruso.
- Atención al cliente por voz: integrado en un pipeline de ASR + NLU, permite transcribir llamadas entrantes en bielorruso antes de pasarlas a un sistema de análisis o enrutamiento.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de archivos de audio históricos en bielorruso para indexación y búsqueda por texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en bielorruso, con menor coste de despliegue que el modelo original.
- Investigación lingüística y corpus: extracción de transcripciones para construir corpus de habla bielorrusa o para estudios dialectales y de reconocimiento fonético.
- Integración en aplicaciones móviles o edge: al reducir el vocabulario y el tamaño del repo a 1,5 GB, es viable cuantizarlo y desplegarlo en dispositivos con recursos limitados para dictado por voz en bielorruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (Word Error Rate) ni comparaciones cuantitativas con el modelo original ni con otras alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB (744 M parámetros × 4 bytes), más overhead de activaciones y buffers de audio.
- VRAM estimada en fp16: aproximadamente 1,5 GB; en int8: aproximadamente 0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4). Para fp32 se recomienda al menos 6 GB (RTX 2060, RTX 3060).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en Apple Silicon con Metal.
- Opciones de despliegue: pipeline de `transformers`, `vLLM` no aplica (no es un modelo de lenguaje generativo), `llama.cpp` no soporta Whisper directamente; alternativas: `faster-whisper` (requiere conversión a CTranslate2), `whisper.cpp` (requiere conversión a GGML), `TGI` no soporta ASR, `Ollama` no soporta Whisper.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen del hardware y del tamaño de los segmentos de audio.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-bel-32768` | 744 M | 32.768 | 30 s por ventana | Apache 2.0 | Hugging Face |
| `openai/whisper-medium` | 764 M | 51.865 | 30 s por ventana | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 244 M | 51.865 | 30 s por ventana | Apache 2.0 | Hugging Face |
| `openai/whisper-large-v3` | 1.550 M | 51.865 | 30 s por ventana | Apache 2.0 | Hugging Face |

El modelo trimmed reduce el vocabulario un 36,82 % y los parámetros un 2,56 % respecto a `whisper-medium`, a cambio de perder cobertura multilingüe. Frente a `whisper-small` es más grande pero más preciso en teoría; frente a `whisper-large-v3` es mucho más ligero pero menos capaz. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en bielorruso; el modelo puede degradarse significativamente en otros idiomas, incluso en aquellos que Whisper medium original soportaba.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla no bielorrusa, comportamiento conocido de la familia Whisper.
- La ventana de audio está limitada a 30 segundos por segmento; audios más largos requieren segmentación previa y pueden perder coherencia entre segmentos.
- No se han publicado métricas de WER ni evaluaciones formales; el rendimiento real en bielorruso no está cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene sus propias condiciones (también Apache 2.0 en el repositorio de OpenAI); conviene revisar la licencia del modelo base antes de producción.
- El modelo tiene muy poca tracción en el Hub (25 descargas, 0 likes) y fue creado en 2026; no hay evidencia comunitaria de calidad ni mantenimiento.
- El tag `region:eu` sugiere un enfoque europeo, pero no hay documentación adicional sobre cumplimiento normativo o privacidad.
- No se recomienda su uso en producción sin una evaluación previa de WER sobre un conjunto de validación propio en bielorruso.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-bel-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
