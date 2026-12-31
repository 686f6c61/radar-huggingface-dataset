# Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm

## Resumen

`Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm` es un modelo borrador (draft model) basado en EAGLE-3 que acelera la decodificación del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-1.7B mediante decodificación especulativa en vLLM. Lo publica el usuario Maxkuo el 28 de diciembre de 2026 y corresponde a la variante base "EAGLE-3 + post-norm" del informe técnico EchoDraft, en la que el estado que se propaga entre predicciones y las tres capas de Qwen que lee el borrador se normalizan.

No es un modelo de reconocimiento del habla: no puede transcribir audio por sí solo y solo funciona emparejado con la revisión `7278e1e7` del checkpoint oficial Qwen3-ASR-1.7B. El borrador propone tokens, Qwen los verifica en una sola pasada y únicamente se conservan las propuestas aceptadas. Con el checkpoint publicado (71,3 M de parámetros, 532.721.888 bytes en `model.safetensors`) se obtienen entre 1,81 y 4,73 tokens por ronda según el número de predicciones, y un speedup de 1,26x en vLLM tal cual, que sube a 1,54x si se pasan los embeddings de audio al borrador.

Es relevante ahora porque la decodificación especulativa es una de las pocas vías prácticas para reducir la latencia de ASR autoregresivo en producción sin cambiar la salida del modelo verificado, y este repo documenta de forma medible cuánto se pierde por una limitación concreta de vLLM (no reenviar los embeddings de audio al borrador) y qué PR la corrige.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-3 (post-norm) para decodificación especulativa sobre Qwen3-ASR-1.7B; pesos en formato Llama con `library_name: vllm` |
| Parametros totales | 71,3 M (checkpoint `model.safetensors`, incluye las filas de salida de los tokens que puntúa) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors en precisión nativa; no se documentan cuantizaciones GGUF ni de otro tipo) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | CC BY-SA 4.0 para los pesos (los tres corpus de entrenamiento imponen share-alike); Apache 2.0 para las filas de salida procedentes de Qwen3-ASR y para el código de echodraft |
| Formato de pesos | `safetensors` + `config.json` (checkpoint vLLM); copia adicional en `qwen3-asr-draft/` con el formato del código de entrenamiento |

## Arquitectura y entrenamiento

El borrador sigue el esquema EAGLE-3: predice por iteración los siguientes tokens a partir del estado oculto del modelo verificado y de sus propias predicciones previas, y lee tres capas del Qwen3-ASR objetivo. La variante `postnorm` normaliza tanto el estado que se transmite de predicción en predicción como las activaciones de esas tres capas, según el informe EchoDraft. El checkpoint incluye las filas de salida necesarias para puntuar los tokens candidatos, lo que explica que ocupe 532.721.888 bytes frente a los 71,3 M de parámetros anunciados.

El entrenamiento se hizo con Qwen3-ASR-1.7B congelado: el borrador aprendió a imitar lo que escribe Qwen, por lo que no se utilizaron transcripciones humanas como objetivo. Los datos son 223 horas de inglés y chino de nueve corpus públicos, 127.948 segmentos en total, de los que 1.185 se reservaron como validación y el resto se empleó durante 10 épocas. El audio, las salidas de Qwen y la licencia de cada corpus están en `Maxkuo/Qwen3-ASR-draft-train`. Ninguno de los conjuntos de test empleados en las mediciones de tokens por ronda forma parte del entrenamiento.

## Capacidades

