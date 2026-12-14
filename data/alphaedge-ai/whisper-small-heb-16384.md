# alphaedge-ai/whisper-small-heb-16384

## Resumen

`whisper-small-heb-16384` es una variante recortada (trimmed) de `openai/whisper-small`, publicada por `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en hebreo. El modelo aplica la técnica de trimming de vocabulario: reduce el tokenizador original de Whisper de 51.865 a 16.384 tokens, conservando únicamente los tokens relevantes para el hebreo, lo que da como resultado un modelo un 11,27 % más pequeño en número de parámetros (214.485.504 frente a 241.734.912) y una huella de memoria notablemente menor.

La arquitectura subyacente es la de Whisper-small: un encoder-decoder transformer de tipo secuencia a secuencia, con encoder convolucional y decoder autorregresivo, entrenado originalmente por OpenAI con supervisión débil a gran escala. La poda del vocabulario se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar qué tokens son realmente necesarios en hebreo.

Es relevante porque permite desplegar ASR en hebreo con menos memoria y menor tamaño de checkpoint (0,4 GB en el Hub) manteniendo un rendimiento esperado cercano al modelo original, a costa de perder cobertura multilingüe. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer secuencia a secuencia) |
| Parámetros totales | 214.485.504 (original: 241.734.912) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones derivadas no listadas) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: tamaño del repositorio 0,4 GB; pipeline `automatic-speech-recognition`; biblioteca `transformers`; vocabulario reducido a 16.384 tokens (reducción del 68,41 % frente a los 51.865 originales); relación con el modelo base marcada como `quantized`; región `eu`; endpoints compatibles.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: encoder convolucional seguido de un transformer encoder, y un transformer decoder que genera tokens de texto de forma autorregresiva. Whisper fue entrenado por OpenAI con supervisión débil sobre una gran cantidad de audio etiquetado de forma imperfecta, según el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (arXiv:2212.04356). El modelo base original tiene 241.734.912 parámetros y un vocabulario multilingüe de 51.865 tokens.

La innovación de esta variante es el trimming de vocabulario. Se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar los tokens más relevantes para el hebreo, y se eliminaron del tokenizador los tokens poco usados en ese idioma, reduciendo el vocabulario a 16.384 tokens. Esto reduce el tamaño del modelo un 11,27 % y el footprint de memoria. No hay información sobre reentrenamiento adicional, fine-tuning específico en hebreo, RLHF ni DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en hebreo (tarea `transcribe`).
- Transcripción de audio muestreado a 16 kHz, requisito de Whisper.
- Generación de texto a partir de audio mediante pipeline de `transformers` (`automatic-speech-recognition`).
- Soporte de la tarea de traducción de Whisper a través del parámetro `task` del pipeline (aunque el modelo está optimizado para hebreo y no se garantiza su rendimiento en otras lenguas).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones y llamadas en hebreo: el modelo convierte audio de 16 kHz en texto, con un checkpoint de 0,4 GB que cabe en memoria de GPU modesta, adecuado para servidores de transcripción en producción.
- Subtitulado automático de vídeo en hebreo: se puede integrar en un pipeline que extrae audio, lo remuestrea a 16 kHz y genera transcripciones para subtítulos.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones de soporte en hebreo para alimentar sistemas de análisis de calidad o búsqueda sobre las transcripciones.
- Archivado y búsqueda de contenido oral: indexación de audio histórico en hebreo para hacerlo recuperable mediante búsqueda de texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en hebreo.
- Investigación en ASR para lenguas de bajos recursos: el modelo sirve como punto de partida compacto para experimentos de trimming y evaluación de ASR en hebreo, con menor coste de memoria que el Whisper-small original.
- Despliegue en entornos con recursos limitados: al ser un 11,27 % más pequeño que el original, encaja mejor en GPUs consumer o en inferencia en CPU con cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 214.485.504 parámetros en precisión completa (fp32) rondaría los 0,86 GB solo de pesos, y en fp16/bf16 aproximadamente 0,43 GB, más overhead de activaciones y del pipeline.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo es apto para GPUs consumer (por ejemplo, RTX 3060 o superiores) y para GPUs de datacenter (A100, H100) sin necesidad de estas últimas.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint (0,4 GB en el Hub) y los parámetros indicados.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card); compatible con endpoints del Hub. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-heb-16384` | 214.485.504 | 16.384 | hebreo | Apache 2.0 | no disponible |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingüe | Apache 2.0 | no disponible |
| Otras variantes trimmed de Whisper-small | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo principal es `openai/whisper-small`, del que deriva: es un 11,27 % más pequeño en parámetros y reduce el vocabulario un 68,41 %, a cambio de perder cobertura multilingüe. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco usados en hebreo; el modelo puede rendir mal en otros idiomas distintos del hebreo.
- El rendimiento esperado es similar al original según el autor, pero no se aportan métricas de benchmarks que lo respalden.
- Riesgo de alucinación y errores de transcripción propio de los modelos Whisper, especialmente con audio ruidoso o acentos no representados.
- Requiere audio a 16 kHz; no remuestrea automáticamente en el pipeline documentado.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos correspondientes; no se indican restricciones adicionales.
- No se documentan sesgos específicos ni limitaciones de contexto en la información disponible.
- El modelo tiene pocas descargas (33) y 0 likes en el Hub, lo que implica poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-heb-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
