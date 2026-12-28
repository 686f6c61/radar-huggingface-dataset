# Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm

## Resumen

`Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm` es un modelo borrador (draft model) de tipo EAGLE-3 disenado para acelerar la decodificacion de `Qwen/Qwen3-ASR-1.7B` en vLLM mediante decodificacion especulativa. Lo publica Maxkuo y no es un modelo de reconocimiento de voz autonomo: predice los siguientes tokens del LLM interno de Qwen3-ASR-1.7B, y el modelo de Qwen verifica esas predicciones en una sola pasada y conserva solo las que acepta.

Corresponde a la variante base "EAGLE-3 + post-norm" del informe tecnico EchoDraft. Frente al EAGLE-3 estandar, normaliza el estado que se propaga entre predicciones y las tres capas de Qwen que lee. Su checkpoint para vLLM tiene 71,3 M de parametros y un repositorio de 0,7 GB, y se carga con el metodo `eagle3` de configuracion especulativa de vLLM (probado con vLLM 0.35.0rc1).

Su relevancia practica es el ahorro de latencia en transcripcion: con 5 predicciones y embeddings de audio pasados al borrador, alcanza un speedup de 1,54x por peticion completa frente a 1,26x sin ellos, con medias de 3,90 tokens por ronda (frente a 1,0 sin modelo borrador). Para uso en PyTorch y MLX el autor recomienda una variante alternativa, EchoDraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador EAGLE-3 para decodificacion especulativa (multi-capa, con post-normalizacion), asociado a `Qwen/Qwen3-ASR-1.7B` |
| Parametros totales | 71,3 M (checkpoint para vLLM, incluye las filas de salida de los tokens que puntua; 532.721.888 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); Apache 2.0 para el codigo y las filas de salida procedentes de Qwen3-ASR |
| Formato de pesos | safetensors + config.json (formato vLLM); copia adicional en `qwen3-asr-draft/` en el formato del codigo de entrenamiento |

## Arquitectura y entrenamiento

Se trata de un modelo borrador EAGLE-3 con post-normalizacion: predice los tokens siguientes del modelo Qwen3-ASR-1.7B a partir del estado oculto que se propaga entre rondas y de las tres capas de Qwen que lee. La post-normalizacion actua tanto sobre ese estado propagado como sobre las representaciones de las tres capas. El modelo base Qwen3-ASR-1.7B permanece congelado, de modo que el borrador aprende a predecir lo que el propio Qwen escribe; no se usan transcripciones humanas como objetivo.

Los datos de entrenamiento son `Maxkuo/Qwen3-ASR-draft-train`: 223 horas de audio en ingles y chino procedentes de nueve corpus publicos, con 127.948 segmentos, de los que 1.185 quedan reservados y el resto se usan durante 10 epocas. Ningun conjunto de test esta incluido en el entrenamiento. La revision objetivo de Qwen3-ASR-1.7B es `7278e1e7`. No se documenta en la informacion disponible el uso de RLHF o DPO, ni la funcion de perdida concreta, ni el detalle de la arquitectura interna (numero de capas, dimension del estado).

## Capacidades

