# Maxkuo/Qwen3-ASR-0.6B-EchoDraft

## Resumen

EchoDraft para Qwen3-ASR-0.6B es un modelo borrador (draft model) de 21,1 millones de parámetros desarrollado por Maxkuo para acelerar la decodificación del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B mediante decodificación especulativa. No es un modelo de ASR autónomo: propone los siguientes tokens y Qwen3-ASR los verifica en una sola pasada, conservando únicamente las propuestas aceptadas, de modo que la decisión final sobre cada token sigue recayendo en el modelo base.

El borrador emplea un único bloque sin self-attention y sin caché creciente durante la decodificación, con 21,0 M de parámetros y los mismos pesos ejecutables tanto en PyTorch como en MLX. Según la model card, consigue 3,90 tokens por ronda con 5 conjeturas y 4,73 con 8 (media de seis conjuntos de prueba en inglés y mandarín), frente a 1 sin modelo borrador, y una aceleración media de 1,89x en Apple M5 (MLX, Qwen en 8 bits) y 2,53x en NVIDIA RTX 3060 Ti (PyTorch, bfloat16).

Su relevancia radica en que reduce el coste de decodificación de un modelo ASR pequeño sin modificar el modelo base ni requerir transcripciones humanas en el entrenamiento: el borrador se entrenó para predecir la salida del propio Qwen3-ASR congelado sobre 223 horas de audio en inglés y mandarín.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque único sin self-attention ni caché creciente; atiende a estados de audio de la capa 21 de 28 del decodificador de Qwen3-ASR |
| Parametros totales | 21.071.066 (metadatos del Hub); 21,0 M según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el borrador opera por ronda de conjeturas sobre el contexto del decodificador de Qwen3-ASR) |
| Tipos de cuantizacion | No disponible para el borrador; el modelo base Qwen3-ASR-0.6B dispone de versión MLX en 8 bits |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PyTorch y safetensors (ejecutable también en MLX) |

## Arquitectura y entrenamiento

En Qwen3-ASR el audio forma parte de la entrada del decodificador y atraviesa todas sus capas. El borrador EchoDraft atiende a los estados que la capa 21 de 28 deja en las posiciones de audio, que Qwen calcula de todos modos; según la model card, estos estados sirven mejor a un borrador pequeño que la salida del codificador de audio, con un 17 % más de tokens por ronda con 5 conjeturas y un 25 % más con 8 (medias de tres ejecuciones de entrenamiento). Para cada conjetura, el bloque combina el token anterior con un estado que arrastra desde la conjetura previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado parte del estado oculto final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de propagarse para mantener la precisión en conjeturas posteriores. Las conjeturas se puntúan con la matriz de embeddings del propio Qwen sobre unos 95.000 tokens: caracteres chinos, palabras inglesas y todo lo que aparece en las transcripciones de entrenamiento.

El entrenamiento mantuvo Qwen congelado y el borrador aprendió a predecir lo que el propio Qwen escribe, sin usar transcripciones humanas. Los datos son 223 horas de inglés y mandarín procedentes de nueve corpus públicos, con 127.948 segmentos (1.185 reservados como validación y el resto usado durante 10 épocas). El audio, las salidas de Qwen y la licencia de cada corpus están en el dataset Maxkuo/Qwen3-ASR-draft-train. No se indica en la información disponible el uso de RLHF o DPO.

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación de Qwen/Qwen3-ASR-0.6B (versión oficial o MLX en 8 bits).
- No transcribe por sí solo: requiere siempre el modelo base Qwen3-ASR-0.6B.
- Verificación en una sola pasada por parte de Qwen3-ASR, que decide cada token final.
- Soporte de 1, 2, 3, 5 y 8 conjeturas por ronda, con métricas publicadas de tokens por ronda para cada configuración.
- Ejecución con los mismos pesos en PyTorch (CUDA, bfloat16 con CUDA Graphs) y en MLX (Apple Silicon, con Qwen en 8 bits).
- Compatible con audio en inglés y mandarín, tanto habla leída como reuniones.
- Incluye VAD opcional en el paquete de instalación (`qwen3-asr-draft[vad]`).
- No es un `assistant_model` directo para transformers ni vLLM.

## Casos de uso

- Transcripción acelerada de audio en inglés y mandarín en producción: usar el borrador junto a Qwen3-ASR-0.6B en el bucle de decodificación (`decode_chunk` del repositorio) para obtener hasta 2,53x de aceleración en decodificación en RTX 3060 Ti.
- Procesamiento por lotes de corpus de habla leída (LibriSpeech test-clean/test-other): con 5 conjeturas se alcanzan 4,75 y 4,42 tokens por ronda respectivamente, lo que reduce el tiempo de decodificación en tareas de transcripción masiva.
- Transcripción de reuniones (AliMeeting, AISHELL-4, AMI): el borrador mantiene entre 3,39 y 3,49 tokens por ronda con 5 conjeturas, útil para pipelines de actas automáticas donde la latencia de decodificación es el cuello de botella.
- Inferencia local en Apple Silicon: con MLX y Qwen en 8 bits se obtiene una aceleración media de 1,89x en Apple M5, adecuado para aplicaciones de escritorio de transcripción sin GPU dedicada.
- Evaluación comparativa de calidad de transcripción: el script `qwen3-asr-draft try` decodifica el audio dos veces (con y sin borrador) e imprime tiempo, tokens por ronda, número de fragmentos idénticos y texto, útil para validar que las diferencias textuales son aceptables antes de desplegar.
- Integración en servicios de ASR de bajo coste con GPU de gama media (RTX 3060 Ti): la ganancia de 2,18x a 3,13x por conjunto de prueba permite servir más segmentos por hora con el mismo hardware.
- Investigación en decodificación especulativa para modelos de audio-lenguaje: el informe técnico y el dataset asociado permiten reproducir y extender el método de selección de estados de audio (capa 21 de 28).

