# litert-community/Kreflux-Reward-9B

## Resumen

Kreflux-Reward-9B en formato LiteRT es una conversión cuantizada del modelo de recompensa Kreflux-AI/Kreflux-Reward-9B, publicada por la comunidad litert-community. Se trata de un modelo de clasificación de texto que asigna una puntuación numérica a cada respuesta candidata para un mismo prompt: una puntuación más alta indica mayor preferencia del modelo por esa respuesta. No genera texto, solo evalúa.

La relevancia de esta ficha radica en que ofrece una alternativa de inferencia en CPU sin dependencias de PyTorch, mediante un único archivo TFLite de 9,40 GB con pesos mayoritariamente en int8. El modelo está pensado para pipelines de evaluación de respuestas, filtrado de datos sintéticos y sistemas de recompensa en entornos donde no hay GPU disponible.

El modelo base tiene 9.000 millones de parámetros (deducido del nombre y del tamaño del archivo), soporta únicamente inglés y lee como máximo 2.048 tokens por puntuación, incluyendo prompt, respuesta y formato de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 8 capas de atención completa y 24 capas de atención lineal (según la descripción de la conversión) |
| Parametros totales | 9B (según el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens por puntuación (prompt + respuesta + formato de chat) |
| Tipos de cuantizacion | Mixta: mayoritariamente int8 con cuantización de activaciones en tiempo de ejecución; proyecciones Q/K/V/O de las 8 capas de atención completa, `in_proj_a`/`in_proj_b` de las 24 capas de atención lineal y pesos finales de scoring en float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`Kreflux-Reward-9B_mixed_int8.tflite`, 9,40 GB) |

## Arquitectura y entrenamiento

La model card de esta conversión no detalla el entrenamiento del modelo original; solo indica que deriva de Kreflux-AI/Kreflux-Reward-9B en la revisión `7ef8e86f640721b499a3c8311caa0b9047b98c8d`. La arquitectura descrita corresponde a un transformer con atención híbrida: 8 capas de atención completa y 24 capas de atención lineal, con proyecciones `in_proj_a` e `in_proj_b` en estas últimas. El código de conversión se adaptó del decodificador Qwen3.5 de LiteRT Torch.

La conversión mantiene el tokenizador y la plantilla de chat del autor byte a byte, y utiliza únicamente operaciones nativas de LiteRT. Las matrices de pesos densas se ejecutan en int8 con cuantización de activaciones en tiempo de ejecución en CPU. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de respuestas candidatas para un mismo prompt (reward modeling), devolviendo un valor numérico por respuesta.
- Clasificación de texto en pipeline `text-classification`.
- Evaluación comparativa de respuestas generadas por otros modelos (útil para ranking y selección).
- Inferencia en CPU sin GPU, mediante LiteRT.
- Procesamiento de textos de hasta 2.048 tokens por puntuación (prompt, respuesta y formato de chat incluidos).
- No genera texto ni mantiene conversaciones multi-turno.
- No soporta tool calling ni razonamiento multi-paso por sí mismo.
- Solo inglés.

## Casos de uso

- Filtrado de datos sintéticos: puntuar pares de respuestas generadas por un LLM y conservar la de mayor puntuación para construir datasets de instrucciones de calidad, ejecutando el scoring en CPU en servidores sin GPU.
- Evaluación de modelos en producción: comparar respuestas de distintos checkpoints o versiones de un asistente sobre el mismo conjunto de prompts y usar las puntuaciones como métrica de preferencia.
- Selección de mejor respuesta (best-of-N) en pipelines de generación: generar N candidatas con un modelo generador y elegir la de mayor puntuación con este reward model antes de devolverla al usuario.
- Sistemas de recompensa en RL offline: usar las puntuaciones como señal de recompensa para filtrar trayectorias o respuestas en procesos de ajuste posteriores.
- Control de calidad de documentación técnica: comparar versiones de una respuesta o explicación y detectar regresiones en claridad o corrección mediante diferencias de puntuación.
- Detección de respuestas de baja calidad en atención al cliente: puntuar borradores de respuesta antes de enviarlos y derivar a revisión humana los que queden por debajo de un umbral.
- Evaluación de instruction following en inglés: puntuar respuestas a instrucciones con restricciones de formato, teniendo en cuenta que el propio autor reporta 45,63 en la parte de Precise Instruction Following de RewardBench 2 para el modelo original.

## Benchmarks y rendimiento

