# Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm

## Resumen

`Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm` es un modelo borrador (draft model) EAGLE-3 para decodificación especulativa sobre `Maxkuo/Qwen3-ASR-0.6B-zh-TW`, un fine-tune de Qwen3-ASR orientado a mandarín de Taiwán. Lo desarrolla el usuario Maxkuo y se carga desde vLLM para acelerar el decodificado del modelo principal: el borrador propone varios tokens y Qwen los verifica en una sola pasada, conservando solo los que acepta.

No es un modelo de reconocimiento automático del habla por sí mismo: no puede transcribir audio de forma autónoma y solo funciona emparejado con ese fine-tune concreto de Qwen3-ASR-0.6B. Su relevancia es de ingeniería: reduce el coste por token generado en despliegues ASR con vLLM, con ganancias medidas de 1,77 a 6,25 tokens por ronda según el conjunto de test y el número de conjeturas.

Frente al EAGLE-3 estándar, normaliza el estado que se transmite entre conjeturas y las tres capas de Qwen que lee, una variante descrita en el preprint arXiv 2605.09992. El checkpoint de vLLM ocupa 241.181.408 bytes y declara 23,1 M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador EAGLE-3 (draft model) con normalizacion del estado y de las capas leidas del modelo objetivo |
| Parametros totales | 23,1 M (checkpoint vLLM, incluye filas de salida de los tokens que puntua) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | zh, en (el modelo objetivo cubre mandarín de Taiwán, mandarín continental e inglés) |
| Licencia | CC BY-SA 4.0; las filas de salida derivan de Qwen3-ASR bajo Apache 2.0 (`LICENSE-APACHE-2.0`) |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`) y copia en `qwen3-asr-draft/` con el formato del codigo de entrenamiento |

## Arquitectura y entrenamiento

El modelo implementa un borrador EAGLE-3 que predice los tokens siguientes del modelo objetivo. La innovación respecto a EAGLE-3 es la normalización ("postnorm") del estado que se pasa de una conjetura a la siguiente y de las tres capas de Qwen de las que lee representaciones, según arXiv 2605.09992. El checkpoint incluye las filas de salida correspondientes a los tokens que puntúa.

El entrenamiento mantiene congelado Qwen y enseña al borrador a imitar lo que el propio Qwen escribe, por lo que no se usaron transcripciones humanas. El corpus suma 223 horas de mandarín de Taiwán, mandarín continental e inglés procedentes de nueve corpus públicos; el audio, las salidas de Qwen y la licencia de cada corpus están en `Maxkuo/Qwen3-ASR-zh-TW-draft-train`. Ninguno de los conjuntos de test aparece en los datos de entrenamiento. No se documenta el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Predicción especulativa de tokens para el modelo objetivo `Maxkuo/Qwen3-ASR-0.6B-zh-TW` en vLLM con el método `eagle3`.
- Verificación en una sola pasada: cada token final lo decide Qwen, no el borrador.
- Aceleración medida de 1,77 a 6,25 tokens por ronda según conjunto de test y número de conjeturas (frente a 1 sin borrador).
- Cobertura de mandarín de Taiwán, mandarín continental e inglés, heredada de los datos de entrenamiento.
- Integración directa con vLLM mediante `--speculative-config`.
- No realiza reconocimiento de voz autónomo, generación de texto, tool calling, razonamiento multi-paso ni visión.
- Existe una alternativa para PyTorch y MLX: `Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft`.

## Casos de uso

- Transcripción ASR de alto rendimiento en producción: servir `Maxkuo/Qwen3-ASR-0.6B-zh-TW` con este borrador en vLLM reduce el número de pasadas del modelo objetivo por token emitido, con 3,12 tokens por ronda a 3 conjeturas en Common Voice 19 zh-TW.
- Subtitulado y transcripción de clases en mandarín de Taiwán: en NTUML2021 (clases con términos en inglés) se miden 3,34 tokens por ronda con 3 conjeturas y 5,70 con 8, lo que abarata el procesado por lotes de audio largo.
- Procesado de reuniones y audio multihablante: en AliMeeting y AISHELL-4 se obtienen 2,84 y 2,80 tokens por ronda con 3 conjeturas, útil para pipelines de diarización y actas donde el coste por hora de audio es el cuello de botella.
- Reconocimiento de inglés en entornos con presupuesto de GPU ajustado: LibriSpeech test-clean alcanza 3,47 tokens por ronda con 3 conjeturas y 6,25 con 8, lo que permite aumentar el throughput sin cambiar de modelo base.
- Servicios de ASR en tiempo real con vLLM: al reducir las pasadas del modelo objetivo, se puede atender a más usuarios concurrentes con la misma GPU; el borrador de 23,1 M de parámetros añade una huella de memoria mínima.
- Evaluación y benchmarking de decodificación especulativa: el repositorio publica cifras por conjunto de test y por número de conjeturas (1, 2, 3, 5 y 8), lo que sirve para calibrar `num_speculative_tokens` en despliegues propios.
- Investigación sobre borradores EAGLE-3 con normalización postnorm: el checkpoint y el dataset de entrenamiento permiten reproducir y comparar la variante de arXiv 2605.09992.

## Benchmarks y rendimiento

Tokens por ronda medidos offline con embeddings de audio (sin borrador el valor es 1):

| Conjunto de test | 1 conjetura | 2 conjeturas | 3 conjeturas | 5 conjeturas | 8 conjeturas |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín de Taiwán, leído) | 1,83 | 2,52 | 3,12 | 4,02 | 5,04 |
| NTUML2021 test (clases en mandarín de Taiwán con términos en inglés) | 1,87 | 2,61 | 3,34 | 4,40 | 5,70 |
| LibriSpeech test-clean (inglés, leído) | 1,90 | 2,72 | 3,47 | 4,74 | 6,25 |
| LibriSpeech test-other (inglés, leído) | 1,87 | 2,62 | 3,30 | 4,36 | 5,53 |
| AISHELL-1 test (mandarín, leído) | 1,80 | 2,46 | 3,00 | 3,79 | 4,42 |
| AliMeeting (reuniones en mandarín) | 1,77 | 2,39 | 2,84 | 3,47 | 4,00 |
| AISHELL-4 test (reunión en mandarín) | 1,77 | 2,36 | 2,80 | 3,41 | 3,84 |
| AMI (reuniones en inglés) | 1,77 | 2,41 | 2,88 | 3,51 | 4,03 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, WER, etc.) en la información disponible.

## Requisitos de hardware

- VRAM del borrador: el checkpoint ocupa 0,3 GB en disco (241.181.408 bytes en safetensors); la huella en memoria es del orden de cientos de MB, muy inferior a la del modelo objetivo que acompaña.
- VRAM total: depende por completo del modelo objetivo `Qwen3-ASR-0.6B-zh-TW`, no del borrador; no se publican cifras de VRAM para ese modelo en la información disponible.
- GPU recomendadas: no disponible; al ser un despliegue vLLM con decodificación especulativa, se beneficia de GPUs con memoria suficiente para el modelo objetivo más las cachés de ambos modelos.
- GPU de consumo: no hay datos publicados para el modelo objetivo; el borrador en sí no es limitante.
- Opciones de despliegue: vLLM (probado con 0.35.0rc1) mediante `--speculative-config '{"method": "eagle3", "model": "Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm", "num_speculative_tokens": 5}'`. Para PyTorch y MLX, el proyecto recomienda `EchoDraft`.
- Latencia y throughput: no se publican medidas de latencia ni de throughput absoluto; solo la aceleración relativa en tokens por ronda de la tabla anterior.
- Caveat de rendimiento: vLLM no pasa los embeddings de audio al borrador EAGLE-3, por lo que en la práctica acierta menos que las cifras de la tabla, que se midieron offline con dichos embeddings. El PR #76282 de vLLM los añade.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm` | Borrador EAGLE-3 para vLLM | 23,1 M | No disponible | 1,77-6,25 tokens/ronda (offline, con embeddings) | CC BY-SA 4.0 (filas de salida Apache 2.0) |
| `Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft` | Borrador para PyTorch y MLX | No disponible | No disponible | No disponible | No disponible |
| EAGLE-3 estandar | Borrador EAGLE-3 | No disponible | No disponible | No disponible | No disponible |
| `Maxkuo/Qwen3-ASR-0.6B-zh-TW` | Modelo ASR objetivo | 0,6B (nominal) | No disponible | Sin borrador: 1 token/ronda | CC BY-SA 4.0 (base Apache 2.0) |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de reconocimiento automático del habla: no transcribe audio por sí solo y funciona únicamente con `Maxkuo/Qwen3-ASR-0.6B-zh-TW`.
- En vLLM 0.35.0rc1 no se pasan los embeddings de audio al borrador, de modo que los tokens por ronda en producción serán inferiores a los de la tabla publicada hasta que llegue el PR #76282.
- La aceleración depende del número de conjeturas: con 1 conjetura el margen es de 1,77 a 1,90 tokens por ronda, y las mayores ganancias (hasta 6,25) solo se dan con 8 conjeturas, lo que aumenta el coste computacional de verificación.
- Los conjuntos con peor resultado son reuniones y audio espontáneo (AISHELL-4: 2,80 a 3 conjeturas), frente a inglés leído (LibriSpeech test-clean: 3,47).
- La licencia CC BY-SA 4.0 es copyleft y exige compartir las obras derivadas bajo la misma licencia; conviene revisar su encaje en uso comercial y en productos propietarios. Las filas de salida, derivadas de Qwen3-ASR, quedan bajo Apache 2.0 con su propio aviso.
- El checkpoint es específico de un fine-tune de un usuario concreto con 40 descargas y 1 "like"; no hay evidencia de mantenimiento, soporte ni validación independiente.
- Los datos de entrenamiento provienen de nueve corpus públicos, tres de ellos bajo la misma CC BY-SA 4.0; el dataset de entrenamiento incluye las salidas de Qwen y las licencias por corpus, pero no se detalla el reparto por corpus.
- Riesgo de alucinación: no aplica en el sentido habitual, porque el borrador no decide el texto final; las conjeturas no aceptadas se descartan, así que no introducen errores en la transcripción, solo pérdidas de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-eagle3-postnorm
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW
- Alternativa para PyTorch y MLX: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper con la variante postnorm: https://arxiv.org/abs/2605.09992
- Repositorio de codigo (echodraft): https://github.com/maxkuo-gc/echodraft
- PR de vLLM que pasa los embeddings de audio: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