- Prediccion especulativa de tokens para `Qwen/Qwen3-ASR-1.7B` en vLLM con el metodo `eagle3`.
- No realiza transcripcion por si mismo: requiere cargarse junto al modelo oficial Qwen3-ASR-1.7B, cuyas decisiones de tokens determinan la salida final.
- Modelo de borrador de paso unico (un prognosticador por ronda) con propagacion de estado entre rondas, propio del diseno EAGLE-3.
- Acepta `num_speculative_tokens` configurable (evaluado entre 1 y 8 predicciones por ronda en el informe).
- Mejora su tasa de acierto si vLLM le pasa los embeddings de audio (funcionalidad pendiente de fusionar en vLLM, PR #76282).
- Alcance linguistico limitado a chino e ingles.
- No dispone de tool calling, capacidades de agente, modo thinking, vision ni audio de forma autonoma; su unica funcion es acelerar el decodificador del modelo base.

## Casos de uso

- Transcripcion de voz en tiempo real con baja latencia: integrando el modelo con Qwen3-ASR-1.7B en vLLM, la decodificacion especulativa con 5 predicciones reduce la latencia por peticion hasta 1,54x, util en subtitulado o asistencia por voz donde el tiempo de respuesta es critico.
- Procesado por lotes de audio a gran escala: el speedup por peticion se traduce en mayor throughput al transcribir horas de audio de entrevistas, podcasts o llamadas, siempre que el cuello de botella sea la decodificacion del LLM y no el codificador de audio.
- Asistentes de voz para atencion al cliente: combinando el modelo base con el borrador se puede mantener un despliegue ya existente de Qwen3-ASR y mejorar la latencia sin cambiar el modelo de reconocimiento ni la calidad de la transcripcion, porque cada token final lo decide Qwen.
- Sistemas de transcripcion de reuniones (ingles y chino): los conjuntos de evaluacion incluyen reuniones (AliMeeting, AISHELL-4, AMI), donde el modelo mantiene medias de 3,90 tokens por ronda con 5 predicciones, aunque con menor ganancia que en habla leida.
- Evaluacion de tecnicas de decodificacion especulativa: al ser la variante base "EAGLE-3 + post-norm" del informe EchoDraft, sirve como punto de partida reproducible para investigar mejoras en borradores de ASR.
- Reentrenamiento para dominios propios: el codigo de entrenamiento (`qwen3-asr-draft`) permite entrenar un borrador equivalente para otra revision o ajuste de Qwen3-ASR-1.7B con datos propios de audio.

## Benchmarks y rendimiento

El informe proporciona un benchmark de speedup en vLLM (RTX 3060 Ti, 5 predicciones, una peticion a la vez, 40 segmentos de cada uno de seis conjuntos de test de ingles y chino):

| Configuracion | Tokens por ronda | Speedup por peticion completa |
|---|---|---|
| vLLM sin cambios | 2,91 | 1,26x |
| vLLM con embeddings de audio pasados al borrador | 3,92 | 1,54x |

Tokens por ronda medidos offline con embeddings de audio (sin modelo borrador el valor es 1):

| Conjunto de test | 1 pred. | 2 pred. | 3 pred. | 5 pred. | 8 pred. |
|---|---|---|---|---|---|
| LibriSpeech test-clean (ingles, leido) | 1,90 | 2,71 | 3,44 | 4,71 | 6,22 |
| LibriSpeech test-other (ingles, leido) | 1,87 | 2,63 | 3,30 | 4,41 | 5,59 |
| AISHELL-1 test (mandarin, leido) | 1,80 | 2,45 | 2,99 | 3,78 | 4,43 |
| AliMeeting (reuniones, mandarin) | 1,77 | 2,40 | 2,89 | 3,53 | 4,07 |
| AISHELL-4 test (reunion, mandarin) | 1,74 | 2,34 | 2,75 | 3,32 | 3,76 |
| AMI (reuniones, ingles) | 1,79 | 2,43 | 2,93 | 3,66 | 4,35 |
| Media | 1,81 | 2,49 | 3,05 | 3,90 | 4,73 |

No se han publicado resultados de benchmarks de calidad (WER u otras metricas) en la informacion disponible; el modelo no afecta a la transcripcion final, solo a la velocidad.

## Requisitos de hardware

- VRAM para inferencia: no se dispone de cifra oficial. El checkpoint ocupa 532.721.888 bytes (unos 0,53 GB sin contar overhead), pero el consumo real depende del modelo base Qwen3-ASR-1.7B y de vLLM, no del borrador.
- GPU recomendadas: no hay recomendaciones publicadas. Las mediciones se realizaron en una RTX 3060 Ti, lo que indica que el borrador pueden cargarlo GPUs de gama media con el modelo base.
- Cabe en GPUs de consumo: si, en el caso probado (RTX 3060 Ti), siempre que el modelo base Qwen3-ASR-1.7B tambien quepa con el margen de cache de KV de vLLM.
- Opciones de despliegue: vLLM (unica opcion documentada y probada, con `--speculative-config` metodo `eagle3` y `num_speculative_tokens`). Para PyTorch y MLX el autor remite a `Maxkuo/Qwen3-ASR-1.7B-EchoDraft`. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se publica el speedup relativo (1,26x-1,54x por peticion en la configuracion medida); no hay valores absolutos de latencia o throughput.
- Requiere vLLM 0.35.0rc1 o compatible; sin el PR #76282 pendiente, el borrador recibe un speedup menor.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm` | 71,3 M | Borrador EAGLE-3 para ASR en vLLM | No disponible | CC BY-SA 4.0 | Hugging Face, vLLM |
| `Maxkuo/Qwen3-ASR-1.7B-EchoDraft` | No disponible | Borrador EAGLE-3 variante EchoDraft, mas rapido en PyTorch/MLX | No disponible | No disponible | Hugging Face |
| EAGLE-3 estandar (baseline del informe) | No disponible | Metodo de decodificacion especulativa generico | No disponible | No disponible | Documentado en arXiv 2503.01840 |
| `Qwen/Qwen3-ASR-1.7B` | Modelo base (no se usa como borrador) | Modelo ASR completo | No disponible | Apache 2.0 (filas de salida) | Hugging Face |

La comparativa de rendimiento entre EchoDraft y esta variante base no esta cuantificada en la informacion disponible; el autor solo indica que EchoDraft es mas rapido en PyTorch y MLX.

## Limitaciones y advertencias

- No es un modelo de reconocimiento de voz: no transcribe por si solo y solo funciona con la revision `7278e1e7` o compatible de Qwen3-ASR-1.7B. Usarlo con otro modelo produce predicciones sin sentido.
- Licencia CC BY-SA 4.0 para los pesos: impone atribucion y que las obras derivadas se compartan con la misma licencia, lo que debe revisarse antes de uso comercial o de redistribucion. Las filas de salida derivadas de Qwen3-ASR estan bajo Apache 2.0.
- Cobertura linguistica restringida a chino e ingles; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinacion: no aplica en el sentido habitual, porque la salida final la decide el modelo base; el unico riesgo es una tasa de aceptacion baja en dominios o acentos distintos de los datos de entrenamiento (habla leida y reuniones de ingles y chino).
- Requiere una version reciente de vLLM (probado en 0.35.0rc1) y, sin el PR #76282, el speedup cae de 1,54x a 1,26x.
- Las mediciones de speedup son de una peticion a la vez en una RTX 3060 Ti; no hay datos de rendimiento con batching concurrente.
- Commit de Qwen3-ASR concreto como objetivo: cambios en el modelo base invalidan el borrador y exigen reentrenarlo.
- Sin datos publicados de cuantizacion ni de uso en GPUs de centros de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-eagle3-postnorm
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Conjunto de datos: https://huggingface.co/datasets/Maxkuo/Qwen3-ASR-draft-train
- Informe tecnico EchoDraft: https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/EchoDraft-report.pdf
- Guia de entrenamiento: https://github.com/maxkuo-gc/qwen3-asr-draft/blob/main/docs/training.md#eagle-3-baseline
- Repositorio de codigo: https://github.com/maxkuo-gc/qwen3-asr-draft
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Paper EchoDraft: https://arxiv.org/abs/2605.09992
- PR de vLLM con embeddings de audio: https://github.com/vllm-project/vllm/pull/76282
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
