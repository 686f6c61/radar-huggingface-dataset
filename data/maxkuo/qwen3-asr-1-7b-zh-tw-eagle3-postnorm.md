# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm

## Resumen

Este repositorio contiene un modelo borrador (draft model) basado en EAGLE-3 diseñado para acelerar la inferencia de `Maxkuo/Qwen3-ASR-1.7B-zh-TW`, un ajuste fino de Qwen3-ASR orientado a mandarín taiwanés. No es un modelo de reconocimiento automático del habla por sí mismo: funciona únicamente emparejado con ese modelo base mediante decodificación especulativa en vLLM. El borrador propone tokens candidatos que el modelo principal verifica en una sola pasada, conservando solo los que acepta.

El modelo incorpora una variante de EAGLE-3 en la que tanto el estado propagado entre predicciones como las tres capas de Qwen que lee están normalizados, según la referencia arXiv 2605.09992. El checkpoint de vLLM ocupa 531.970.856 bytes (unos 0,53 GB) e incluye las filas de salida de los tokens que puntúa.

Es relevante para desarrolladores que desplieguen ASR en producción con vLLM y necesiten reducir la latencia de decodificación sin cambiar el modelo de transcripción ni la calidad del resultado. El entrenamiento se realizó con Qwen congelado y sobre 223 horas de audio de nueve corpus públicos, usando las salidas del propio modelo en lugar de transcripciones humanas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-3 (transformer ligero con normalización del estado y de las tres capas leídas del modelo objetivo) |
| Parámetros totales | 71,3 M en el checkpoint de vLLM (el recuento del Hub no está verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo checkpoint safetensors para vLLM) |
| Idiomas soportados | zh (mandarín, con enfoque en mandarín taiwanés) y en |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 para el código y el modelo base Qwen3-ASR |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`); también carpeta `qwen3-asr-draft/` en el formato del código de entrenamiento |

## Arquitectura y entrenamiento

El modelo es un borrador EAGLE-3 que predice los siguientes tokens a partir del estado oculto del modelo objetivo. A diferencia del EAGLE-3 estándar, normaliza el estado que se pasa de una predicción a la siguiente y las tres capas de Qwen3-ASR que consume, lo que se describe en arXiv 2605.09992. El checkpoint de vLLM tiene 531.970.856 bytes, SHA-256 `d7dc8437590e4877292efc5f93633659246fc38ec550647b90bf1910265e2855`, e incluye las filas de salida necesarias para puntuar los tokens candidatos.

El entrenamiento se hizo con Qwen3-ASR congelado: el borrador aprende a predecir lo que el propio modelo escribe, sin transcripciones humanas. El conjunto de datos son 223 horas de mandarín taiwanés, mandarín continental e inglés procedentes de nueve corpus públicos, publicados junto a las salidas de Qwen y la licencia de cada corpus en `Maxkuo/Qwen3-ASR-zh-TW-draft-train`. Ninguno de los conjuntos de evaluación empleados en la tabla de rendimiento forma parte de los datos de entrenamiento.

## Capacidades

- Predicción especulativa de tokens para decodificación acelerada en vLLM con el método `eagle3`.
- Aceleración de la transcripción ASR del modelo `Qwen3-ASR-1.7B-zh-TW` en mandarín taiwanés, mandarín continental e inglés.
- Integración directa mediante `--speculative-config` en `vllm serve`, con parámetro configurable `num_speculative_tokens`.
- No realiza reconocimiento del habla de forma autónoma: necesita siempre el modelo objetivo Qwen3-ASR.
- No dispone de tool calling, razonamiento multi-paso, visión ni modo thinking.
- Capacidad multilingüe limitada al par zh/en heredado del modelo objetivo.
- Se recomienda usar la variante EchoDraft si el despliegue es en PyTorch o MLX en lugar de vLLM.

## Casos de uso

- Transcripción de audio en producción con requisito de latencia baja: desplegar Qwen3-ASR-1.7B-zh-TW en vLLM con este borrador como `speculative-config` permite multiplicar los tokens generados por ronda (hasta 4,96 en Common Voice 19 zh-TW con 8 tokens especulativos) manteniendo la decisión final de cada token en el modelo principal.
- Servicio de subtitulado en mandarín taiwanés: el borrador acelera la decodificación autoregresiva sobre audio leído de Common Voice y charlas del NTUML2021 con terminología en inglés sin cambiar la calidad de la transcripción.
- Procesado por lotes de reuniones y conferencias: con la ventana de contexto del modelo objetivo (no publicada para el borrador), se pueden transcribir audios largos en lotes y reducir el coste computacional al aceptar varias propuestas por pasada del modelo principal.
- Integración en pipelines de audio en tiempo real: con el modelo objetivo ya servido en vLLM, basta añadir la configuración especulativa para obtener ganancias de throughput sin reentrenar ni cuantizar el ASR.
- Evaluación de esquemas de decodificación especulativa: el borrador es útil como referencia para medir el impacto de la normalización de estado y de capas descrita en arXiv 2605.09992 frente a EAGLE-3 estándar.
- Soporte bilingüe mandarín-inglés: adecuado para entornos de Taiwan con mezcla de mandarín taiwanés y términos técnicos en inglés, como charlas universitarias o reuniones AMI.
- Aceleración de transcripción en centros de datos con GPUs de alta capacidad: con hasta 6,00 tokens por ronda en NTUML2021 y 6,17 en LibriSpeech test-clean con 8 tokens especulativos, se reduce el coste por minuto de audio transcrito.

## Benchmarks y rendimiento

Tokens generados por ronda con decodificación especulativa (medidos offline, con los audio embeddings pasados al borrador; sin borrador el valor es 1):

| Conjunto de prueba | 1 guess | 2 guesses | 3 guesses | 5 guesses | 8 guesses |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín taiwanés, lectura) | 1,83 | 2,51 | 3,12 | 3,90 | 4,96 |
| NTUML2021 test (mandarín taiwanés, clases con términos en inglés) | 1,88 | 2,65 | 3,41 | 4,51 | 6,00 |
| LibriSpeech test-clean (inglés, lectura) | 1,90 | 2,71 | 3,43 | 4,69 | 6,17 |
| LibriSpeech test-other (inglés, lectura) | 1,87 | 2,62 | 3,27 | 4,35 | 5,50 |
| AISHELL-1 test (mandarín, lectura) | 1,78 | 2,39 | 2,89 | 3,58 | 4,07 |
| AliMeeting (reuniones en mandarín) | 1,76 | 2,38 | 2,84 | 3,48 | 3,99 |
| AISHELL-4 test (reunión en mandarín) | 1,75 | 2,32 | 2,73 | 3,27 | 3,64 |
| AMI (reuniones en inglés) | 1,78 | 2,47 | 2,94 | 3,67 | 4,23 |

No se han publicado resultados de benchmarks de WER en la información disponible, ya que el borrador no es un modelo de transcripción por sí mismo.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,5 GB en safetensors (531.970.856 bytes) más el estado adicional de la decodificación especulativa; el modelo objetivo Qwen3-ASR-1.7B-zh-TW añade su propio consumo, no detallado en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está validado con vLLM 0.35.0rc1 y puede combinarse con GPUs consumer si el modelo objetivo cabe en ellas.
- Capacidad en GPU consumer: el borrador cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre, siempre que el modelo objetivo Qwen3-ASR-1.7B-zh-TW también quepa en la misma GPU (no se publica el requisito del modelo objetivo).
- Opciones de despliegue: vLLM (`vllm serve` con `--speculative-config '{"method": "eagle3", "model": "Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm", "num_speculative_tokens": 5}'`). Para PyTorch y MLX el autor recomienda usar la variante EchoDraft.
- Latencia y throughput estimados: no se publican tiempos absolutos; las ganancias medidas se expresan en tokens por ronda (hasta 4,96-6,17 con 8 tokens especulativos en los conjuntos con mejor aceptación).
- Advertencia de rendimiento: vLLM actualmente no pasa los audio embeddings al borrador, por lo que el rendimiento real en vLLM es inferior al de la tabla; vLLM PR #76282 añade ese soporte.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm | Borrador EAGLE-3 con normalización | 71,3 M (checkpoint vLLM) | No disponible | Hasta 6,17 tokens/ronda con 8 propuestas (offline) | CC BY-SA 4.0 |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft | Borrador EAGLE-3 para PyTorch/MLX | No disponible | No disponible | No disponible en la información | No disponible |
| EAGLE-3 estándar (arXiv 2503.01840) | Metodología de referencia | Depende del modelo base | No disponible | Referencia sin los cambios de normalización | No disponible |
| Qwen3-ASR-1.7B-zh-TW (modelo objetivo) | Modelo ASR completo | No disponible en la información | No disponible | Sin decodificación especulativa (1 token/ronda) | Apache 2.0 / CC BY-SA 4.0 según el autor |

## Limitaciones y advertencias

- No es un modelo de reconocimiento automático del habla: no puede transcribir audio por sí solo y solo funciona con `Qwen3-ASR-1.7B-zh-TW`.
- En vLLM actual no recibe los audio embeddings, lo que degrada las tasas de aceptación respecto a las cifras de la tabla; el soporte requiere el PR #76282 de vLLM.
- Validado solo con vLLM 0.35.0rc1; versiones distintas pueden no ser compatibles con la configuración de decodificación especulativa.
- Licencia CC BY-SA 4.0 en los pesos: impone atribución y compartición bajo la misma licencia, lo que hay que verificar antes de uso comercial en productos derivados. El código es Apache 2.0 y las filas de salida heredan la licencia Apache 2.0 de Qwen3-ASR.
- Al estar centrado en mandarín taiwanés, el rendimiento del modelo objetivo y la aceptación del borrador pueden variar en dominios de audio no representados (habla espontánea, ruido, acentos poco frecuentes); en AISHELL-4 y AliMeeting la aceptación baja a 3,64-3,99 tokens por ronda frente a 6,00-6,17 en conjuntos de lectura.
- El entrenamiento usó las salidas del modelo objetivo en lugar de transcripciones humanas, lo que puede reforzar los sesgos propios del modelo objetivo; no se han publicado análisis de sesgo ni de errores específicos.
- Riesgo de alucinación no evaluado en esta ficha: el borrador no decide los tokens, pero las propuestas aceptadas dependen de la distribución del modelo objetivo y no hay datos de evaluación cualitativa.
- El alcance del recuento de parámetros del Hub no está verificado; los datos de hardware y contexto del borrador no se publican.

## Enlaces

- Hugging Face (borrador): https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante para PyTorch/MLX: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper de la variante con normalización: https://arxiv.org/abs/2605.09992
- Código de entrenamiento (Apache 2.0): https://github.com/maxkuo-gc/qwen3-asr-draft
- PR de vLLM para soporte de audio embeddings: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