La model card de la conversión reporta una evaluación propia sobre 60 pares del split filtrado de RewardBench (10 por cada uno de seis subconjuntos, cuatro de ellos de LLMBar), con respuestas de hasta 96 tokens:

| Modelo | Pares donde la respuesta marcada como mejor obtuvo mayor puntuación |
|---|---|
| Original en PyTorch (bf16, Linux) | 50 / 60 |
| Este archivo, Linux x86-64 | 51 / 60 |
| Este archivo, Apple M4 Max | 50 / 60 |

Correlación de Pearson entre las puntuaciones de este archivo y las del original: 0,997 en Linux y 0,996 en Apple M4 Max. Diferencia máxima para una misma respuesta: 2,1 en Linux y 2,8 en Mac. En 13 textos largos (692 a 2.048 tokens), todas las puntuaciones quedaron a menos de 0,8 del original en Linux y a menos de 1,0 en Mac.

Ejemplo incluido en la model card (prompt: "How can I return a sorted copy of a Python list?"):

| Respuesta | Este archivo, Linux x86-64 | Este archivo, Apple M4 Max | Original en PyTorch (bf16, Linux) |
|---|---:|---:|---:|
| Call values.sort() in place. | aprox. -10,5 | aprox. -11,4 | -10,6 |
| Call sorted(values) to return a new sorted list. | aprox. 0,9 | aprox. 0,7 | 1,3 |

El autor indica que el modelo original tiene resultados publicados en RewardBench 2 (1.865 preguntas) en su propia model card, pero ese benchmark no se ejecutó con este archivo.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Memoria de proceso pico (RSS) de 17,5 GB en Linux.
- GPU recomendadas: no se requiere GPU; el archivo está diseñado para CPU.
- Cabe en GPU de consumo: no aplica (ejecución en CPU); el archivo pesa 9,40 GB y no se ha probado en teléfonos.
- Opciones de despliegue: LiteRT (script `score.py` incluido en el repositorio), con Python 3.12 y `huggingface_hub` para la descarga. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la velocidad sigue en ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| litert-community/Kreflux-Reward-9B | 9B | 2.048 tokens por puntuación | TFLite (int8 mixto) | Apache-2.0 | Conversión CPU, evaluación propia de 60 pares |
| Kreflux-AI/Kreflux-Reward-9B (original) | 9B | No disponible en la información proporcionada | PyTorch (bf16) | Apache-2.0 | Modelo base; resultados en RewardBench 2 en su card |
| Otros reward models de 7-9B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Puntuaciones distintas entre máquinas: hasta 2,5 puntos de diferencia para la misma respuesta entre Mac y Linux, y preferencia distinta en 1 de 60 pares. Puntuar todas las respuestas comparadas en la misma máquina y no fiarse de diferencias pequeñas.
- Texto largo: solo se puntúan los últimos 2.048 tokens del texto formateado; una respuesta larga puede desplazar el prompt y el inicio de la propia respuesta. El script avisa cuando recorta.
- Reglas estrictas de formato: el autor reporta 45,63 en Precise Instruction Following de RewardBench 2 para el original; conviene verificar manualmente reglas como "no usar comas".
- Etiquetas en el texto: si una respuesta contiene la etiqueta de cierre think, la plantilla de chat del autor trata el texto anterior como razonamiento y no como respuesta. Un prompt envuelto en `<tool_response>` y `</tool_response>` provoca un error.
- Teléfonos: no probado; el archivo pesa 9,40 GB.
- Evaluación limitada: los 60 pares usados son pocos para afirmar que el archivo iguala al original en general; dos de esos pares se usaron para decidir qué pesos quedan en float.
- Idioma: solo inglés; no hay soporte multilingüe.
- Licencia: Apache-2.0, sin restricciones conocidas para uso comercial, pero se recomienda revisar el LICENSE y NOTICE del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Kreflux-Reward-9B
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Archivo TFLite: https://huggingface.co/litert-community/Kreflux-Reward-9B/blob/main/Kreflux-Reward-9B_mixed_int8.tflite
- Script de puntuación: https://huggingface.co/litert-community/Kreflux-Reward-9B/blob/main/score.py
- LiteRT: https://github.com/google-ai-edge/LiteRT
- LiteRT Torch (código de conversión adaptado): https://github.com/google-ai-edge/litert-torch/tree/ad9a5ae586ae779ddd4e3296b3c9eabb4ba259bf/litert_torch/generative/export_hf/model_ext/qwen3_5
- Dataset RewardBench: https://huggingface.co/datasets/allenai/reward-bench
