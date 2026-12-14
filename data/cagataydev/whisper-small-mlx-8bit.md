# cagataydev/whisper-small-mlx-8bit

## Resumen

whisper-small-mlx-8bit es una conversión a formato MLX y cuantización a 8 bits del modelo de reconocimiento automático de voz openai/whisper-small, publicada por el usuario cagataydev. El objetivo es ejecutar transcripción de audio en hardware de Apple (chips de la serie M y dispositivos iOS) con un peso de repositorio de aproximadamente 0,3 GB, lo que facilita el despliegue en entornos con memoria unificada limitada y en aplicaciones móviles.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper small, diseñada para transcripción multilingüe y traducción de voz a texto. La cuantización a 8 bits reduce el espacio de almacenamiento y los requisitos de memoria respecto al original, manteniendo una precisión muy cercana según las mediciones del propio autor: la tasa de palabras erróneas pasa de 14,8 % a 14,9 % en turco y de 5,9 % a 6,1 % en inglés sobre los primeros 100 clips del conjunto de test de FLEURS.

Es relevante para desarrolladores que quieran integrar ASR local en aplicaciones de Apple sin depender de servicios en la nube, usando la librería mlx-audio. No es un modelo nuevo entrenado desde cero, sino una distribución optimizada del checkpoint de OpenAI bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, hi, etc. |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small de OpenAI: un encoder transformer que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto, con tokens especiales para detección de idioma y marcas de tiempo. El modelo original fue entrenado por OpenAI sobre una gran colección de audio supervisado multilingüe y multitarea; esta versión no reentrena el modelo, solo lo convierte al formato MLX y lo cuantiza a 8 bits.

La innovación de esta distribución es la cuantización para el ecosistema MLX, que permite ejecución eficiente en Apple Silicon y en iOS mediante mlx-audio. No se documentan en la información disponible detalles sobre el proceso exacto de cuantización (por ejemplo, granularidad por canal o grupo), ni datos de entrenamiento adicionales, ni técnicas de RLHF o DPO, que no aplican a este tipo de modelo ASR.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) en 99 idiomas, con detección automática del idioma de entrada.
- Transcripción de audio en formato de onda, devolviendo texto plano mediante la API `generate` de mlx-audio.
- Traducción de voz a texto en inglés (capacidad heredada de Whisper).
- Marcas de tiempo a nivel de segmento (capacidad estándar de Whisper, aunque no se detalla en la model card).
- Ejecución local en dispositivos Apple (macOS, iOS) sin conexión a red.
- No soporta tool calling, function calling ni razonamiento multi-paso; no es un modelo de lenguaje generativo de propósito general.
- No dispone de modo thinking, visión ni audio de salida.

## Casos de uso

- Transcripción de reuniones en local: integrar el modelo en una app de macOS para convertir grabaciones de audio en actas de texto sin enviar datos a servidores externos, aprovechando el reducido tamaño de 0,3 GB.
- Subtitulado automático en apps iOS: usar mlx-audio para generar subtítulos de vídeos grabados en el dispositivo, con detección automática de idioma para contenido multilingüe.
- Dictado por voz en aplicaciones de productividad: incorporar el modelo como motor de dictado en apps de notas o correo, con latencia baja al ejecutarse en memoria unificada del chip.
- Búsqueda por voz en archivos de audio: transcribir grandes volúmenes de grabaciones y alimentar un índice de búsqueda de texto, aprovechando el soporte de 99 idiomas.
- Accesibilidad: generar transcripciones en tiempo real de conversaciones para personas con discapacidad auditiva en dispositivos Apple, sin depender de conectividad.
- Prototipado rápido de pipelines ASR: usar el modelo como baseline ligero en experimentos de investigación antes de escalar a variantes mayores de Whisper, gracias a su licencia Apache 2.0 y su formato MLX.
- Análisis de llamadas de atención al cliente: transcribir audio de llamadas en local para extraer métricas y palabras clave, manteniendo la privacidad de los datos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS (frases leídas, audio limpio), con idioma detectado por el modelo, ignorando mayúsculas y puntuación. La métrica es la tasa de palabras erróneas (menor es mejor):

| Version | Turco | Ingles |
|---|---|---|
| Original sin cuantizar | 14,8 % | 5,9 % |
| 8 bits (este modelo) | 14,9 % | 6,1 % |

El autor advierte que, con 100 clips, diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB y la cuantización a 8 bits reduce la huella respecto al original.
- GPU recomendadas: chips de Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; también ejecutable en dispositivos iOS compatibles.
- Cabe en GPU de consumo: sí, en equipos Apple con memoria unificada; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: mlx-audio (librería oficial de carga e inferencia), ecosistema MLX de Apple; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small-mlx-8bit | no disponible (base Whisper small) | ventana de audio de 30 s | 99 | Apache 2.0 | safetensors MLX 8 bits |
| openai/whisper-small | no disponible | ventana de audio de 30 s | 99 | Apache 2.0 | safetensors (PyTorch) |
| openai/whisper-base | no disponible | ventana de audio de 30 s | 99 | Apache 2.0 | safetensors (PyTorch) |
| openai/whisper-medium | no disponible | ventana de audio de 30 s | 99 | Apache 2.0 | safetensors (PyTorch) |

La ventaja de esta versión frente al original es la ejecución nativa en Apple Silicon y el menor tamaño; frente a whisper-base ofrece mayor precisión a costa de más cómputo, y frente a whisper-medium es más ligero pero menos preciso. No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce una ligera pérdida de precisión (hasta 0,2 puntos porcentuales en las mediciones del autor), que puede ampliarse en dominios con ruido o acentos no representados en FLEURS.
- El modelo hereda los sesgos y errores del Whisper small original, incluidas posibles alucinaciones en audio silencioso o con ruido, y peor rendimiento en idiomas con pocos recursos.
- La ventana de audio está limitada a 30 segundos por segmento, como en Whisper; audios más largos requieren segmentación externa.
- Solo está optimizado para el ecosistema MLX de Apple; no es portable directamente a GPUs NVIDIA sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de OpenAI y citar la autoría original.
- No se documentan garantías de calidad para producción ni procesos de evaluación más allá de los 100 clips de FLEURS en turco e inglés.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/whisper-small-mlx-8bit
- Modelo base: https://huggingface.co/openai/whisper-small
- Librería mlx-audio: no disponible en la información proporcionada
- Paper de Whisper: no disponible en la información proporcionada
- Repositorio MLX de Apple: no disponible en la información proporcionada
