# davia1337/Fonlume-2-ASR-2B

## Resumen

Fonlume 2 ASR 2B es un adaptador LoRA experimental para reconocimiento automatico del habla (ASR) en portugues brasileno e ingles, publicado por el usuario davia1337 sobre el modelo base CohereLabs/cohere-transcribe-2.0. No es un modelo completo, sino una actualizacion de bajo rango (131.072 parametros entrenables en FP32) que se aplica sobre el decodificador del reconocedor original con una fuerza de 0,25. Su objetivo es mejorar la precision de palabras en dictado en portugues, especialmente en condiciones de ruido, manteniendo los pesos originales congelados.

La relevancia de esta ficha es acotada y debe entenderse como una nota tecnica de investigacion: el propio autor documenta que la mejora es marginal (una reduccion media de 0,016 puntos porcentuales en el conjunto limpio adicional, por debajo del objetivo de 0,25) y que el adaptador degrada la puntuacion en portugues (la cobertura de signos cae de 61 a 46 clips). El modelo se distribuye en formato MLX de 6 bits para Apple Silicon, con licencia Apache 2.0, y no incluye pesos fundacionales ni grabaciones de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el decodificador de CohereLabs/cohere-transcribe-2.0 (transformer encoder-decoder para ASR); LoRA en 8 proyecciones cross-attention query y value, rango 4, alpha 8 |
| Parametros totales | 131.072 parametros entrenables en el adaptador (FP32); tamano total del modelo base no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de entrada de hasta 35 segundos (mono, 16 kHz); decodificacion con parada a 112 tokens |
| Tipos de cuantizacion | Base en MLX de 6 bits; adaptador en FP32 |
| Idiomas soportados | Portugues brasileno (pt) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA); pesos base en BF16/MLX 6-bit no incluidos en el repo |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base CohereLabs/cohere-transcribe-2.0, un reconocedor de voz de tipo encoder-decoder transformer. La actualizacion LoRA se aplica unicamente a las ocho proyecciones cross-attention de query y value del decodificador, con rango 4 y alpha 8, dejando congelados los pesos BF16 originales del modelo base. El entrenamiento se realizo en una A100 con Adam, 64 pasos, tasa de aprendizaje 0,00015, tamano de batch 4 y semilla 315.

Los datos de entrenamiento consistieron en 128 lecturas publicas en portugues brasileno y 128 en ingles (59 minutos en total), con atribucion y seleccion de MLS y LibriSpeech documentadas en el repositorio del autor. No se distribuye audio en el repositorio. El adaptador se evalua con fuerza 0,25 sobre una conversion MLX de 6 bits del modelo base, con idioma conocido, decodificacion verbatim y filtro de silencio digital.

## Capacidades

- Reconocimiento automatico del habla (ASR) en portugues brasileno e ingles sobre audio mono de 16 kHz y hasta 35 segundos.
- Dictado de voz con decodificacion verbatim y parada a 112 tokens.
- Mejora documentada en precision de palabras en portugues bajo ruido blanco sintetico a 10 dB (errores reducidos de 72 a 67 sobre 1.033 palabras).
- Rendimiento identico al modelo base en ingles limpio.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.
- Capacidades multilingues limitadas a los dos idiomas indicados; no hay validacion de otros idiomas.

## Casos de uso

- Dictado en portugues brasileno en Apple Silicon: el adaptador se ejecuta sobre MLX 6-bit en un M4 Pro con latencias p50/p95 de 484/773 ms en portugues, adecuado para transcripcion de notas de voz cortas en local.
- Transcripcion de lecturas y audiolibros: el modelo se entreno con lecturas publicas de MLS y LibriSpeech, por lo que encaja en la transcripcion de voz leida en portugues e ingles.
- Evaluacion de investigacion en ASR: sirve como banco de pruebas reproducible para medir el efecto de adaptadores LoRA de bajo rango sobre un reconocedor congelado, con scripts y mediciones publicados por el autor.
- Prototipado de pipelines de dictado offline: al no requerir descargas autenticadas y usar HF_HUB_OFFLINE, permite pruebas reproducibles en entornos aislados.
- Transcripcion de conversaciones en portugues con revision humana: el autor documenta un WER de 6,89% en la muestra NURC-SP, util como punto de partida si se mantiene la revision activada.
- Comparacion de configuraciones de cuantizacion: el adaptador se evalua sobre MLX 6-bit, lo que permite contrastar el impacto de la cuantizacion en la precision del reconocedor.

## Benchmarks y rendimiento

Resultados publicados por el autor (unidad de referencia: palabra tras normalizar mayusculas y eliminar puntuacion):

