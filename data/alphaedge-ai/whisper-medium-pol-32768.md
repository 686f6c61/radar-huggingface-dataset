# alphaedge-ai/whisper-medium-pol-32768

## Resumen

whisper-medium-pol-32768 es un modelo de reconocimiento automático del habla (ASR) derivado de openai/whisper-medium, publicado por alphaedge-ai. Se trata de una versión "trimmed" (podada) del modelo original, optimizada específicamente para el idioma polaco mediante la reducción del vocabulario del tokenizer de 51.865 a 32.768 tokens, lo que elimina los tokens poco frecuentes en polaco y reduce el tamaño del modelo un 2,56% (de 763.857.920 a 744.302.592 parámetros).

El modelo mantiene la arquitectura encoder-decoder transformer propia de la familia Whisper y está pensado para transcripción de audio en polaco con una huella de memoria menor que la del modelo original. La poda del vocabulario se realizó mediante el método de trimming descrito por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el polaco.

Es relevante porque demuestra una técnica de compresión ligera que reduce el coste de despliegue de Whisper en un idioma concreto sin reentrenar el modelo desde cero, manteniendo la compatibilidad con la librería transformers y la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 744.302.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion posterior posible con herramientas estándar) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-medium: un transformer encoder-decoder entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). Whisper procesa audio de 16 kHz convertido en espectrogramas log-Mel y genera texto mediante decodificación autoregresiva con tokens especiales de idioma y tarea.

Sobre esa base, alphaedge-ai aplica el método de trimming: se reduce el vocabulario del tokenizer de 51.865 a 32.768 tokens, eliminando los tokens no utilizados habitualmente en polaco. La selección de tokens se realizó minando 200.000 textos del dataset lbourdois/fineweb-2-trimming. El resultado es una reducción del 36,82% en el tamaño del vocabulario y del 2,56% en el número total de parámetros, con una disminución proporcional del tamaño del repositorio (1,5 GB). No se indica que se haya realizado reentrenamiento adicional ni ajuste fino posterior a la poda.

## Capacidades

- Reconocimiento automático del habla (ASR) en polaco, con transcripción de audio a texto.
- Compatible con el pipeline `automatic-speech-recognition` de transformers.
- Soporte de los parámetros de generación estándar de Whisper: `language` (polish) y `task` (transcribe).
- Entrada de audio a 16 kHz (requisito de Whisper).
- Compatible con endpoints (tag `endpoints_compatible`).
- No dispone de soporte multilingüe: el vocabulario podado está optimizado para polaco y puede degradarse en otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Transcripción de reuniones y llamadas en polaco: el modelo convierte audio de 16 kHz en texto, adecuado para generar actas o resúmenes posteriores en pipelines de productividad.
- Subtitulado automático de vídeo en polaco: integrable en flujos que segmentan audio en ventanas de hasta 30 segundos (ventana nativa de Whisper) para generar subtítulos.
- Atención al cliente con voz en polaco: transcripción de grabaciones o llamadas para análisis de calidad, búsqueda de palabras clave o alimentación de sistemas de análisis de sentimiento.
- Archivado y búsqueda de contenido audiovisual: indexación de podcasts o grabaciones en polaco para búsqueda textual posterior.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en polaco.
- Despliegue en entornos con memoria limitada: al reducir el vocabulario y el tamaño del modelo un 2,56%, es una opción algo más ligera que whisper-medium original para servidores con restricciones de VRAM o RAM.
- Investigación en ASR de bajo coste: punto de partida para experimentos de compresión de vocabulario o evaluación de técnicas de trimming en idiomas específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparativas cuantitativas con el modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 744 millones de parámetros en precisión completa (fp32) el modelo ronda los 3 GB de pesos, y en fp16 aproximadamente 1,5 GB, por lo que cabe en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamaño, es viable en RTX 3060/4060 o superiores, y también en A100/H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con al menos 4 GB de VRAM en fp16.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (Whisper no es un modelo de texto estándar para esos motores).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-pol-32768 | 744.302.592 | 32.768 | No disponible (ventana de audio de 30 s) | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | 51.865 | No disponible (ventana de audio de 30 s) | Apache 2.0 | Hugging Face |
| whisper-small (referencia de menor tamaño) | No disponible en la informacion proporcionada | No disponible | No disponible | Apache 2.0 | Hugging Face |

La diferencia principal frente a openai/whisper-medium es la reducción del vocabulario (36,82%) y de parámetros (2,56%), con la contrapartida de perder cobertura multilingüe. Frente a whisper-small, no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está optimizado exclusivamente para polaco; el vocabulario podado elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del polaco puede degradarse notablemente.
- No se han publicado métricas de WER ni benchmarks que confirmen que el rendimiento en polaco sea equivalente al del modelo original; la model card afirma que "debería" comportarse de forma similar, pero no lo demuestra con datos.
- Riesgo de alucinación propio de Whisper en audio con ruido, silencios o habla no clara.
- Sesgos heredados del modelo base openai/whisper-medium, entrenado con datos web de gran escala.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de trimming.
- Es un modelo con pocas descargas (31) y sin likes, lo que sugiere poca validación comunitaria; conviene evaluarlo en el caso de uso concreto antes de producción.
- No se documentan requisitos de versión de transformers ni compatibilidad con cuantizaciones específicas.
- El tamaño del repositorio (1,5 GB) y el formato safetensors implican que la carga requiere memoria suficiente para el modelo completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-pol-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadísticas de trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-medium-32768.png
