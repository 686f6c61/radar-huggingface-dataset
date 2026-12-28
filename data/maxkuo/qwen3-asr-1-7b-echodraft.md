# Maxkuo/Qwen3-ASR-1.7B-EchoDraft

## Resumen

EchoDraft para Qwen3-ASR-1.7B es un modelo borrador (draft model) de 71,3 millones de parámetros diseñado para acelerar la decodificación de [Qwen/Qwen3-ASR-1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B) mediante decodificación especulativa. Lo publica el usuario Maxkuo y no es un modelo de reconocimiento de voz autónomo: propone los siguientes tokens, Qwen3-ASR los verifica en una sola pasada y solo se conservan los aciertos, de modo que el modelo base sigue decidiendo cada token.

Su relevancia reside en la eficiencia: la decodificación es 2,1 veces más rápida en un Apple M5 (MLX, Qwen en 8 bits, 5 predicciones) y 2,6 veces en una NVIDIA RTX 3060 Ti, con 3,99 tokens por ronda de media con 5 predicciones y 4,90 con 8. La arquitectura es un único bloque sin self-attention ni caché creciente, y los mismos pesos funcionan en PyTorch y en MLX. Está orientado exclusivamente a inglés y mandarín, y se publica bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque único sin self-attention ni caché creciente; atiende a estados del decodificador de Qwen3-ASR en las posiciones de audio |
| Parametros totales | 71,3 M (71.406.666 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados para el borrador; el modelo base puede usarse en bfloat16 (PyTorch/CUDA) o en 8 bits (MLX) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería pytorch); compatible con MLX |

## Arquitectura y entrenamiento

En Qwen3-ASR el audio forma parte de la entrada del decodificador y atraviesa todas sus capas. El borrador atiende a los estados que deja la capa 21 de 28 en las posiciones de audio, que Qwen calcula de todos modos. Según la model card, con los mismos datos y épocas de entrenamiento esta elección aporta un 11 % más de tokens por ronda con 5 predicciones y un 17 % más con 8, respecto a usar la salida del codificador de audio.

Para cada predicción, el bloque combina el token anterior con un estado arrastrado desde la predicción previa, atiende a esos estados de audio y aplica una capa feed-forward. El estado arrastrado parte del hidden state final de Qwen y de las salidas de las capas 7, 14 y 21, y se normaliza antes de pasarlo para mantener precisión en predicciones posteriores. Las predicciones se puntúan con la matriz de embeddings de Qwen sobre unos 95.000 tokens: caracteres chinos, palabras inglesas y todo lo presente en las transcripciones de entrenamiento.

El entrenamiento mantuvo Qwen congelado y el borrador aprendió a predecir lo que el propio Qwen genera, sin transcripciones humanas. Los datos son 223 horas de inglés y mandarín procedentes de nueve corpus públicos (127.948 segmentos), de los que 1.185 se reservaron para validación y el resto se usó durante 10 épocas. El dataset y las licencias de cada corpus están en Maxkuo/Qwen3-ASR-draft-train.

## Capacidades

- Predicción especulativa de tokens para acelerar la decodificación de Qwen3-ASR-1.7B (no transcripción autónoma).
- Compatible con Qwen3-ASR-1.7B oficial en bfloat16 (PyTorch) y con su versión MLX de 8 bits.
- Mismos pesos ejecutables en PyTorch y MLX.
- Sin caché creciente durante la decodificación; un solo bloque de 71,3 M de parámetros.
- Cobertura de vocabulario de unos 95.000 tokens (caracteres chinos, palabras inglesas y tokens de las transcripciones de entrenamiento).
- Soporte de inglés y mandarín en reconocimiento de voz (heredado del modelo base).
- Disponible una variante afinada para mandarín de Taiwán (Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft).
- No es un `assistant_model` directo para transformers ni vLLM; requiere el repositorio qwen3-asr-draft (versión 0.2.0 o superior).

## Casos de uso

- Transcripción acelerada de audio en GPU de consumo: en una RTX 3060 Ti la decodificación es hasta 2,6 veces más rápida, útil para procesar lotes de archivos en un equipo doméstico o de pyme.
- Transcripción local en Apple Silicon: con MLX y Qwen en 8 bits se obtiene 2,1 veces más velocidad en un M5, adecuado para aplicaciones de escritorio de dictado o subtitulado sin nube.
- Subtitulado y transcripción de reuniones en mandarín e inglés: los conjuntos de reuniones (AliMeeting, AISHELL-4, AMI) muestran 3,5 tokens por ronda con 5 predicciones, lo que reduce el tiempo de decodificación en audios largos.
- Integración en pipelines de generación de actas: usar `decode_chunk` del repositorio para incorporar el borrador en un bucle de decodificación propio con detección de actividad de voz.
- Investigación en decodificación especulativa: el informe técnico y el dataset permiten reproducir experimentos sobre dónde debe atender el borrador en modelos de audio.
- Prototipado de ASR en streaming o por segmentos: la ausencia de caché creciente simplifica la gestión de memoria en el decodificador.
- Benchmarking y ajuste para otros idiomas o dominios: la receta de entrenamiento con Qwen congelado permite entrenar borradores específicos para nuevos modelos base similares.