## Benchmarks y rendimiento

Tokens por ronda medidos offline sobre todos los segmentos de cada conjunto para este checkpoint:

| Conjunto de prueba | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| LibriSpeech test-clean (inglés, leído) | 1,91 | 2,72 | 3,47 | 4,75 | 6,30 |
| LibriSpeech test-other (inglés, leído) | 1,88 | 2,64 | 3,30 | 4,42 | 5,62 |
| AISHELL-1 test (mandarín, leído) | 1,82 | 2,49 | 3,04 | 3,92 | 4,63 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,39 | 2,86 | 3,49 | 4,04 |
| AISHELL-4 test (reunión en mandarín) | 1,77 | 2,35 | 2,79 | 3,39 | 3,87 |
| AMI (reuniones en inglés) | 1,76 | 2,34 | 2,78 | 3,39 | 3,92 |
| **Media** | 1,82 | 2,49 | 3,04 | 3,90 | 4,73 |

Aceleración de decodificación con 5 conjeturas por ronda, un segmento a la vez, 40 segmentos por conjunto, cada uno cronometrado tres veces; M5 con MLX y Qwen en 8 bits, RTX 3060 Ti con PyTorch y CUDA Graphs en bfloat16:

| Conjunto de prueba | Apple M5 | RTX 3060 Ti |
|---|---|---|
| LibriSpeech test-clean | 2,34x | 3,13x |
| LibriSpeech test-other | 2,07x | 2,80x |
| AISHELL-1 test | 1,96x | 2,57x |
| AliMeeting | 1,70x | 2,26x |
| AISHELL-4 test | 1,67x | 2,26x |
| AMI | 1,59x | 2,18x |
| **Media** | 1,89x | 2,53x |

No se han publicado resultados de benchmarks de precisión de transcripción (por ejemplo, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el borrador suma 21,0 M de parámetros, por lo que el coste adicional es pequeño frente al modelo base Qwen3-ASR-0.6B.
- Modelo base compatible: Qwen/Qwen3-ASR-0.6B en precisión completa o su versión MLX en 8 bits (Maxkuo/Qwen3-ASR-0.6B-mlx-q8).
- GPU testadas en la model card: NVIDIA RTX 3060 Ti (PyTorch, CUDA Graphs, bfloat16) y Apple M5 mediante MLX; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RTX 3060 Ti (según las pruebas publicadas) y en Apple Silicon de las series M.
- Opciones de despliegue: paquete `qwen3-asr-draft` desde GitHub con PyTorch/uv, script `examples/mlx_try.py` para MLX en Apple Silicon, y la función `decode_chunk` para integrar en un bucle propio. Requiere la versión 0.2.0 o superior del paquete. No es un `assistant_model` para transformers ni vLLM.
- Latencia y throughput: la aceleración cubre solo la decodificación; el codificador de audio y el prompt tardan lo mismo con y sin borrador. Con varios segmentos decodificados a la vez la ganancia es menor.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto/idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-EchoDraft | 21,1 M | Modelo borrador para decodificación especulativa | zh, en | CC-BY-SA-4.0 | Hugging Face, repo GitHub |
| Qwen/Qwen3-ASR-0.6B | ~0,6 B (no disponible el dato exacto) | Modelo ASR completo | zh, en; 28 capas de decodificador | No disponible en la información | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft | No disponible | Borrador para el fine-tune en mandarín de Taiwán | zh-TW | No disponible | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-mlx-q8 | No disponible | Modelo base Qwen3-ASR en MLX 8 bits | zh, en | No disponible | Hugging Face |

No se dispone de datos de benchmarks de precisión para comparar rendimiento entre estos modelos; la única comparación cuantitativa publicada es la aceleración y los tokens por ronda frente al uso de Qwen3-ASR-0.6B sin borrador (línea base de 1 token por ronda).

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-0.6B (pesos oficiales o MLX 8-bit).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el paquete `qwen3-asr-draft` (0.2.0 o superior) o el ejemplo MLX.
- El texto puede diferir ligeramente del decodificado sin borrador: al verificar varios tokens a la vez, dos opciones casi empatadas pueden intercambiarse. En las pruebas, 3 de 240 segmentos difirieron en M5 y 23 en RTX 3060 Ti.
- La aceleración publicada es de decodificación únicamente; el codificador de audio y el prompt no se aceleran, y con decodificación batcheada de varios segmentos a la vez la ganancia es menor.
- Soporte solo de chino e inglés; no hay datos sobre otros idiomas.
- El vocabulario puntuado cubre caracteres chinos, palabras inglesas y lo que aparece en las transcripciones de entrenamiento (unos 95.000 tokens), lo que limita la cobertura de términos fuera de ese dominio.
- Licencia CC-BY-SA-4.0: implica atribución y compartir derivados bajo la misma licencia, con posibles implicaciones para uso comercial.
- Los datos de entrenamiento provienen de nueve corpus públicos con licencias propias; el dataset Maxkuo/Qwen3-ASR-draft-train documenta la licencia de cada corpus.
- La model card no aporta datos de sesgos ni de precisión de transcripción ni requisitos de VRAM detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Versión MLX 8-bit del modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-mlx-q8
- Borrador para el fine-tune zh-TW: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio de código: https://github.com/maxkuo-gc/echodraft
- Informe técnico (PDF): https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
