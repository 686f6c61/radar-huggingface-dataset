# Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm

## Resumen

`Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm` es un modelo borrador (draft model) basado en EAGLE-3 que acelera la decodificación del modelo de reconocimiento automático del habla `Maxkuo/Qwen3-ASR-1.7B-zh-TW`, un fine-tune de Qwen3-ASR especializado en mandarín de Taiwán. Lo desarrolla el usuario de Hugging Face Maxkuo y se publica bajo licencia CC BY-SA 4.0. No es un modelo de ASR por sí mismo: predice los siguientes tokens del modelo base para que vLLM aplique decodificación especulativa, validando cada propuesta en una sola pasada del modelo objetivo.

El modelo ocupa 71,3 millones de parámetros (checkpoint de 531.970.856 bytes) y su relevancia radica en que reduce la latencia de transcripción sin modificar la calidad del texto final, ya que el modelo base sigue decidiendo cada token aceptado. Frente a EAGLE-3 estándar, normaliza el estado que se pasa entre predicciones y las tres capas del modelo Qwen que lee, según el paper arXiv 2605.09992. Está pensado para despliegues en producción con vLLM 0.35.0rc1, donde puede multiplicar por entre 1,75 y 6,17 los tokens generados por ronda según el conjunto de evaluación y el número de tokens especulados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft model (transformer auxiliar con normalización post-norm del estado y de las capas del modelo objetivo) |
| Parámetros totales | 71,3 M (checkpoint vLLM de 531.970.856 bytes) |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | zh, en |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 para las filas de salida derivadas de Qwen3-ASR y para el código de echodraft |
| Formato de pesos | safetensors (`model.safetensors`, `config.json`), más copia en `qwen3-asr-draft/` con el formato del código de entrenamiento |

## Arquitectura y entrenamiento

Se trata de un modelo borrador EAGLE-3 que acompaña a un modelo objetivo de ASR. EAGLE-3 propone varios tokens futuros por ronda y el modelo Qwen los verifica en una única pasada de atención, conservando solo aquellos con los que coincide. La variante `postnorm` añade normalización al estado que se propaga entre predicciones y a las tres capas del modelo Qwen que el borrador lee, lo que según el autor mejora la tasa de aceptación respecto a EAGLE-3 sin normalizar (arXiv 2605.09992). El checkpoint incluye las filas de salida correspondientes a los tokens que puntúa.

Durante el entrenamiento, el modelo Qwen permaneció congelado y el borrador aprendió a predecir la propia salida de Qwen, sin usar transcripciones humanas. Los datos son 223 horas de mandarín de Taiwán, mandarín continental e inglés procedentes de nueve corpus públicos, publicados junto con las salidas de Qwen y la licencia de cada corpus en `Maxkuo/Qwen3-ASR-zh-TW-draft-train`. Ninguno de los conjuntos de test aparece en los datos de entrenamiento.

## Capacidades

- Predicción especulativa de tokens para el modelo objetivo `Maxkuo/Qwen3-ASR-1.7B-zh-TW` en vLLM.
- Integración con decodificación especulativa de vLLM mediante `--speculative-config` con `method: "eagle3"`.
- Aceleración de transcripción ASR en mandarín de Taiwán, mandarín continental e inglés, medida en tokens aceptados por ronda.
- Funcionamiento únicamente acoplado al modelo base indicado; no realiza transcripción de audio por sí solo.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento propios.
- No es un modelo conversacional ni multilingüe general: sus idiomas de entrenamiento y uso son zh y en.

## Casos de uso

- Transcripción en tiempo real de audio en mandarín de Taiwán: el borrador acelera la generación de tokens sobre Common Voice 19 zh-TW (hasta 4,96 tokens por ronda con 8 tokens especulados), reduciendo la latencia en flujos de subtitulado en directo.
- Actas de reuniones y clases en mandarín con términos en inglés: en NTUML2021 y AISHELL-4 el modelo multiplica por 4,51 y 3,27 los tokens por ronda (5 tokens especulados), lo que resulta útil para pipelines de transcripción por lotes de grabaciones largas.
- Servicio de ASR desplegado con vLLM: se carga el modelo base con `--speculative-config` apuntando a este checkpoint y se obtienen ganancias de throughput sin cambiar la salida de Qwen.
- Evaluación de sistemas de decodificación especulativa: el modelo sirve como caso de estudio reproducible para medir el efecto de la normalización post-norm en EAGLE-3 sobre distintos dominios (lectura, reuniones, inglés).
- Transcripción de audio en inglés en entornos con GPU limitadas: en LibriSpeech test-clean alcanza 4,69 tokens por ronda con 5 tokens especulados, lo que amortiza el coste de servir el modelo base.
- Investigación en ASR y decodificación acelerada: el dataset de entrenamiento y las métricas por conjunto permiten reproducir experimentos de destilación de borradores sobre modelos ASR de 1,7 B.
- Integración en pipelines de generación de subtítulos para plataformas de vídeo en mandarín de Taiwán, donde la reducción de latencia mantiene la cuota de GPU en niveles gestionables.

