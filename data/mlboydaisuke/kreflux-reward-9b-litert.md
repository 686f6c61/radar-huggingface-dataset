# mlboydaisuke/Kreflux-Reward-9B-LiteRT

## Resumen

Kreflux-Reward-9B-LiteRT es una conversión a LiteRT (TFLite) del modelo de recompensa Kreflux-Reward-9B de Kreflux-AI, publicada por el usuario mlboydaisuke. Se trata de un reward model de 9B parámetros que asigna una puntuación numérica a cada respuesta candidata para un mismo prompt: a mayor puntuación, mayor preferencia del modelo. No genera texto, solo clasifica y puntúa.

La versión LiteRT está pensada para ejecutarse en la CPU de un ordenador de escritorio, sin GPU, mediante un único fichero de 9,40 GB con la mayoría de matrices de pesos cuantizadas a int8 y unas pocas capas mantenidas en float32. El modelo lee como máximo 2.048 tokens por puntuación (prompt, respuesta y formato de chat incluidos) y solo soporta inglés.

Su relevancia práctica es que permite ejecutar localmente un reward model de 9B para evaluar respuestas, filtrar datos de entrenamiento o construir pipelines de RLHF/DPO sin depender de GPUs ni de APIs externas, a costa de una ventana de contexto corta y de cierta variabilidad numérica entre plataformas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con 8 capas de atención completa y 24 capas de atención lineal (según la conversión desde el decoder Qwen3.5 de LiteRT Torch) |
| Parametros totales | 9B (heredados del modelo base Kreflux-Reward-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens por puntuación (prompt + respuesta + formato de chat) |
| Tipos de cuantizacion | Mixta: int8 en la mayoría de matrices de pesos con cuantización de activaciones en tiempo de ejecución; float32 en proyecciones Q/K/V/O de las 8 capas de atención completa, en `in_proj_a`/`in_proj_b` de las 24 capas de atención lineal y en los pesos finales de scoring |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite / LiteRT (fichero único `Kreflux-Reward-9B_mixed_int8.tflite`, 9,40 GB) |

## Arquitectura y entrenamiento

El modelo base es un reward model de 9B parámetros derivado de una arquitectura tipo Qwen3.5, con un diseño híbrido que combina 8 capas de atención completa con 24 capas de atención lineal. La conversión a LiteRT se realizó desde la revisión `7ef8e86f640721b499a3c8311caa0b9047b98c8d` del modelo original, adaptando el código de exportación del decoder Qwen3.5 de LiteRT Torch. El fichero resultante utiliza únicamente operaciones nativas de LiteRT, y el tokenizador y la plantilla de chat son los del autor, byte a byte.

La cuantización es mixta: la mayor parte de las matrices de pesos están en int8 y las capas densas int8 se ejecutan con cuantización de activaciones en tiempo de ejecución en CPU. Se mantienen en float32 las proyecciones de query, key, value y output de las 8 capas de atención completa, las proyecciones pequeñas `in_proj_a` e `in_proj_b` de las 24 capas de atención lineal, y los pesos finales de scoring. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Puntuación de respuestas candidatas: dado un prompt y varias respuestas, devuelve un número por respuesta; las puntuaciones solo son comparables entre respuestas al mismo prompt.
- Clasificación de preferencias: útil para ranking y selección de respuestas.
- Procesamiento en CPU: el fichero está diseñado para ejecutarse en la CPU de un ordenador, sin GPU.
- Instrucciones en inglés: el modelo solo soporta inglés.
- No genera texto: es un modelo de scoring, no un modelo generativo.
- Ventana de 2.048 tokens: solo se puntúan los últimos 2.048 tokens del texto formateado, por lo que respuestas largas pueden desplazar el prompt y el inicio de la propia respuesta.
- Compatibilidad con la plantilla de chat del autor: si una respuesta contiene la etiqueta de cierre think, el texto anterior se trata como razonamiento y no como respuesta; un prompt envuelto en etiquetas `tool_response` provoca error.
- No verificado en móviles: el fichero de 9,40 GB no se ha probado en teléfonos.

## Casos de uso

- Evaluación local de respuestas de LLM: puntuar varias respuestas a un mismo prompt en la CPU de un equipo de escritorio para elegir la mejor sin depender de APIs externas ni GPUs.
- Filtrado de datasets de instrucciones: usar las puntuaciones para descartar respuestas de baja calidad en conjuntos de datos de entrenamiento o ajuste fino.
- Construcción de pares de preferencia para DPO/RLHF: generar pares (respuesta elegida, respuesta rechazada) a partir de las puntuaciones del modelo y usarlos para entrenar modelos de alineación.
- Sistemas de ranking en pipelines de generación: integrar el script `score.py` en un pipeline que genere N candidatos y seleccione el de mayor puntuación antes de devolverlo al usuario.
- Auditoría de calidad de asistentes conversacionales: puntuar respuestas de un asistente en producción sobre un conjunto de prompts de referencia para detectar regresiones.
- Investigación en alineación: experimentar con reward models de 9B en entornos sin GPU, comparando puntuaciones frente a la versión PyTorch en bf16.
- Prototipado de evaluación automática: validar respuestas cortas (hasta 96 tokens por respuesta en las pruebas publicadas) en tareas de instrucciones y razonamiento en inglés.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 60 pares del split filtrado de RewardBench (10 por cada uno de seis subconjuntos, cuatro de ellos de LLMBar), con pares cortos de hasta 96 tokens por respuesta:

| Modelo / plataforma | Pares donde la respuesta marcada obtuvo mayor puntuación |
|---|---|
| Original en PyTorch (bf16, Linux) | 50 / 60 |
| Este fichero, Linux x86-64 | 51 / 60 |
| Este fichero, Apple M4 Max | 50 / 60 |

Correlación de Pearson con el original sobre 120 respuestas y los cuatro ejemplos de la model card: 0,997 en Linux y 0,996 en Mac; diferencia máxima para una respuesta: 2,1 en Linux y 2,8 en Mac. En 13 textos largos de 692 a 2.048 tokens, todas las puntuaciones quedaron dentro de 0,8 del original en Linux y de 1,0 en Mac.

Ejemplo de puntuación publicado (prompt: "How can I return a sorted copy of a Python list?"):

| Respuesta | Este fichero, Linux x86-64 | Este fichero, Apple M4 Max | Original en PyTorch (bf16, Linux) |
|---|---:|---:|---:|
| Call values.sort() in place. | aprox. -10,5 | aprox. -11,4 | -10,6 |
| Call sorted(values) to return a new sorted list. | aprox. 0,9 | aprox. 0,7 | 1,3 |

El autor indica que el original obtiene 45,63 en la parte de Precise Instruction Following de RewardBench 2, su peor resultado en ese benchmark; RewardBench 2 (1.865 preguntas) no se ejecutó con este fichero LiteRT.

## Requisitos de hardware

- VRAM estimada: no aplica, el modelo está diseñado para ejecutarse en CPU; el fichero ocupa 9,40 GB en disco.
- Memoria RAM: pico de proceso (RSS) de 17,5 GB en Linux.
- GPU recomendadas: no son necesarias; el modelo no está pensado para GPU.
- Cabe en consumer GPU: no aplica (ejecución en CPU).
- Opciones de despliegue: LiteRT (librería `litert`) con el script `score.py` incluido en el repositorio; se instala con `pip install huggingface_hub`, `hf download` y `pip install -r requirements.txt`.
- Latencia y throughput: no disponibles; el autor indica que la velocidad se está ajustando.
- Requisitos de entorno: Python 3.12 (versión verificada); en Mac con Apple Silicon, Python arm64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kreflux-Reward-9B-LiteRT | 9B | 2.048 tokens | TFLite/LiteRT, CPU | Apache-2.0 | Hugging Face (mlboydaisuke) |
| Kreflux-Reward-9B (original) | 9B | No disponible | PyTorch (bf16) | Apache-2.0 | Hugging Face (Kreflux-AI) |
| Otros reward models de 9B | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable directo con datos en la información proporcionada es el modelo base en PyTorch bf16, que obtiene 50/60 en los 60 pares de prueba frente a 51/60 (Linux) y 50/60 (Mac) del fichero LiteRT. No se dispone de datos de otros reward models de la misma categoría.

## Limitaciones y advertencias

- Puntuaciones distintas según la plataforma: la misma respuesta puede obtener puntuaciones con diferencias de hasta 2,5 entre Mac y Linux, y los dos equipos prefirieron respuestas distintas en 1 de los 60 pares. Hay que puntuar todas las respuestas comparadas en el mismo equipo y no fiarse de diferencias pequeñas.
- Texto largo: solo se puntúan los últimos 2.048 tokens del texto formateado, por lo que una respuesta larga puede desplazar el prompt y el inicio de la propia respuesta; el script avisa cuando recorta.
- Reglas de formato estrictas: el modelo no verifica reglas como "no usar comas"; el original obtiene 45,63 en Precise Instruction Following de RewardBench 2, su peor apartado.
- Etiquetas en el texto: si una respuesta contiene la etiqueta de cierre think, la plantilla de chat del autor trata el texto anterior como razonamiento y no como respuesta; un prompt envuelto en etiquetas `tool_response` produce error.
- Teléfonos: no probado; el fichero es de 9,40 GB.
- Evaluación limitada: los 60 pares cortos son pocos para afirmar que el fichero es tan bueno como el original en general; dos de esos pares se usaron para elegir qué pesos quedan en float.
- Idioma: solo inglés.
- Licencia: Apache-2.0, igual que el original, sin restricciones adicionales conocidas para uso comercial.
- Sesgos: no se ha publicado información sobre sesgos del modelo base ni de esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/Kreflux-Reward-9B-LiteRT
- Modelo base: https://huggingface.co/Kreflux-AI/Kreflux-Reward-9B
- Fichero de pesos: https://huggingface.co/mlboydaisuke/Kreflux-Reward-9B-LiteRT/blob/main/Kreflux-Reward-9B_mixed_int8.tflite
- Script de puntuación: https://huggingface.co/mlboydaisuke/Kreflux-Reward-9B-LiteRT/blob/main/score.py
- Licencia: https://huggingface.co/mlboydaisuke/Kreflux-Reward-9B-LiteRT/blob/main/LICENSE
- LiteRT (Google AI Edge): https://github.com/google-ai-edge/LiteRT
- LiteRT Torch (código de exportación Qwen3.5): https://github.com/google-ai-edge/litert-torch/tree/ad9a5ae586ae779ddd4e3296b3c9eabb4ba259bf/litert_torch/generative/export_hf/model_ext/qwen3_5
- Dataset RewardBench: https://huggingface.co/datasets/allenai/reward-bench
