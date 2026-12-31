# Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm

## Resumen

Qwen3-ASR-0.6B-eagle3-postnorm es un modelo borrador (draft model) basado en EAGLE-3 desarrollado por Maxkuo para acelerar la decodificacion especulativa de Qwen/Qwen3-ASR-0.6B en vLLM. No es un modelo de reconocimiento automatico del habla por si mismo: predice los siguientes tokens que generaria Qwen3-ASR-0.6B y el modelo base los verifica en una sola pasada, conservando unicamente las predicciones aceptadas. Con 23,1 millones de parametros, su funcion es reducir el coste de decodificacion sin alterar la salida del modelo oficial.

La variante "post-norm" corresponde al baseline EAGLE-3 + post-norm del informe tecnico EchoDraft, en el que tanto el estado propagado entre predicciones como las tres capas de Qwen que lee el borrador se normalizan. Frente a la version EAGLE-3 estandar, esta configuracion mejora la calidad de las predicciones y, combinada con el paso de embeddings de audio al borrador, alcanza hasta 1,55x de aceleracion por peticion en vLLM. El modelo solo soporta chino y ingles y esta pensado para despliegues de transcripcion en produccion sobre GPU de gama media.

Su relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir latencia en ASR de extremo a extremo, y este checkpoint ofrece un borrador ya entrenado y listo para cargar en vLLM con una unica bandera de configuracion, evitando entrenar uno propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (borrador EAGLE-3 con post-normalizacion) |
| Parametros totales | 23,1 M (checkpoint vLLM; incluye filas de salida para los tokens puntuados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 para las filas de salida y el codigo |
| Formato de pesos | safetensors (checkpoint vLLM) y formato del codigo de entrenamiento en `qwen3-asr-draft/` |

## Arquitectura y entrenamiento

El modelo implementa un borrador EAGLE-3 que predice tokens futuros a partir del estado oculto del modelo objetivo. La variante post-norm aplica normalizacion al estado que se propaga entre predicciones y a las tres capas de Qwen3-ASR que el borrador lee, lo que estabiliza la prediccion multistep. El checkpoint vLLM ocupa 241.872.224 bytes (SHA-256 `918616e39531a2c69516fe6556673bedc5e43ac64c907dd0bb6e8cbb5a38d6c4`) e incluye las filas de salida correspondientes a los tokens que puntua. La revision objetivo del modelo base es Qwen/Qwen3-ASR-0.6B en el commit `5eb14417`.

Durante el entrenamiento Qwen3-ASR-0.6B permanecio congelado: el borrador aprendio a replicar las salidas del propio modelo base, sin usar transcripciones humanas. Los datos consisten en 223 horas de audio en ingles y chino procedentes de nueve corpus publicos, con 127.948 segmentos, de los cuales 1.185 se reservaron para validacion y el resto se uso durante 10 epocas. Ninguno de los conjuntos de evaluacion forma parte del entrenamiento. El dataset con audio, salidas de Qwen y licencias de cada corpus esta en Maxkuo/Qwen3-ASR-draft-train.

## Capacidades

- Prediccion de tokens siguientes para decodificacion especulativa sobre Qwen3-ASR-0.6B en vLLM.
- Integracion directa con el motor vLLM mediante `--speculative-config` (metodo `eagle3`).
- Mejora del numero de tokens aceptados por ronda: hasta 4,74 de media con 8 predicciones y 3,90 con 5.
- Soporte de paso de embeddings de audio al borrador, habilitado por la vLLM PR #76282, que eleva la aceleracion de 1,26x a 1,55x.
- Compatibilidad con el modo de inferencia de una sola peticion y con lotes; mediciones publicadas con una peticion a la vez.
- No realiza transcripcion ni reconocimiento del habla por cuenta propia: toda decision de token la toma Qwen3-ASR-0.6B.
- Idiomas: unicamente chino e ingles, en linea con el modelo base.

## Casos de uso

- Transcripcion de audio en produccion con baja latencia: desplegando Qwen3-ASR-0.6B junto a este borrador en vLLM, cada peticion acelera entre 1,26x y 1,55x segun la configuracion, manteniendo la salida identica a la del modelo base.
- Servicio de subtitulado en tiempo real: al reducir el numero de pasos de decodificacion por segmento, el borrador permite procesar flujos de audio continuos con menor latencia de extremo a extremo en GPU de gama media como la RTX 3060 Ti.
- Procesamiento por lotes de corpus en ingles y chino: con 3,90 tokens aceptados por ronda de media a 5 predicciones, se reduce el tiempo total de transcripcion de horas de audio en tareas offline.
- Evaluacion de tecnicas de decodificacion especulativa: el checkpoint sirve como linea base reproducible para comparar variantes de borradores EAGLE-3 frente al baseline post-norm en vLLM.
- Transcripcion de reuniones y audio conversacional: los conjuntos de evaluacion incluyen AliMeeting, AISHELL-4 y AMI, con 3,39 a 3,44 tokens por ronda a 5 predicciones, lo que indica un comportamiento util en audio de tipo reunion.
- Integracion en pipelines de ASR multilingue ingles-chino: el borrador esta entrenado exclusivamente con estos dos idiomas y con las salidas de Qwen3-ASR, por lo que encaja en despliegues que ya usen el modelo base para ese par de idiomas.
- Prototipado de servidores de transcripcion en vLLM: la configuracion se limita a una bandera de `--speculative-config`, lo que permite medir el beneficio de especulacion en un entorno ya existente sin reentrenar el modelo principal.

## Benchmarks y rendimiento

Rendimiento en vLLM con RTX 3060 Ti, 5 predicciones, una peticion a la vez y 40 segmentos por cada uno de seis conjuntos de prueba en ingles y mandarin:

| Configuracion | Tokens por ronda | Aceleracion de la peticion completa |
|---|---|---|
| vLLM sin cambios | 2,67 | 1,26x |
| vLLM con embeddings de audio pasados al borrador | 3,89 | 1,55x |

Tokens por ronda medidos offline con embeddings de audio (sin borrador el valor es 1):

| Conjunto de prueba | 1 pred. | 2 pred. | 3 pred. | 5 pred. | 8 pred. |
|---|---|---|---|---|---|
| LibriSpeech test-clean (ingles, lectura) | 1,91 | 2,73 | 3,49 | 4,79 | 6,35 |
| LibriSpeech test-other (ingles, lectura) | 1,88 | 2,65 | 3,33 | 4,45 | 5,70 |
| AISHELL-1 test (mandarin, lectura) | 1,81 | 2,47 | 3,02 | 3,84 | 4,52 |
| AliMeeting (mandarin, reuniones) | 1,78 | 2,40 | 2,88 | 3,52 | 4,06 |
| AISHELL-4 test (mandarin, reunion) | 1,76 | 2,36 | 2,80 | 3,39 | 3,82 |
| AMI (ingles, reuniones) | 1,76 | 2,35 | 2,80 | 3,44 | 3,97 |
| **Media** | 1,82 | 2,49 | 3,05 | 3,90 | 4,74 |

No se han publicado resultados de benchmarks de calidad de transcripcion (WER, MMLU, etc.) en la informacion disponible; el modelo hereda las metricas del modelo base, que no se detallan en la ficha.

## Requisitos de hardware

- VRAM estimada para el borrador: el checkpoint pesa 241,9 MB (0,3 GB de repo), por lo que el borrador anade una huella de memoria reducida sobre la del modelo principal Qwen3-ASR-0.6B. No se proporcionan cifras totales de VRAM.
- GPU recomendada: RTX 3060 Ti (mediciones oficiales), y por extension cualquier GPU consumer con soporte vLLM y suficiente memoria para Qwen3-ASR-0.6B; no se publican datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, segun las pruebas del autor en RTX 3060 Ti.
- Opciones de despliegue: vLLM 0.35.0rc1 (unico backend probado y recomendado, mediante `vllm serve` con `--speculative-config`). Para PyTorch y MLX se recomienda el modelo Hermano EchoDraft.
- Latencia y throughput: 1,26x de aceleracion por peticion con vLLM estandar y 1,55x con embeddings de audio pasados al borrador; no se publican valores absolutos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-eagle3-postnorm (este) | 23,1 M | No disponible | 1,26x-1,55x en peticion completa | CC BY-SA 4.0 (pesos), Apache 2.0 (filas de salida) | vLLM 0.35.0rc1 |
| Qwen3-ASR-0.6B-EchoDraft (Maxkuo) | No disponible | No disponible | Descripcion del autor: mas rapido en PyTorch y MLX | No disponible | PyTorch, MLX |
| EAGLE-3 baseline (sin post-norm) | No disponible | No disponible | Referencia del informe EchoDraft, inferior segun el autor | No disponible | Instrucciones de entrenamiento en echodraft |
| Qwen3-ASR-0.6B (modelo base) | No disponible | No disponible | Referencia sin especulacion (1 token por ronda) | Apache 2.0 | vLLM, bibliotecas Qwen |

Los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada salvo el del checkpoint actual.

## Limitaciones y advertencias

- El modelo no transcribe audio por cuenta propia: debe usarse exclusivamente con la revision `5eb14417` de Qwen/Qwen3-ASR-0.6B. Cualquier otra version o modelo no es compatible.
- El rendimiento en vLLM esta penalizado porque vLLM no pasa los embeddings de audio al borrador EAGLE-3; sin la vLLM PR #76282 el mejoramiento es de 1,26x y no de 1,55x.
- las mediciones de aceleracion se tomaron con una sola peticion a la vez; no se publican resultados bajo carga concurrente ni con lotes grandes.
- La licencia de los pesos es CC BY-SA 4.0, lo que impone obligaciones de atribucion y de compartir bajo la misma licencia las obras derivadas; no se declara una exencion para uso comercial, por lo que debe revisarse antes de desplegarlo en produccion.
- Las filas de salida provienen de Qwen3-ASR bajo Apache 2.0 y el codigo de echodraft tambien es Apache 2.0, mientras que los pesos del borrador quedan bajo CC BY-SA 4.0.
- Idiomas limitados a chino e ingles; no hay datos para otros idiomas.
- No se publican metricas de calidad de transcripcion (WER) del modelo base ni del sistema especulativo.
- Riesgo de dependencia de una version concreta de vLLM: el checkpoint esta probado solo con vLLM 0.35.0rc1.
- No se ha publicado longitud de contexto efectiva del borrador ni requisitos exactos de memoria total.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-eagle3-postnorm
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Version EchoDraft para PyTorch y MLX: https://huggingface.co/Maxkuo/Qwen3-ASR-0.6B-EchoDraft
- Dataset de entrenamiento: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Informe tecnico EchoDraft: https://github.com/maxkuo-gc/echodraft/blob/main/docs/EchoDraft-report.pdf
- Guia de entrenamiento: https://github.com/maxkuo-gc/echodraft/blob/main/docs/training.md#eagle-3-baseline
- Codigo echodraft: https://github.com/maxkuo-gc/echodraft
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper EchoDraft (arXiv 2605.09992): https://arxiv.org/abs/2605.09992
- vLLM PR #76282: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
