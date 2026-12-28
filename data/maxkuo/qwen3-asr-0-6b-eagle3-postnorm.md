# Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm

## Resumen
Qwen3-ASR-0.6B-eagle3-postnorm es un modelo borrador (draft model) basado en la arquitectura EAGLE-3, desarrollado por Maxkuo, que se utiliza junto a Qwen/Qwen3-ASR-0.6B para acelerar la decodificación mediante decodificación especulativa en vLLM. No es un modelo de reconocimiento automático del habla (ASR) independiente: genera conjeturas sobre los siguientes tokens que el modelo oficial Qwen3-ASR-0.6B verifica y acepta o rechaza en una sola pasada, manteniendo intacta la salida final del modelo base.

El modelo está entrenado específicamente para predecir lo que Qwen3-ASR-0.6B escribe, congelando el modelo base durante el entrenamiento. Se trata del "baseline EAGLE-3 + post-norm" del informe técnico EchoDraft, que normaliza el estado que se pasa entre conjeturas y las tres capas de Qwen que lee el borrador. El checkpoint de vLLM tiene 23,1 M de parámetros (241.872.224 bytes), y su repo ocupa 0,3 GB.

Su relevancia radica en que permite reducir la latencia de inferencia del modelo ASR sin alterar su precisión, siempre que se utilice con vLLM y con el modelo base oficial en la revisión `5eb14417`. Está pensado para entornos de producción con requisitos de latencia ajustados en transcripción en inglés y chino mandarín.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 (draft model con post-norm) para decodificación especulativa; transformer |
| Parametros totales | 23,1 M (checkpoint de vLLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh, en |
| Licencia | CC BY-SA 4.0 (pesos); filas de salida derivadas de Qwen3-ASR bajo Apache 2.0 |
| Formato de pesos | safetensors (checkpoint vLLM); directorio `qwen3-asr-draft/` en formato del código de entrenamiento |

## Arquitectura y entrenamiento
El modelo es un borrador EAGLE-3 (arXiv 2503.01840) diseñado para decodificación especulativa sobre Qwen/Qwen3-ASR-0.6B. En cada ronda propone varios tokens candidatos; el modelo base verifica todos en una sola pasada y solo se conservan los que Qwen acepta. Esta variante incorpora la modificación "post-norm" del informe EchoDraft (arXiv 2605.09992), que normaliza tanto el estado transmitido entre conjeturas como las tres capas de Qwen que el borrador lee.

Durante el entrenamiento, Qwen3-ASR-0.6B permaneció congelado y el borrador aprendió a predecir las salidas que produce Qwen, por lo que no se emplearon transcripciones humanas. Los datos consisten en 223 horas de audio en inglés y chino mandarín procedente de nueve corpus públicos, con 127.948 segmentos, de los cuales 1.185 se reservaron como validación y el resto se usó durante 10 épocas. Los conjuntos de test no están incluidos en los datos de entrenamiento. La revisión objetivo del modelo base es `Qwen/Qwen3-ASR-0.6B` en `5eb14417`.

## Capacidades
- Generación de conjeturas de tokens para acelerar la decodificación especulativa de Qwen3-ASR-0.6B en vLLM.
- Verificación inalterada de la salida: cada token final lo decide Qwen3-ASR-0.6B, no el borrador.
- Soporte nativo en vLLM mediante `--speculative-config` con `method: eagle3`.
- Compatible con textos en inglés y chino mandarín (los dos idiomas del modelo base).
- No es un modelo ASR autónomo: no puede transcribir audio por sí solo ni funciona con otros modelos base.
- Modo de decodificación especulativa configurable (`num_speculative_tokens`, probado con 1, 2, 3, 5 y 8 conjeturas).

## Casos de uso
- Transcripción en tiempo real de audio en inglés o chino mandarín: sirve como borrador para Qwen3-ASR-0.6B en vLLM, reduciendo la latencia por petición (hasta 1,55x con las embeddings de audio pasadas al borrador en una RTX 3060 Ti, 5 conjeturas).
- Servicio de ASR en producción con SLA de latencia estricto: el borrador permite procesar 3,90 tokens por ronda de media con 5 conjeturas (4,74 con 8), frente a 1 sin borrador, multiplicando el throughput efectivo de vLLM.
- Procesamiento por lotes de corpus en inglés y mandarín: aprovecha la mejora de tokens por ronda (1,82 con 1 conjetura; 2,49 con 2; 3,05 con 3) para reducir el coste por hora de audio transcripto.
- Integración en pipelines de transcripción de reuniones (AliMeeting, AMI): el borrador mantiene 3,52 tokens por ronda con 5 conjeturas en mandarín de reuniones y 3,44 en inglés de reuniones.
- Experimentación con decodificación especulativa en vLLM: útil como referencia EAGLE-3 baseline para comparar con variantes EchoDraft (PyTorch/MLX) y evaluar el impacto del post-norm y del paso de embeddings de audio.
- Evaluación del PR de vLLM #76282: permite medir la mejora al pasar embeddings de audio al borrador (1,26x frente a 1,55x de speedup global de petición).

## Benchmarks y rendimiento

| Conjunto de test | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| LibriSpeech test-clean (en, lectura) | 1,91 | 2,73 | 3,49 | 4,79 | 6,35 |
| LibriSpeech test-other (en, lectura) | 1,88 | 2,65 | 3,33 | 4,45 | 5,70 |
| AISHELL-1 test (zh, lectura) | 1,81 | 2,47 | 3,02 | 3,84 | 4,52 |
| AliMeeting (zh, reuniones) | 1,78 | 2,40 | 2,88 | 3,52 | 4,06 |
| AISHELL-4 test (zh, reunión) | 1,76 | 2,36 | 2,80 | 3,39 | 3,82 |
| AMI (en, reuniones) | 1,76 | 2,35 | 2,80 | 3,44 | 3,97 |
| **Media** | 1,82 | 2,49 | 3,05 | 3,90 | 4,74 |

Métricas en vLLM (RTX 3060 Ti, 5 conjeturas, una petición a la vez, 40 segmentos de seis test sets en inglés y mandarín):

| Configuración | Tokens por ronda | Speedup de petición completa |
|---|---|---|
| vLLM sin cambios | 2,67 | 1,26x |
| Con embeddings de audio pasadas al borrador | 3,89 | 1,55x |

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible; el modelo no altera la calidad del modelo base porque cada token lo valida Qwen.

## Requisitos de hardware
- VRAM estimada para el borrador: baja, al tratarse de un checkpoint de 23,1 M de parámetros (0,3 GB de repo). Suma el requisito del modelo base Qwen3-ASR-0.6B, no detallado en la información disponible.
- GPU recomendadas para el modelo base: no disponible; el autor probó el borrador en una RTX 3060 Ti.
- Cabe en GPU de consumo: sí, validado en RTX 3060 Ti con vLLM (probado con vLLM 0.35.0rc1).
- Opciones de despliegue: vLLM es el único runtime documentado (`vllm serve Qwen/Qwen3-ASR-0.6B --speculative-config '{"method": "eagle3", "model": "Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm", "num_speculative_tokens": 5}'`). Para PyTorch y MLX se recomienda la variante EchoDraft.
- Latencia y throughput: speedup de petición completa de 1,26x (vLLM sin cambios) y 1,55x (con embeddings de audio al borrador); tokens por ronda según la tabla anterior.
- Requiere vLLM con soporte EAGLE-3; el PR #76282 (no incluido en vLLM 0.35.0rc1) añade el paso de embeddings de audio al borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-eagle3-postnorm (este) | 23,1 M (borrador) | EAGLE-3 draft para vLLM | no disponible | CC BY-SA 4.0 | HF, vLLM 0.35.0rc1 | Baseline del informe EchoDraft |
| Maxkuo/Qwen3-ASR-0.6B-EchoDraft | no disponible | EchoDraft draft para PyTorch/MLX | no disponible | no disponible en la ficha | HF | Recomendado para PyTorch y MLX; más rápido en esos runtimes |
| Qwen/Qwen3-ASR-0.6B | 0,6 B (base) | ASR | no disponible | Apache 2.0 | HF, vLLM | Modelo base oficial; el borrador depende de la revisión 5eb14417 |
| Borrador EAGLE-3 estándar sin post-norm | no disponible | EAGLE-3 draft | no disponible | no disponible | no disponible | Referencia frente a la cual se introduce el post-norm |

## Limitaciones y advertencias
- No es un modelo ASR autónomo: no puede transcribir audio por sí solo ni funciona con modelos distintos de Qwen3-ASR-0.6B en la revisión `5eb14417`.
- Solo soporta inglés y chino mandarín; fuera de esos idiomas el rendimiento cae al del modelo base o no se garantiza.
- En vLLM sin el PR #76282 no se pasan embeddings de audio al borrador, lo que reduce el speedup a 1,26x frente a 1,55x.
- Licencia de los pesos CC BY-SA 4.0 (condicionada por tres corpus de entrenamiento), con obligación de compartir bajo la misma licencia; las filas de salida derivan de Qwen3-ASR bajo Apache 2.0. Verificar compatibilidad para uso comercial.
- Checkpoint pequeño (0,3 GB) que exige el modelo base y vLLM; no reemplaza al ASR en despliegues independientes.
- Número de descargas y likes a fecha de creación: 0, lo que indica un modelo recién publicado sin validación comunitaria amplia.
- Los datos de velocidad se midieron en RTX 3060 Ti con una petición a la vez; el throughput en lotes concurrentes no está documentado.
- Los conjuntos de test no se incluyeron en entrenamiento, pero no hay datos de WER publicados en la ficha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Variante EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Repositorio de código: https://github.com/maxkuo-gc/qwen3-asr-draft
- Informe técnico EchoDraft (PDF): https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
- Guía de entrenamiento: https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/training.md
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper EchoDraft: https://arxiv.org/abs/2605.09992
- PR de vLLM (embeddings de audio al borrador): https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
