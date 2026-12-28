# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm

## Resumen
Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm es un modelo borrador (draft model) basado en EAGLE-3, desarrollado por el usuario Maxkuo, diseñado para acelerar la decodificación del modelo de reconocimiento automático del habla Maxkuo/Qwen3-ASR-0.6B-zh-TW mediante decodificación especulativa en vLLM. No es un modelo de ASR autónomo: predice los siguientes tokens y el modelo Qwen3-ASR subyacente los verifica en una sola pasada, conservando únicamente las predicciones aceptadas.

El modelo emplea la arquitectura EAGLE-3 con una variante que normaliza el estado transmitido entre predicciones consecutivas y las tres capas del modelo Qwen que lee, según se describe en el paper arXiv 2605.09992. El checkpoint de vLLM contiene 23,1 millones de parámetros y requiere un archivo safetensors de 241.181.408 bytes.

Su relevancia radica en que permite multiplicar el número de tokens generados por ronda de decodificación sin alterar la fidelidad de la transcripción: cada token final sigue siendo decidido por el modelo Qwen3-ASR, de modo que la aceleración no compromete la calidad de la salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model para decodificación especulativa) |
| Parametros totales | 23,1 M (checkpoint de vLLM) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 (código y filas de salida procedentes de Qwen3-ASR) |
| Formato de pesos | safetensors (checkpoint vLLM) y formato del código de entrenamiento en `qwen3-asr-draft/` |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura EAGLE-3, un enfoque de decodificación especulativa en el que un modelo borrador ligero predice varios tokens que el modelo principal verifica en paralelo. En esta variante «postnorm» se normalizan tanto el estado que se propaga entre predicciones sucesivas como las tres capas del modelo Qwen3-ASR que el borrador lee, una modificación descrita en arXiv 2605.09992.

Durante el entrenamiento el modelo Qwen3-ASR permaneció congelado: el borrador aprendió a predecir exactamente lo que Qwen3-ASR genera, por lo que no se emplearon transcripciones humanas. El conjunto de entrenamiento comprende 223 horas de audio procedente de nueve corpus públicos, con taiwanés mandarín, mandarín continental e inglés, disponible en Maxkuo/Qwen3-ASR-zh-TW-draft-train junto con las salidas de Qwen3-ASR y las licencias de cada corpus. Ninguno de los conjuntos de prueba forma parte de los datos de entrenamiento.

## Capacidades
- Predicción especulativa de tokens para el modelo Maxkuo/Qwen3-ASR-0.6B-zh-TW exclusivamente; no funciona con otros modelos.
- Integración directa con vLLM mediante configuración de decodificación especulativa EAGLE-3.
- Aceleración de la generación de transcripciones en zh y en.
- Soporte de múltiples configuraciones de `num_speculative_tokens` (evaluado hasta 8).
- No es un modelo de ASR autónomo: no transcribe audio por sí mismo y no acepta embeddings de audio en el flujo actual de vLLM.

## Casos de uso
- Transcripción de audio en producción a través de vLLM: se sirve Maxkuo/Qwen3-ASR-0.6B-zh-TW con `--speculative-config` apuntando a este borrador para reducir el coste por token generado sin cambiar el resultado final.
- Servicios de subtitulado o diarización con mandarín de Taiwán: el modelo acelera la decodificación en tareas de lectura y lecturas con términos en inglés (NTUML2021, entre 3,34 y 5,70 tokens por ronda según el número de predicciones).
- Procesamiento por lotes de grandes volúmenes de audio archivado: incrementar los tokens aceptados por paso (hasta 6,25 en LibriSpeech test-clean con 8 predicciones) reduce el tiempo total de transcripción.
- Evaluación de pipelines de ASR: permite medir la tasa de aceptación (tokens por ronda) sobre distintos corpus para decidir si compensa desplegar la decodificación especulativa.
- Portabilidad con EchoDraft: cuando se necesita usar PyTorch o MLX en lugar de vLLM, el autor publica una variante equivalente en Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft.
- Investigación sobre EAGLE-3 con normalización posterior: el modelo sirve como referencia reproducible de la técnica descrita en arXiv 2605.09992 aplicada a ASR multilingüe.