- Predicción especulativa de tokens para Qwen3-ASR-1.7B: genera candidatos que el modelo verificado acepta o rechaza en una pasada.
- Integración nativa con vLLM mediante decodificación especulativa `eagle3` (probado con vLLM 0.35.0rc1).
- Soporte de audio cumplido: en la medición con embeddings de audio pasados al borrador promedio de 3,90 tokens por ronda con 5 predicciones, frente a 2,91 sin ese paso.
- Mejora del número de tokens por ronda al aumentar las predicciones: 1,81 (1 predicción), 2,49 (2), 3,05 (3), 3,90 (5) y 4,73 (8) en media sobre seis conjuntos de test.
- Ámbito lingüístico limitado a inglés y chino, en condiciones de lectura y de reunión.
- No realiza transcripción autónoma: no genera salidas válidas sin el modelo que debe verificar.
- No se documentan tool calling, capacidades multimodales propias ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo casi real de reuniones en chino e inglés: emparejado con Qwen3-ASR-1.7B en vLLM, reduce las rondas de decodificación necesarias; en los conjuntos de reunión medidos (AliMeeting, AISHELL-4, AMI) se obtienen 3,32 a 3,66 tokens por ronda con 5 predicciones, lo que recorta la latencia con salida idéntica a la del modelo verificado.
- Servicio de ASR por lotes con latencia acotada: el speedup de 1,54x medido con una petición simultánea en una RTX 3060 Ti sobre 40 segmentos por conjunto permite cumplir SLA más estrictos sin cambiar de modelo.
- Dictado y subtitulado de contenido en inglés y mandarín: en habla leída (LibriSpeech, AISHELL-1) el borrador logra entre 3,78 y 4,71 tokens por ronda con 5 predicciones, por lo que es el escenario donde el beneficio en latencia es mayor.
- Experimentación con decodificación especulativa en pipelines vLLM: el repo sirve como referencia reproducible para comparar el efecto de modificar el paso de embeddings de audio (PR #76282 de vLLM) y medir el impacto en tokens por ronda.
- Evaluación de ASR en investigación: al ser un borrador entrenado para imitar a Qwen y no al habla real, permite estudiar la divergencia entre el modelo verificado y el borrador sin tocar los pesos de 1,7 B de parámetros.
- Despliegue en entornos con GPU modesta: con 532.721.888 bytes el borrador añade poco peso al checkpoint objetivo, de modo que acelerar la decodificación no obliga a pasar a una GPU de centro de datos.
- Reentrenamiento para variantes de Qwen3-ASR: el repositorio incluye guía de entrenamiento y la copia del borrador en el formato del código de entrenamiento, útil para adaptar el borrador a otra revisión del modelo base.

## Benchmarks y rendimiento

Speedup en vLLM (RTX 3060 Ti, 5 predicciones, una petición simultánea, 40 segmentos de cada uno de seis conjuntos de test en inglés y mandarín):

| Configuración | Tokens por ronda | Speedup, petición completa |
|---|---|---|
| vLLM tal cual | 2,91 | 1,26x |
| Con los embeddings de audio pasados al borrador | 3,92 | 1,54x |

Tokens por ronda medidos offline con los embeddings de audio (sin borrador el valor sería 1):

| Conjunto de test | 1 predicción | 2 predicciones | 3 predicciones | 5 predicciones | 8 predicciones |
|---|---|---|---|---|---|
| LibriSpeech test-clean, inglés, lectura | 1,90 | 2,71 | 3,44 | 4,71 | 6,22 |
| LibriSpeech test-other, inglés, lectura | 1,87 | 2,63 | 3,30 | 4,41 | 5,59 |
| AISHELL-1 test, mandarín, lectura | 1,80 | 2,45 | 2,99 | 3,78 | 4,43 |
| AliMeeting, reuniones en mandarín | 1,77 | 2,40 | 2,89 | 3,53 | 4,07 |
| AISHELL-4 test, reunión en mandarín | 1,74 | 2,34 | 2,75 | 3,32 | 3,76 |
| AMI, reuniones en inglés | 1,79 | 2,43 | 2,93 | 3,66 | 4,35 |
| Media | 1,81 | 2,49 | 3,05 | 3,90 | 4,73 |

Nota: los valores de la tabla de speedup (2,91 y 3,92 tokens por ronda con 5 predicciones) no coinciden exactamente con la media de 3,90 de la tabla offline; la model card no explica la diferencia. No se han publicado resultados de benchmarks de calidad de transcripción (WER ni similares) en la información disponible, ya que el borrador no altera la salida del modelo verificado.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia de tamaño, el checkpoint ocupa 532.721.888 bytes (unos 0,53 GB), sin contar las activaciones ni el estado de decodificación especulativa; debe sumarse a la memoria necesaria para Qwen3-ASR-1.7B en vLLM.
- GPU recomendadas: no disponibles. La única GPU empleada en las mediciones publicadas es una RTX 3060 Ti con una petición simultánea.
- Compatibilidad con GPU de consumo: el borrador cabe holgadamente en cualquier GPU de consumo por tamaño de pesos, pero el despliegue completo depende del modelo objetivo de 1,7 B y de la versión de vLLM.
- Opciones de despliegue: vLLM con `--speculative-config '{"method": "eagle3", "model": "Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm", "num_speculative_tokens": 5}'` (probado con vLLM 0.35.0rc1). Para PyTorch y MLX, la model card recomienda en su lugar EchoDraft. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos de latencia ni de tokens por segundo; solo los speedups relativos de 1,26x y 1,54x y los tokens por ronda de las tablas anteriores.
- Requisito de versión: el checkpoint objetivo debe ser Qwen/Qwen3-ASR-1.7B en la revisión `7278e1e7`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm | Borrador EAGLE-3 post-norm para vLLM | 71,3 M | No disponible | 1,81-4,73 tokens por ronda; speedup 1,26x-1,54x | CC BY-SA 4.0 (pesos) | Hugging Face, 35 descargas, 1 like |
| Maxkuo/Qwen3-ASR-1.7B-EchoDraft | Borrador EchoDraft para PyTorch y MLX | No disponible | No disponible | Declarado más rápido en PyTorch y MLX; sin cifras en la información disponible | No disponible | Hugging Face |
| Qwen/Qwen3-ASR-1.7B | Modelo ASR objetivo (verificado) | 1,7 B | No disponible | Sin borrador, 1 token por ronda | Apache 2.0 (según LICENSE-APACHE-2.0 del repo) | Hugging Face |

El repo no incluye comparación cuantitativa con otros borradores EAGLE-3 para ASR ni con decodificación especulativa basada en n-gramas o en borradores autoregresivos independientes.

## Limitaciones y advertencias

- No es un modelo de ASR: no puede transcribir por sí solo y produce basura si se usa sin Qwen3-ASR-1.7B.
- Dependencia estricta de versión: está entrenado contra la revisión `7278e1e7` de Qwen/Qwen3-ASR-1.7B; otra revisión puede degradar la tasa de aceptación de las predicciones.
- vLLM no reenvía los embeddings de audio a los borradores EAGLE-3, por lo que con vLLM actual el borrador predice peor de lo que podría (2,91 frente a 3,92 tokens por ronda); la corrección está en el PR #76282, no publicado como estable en la información disponible.
- Licencia share-alike: los pesos salen en CC BY-SA 4.0 porque tres de los corpus usados lo son, lo que obliga a distribuir bajo la misma licencia cualquier derivado; las filas de salida de Qwen quedan bajo Apache 2.0. Conviene revisar la compatibilidad en un uso comercial.
- Cobertura lingüística limitada a inglés y chino; no hay datos de rendimiento en otros idiomas.
- Rendimiento medido en condiciones estrechas: una sola petición simultánea en una RTX 3060 Ti, 40 segmentos por conjunto; no hay datos de throughput con concurrencia ni en GPU de centro de datos.
- El número de tokens por ronda cae en habla de reunión (3,32-3,66 con 5 predicciones) frente a habla leída (3,78-4,71), por lo que el speedup en audio ruidoso o solapado será menor.
- No se documentan sesgos del borrador; cualquier sesgo de transcripción proviene del modelo Qwen3-ASR verificado y de los corpus de entrenamiento.
- El riesgo de alucinación en la transcripción no lo introduce el borrador: las propuestas no aceptadas se descartan, pero los fallos del modelo verificado se mantienen intactos.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Variante EchoDraft para PyTorch y MLX: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Informe técnico EchoDraft: https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper EchoDraft: https://arxiv.org/abs/2605.09992
- Código: https://github.com/maxkuo-gc/echodraft
- Guía de entrenamiento: https://github.com/maxkuo-gc/echodraft/blob/main/docs/training.md#eagle-3-baseline
- PR de vLLM con embeddings de audio: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
