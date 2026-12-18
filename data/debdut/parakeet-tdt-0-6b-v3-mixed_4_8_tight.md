# debdut/parakeet-tdt-0.6b-v3-mixed_4_8_tight

## Resumen

`debdut/parakeet-tdt-0.6b-v3-mixed_4_8_tight` es una conversion al formato MLX del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`. El autor del repositorio, debdut, publica una version cuantizada en safetensors para ejecucion en Apple Silicon mediante el framework MLX, con un esquema de cuantizacion mixto de 4 y 8 bits (`mixed_4_8_tight`) que reduce el peso en disco a unos 401 MB con una media de 5,12 bits por parametro.

El modelo resuelve transcripcion de voz a texto con marcas de tiempo, puntuacion y capitalizacion, cubriendo 25 idiomas europeos. Su interes practico reside en que permite ejecutar un ASR de calidad cercana a estado del arte de forma local en un Mac con memoria unificada, con un RTFx de 64,4 (es decir, transcribe unas 64 veces mas rapido que tiempo real en el hardware de prueba) y un WER global del 5,29 %. La arquitectura subyacente es FastConformer con decodificacion TDT (Token-and-Duration Transducer) y duraciones `[0,1,2,3,4]`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (Token-and-Duration Transducer), duraciones `[0,1,2,3,4]` |
| Parametros totales | 116.115.902 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/8 bits (`mixed_4_8_tight`), media de 5,12 bits por parametro |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | no disponible |
| Formato de pesos | Safetensors en formato MLX |
| Tamano en disco | 401,2 MB (repo de 0,4 GB) |
| Pipeline | no disponible (tarea ASR) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un sistema ASR basado en FastConformer (una variante de Conformer con atencion de complejidad lineal por bloques) acoplado a un decodificador TDT. La decodificacion TDT predice conjuntamente el token y la duracion del salto, lo que reduce el numero de pasos de decodificacion frente a un RNN-T clasico y mejora el rendimiento en inferencia. El modelo conserva las capacidades de puntuacion, capitalizacion y emision de marcas de tiempo (`--timestamps`), asi como la evaluacion por lotes y mediante manifiesto (`--manifest`).

Este repositorio no es un entrenamiento nuevo, sino una conversion y cuantizacion del checkpoint original de NVIDIA al formato MLX. La cuantizacion `mixed_4_8_tight` asigna 4 o 8 bits por capa segun sensibilidad, logrando una media de 5,12 bits y un peso de 401,2 MB. No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion del corpus, uso de RLHF o fine-tuning supervisado) en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos.
- Emision de marcas de tiempo por segmento mediante la opcion `--timestamps`.
- Puntuacion y capitalizacion automaticas en la salida.
- Decodificacion TDT con duraciones `[0,1,2,3,4]`, que reduce pasos de inferencia.
- Evaluacion por lotes y mediante manifiesto (`--manifest`).
- Ejecucion local en Apple Silicon via MLX.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio en un Mac sin enviar datos a la nube, con marcas de tiempo utiles para alinear transcripcion y grabacion.
- Subtitulado automatico de video: las marcas de tiempo y la puntuacion permiten generar ficheros de subtitulos con segmentacion temporal directamente desde el audio.
- Atencion al cliente con transcripcion de llamadas: el soporte multilingue (25 idiomas) permite transcribir conversaciones en distintos mercados europeos para su posterior analisis.
- Generacion de actas y busqueda sobre audio archivado: la transcripcion local con timestamps facilita indexar grabaciones y localizar fragmentos concretos.
- Prototipado de asistentes de voz en Apple Silicon: al ejecutarse en MLX con ~854 MB de memoria pico, es adecuado para pruebas en portatiles Mac sin GPU dedicada.
- Evaluacion comparativa de ASR: el soporte de manifiestos permite ejecutar el modelo sobre corpus de prueba y calcular WER/CER por idioma.
- Pipelines de accesibilidad: transcripcion en tiempo real de contenido audiovisual para personas con discapacidad auditiva, con un RTFx de 64,4 que deja margen para procesar varios flujos.

## Benchmarks y rendimiento

Datos publicados en la model card del repositorio (hardware de prueba no especificado):

| Metrica | Valor |
|---|---|
| Bits medios por parametro | 5,12 |
| Tamano en disco | 401,2 MB |
| Memoria pico | 853,7 MB |
| Tiempo de carga | 0,02 s |
| RTFx | 64,4 |
| WER global | 5,29 % |
| CER global | 1,83 % |

WER / CER por idioma:

| Idioma | WER | CER |
|---|---:|---:|
| Aleman (de) | 5,4 % | 1,2 % |
| Ingles (en) | 4,5 % | 1,6 % |
| Espanol (es) | 5,1 % | 2,4 % |
| Frances (fr) | 9,0 % | 2,2 % |
| Italiano (it) | 0,0 % | 0,0 % |
| Portugues (pt) | 7,6 % | 3,7 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria pico en inferencia: 853,7 MB segun la model card, lo que permite ejecucion en equipos con poca memoria unificada.
- Peso en disco: 401,2 MB en cuantizacion `mixed_4_8_tight`.
- Hardware objetivo: Apple Silicon (MLX); no se documenta soporte para CUDA ni para GPUs NVIDIA en este repositorio.
- Cabe en cualquier Mac con Apple Silicon (M1 o superior), incluidos modelos con 8 GB de memoria unificada.
- Despliegue: script `scripts/parakeet_tdt_mlx_infer.py` incluido en el repo; descarga via `hf download` con endpoint local.
- Latencia y throughput: RTFx de 64,4 y carga de 0,02 s en el entorno de prueba del autor; no se especifica el chip concreto.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia cualitativa, el modelo base `nvidia/parakeet-tdt-0.6b-v3` es la version oficial en PyTorch/NVIDIA, mientras que este repositorio ofrece una conversion MLX cuantizada para Apple Silicon; no se han publicado metricas comparativas entre ambas versiones en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| `debdut/parakeet-tdt-0.6b-v3-mixed_4_8_tight` | 116.115.902 | no disponible | no disponible | Safetensors MLX |
| `nvidia/parakeet-tdt-0.6b-v3` | no disponible | no disponible | no disponible | no disponible |
| Alternativas adicionales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta indicada en la informacion disponible; es imprescindible verificar la licencia del modelo base `nvidia/parakeet-tdt-0.6b-v3` antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; no hay evidencia de validacion externa de la conversion.
- La cuantizacion mixta 4/8 bits puede degradar la precision frente al checkpoint original; no se publican comparativas de WER entre la version cuantizada y la original.
- El WER en frances (9,0 %) y portugues (7,6 %) es notablemente superior al de ingles (4,5 %), por lo que el rendimiento no es uniforme entre idiomas.
- El valor de WER/CER de 0,0 % en italiano resulta sospechoso y probablemente refleje un conjunto de evaluacion muy reducido; conviene tratarlo con cautela.
- Solo se documenta ejecucion en MLX (Apple Silicon); no hay soporte declarado para CUDA, vLLM, llama.cpp u otros runtimes.
- No se documentan sesgos, comportamiento ante audio ruidoso, ni limites de duracion de audio por inferencia.
- El pipeline no esta declarado en el Hub, lo que puede complicar la integracion automatica con herramientas que dependen de ese metadato.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/debdut/parakeet-tdt-0.6b-v3-mixed_4_8_tight
- Modelo base: `nvidia/parakeet-tdt-0.6b-v3` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