## Benchmarks y rendimiento

Tokens por ronda medidos offline para este checkpoint:

| Conjunto de prueba | 1 predicción | 2 predicciones | 3 predicciones | 5 predicciones | 8 predicciones |
|---|---|---|---|---|---|
| LibriSpeech test-clean (inglés, lectura) | 1,90 | 2,72 | 3,48 | 4,78 | 6,38 |
| LibriSpeech test-other (inglés, lectura) | 1,88 | 2,64 | 3,33 | 4,49 | 5,75 |
| AISHELL-1 test (mandarín, lectura) | 1,82 | 2,50 | 3,08 | 4,00 | 4,83 |
| AliMeeting (reuniones, mandarín) | 1,78 | 2,42 | 2,92 | 3,62 | 4,28 |
| AISHELL-4 test (reunión, mandarín) | 1,76 | 2,38 | 2,83 | 3,50 | 4,05 |
| AMI (reuniones, inglés) | 1,77 | 2,38 | 2,85 | 3,54 | 4,13 |
| **Media** | 1,82 | 2,51 | 3,08 | 3,99 | 4,90 |

Aceleración con 5 predicciones por ronda, un segmento a la vez (40 segmentos por conjunto, cada uno cronometrado tres veces):

| Conjunto de prueba | Apple M5 | RTX 3060 Ti |
|---|---|---|
| LibriSpeech test-clean | 2,53x | 3,11x |
| LibriSpeech test-other | 2,38x | 2,91x |
| AISHELL-1 test | 2,12x | 2,62x |
| AliMeeting | 1,96x | 2,35x |
| AISHELL-4 test | 1,79x | 2,32x |
| AMI | 1,91x | 2,32x |
| **Media** | 2,12x | 2,60x |

No se han publicado resultados de benchmarks de precisión WER/CER en la información disponible; las métricas anteriores son de eficiencia de decodificación.

## Requisitos de hardware

- El borrador pesa 71,3 M de parámetros (repo de 0,1 GB), por lo que cabe holgadamente en cualquier GPU; la memoria dominante la determina Qwen3-ASR-1.7B.
- Configuración MLX: Apple M5 con Qwen en 8 bits, 5 predicciones, 2,12x de media.
- Configuración PyTorch: NVIDIA RTX 3060 Ti con CUDA Graphs en bfloat16, 5 predicciones, 2,60x de media.
- Opciones de despliegue: paquete `qwen3-asr-draft` (instalación vía pip con backend PyTorch automático y extras `vad`), script `examples/mlx_try.py` para MLX con `mlx-qwen3-asr`, o el bucle propio partiendo de `decode_chunk`.
- La aceleración cubre solo la decodificación; el codificador de audio y el prompt tardan lo mismo con o sin borrador.
- Con varios segmentos decodificados a la vez la ganancia es menor.
- No disponible como `assistant_model` de transformers ni vLLM.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de otros borradores o modelos comparables. Como referencia interna, esta ficha se relaciona exclusivamente con la variante Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft (mismo método, afinada para mandarín de Taiwán) y con el modelo base Qwen/Qwen3-ASR-1.7B, del que depende.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo y solo funciona con Qwen3-ASR-1.7B (pesos oficiales o su versión MLX 8 bits).
- La salida de texto puede diferir ligeramente de la decodificación sin borrador: 2 de 240 segmentos difirieron en el M5 y 12 en la RTX 3060 Ti.
- La ganancia es menor cuando se decodifican varios segmentos simultáneamente.
- Cobertura lingüística limitada a inglés y mandarín (y la variante zh-TW); no se reportan otros idiomas.
- Vocabulario de puntuación restringido a unos 95.000 tokens definidos por los datos de entrenamiento.
- Licencia CC BY-SA 4.0: permite uso comercial con atribución y obligación de compartir derivados bajo la misma licencia; conviene revisar el cumplimiento en productos propietarios.
- Descargas y likes en el Hub: 0 en el momento de la consulta; el proyecto es reciente y sin adopción comunitaria demostrable.
- Requiere el repositorio qwen3-asr-draft (versión 0.2.0 o superior); no es utilizable como `assistant_model` estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Versión MLX 8 bits del base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Variante zh-TW: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio: https://github.com/maxkuo-gc/qwen3-asr-draft
- Informe técnico (PDF): https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
