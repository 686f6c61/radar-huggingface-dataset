# chunwmak9/benny-lightweight-cantonese-to-text-model

## Resumen

benny-lightweight-cantonese-to-text-model es un modelo de reconocimiento automático del habla (ASR) especializado en cantonés, desarrollado por el usuario chunwmak9 a partir de un ajuste fino de openai/whisper-base. El modelo parte de la arquitectura transformer encoder-decoder de Whisper, con 72,59 millones de parámetros, y se ha entrenado mediante LoRA sobre aproximadamente el 73,71 % del corpus cantones MDCC, fusionando después los adaptadores con los pesos originales. Resuelve el problema de la baja cobertura del cantonés en los modelos ASR multilingües genéricos, que tienden a transcribir el cantonés como mandarín estándar y pierden partículas y vocabulario propios de la lengua.

La relevancia del modelo reside en su tamaño reducido (0,1 GB de repositorio) y su enfoque ligero, lo que permite desplegarlo en entornos con recursos limitados. No obstante, se trata de un modelo experimental con escasa adopción (73 descargas, 0 likes) y sin resultados de benchmarks publicados, por lo que debe evaluarse con cautela antes de usarlo en producción.

El modelo está pensado para la transcripción de audio en cantonés (código yue) y, secundariamente, en chino (zh), con una ventana de contexto heredada de Whisper base de 30 segundos de audio por segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (heredado de Whisper base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | yue (cantonés), zh (chino) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en openai/whisper-base, un transformer encoder-decoder con 72,59 millones de parámetros diseñado originalmente para ASR multilingüe y traducción de voz. El ajuste fino se realizó con LoRA (Low-Rank Adaptation) sobre aproximadamente el 73,71 % del corpus cantones MDCC, y posteriormente los adaptadores se fusionaron con los pesos del modelo base, de modo que la inferencia no requiere cargar módulos LoRA adicionales.

No se documentan en la información disponible el número exacto de tokens de audio de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). La innovación principal es el propio ajuste ligero sobre un corpus específico de cantonés, que mejora la captura de partículas y vocabulario coloquial (por ejemplo, "嘢", "啊") frente al modelo base.

## Capacidades

- Transcripción de voz a texto en cantonés (yue) y chino (zh).
- Reconocimiento de vocabulario y partículas coloquiales del cantonés que el modelo base tiende a normalizar hacia mandarín.
- Pipeline de automatic-speech-recognition compatible con la librería transformers.
- Procesamiento de segmentos de audio de hasta 30 segundos por inferencia (ventana de Whisper base).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio generativo ni modo thinking.
- Capacidad multilingüe limitada a los idiomas declarados (yue, zh).

## Casos de uso

- Transcripción de conversaciones coloquiales en cantonés: el modelo reconoce partículas y expresiones propias del habla cantonesa, útil para subtitular contenido informal de vídeo o pódcast.
- Generación de subtítulos para medios audiovisuales en cantonés: al ser un modelo ligero, puede ejecutarse en pipelines por lotes sin requerir GPU de gama alta.
- Prototipado rápido de asistentes de voz en cantonés: su tamaño reducido y su integración con transformers permiten montar demos en pocas líneas de código.
- Investigación lingüística sobre cantonés: permite transcribir corpus orales y analizar vocabulario coloquial con un modelo ajustado al dominio.
- Despliegue en dispositivos con recursos limitados: con 72,59 millones de parámetros y 0,1 GB de pesos, es viable en CPU o GPU de gama baja para transcripciones de audio corto.
- Preprocesamiento de datos de audio en cantonés para otros sistemas: transcripción previa de grabaciones antes de tareas de análisis de sentimiento o extracción de información.
- Evaluación comparativa de ASR en lenguas de bajos recursos: sirve como referencia ligera frente a modelos multilingües de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye un ejemplo cualitativo comparando la transcripción antes y después del ajuste fino sobre un mismo clip de audio:

| Estado | Transcripcion de ejemplo |
|---|---|
| Antes del ajuste fino | 帮我买东西吗? |
| Después del ajuste fino | 幫我買嘢啊 |

Este ejemplo ilustra la mejora en la captura de partículas cantonesas, pero no constituye una evaluación cuantitativa (WER/CER) ni permite comparaciones rigurosas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión FP32 dado el tamaño del modelo (72,59 millones de parámetros); en la práctica, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona también en CPU para audio corto.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: pipeline de transformers (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estas herramientas están orientadas a modelos de texto, no a ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| benny-lightweight-cantonese-to-text-model | 72,59 M | 30 s por segmento | yue, zh | no disponible | Hugging Face |
| openai/whisper-base (modelo base) | 74 M | 30 s por segmento | multilingüe (99 idiomas) | MIT (según el modelo original) | Hugging Face |
| openai/whisper-small | 244 M | 30 s por segmento | multilingüe | MIT (según el modelo original) | Hugging Face |
| whisper-large-v3 | 1.550 M | 30 s por segmento | multilingüe | MIT (según el modelo original) | Hugging Face |

La comparación cuantitativa de rendimiento en cantonés no está disponible. El modelo base y las variantes de Whisper ofrecen mayor cobertura multilingüe y, presumiblemente, mayor precisión general, pero no están especializados en partículas coloquiales del cantonés.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo relevante para producción.
- Ausencia de benchmarks: no hay métricas de WER/CER publicadas, por lo que el rendimiento real es desconocido.
- Modelo experimental con muy baja adopción (73 descargas, 0 likes) y sin mantenimiento documentado.
- Ventana de audio limitada a 30 segundos por segmento, heredada de Whisper base; requiere segmentación previa para audios largos.
- Entrenado sobre aproximadamente el 73,71 % del corpus MDCC, lo que puede introducir sesgos hacia el dominio y registro de ese corpus.
- Riesgo de alucinación típico de los modelos Whisper, especialmente en audio con ruido o fuera de dominio.
- Cobertura limitada a yue y zh; no se recomienda para otros idiomas.
- No se documentan procesos de alineación o mitigación de sesgos.
- El ejemplo de la model card sugiere que el modelo base transcribía cantonés como mandarín; el ajuste mejora este aspecto, pero no se cuantifica en qué grado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chunwmak9/benny-lightweight-cantonese-to-text-model
- Modelo base: https://huggingface.co/openai/whisper-base
- Corpus MDCC (referencia citada en la model card): no disponible en la información proporcionada