| Muestra | Errores base | Errores adaptado | WER adaptado |
|---|---:|---:|---:|
| Lecturas en portugues (100) | 98 / 3.095 | 97 / 3.095 | 3,13% |
| Lecturas en ingles (100) | 37 / 2.162 | 37 / 2.162 | 1,71% |
| Subconjunto NURC-SP (100) | 132 / 1.915 | 132 / 1.915 | 6,89% |
| Hablante brasileno EdAcc (16) | 36 / 360 | 36 / 360 | 10,00% |
| Lecturas adicionales en portugues | 161 / 3.195 | 160 / 3.195 | 5,01% |
| Lecturas adicionales en ingles | 37 / 2.067 | 37 / 2.067 | 1,79% |
| Conversacion NURC-SP | 132 / 1.915 | 132 / 1.915 | 6,89% |
| EdAcc, hablante brasileno de ingles | 36 / 360 | 36 / 360 | 10,00% |
| EdAcc, interlocutor | 22 / 279 | 22 / 279 | 7,89% |

En ruido blanco sintetico a 10 dB, los errores en portugues bajaron de 72 a 67 sobre 1.033 palabras. En las 32 lecturas limpias correspondientes, ambos sistemas cometieron 61 errores. La reduccion media entre idiomas en el conjunto limpio adicional fue de 0,016 puntos porcentuales, por debajo del objetivo de 0,25. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base se ejecuta en MLX 6-bit y el adaptador anade 131.072 parametros en FP32, por lo que el consumo dominante es el del modelo base cuantizado.
- GPU recomendadas: Apple Silicon (mediciones en M4 Pro); el entrenamiento se realizo en A100.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: runtime MLX del repositorio nexo-model (script `fonlume.py asr`), con soporte para modo `--base` y `HF_HUB_OFFLINE=1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M4 Pro con uso ocasional concurrente de GPU, p50/p95 de 484/773 ms en portugues y 266/573 ms en ingles sobre las lecturas adicionales (excluye captura de microfono, carga y edicion). En la comparativa de la version anterior, la latencia en portugues fue de 319 ms en p50 y 402 ms en p95 con modelo caliente y forma de onda en memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fonlume 2 ASR 2B (adaptador) | 131.072 entrenables sobre base | Audio hasta 35 s | WER 3,13% pt / 1,71% en lecturas; 6,89% NURC-SP | Apache 2.0 | Hugging Face (MLX) |
| CohereLabs/cohere-transcribe-2.0 (base) | No disponible | No disponible | Practicamente identico al adaptador en las muestras evaluadas | No disponible en la informacion | Hugging Face |
| mlx-community/cohere-transcribe-2.0-6bit | No disponible | No disponible | Base cuantizada usada en la evaluacion | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros reconocedores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora es marginal: reduccion media de 0,016 puntos porcentuales en el conjunto limpio adicional, por debajo del objetivo de 0,25 puntos.
- Degrada la puntuacion en portugues: los clips con coma, punto, interrogacion o exclamacion caen de 55 a 36 sobre 100.
- Puede omitir fechas y numeros: en una fecha grabada, el modelo base elimino el dia y conservo "1773"; el adaptador tambien elimino el ano.
- Alucinacion en entrada silenciosa o de baja energia: ambos sistemas emitieron texto en 7 de 36 ensayos de no-habla tras el filtro de silencio digital.
- La validacion de acentos es insuficiente: un unico hablante brasileno no permite validar robustez de acentos; la prueba de acento cubre una sola conversacion.
- Las grabaciones adicionales usaron voces familiares al entrenamiento, lo que puede sobreestimar el rendimiento.
- El autor recomienda mantener la revision humana activada y no implica respaldo para produccion.
- El repositorio no contiene pesos fundacionales ni grabaciones privadas; es necesario descargar el modelo base por separado.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el estado experimental y las limitaciones documentadas desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davia1337/Fonlume-2-ASR-2B
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion MLX 6-bit del base: https://huggingface.co/mlx-community/cohere-transcribe-2.0-6bit
- Repositorio del autor: https://github.com/davi-1337/nexo-model
- Ejemplos de benchmark y escucha: https://github.com/davi-1337/nexo-model/tree/352359fdbc89a1cd6dc089ec27a3b92e42b0a56a/lab/asrbench
- Mediciones y limitaciones: https://github.com/davi-1337/nexo-model/blob/352359fdbc89a1cd6dc089ec27a3b92e42b0a56a/research/asrbench.md
- Receta de entrenamiento: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/lab/linux/cohere
- Atribucion y seleccion de datos: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/lab/speech/DATA.md
- Resultados y limitaciones de la version anterior: https://github.com/davi-1337/nexo-model/tree/c77d2ec85b08f6762c9058f792ba2876a391ad85/research/large-results.md
- Revision anterior del modelo: https://huggingface.co/davia1337/Fonlume-2-ASR-2B/tree/6f8d0f166df6b1e8e1fbd915e3629a69b92cfae9
