# Maxkuo/Qwen3-ASR-0.6B-EchoDraft

## Resumen
EchoDraft es un modelo borrador (draft model) de 21,07 millones de parámetros diseñado específicamente para acelerar la decodificación de Qwen/Qwen3-ASR-0.6B mediante decodificación especulativa. Lo desarrolla Maxkuo y no es un modelo de reconocimiento de voz: no puede transcribir por sí solo y depende del modelo base Qwen3-ASR-0.6B (en pesos oficiales o en su versión MLX 8-bit).

Su función es predecir los siguientes tokens durante la generación; Qwen3-ASR los verifica en una sola pasada y conserva únicamente sus propios tokens, por lo que la salida final la decide siempre el modelo base. El checkpoint se publica con licencia CC-BY-SA-4.0, soporta chino y inglés, y ofrece pesos en formato safetensors utilizable tanto en PyTorch como en MLX. Es relevante para quienes despliegan ASR de Qwen3-ASR-0.6B en producción y buscan ganancias de velocidad en la fase de decodificación sin cambiar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque único sin self-attention (draft model para decodificación especulativa); atiende a estados de audio y estado recurrente propio |
| Parametros totales | 21.071.066 (21,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precisión estándar; compatible con el base en bfloat16/8-bit MLX) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (librería pytorch; ejecutable también en MLX) |

## Arquitectura y entrenamiento
EchoDraft es un bloque singular de 21,0 M de parámetros sin self-attention ni caché que crece durante la decodificación. En Qwen3-ASR-0.6B el audio forma parte de la entrada del decoder y atraviesa todas sus capas; el borrador atiende a los estados que la capa 21 de 28 produce en las posiciones de audio. Estos estados están disponibles gratuitamente porque Qwen los calcula de todos modos y, con los mismos datos y épocas, rindieron un 17 % más de tokens por ronda con 5 predicciones y un 25 % más con 8. Para cada predicción, el bloque combina el token anterior con un estado que arrastra de la predicción previa, atiende a los estados de audio y aplica una capa feed-forward. El estado arrastrado parte del hidden state final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse. Las predicciones se puntúan con la matriz de embeddings del propio Qwen sobre unos 95.000 tokens (caracteres chinos, palabras inglesas y todo lo presente en las transcripciones de entrenamiento).

El entrenamiento mantuvo Qwen congelado; el borrador aprendió a predecir lo que el propio Qwen escribe, sin usar transcripciones humanas. Se emplearon 223 horas de audio en inglés y mandarín procedentes de nueve corpus públicos, con 127.948 segmentos (1.185 en holdout) durante 10 épocas. El dataset, las salidas de Qwen y la licencia de cada corpus están en Maxkuo/Qwen3-ASR-draft-train.

## Capacidades
- Predicción de tokens para decodificación especulativa sobre Qwen3-ASR-0.6B (no transcripción autónoma).
- Atención a estados intermedios de audio del modelo base (capa 21) mediante un estado recurrente normalizado.
- Puntuación de predicciones con la matriz de embeddings de Qwen sobre ~95.000 tokens.
- Funcionamiento en PyTorch (NVIDIA, bfloat16 con CUDA Graphs) y en MLX (Apple Silicon, Qwen en 8-bit).
- Compatibilidad con el paquete qwen3-asr-draft (v0.2.0 o posterior) y su script de ejemplo `decode_chunk`.
- Soporte multilingüe limitado a chino e inglés.
- No es un `assistant_model` directo para transformers ni vLLM.

## Casos de uso
- Transcripción en tiempo real en Apple Silicon: desplegar Qwen3-ASR-0.6B en MLX 8-bit con este borrador y 5 predicciones por ronda ofrece ~1,9x de velocidad de decodificación en M5, útil en dictado o subtitulado interactivo.
- Servidores ASR con GPU de gama media: en una RTX 3060 Ti con PyTorch bfloat16 y CUDA Graphs, el borrador aporta ~2,5x de aceleración en decodificación, permitiendo atender más segmentos por segundo sin escalar hardware.
- Procesamiento por lotes de reuniones en mandarín e inglés: los conjuntos AliMeeting y AMI muestran 3,4-3,5 tokens por ronda con 5 predicciones, adecuado para pipelines offline de transcripción de many-to-many con puntuación y diarización posterior.
- Integración en pipelines de reconocimiento de voz bajo demanda: como el borrador no altera los pesos ni la lógica de aceptación de Qwen, se puede activar o desactivar dinámicamente según la carga del sistema.
- Evaluación de calidad de ASR en entornos de investigación: permite comparar la salida con y sin borrador (el CLI decodifica el archivo dos veces e informa segmentos idénticos), midiendo el impacto de la verificación especulativa.
- Subtitulado de vídeo corto en mandarín/inglés: con 8 predicciones por ronda se alcanzan 4,73 tokens por ronda de media, reduciendo el tiempo de generación de transcripciones temporizadas.
- Prototipado en local con `qwen3-asr-draft try audio.wav --model Qwen/Qwen3-ASR-0.6B --draft qwen-draft`: permite validar la ganancia de velocidad antes de adoptar el borrador en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No obstante, la model card proporciona métricas de eficiencia (tokens por ronda y velocidad):

