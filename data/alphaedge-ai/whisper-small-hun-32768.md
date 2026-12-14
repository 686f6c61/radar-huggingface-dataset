# alphaedge-ai/whisper-small-hun-32768

## Resumen

`alphaedge-ai/whisper-small-hun-32768` es una variante podada (trimmed) de `openai/whisper-small` optimizada para húngaro mediante reducción de vocabulario. El autor, alphaedge-ai, parte del modelo base de OpenAI para reconocimiento automático de voz y aplica la técnica de trimming descrita por Loïck Bourdois y colaboradores en el blog de Hugging Face, eliminando los tokens del vocabulario que no son relevantes para el húngaro.

El resultado reduce el vocabulario de 51.865 a 32.768 tokens (un 36,82% menos) y el total de parámetros de 241.734.912 a 227.068.416 (un 6,07% menos), con un tamaño de repositorio de 0,5 GB. La arquitectura subyacente es la de Whisper-small, un transformer encoder-decoder para speech-to-text con ventana de audio de 30 segundos.

Es relevante porque demuestra una vía práctica de compresión de modelos ASR sin reentrenamiento completo: el modelo debería comportarse de forma similar al original en húngaro con menor huella de memoria, a costa de perder capacidad en otros idiomas cuyos tokens fueron eliminados del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | húngaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper-small de OpenAI: un transformer encoder-decoder entrenado con supervisión débil a gran escala para transcripción y traducción de voz, según el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (arXiv:2212.04356). No se ha realizado un reentrenamiento completo desde cero; la modificación consiste en la poda del vocabulario y de las filas/columnas correspondientes en las capas de embeddings y de salida.

El proceso de trimming emplea 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar qué tokens del vocabulario son relevantes en húngaro. Los tokens no utilizados se eliminan, reduciendo el vocabulario a 32.768 tokens y el número total de parámetros en un 6,07%. No se proporciona información sobre datos de audio de entrenamiento adicionales ni sobre ajuste fino posterior a la poda.

## Capacidades

- Reconocimiento automático de voz (ASR) en húngaro, con transcripción de audio a 16 kHz.
- Generación de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de transformers.
- Compatible con el ecosistema transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de la tarea de transcripción configurable mediante `generate_kwargs` (`language: "hungarian"`, `task: "transcribe"`).
- No se documentan capacidades de traducción, diarización, tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.

## Casos de uso

- Transcripción de reuniones y llamadas en húngaro: el modelo puede procesar audio muestreado a 16 kHz y devolver texto plano mediante el pipeline de transformers, con una huella de memoria menor que el Whisper-small original.
- Subtitulado automático de contenido audiovisual en húngaro: integrable en un pipeline que cargue audio con librosa, aplique el pipeline ASR y genere ficheros de subtítulos.
- Búsqueda y archivado de grabaciones: transcripción previa de audio para indexar contenido en húngaro en sistemas de búsqueda textual.
- Atención al cliente en húngaro: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando el menor tamaño del modelo en despliegues con recursos limitados.
- Despliegue en edge o entornos con poca VRAM: al reducir parámetros y vocabulario, el modelo es adecuado para inferencia en CPU o GPU consumer cuando solo se necesita húngaro.
- Evaluación comparativa de técnicas de compresión: útil como caso de estudio para medir el impacto del trimming en calidad ASR frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 227 millones de parámetros y un repositorio de 0,5 GB, por lo que en fp32 ocuparía aproximadamente 0,9 GB de pesos y en fp16 alrededor de 0,45 GB, más el overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4060 o superiores, así como en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, por el tamaño de parámetros indicado.
- Opciones de despliegue: pipeline de transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-hun-32768 | 227.068.416 | 32.768 | húngaro | Apache 2.0 | no disponible (estándar Whisper 30 s) |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe | Apache 2.0 | no disponible (estándar Whisper 30 s) |
| Otras variantes trimmed de Whisper-small | no disponible | no disponible | según idioma | no disponible | no disponible |

La comparación principal es frente al modelo base `openai/whisper-small`: el modelo podado reduce parámetros un 6,07% y vocabulario un 36,82%, pero pierde cobertura multilingüe. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para húngaro; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario.
- No se han publicado métricas de calidad (WER u otras) que confirmen que el rendimiento es equivalente al modelo original en húngaro.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido o silencio.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base de OpenAI.
- No se documentan sesgos específicos ni restricciones adicionales más allá de las del modelo base.
- El número de descargas (34) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-hun-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
