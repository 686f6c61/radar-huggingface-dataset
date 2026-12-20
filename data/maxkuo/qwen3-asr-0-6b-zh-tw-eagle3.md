# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3

## Resumen

`Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3` es un modelo borrador (*draft model*) para decodificación especulativa basado en la arquitectura EAGLE-3, desarrollado por Maxkuo como línea base reproducible del informe técnico EchoDraft sobre decodificación especulativa sin caché en reconocimiento automático del habla. No es un modelo de ASR autónomo: su única función es proponer tokens candidatos que el modelo base `Maxkuo/Qwen3-ASR-0.6B-zh-TW` verifica en una sola pasada, de modo que el modelo Qwen sigue decidiendo cada token final.

El modelo ocupa 23,07 millones de parámetros en float16 (23.105.536 según los metadatos del Hub) y se publica principalmente para que la comparativa del informe EchoDraft sea reproducible. Para uso práctico, el autor recomienda el borrador EchoDraft, más sencillo, sin autoatención ni caché creciente durante la decodificación. Se distribuye bajo licencia CC BY-SA 4.0 y depende estrictamente del modelo base Qwen3-ASR-0.6B-zh-TW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con una capa decodificadora y autoatención causal (EAGLE-3), que lee estados ocultos de las capas 2, 14 y 25 de Qwen3-ASR-0.6B-zh-TW |
| Parametros totales | 23.105.536 (23,07 M en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la atención cubre toda la secuencia, incluidas las posiciones de audio, con caché KV propia) |
| Tipos de cuantizacion | No disponible (pesos publicados en float16) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 (el modelo base Qwen3-ASR-0.6B es Apache 2.0) |
| Formato de pesos | safetensors (model.safetensors, 46.408.760 bytes, SHA-256 `e2bee9e6689123a8ffbfa52de45993938e0a6981b8e727bb18a46ccf7badb24b`) |

## Arquitectura y entrenamiento

El modelo sigue la estructura EAGLE-3 (arXiv:2503.01840). Los estados ocultos de Qwen tras las capas 2, 14 y 25 en una posición dada se concatenan y se proyectan de vuelta al ancho del modelo. Una única capa decodificadora con autoatención causal lee, en cada posición, el embedding del siguiente token junto con ese estado; su atención cubre toda la secuencia, incluidas las posiciones de audio, y el borrador mantiene su propia caché de clave/valor. Cada conjetura se puntúa con los embeddings de tokens del propio Qwen, restringidos a los 32.768 tokens que Qwen escribe con más frecuencia; la verificación final utiliza el vocabulario completo.

El entrenamiento empleó el mismo audio, transcripciones, vocabulario de borrador y ajustes de optimizador que el borrador EchoDraft: transcripciones propias de Qwen sobre 98.245 segmentos (122,6 horas), AdamW con tasa de aprendizaje 3e-4, 10 épocas e inicialización aleatoria. El entrenamiento desenrolla 5 pasos con pesos 0,9^(j−1), donde el paso j usa la posición t+j; el artículo original de EAGLE-3 desenrolla más pasos, pero aquí se fijó en 5 para igualar el presupuesto de entrenamiento de ambos borradores. Las conjeturas forman una única cadena sin árbol de borrador. Este archivo corresponde a la semilla 0 de las tres semillas del informe.

## Capacidades

- Predicción de tokens candidatos para decodificación especulativa sobre Qwen3-ASR-0.6B-zh-TW (no genera transcripciones por sí solo).
- Propuesta de cadenas de hasta 5 conjeturas por ronda, verificadas en una sola pasada por el modelo base.
- Lectura de estados ocultos intermedios (capas 2, 14 y 25) del modelo Qwen.
- Puntuación de conjeturas limitada a un vocabulario reducido de 32.768 tokens.
- Soporte de idiomas chino e inglés, heredado del modelo base.
- No dispone de tool calling, capacidades de agente ni multimodalidad propia.

## Casos de uso