## Benchmarks y rendimiento

Tokens por ronda medidos offline con los embeddings de audio activados (sin modelo borrador la cifra es 1):

| Conjunto de test | 1 token | 2 tokens | 3 tokens | 5 tokens | 8 tokens |
|---|---|---|---|---|---|
| Common Voice 19 zh-TW test (mandarín de Taiwán, lectura) | 1,83 | 2,51 | 3,12 | 3,90 | 4,96 |
| NTUML2021 test (clases en mandarín de Taiwán con términos en inglés) | 1,88 | 2,65 | 3,41 | 4,51 | 6,00 |
| LibriSpeech test-clean (inglés, lectura) | 1,90 | 2,71 | 3,43 | 4,69 | 6,17 |
| LibriSpeech test-other (inglés, lectura) | 1,87 | 2,62 | 3,27 | 4,35 | 5,50 |
| AISHELL-1 test (mandarín, lectura) | 1,78 | 2,39 | 2,89 | 3,58 | 4,07 |
| AliMeeting (reuniones en mandarín) | 1,76 | 2,38 | 2,84 | 3,48 | 3,99 |
| AISHELL-4 test (reunión en mandarín) | 1,75 | 2,32 | 2,73 | 3,27 | 3,64 |
| AMI (reuniones en inglés) | 1,78 | 2,47 | 2,94 | 3,67 | 4,23 |

No se han publicado resultados de benchmarks de precisión de transcripción (WER) en la información disponible.

## Requisitos de hardware

- El borrador es un checkpoint de 0,7 GB en el repositorio (71,3 M de parámetros); el requisito dominante es el del modelo objetivo `Maxkuo/Qwen3-ASR-1.7B-zh-TW` (1,7 B de parámetros), no este archivo.
- VRAM estimada: no disponible en la información proporcionada para el modelo objetivo en cuantizaciones concretas.
- GPU recomendadas: no especificadas por el autor; el despliegue se documenta con vLLM, lo que implica GPUs CUDA (A100, H100, RTX 4090 u otras compatibles con vLLM).
- Consumo en GPU de consumo: el borrador en sí ocupa menos de 1 GB, por lo que la viabilidad depende de si el modelo base de 1,7 B cabe en la GPU elegida; no se ofrecen cifras verificadas.
- Opciones de despliegue: vLLM 0.35.0rc1 (probado por el autor) con `--speculative-config`; para PyTorch y MLX se remite a `EchoDraft`, otra variante del mismo autor.
- Nota importante: vLLM no pasa los embeddings de audio al borrador EAGLE-3, por lo que en la práctica predice peor que las cifras de la tabla; el PR #76282 de vLLM añade esa funcionalidad.
- Latencia y throughput: no se publican valores absolutos, solo ratios de tokens por ronda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm | 71,3 M (borrador) | No disponible | 1,75–6,17 tokens/ronda (tabla anterior) | CC BY-SA 4.0 | Hugging Face, vLLM |
| EAGLE-3 estándar (arXiv 2503.01840) | No disponible | No disponible | Referencia general de spec decoding; sin datos en la ficha | No disponible | Framework público |
| Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft | No disponible | No disponible | No disponible | No disponible | Hugging Face, PyTorch y MLX |
| Modelo base Maxkuo/Qwen3-ASR-1.7B-zh-TW | 1,7 B | No disponible | 1 token/ronda sin decodificación especulativa | CC BY-SA 4.0 / Apache 2.0 | Hugging Face, vLLM |

## Limitaciones y advertencias

- No es un modelo de reconocimiento del habla: solo funciona con `Maxkuo/Qwen3-ASR-1.7B-zh-TW` y no puede transcribir audio por sí solo.
- En vLLM 0.35.0rc1 no se pasan los embeddings de audio al borrador, lo que reduce la tasa de aceptación respecto a las cifras medidas offline; las ganancias reales serán inferiores hasta que se integre el PR #76282.
- Alcance idiomático limitado a zh y en, coherente con los datos de entrenamiento; no hay cobertura documentada para otras lenguas.
- Riesgo de alucinación: las propuestas del borrador se validan contra el modelo base, por lo que no introduce texto nuevo que Qwen no acepte; el riesgo recae en el modelo objetivo.
- Licencia CC BY-SA 4.0: impone atribución y obligación de compartir igual las obras derivadas; revisar compatibilidad en uso comercial o productos cerrados.
- Las filas de salida derivadas de Qwen3-ASR están bajo Apache 2.0 y el código de echodraft también; hay que respetar ambas licencias.
- No se han documentado sesgos específicos del borrador; al heredar las salidas de Qwen, los sesgos del modelo base se trasladan.
- No se documentan longitudes de contexto ni restricciones de ventana; no asumir valores concretos.

## Enlaces

- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-eagle3-postnorm
- Modelo base: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW
- Variante EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-zh-TW-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-zh-TW-draft-train
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper de normalización post-norm: https://arxiv.org/abs/2605.09992
- Repositorio de código: https://github.com/maxkuo-gc/echodraft
- PR de vLLM: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