## Benchmarks y rendimiento
Número de tokens generados por ronda de decodificación (medido offline con embeddings de audio; sin modelo borrador el valor sería 1):

| Conjunto de test | 1 predicción | 2 predicciones | 3 predicciones | 5 predicciones | 8 predicciones |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín de Taiwán, lectura) | 1,83 | 2,52 | 3,12 | 4,02 | 5,04 |
| NTUML2021 test (clases en mandarín de Taiwán con términos en inglés) | 1,87 | 2,61 | 3,34 | 4,40 | 5,70 |
| LibriSpeech test-clean (inglés, lectura) | 1,90 | 2,72 | 3,47 | 4,74 | 6,25 |
| LibriSpeech test-other (inglés, lectura) | 1,87 | 2,62 | 3,30 | 4,36 | 5,53 |
| AISHELL-1 test (mandarín, lectura) | 1,80 | 2,46 | 3,00 | 3,79 | 4,42 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,39 | 2,84 | 3,47 | 4,00 |
| AISHELL-4 test (reunión en mandarín) | 1,77 | 2,36 | 2,80 | 3,41 | 3,84 |
| AMI (reuniones en inglés) | 1,77 | 2,41 | 2,88 | 3,51 | 4,03 |

## Requisitos de hardware
- El checkpoint de vLLM ocupa aproximadamente 0,3 GB en disco (241.181.408 bytes solo en `model.safetensors`); la VRAM necesaria es la del modelo principal Qwen3-ASR-0.6B-zh-TW más un margen adicional pequeño para el borrador.
- La información proporcionada no incluye GPU concretas recomendadas ni requisitos de VRAM detallados; el modelo es lo bastante pequeño para añadirse a cualquier despliegue existente del modelo base.
- Opciones de despliegue: vLLM (probado con vLLM 0.35.0rc1), mediante `--speculative-config '{"method": "eagle3", "model": "Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm", "num_speculative_tokens": 5}'`. Para PyTorch/MLX se recomienda la variante EchoDraft.
- Latencia y throughput: no se publican métricas de latencia o throughput en segundos; el rendimiento se caracteriza en tokens por ronda (hasta 6,25 en LibriSpeech test-clean con 8 predicciones).
- En vLLM 0.35.0rc1 los embeddings de audio no se pasan al borrador EAGLE-3, por lo que la tasa real de aceptación es inferior a la tabla anterior; la PR #76282 de vLLM añade ese soporte.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm | Borrador EAGLE-3 | 23,1 M | Solo con Qwen3-ASR-0.6B-zh-TW en vLLM | CC BY-SA 4.0 | Hugging Face |
| Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft | Borrador alternativo | no disponible | con Qwen3-ASR-0.6B-zh-TW en PyTorch/MLX | no disponible | Hugging Face |

No se proporcionan otros modelos EAGLE-3 comparables en la información disponible.

## Limitaciones y advertencias
- No es un modelo de reconocimiento del habla: no puede transcribir audio por sí mismo ni sustituir a Qwen3-ASR-0.6B-zh-TW.
- Solo funciona con el modelo base Maxkuo/Qwen3-ASR-0.6B-zh-TW; con cualquier otro modelo Qwen3-ASR los resultados no son válidos.
- En vLLM 0.35.0rc1 los embeddings de audio no llegan al borrador, por lo que las cifras de la tabla no se reproducen directamente; se requiere una versión de vLLM con la PR #76282.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir igual sobre los pesos derivados; el código está bajo Apache 2.0 y las filas de salida proceden del modelo Qwen3-ASR (Apache 2.0).
- No hay datos de benchmarks en tarea de transcripción (por ejemplo, WER) porque el modelo no produce transcripciones propias; las métricas se limitan a la tasa de aceptación de tokens.
- Sesgos y alucinaciones: no se documentan de forma específica; al heredar las predicciones del modelo base, su comportamiento sigue el de este.
- El modelo es reciente (fecha de creación 2026-12-28), sin descargas ni valoraciones, por lo que su validación en producción es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Variante EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Repositorio de código: https://github.com/maxkuo-gc/qwen3-asr-draft
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper de la variante con normalización: https://arxiv.org/abs/2605.09992
- PR de vLLM con soporte de embeddings de audio: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
