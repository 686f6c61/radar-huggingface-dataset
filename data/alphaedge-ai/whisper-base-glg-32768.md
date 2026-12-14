# alphaedge-ai/whisper-base-glg-32768

## Resumen

`alphaedge-ai/whisper-base-glg-32768` es una versión recortada (*trimmed*) de `openai/whisper-base` optimizada para gallego mediante reducción del vocabulario. El modelo pertenece a la familia Whisper de OpenAI para reconocimiento automático del habla (ASR), y ha sido adaptado por alphaedge-ai aplicando la técnica de *trimming* documentada por Loïck Bourdois, que elimina del vocabulario los tokens poco relevantes para el idioma objetivo.

La reducción es significativa: el vocabulario pasa de 51.865 a 32.768 tokens (un 36,82% menos) y el total de parámetros baja de 72.593.920 a 62.816.256 (un 13,47% menos), lo que se traduce en una huella de memoria menor y un modelo más ligero para despliegue en entornos con recursos limitados. El proceso de selección de tokens se realizó a partir de 200.000 textos del conjunto `lbourdois/fineweb-2-trimming`.

Es relevante porque demuestra una vía práctica de especialización de modelos ASR multilingües para lenguas de menor representación como el gallego, manteniendo la licencia Apache 2.0 y la compatibilidad con el ecosistema `transformers`. La contrapartida es que el modelo pierde cobertura para otros idiomas al eliminar tokens de su vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con reducción de vocabulario por trimming |
| Parametros totales | 62.816.256 (frente a 72.593.920 del original) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se indica explícitamente en la información) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (gl) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado el modelo desde cero; se parte de `openai/whisper-base` y se aplica una técnica de *trimming* consistente en reducir el vocabulario del tokenizador y eliminar las filas correspondientes de la matriz de embeddings (y de la proyección de salida), lo que reduce el número de parámetros sin alterar el resto del cómputo.

La selección de tokens se realizó analizando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, conservando los 32.768 tokens más relevantes para el gallego. No se dispone de información sobre si hubo ajuste fino posterior al recorte, ni sobre datos de entrenamiento adicionales, RLHF o DPO. La relación con el modelo base se declara como `quantized` en los metadatos.

## Capacidades

- Reconocimiento automático del habla (transcripción) en gallego.
- Generación de texto a partir de audio mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con `AutoProcessor` y `pipeline` estándar de Hugging Face.
- Soporte de la tarea de transcripción con parámetros de idioma (`language: galician`) y tarea (`task: transcribe`).
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio adicional ni modo de razonamiento.
- Capacidad multilingüe limitada: el recorte del vocabulario reduce el rendimiento fuera del gallego, según advierte la propia model card.

## Casos de uso

- Transcripción de audio en gallego para medios de comunicación: el modelo puede procesar grabaciones de entrevistas, ruedas de prensa o programas de radio y generar transcripciones automáticas con un modelo de 62,8 millones de parámetros, adecuado para despliegue en servidores modestos.
- Subtitulado automático de vídeo en gallego: integrado en un pipeline de transcripción con ventanas de 30 s, permite generar subtítulos para contenido audiovisual en gallego sin depender de modelos multilingües más pesados.
- Atención al cliente en gallego: transcripción de llamadas o mensajes de voz entrantes en un centro de atención telefónica, con menor huella de memoria que el Whisper base original.
- Archivado y búsqueda de audio histórico: transcripción de fondos de audio en gallego para indexación y búsqueda textual, aprovechando la reducción de tamaño para procesar lotes grandes en hardware limitado.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo casi real para personas con discapacidad auditiva en entornos gallegoparlantes, desplegable en dispositivos con GPU de gama media.
- Investigación lingüística y corpus orales: generación de transcripciones para estudios de fonética o análisis de discurso en gallego, con un modelo especializado y ligero que facilita la reproducibilidad.
- Despliegue en el borde (*edge*): al ser un 13,47% más pequeño que `whisper-base`, es candidato para entornos con VRAM reducida o CPU, siempre que el dominio de audio sea en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "debería comportarse de forma similar al original" con 32.768 tokens y una huella de memoria menor, sin cifras de WER ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 62,8 millones de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 250 MB de pesos, y en fp16 alrededor de 125 MB, más el overhead de activaciones y del procesador de audio.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente para inferencia.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), y por compatibilidad con el ecosistema Whisper, cabría esperar soporte en `whisper.cpp`, `faster-whisper` o `vLLM`/`TGI` para ASR, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-base-glg-32768` | 62.816.256 | ventanas de 30 s (Whisper) | gallego | apache-2.0 | Hugging Face |
| `openai/whisper-base` | 72.593.920 | ventanas de 30 s (Whisper) | multilingüe | apache-2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la información | ventanas de 30 s (Whisper) | multilingüe | apache-2.0 | Hugging Face |

El modelo recortado es un 13,47% más pequeño que `whisper-base` y está especializado en gallego, mientras que el original mantiene cobertura multilingüe. Frente a `whisper-small`, el recortado es sustancialmente menor en parámetros, pero no se dispone de datos comparativos de rendimiento (WER) en la información proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens poco usados en gallego, por lo que el rendimiento en otros idiomas puede degradarse notablemente; la model card lo advierte explícitamente.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con ruido, silencios o habla no gallega.
- No se han publicado métricas de evaluación (WER) para esta versión recortada, por lo que no hay evidencia cuantitativa de paridad con el modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `openai/whisper-base` y del dataset de *trimming*.
- El modelo está orientado exclusivamente a transcripción en gallego; no se documentan capacidades de traducción ni de otras tareas de voz.
- La información sobre cuantización, latencia y requisitos de hardware es escasa, lo que limita la planificación de despliegues en producción sin pruebas propias.
- El número de descargas (26) y likes (0) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-glg-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