| Conjunto de prueba | 1 pred. | 2 pred. | 3 pred. | 5 pred. | 8 pred. |
|---|---|---|---|---|---|
| LibriSpeech test-clean (inglés, leído) | 1,91 | 2,72 | 3,47 | 4,75 | 6,30 |
| LibriSpeech test-other (inglés, leído) | 1,88 | 2,64 | 3,30 | 4,42 | 5,62 |
| AISHELL-1 test (mandarín, leído) | 1,82 | 2,49 | 3,04 | 3,92 | 4,63 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,39 | 2,86 | 3,49 | 4,04 |
| AISHELL-4 test (reunión en mandarín) | 1,77 | 2,35 | 2,79 | 3,39 | 3,87 |
| AMI (reuniones en inglés) | 1,76 | 2,34 | 2,78 | 3,39 | 3,92 |
| **Media** | 1,82 | 2,49 | 3,04 | 3,90 | 4,73 |

| Conjunto de prueba | Apple M5 | RTX 3060 Ti |
|---|---|---|
| LibriSpeech test-clean | 2,34x | 3,13x |
| LibriSpeech test-other | 2,07x | 2,80x |
| AISHELL-1 test | 1,96x | 2,57x |
| AliMeeting | 1,70x | 2,26x |
| AISHELL-4 test | 1,67x | 2,26x |
| AMI | 1,59x | 2,18x |
| **Media** | 1,89x | 2,53x |

Aceleración con 5 predicciones por ronda, un segmento cada vez, 40 segmentos por conjunto, cada uno medido tres veces. M5 usa MLX con Qwen en 8-bit; RTX 3060 Ti usa PyTorch con CUDA Graphs en bfloat16.

## Requisitos de hardware
- El borrador ocupa 21,07 M de parámetros (tamaño de repo 0,0 GB), por lo que su huella de VRAM es marginal; el requisito dominante es el del modelo base Qwen3-ASR-0.6B.
- GPU recomendadas para el modelo base: NVIDIA RTX 3060 Ti (métricas oficiales, 2,53x de media) y Apple M5 con MLX (1,89x de media); no hay datos publicados para A100/H100.
- Cabe en GPU consumidora: la aceleración está medida en una RTX 3060 Ti y en Apple M5 (Apple Silicon).
- Opciones de despliegue: paquete `qwen3-asr-draft` (PyTorch + CUDA Graphs) y ejemplos MLX; no es compatible como `assistant_model` de transformers ni vLLM.
- Latencia y throughput: se reporta la aceleración de la fase de decodificación (no incluye encoder de audio ni prompt, cuyos tiempos no cambian); con varios segmentos decodificados a la vez la ganancia es menor.
- Diferencia de salida: 3 de 240 segmentos difirieron de la decodificación sin borrador en M5; 23 de 240 en RTX 3060 Ti, por redondeo al verificar varios tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Límite / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EchoDraft para Qwen3-ASR-0.6B | 21,0 M | no disponible | 3,90 t/ronda (5 pred.); 2,53x en RTX 3060 Ti | CC-BY-SA-4.0 | Hugging Face (PyTorch/MLX) |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos base Qwen3-ASR-0.6B sin borrador | no disponible | no disponible | 1 token por ronda (línea base) | no disponible en la información | Hugging Face |

No se dispone de datos de otros draft models genéricos comparables en la información proporcionada.

## Limitaciones y advertencias
- No es un modelo de reconocimiento de voz autónomo: no puede transcribir por sí solo.
- Solo funciona con Qwen/Qwen3-ASR-0.6B o su versión 8-bit MLX (Maxkuo/Qwen3-ASR-0.6B-mlx-q8).
- No es un `assistant_model` reemplazable directamente en transformers ni en vLLM.
- La salida puede diferir ligeramente de la decodificación sin borrador (redondeo al verificar varios tokens); se documentan 3/240 segmentos en M5 y 23/240 en RTX 3060 Ti.
- La ganancia es solo de decodificación: el encoder de audio y el prompt mantienen su tiempo, y con varios segmentos en paralelo la aceleración se reduce.
- Idiomas limitados a chino e inglés; no se mencionan más.
- Licencia CC-BY-SA-4.0 del borrador; para el uso comercial del modelo base hay que consultar las condiciones de Qwen/Qwen3-ASR-0.6B, no disponibles en esta información.
- Entrenado solo sobre salidas de Qwen, no sobre transcripciones humanas; su calidad está acotada por la del modelo base.
- No disponible: longitud de contexto, cuantizaciones propias y sesgos conocidos del borrador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión MLX 8-bit: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Variante zh-TW: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio de código: https://github.com/maxkuo-gc/qwen3-asr-draft
- Informe técnico: https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