- Aceleración de transcripción en producción: el modelo se integra en el pipeline de decodificación especulativa de Qwen3-ASR-0.6B-zh-TW para reducir el número de pasadas del modelo grande por cada transcripción, manteniendo la calidad de salida controlada por Qwen.
- Reproducción de resultados de investigación: permite replicar la línea base EAGLE-3 del informe EchoDraft con los mismos datos de entrenamiento y presupuesto, útil para validar comparativas de decodificación especulativa.
- Evaluación comparativa de borradores: sirve como referencia frente al borrador EchoDraft en conjuntos como AliMeeting, AISHELL-4, Common Voice 19 y AMI para medir tokens por ronda.
- Transcripción de reuniones en mandarín e inglés: con el modelo base, el borrador acelera la decodificación de audio lejano (*far-field*) en escenarios de reunión multilingüe.
- Procesamiento por lotes de audio largo: el script `example.py` trocea archivos de más de 30 segundos en fragmentos de habla y decodifica cada uno con el borrador, adecuado para pipelines offline.
- Investigación en decodificación especulativa para ASR: base para experimentos sobre arquitecturas de borrador con autoatención frente a alternativas sin caché.

## Benchmarks y rendimiento

Tokens escritos por ronda de Qwen con 5 conjeturas por ronda, en modo offline y sobre todos los segmentos de cada conjunto de prueba, comparado con el borrador EchoDraft en los mismos segmentos:

| Conjunto de prueba | Este modelo | EchoDraft |
|---|---|---|
| Reuniones en mandarín, audio lejano (AliMeeting, 1.101 segmentos) | 3,47 | 3,38 |
| Reunión en mandarín (AISHELL-4 test, 211 segmentos) | 3,41 | 3,31 |
| Mandarín de Taiwán, lectura (Common Voice 19 test, 300 frases) | 3,99 | 3,81 |
| Reuniones en inglés (AMI, 913 frases) | 3,37 | 3,25 |

Casi toda la diferencia proviene de las conjeturas tardías de cada ronda, donde la autoatención puede mirar atrás hacia las conjeturas previas. La velocidad de decodificación, el coste por ronda y la comparación con EchoDraft se detallan en el informe técnico.

## Requisitos de hardware

- VRAM estimada para inferencia: el borrador pesa unos 46 MB en float16; la memoria dominante la determina el modelo base Qwen3-ASR-0.6B-zh-TW.
- GPU recomendadas: cualquier GPU con soporte para bfloat16 o float32; el ejemplo del autor se ejecuta en GPU en bfloat16.
- Cabe en GPU de consumo: sí, el borrador es de 23 M de parámetros; el modelo base de 0,6 B también cabe en tarjetas de consumo con VRAM suficiente.
- Opciones de despliegue: paquete `qwen3-asr-draft` instalado desde `git+https://github.com/maxkuo-gc/qwen3-asr-draft` con soporte opcional de VAD; no es un `assistant_model` directo para transformers ni vLLM.
- Latencia y throughput: no se publican cifras concretas en la información disponible; el script `example.py` imprime tiempos, tokens por ronda y número de fragmentos idénticos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tokens/ronda, AliMeeting) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-zh-TW-eagle3 (este) | 23,07 M | No disponible | 3,47 | CC BY-SA 4.0 | Hugging Face |
| EchoDraft draft model | No disponible | Sin caché creciente | 3,38 | CC BY-SA 4.0 | Hugging Face |
| Qwen3-ASR-0.6B-zh-TW (modelo base) | No disponible | No disponible | No aplica (modelo principal) | Apache 2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir audio por sí solo y solo funciona junto a Qwen3-ASR-0.6B-zh-TW.
- No es un `assistant_model` intercambiable en transformers ni vLLM; requiere el paquete `qwen3-asr-draft`.
- En bfloat16 sobre GPU, algunos fragmentos pueden diferir ligeramente respecto a la decodificación sin borrador, porque verificar varios tokens a la vez redondea de forma distinta; en float32 las salidas son idénticas.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartición bajo la misma licencia, relevante para uso comercial.
- La licencia deriva de que tres de los corpus de entrenamiento son CC BY-SA 4.0; el modelo base Qwen3-ASR-0.6B es Apache 2.0.
- El vocabulario de conjeturas está limitado a 32.768 tokens, aunque la verificación usa el vocabulario completo.
- Idiomas limitados a chino e inglés; no hay datos publicados sobre otros idiomas.
- El archivo corresponde a una única semilla (semilla 0) de las tres del informe.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft
- Informe técnico EchoDraft (PDF): https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-draft/blob/main/EchoDraft-report.pdf
- Artículo EAGLE-3: https://arxiv.org/abs/2503.01840
- Repositorio del paquete: https://github.com/maxkuo-gc/qwen3-asr-draft
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
