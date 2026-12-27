# felledsequoia/parakeet-tdt-0.6b-v2-onnx-q8

## Resumen
Este repositorio contiene una copia cuantizada a 8 bits del modelo ONNX `istupakov/parakeet-tdt-0.6b-v2-onnx`, que a su vez es la exportacion ONNX de NVIDIA Parakeet TDT 0.6B v2, un modelo de reconocimiento automatico del habla (ASR) en ingles de arquitectura NeMo Conformer-TDT. La publica el usuario felledsequoia como artefacto derivado pensado para su uso en el dictado por voz de escritorio wl-dictate.

La relevancia de esta variante concreta radica en la cuantizacion selectiva: solo las matrices `MatMul` del codificador se comprimen a 8 bits simetricos con bloque de 32 (`MatMulNBits`, que dispone de kernel CUDA en ONNX Runtime), mientras el resto del codificador queda en fp16 y la decodificacion conjunta se mantiene en fp32. El resultado es un codificador de 0,74 GB que conserva la exactitud del fp16 (WER 1,64 / 3,05 / 2,29 % en LibriSpeech) y un tiempo de decodificacion de 16 ms para 2 segundos de audio en una RTX 3090.

El modelo esta orientado a GPU NVIDIA mediante el `CUDAExecutionProvider` de ONNX Runtime. La libreria `onnx-asr` permite cargarlo con la etiqueta de cuantizacion `q8`. El repo ocupa 0,8 GB y se distribuye bajo licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (transcribe + duration + token, decodificacion conjunta) en formato ONNX |
| Parametros totales | 0,6 mil millones (nomenclatura del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; los articulos no indican duracion maxima) |
| Tipos de cuantizacion | q8 (8 bits simetrico, bloque 32) en los `MatMul` del codificador; el resto del codificador en fp16; `decoder_joint` en fp32 |
| Idiomas soportados | ingles (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (con `MatMulNBits`); `vocab.txt` y `config.json` adicionales |

## Arquitectura y entrenamiento
El modelo base es NVIDIA Parakeet TDT 0.6B v2, un sistema ASR end-to-end con arquitectura NeMo Conformer y esquema de decodificacion TDT (Token-and-Duration Transducer). La salida se obtiene mediante un decodificador conjunto (`decoder_joint`) que predice de forma coordinada el token y su duracion, lo que permite al modelo ajustar el paso temporal entre emisiones. En esta variante, el codificador emplea pesos fp16 excepto en las matrices `MatMul`, convertidas a 8 bits con cuantizacion simetrica por bloque de 32 y emitidas como operacion `MatMulNBits` para aprovechar el kernel CUDA de ONNX Runtime. El script de transformacion es `utils/parakeet_nbits.py` del repo wl-dictate, ejecutado con los argumentos `8 fp16`.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La unica informacion de evaluacion disponible es la medicion del autor sobre 320 clips de LibriSpeech (7.364 palabras) normalizados con el normalizador de ingles de Whisper: frente a fp32, fp16 e int8, la version q8 iguala al fp16 (WER 1,64 / 3,05 / 2,29 % en las particiones clean, other y long) y supera con claridad en latencia al int8 de cuartizacion uniforme (16 ms frente a 175 ms para 2 s de audio; 59 ms frente a 984 ms para 20 s).

## Capacidades
- Transcripcion de voz a texto en ingles (ASR end-to-end) con salida de texto plano.
- Reconocimiento de discurso continuo y de clips largos (evaluado hasta 20 s y mas en el caso de LibriSpeech long).
- Ejecucion en GPU NVIDIA mediante `CUDAExecutionProvider` de ONNX Runtime; el codificador usa `MatMulNBits`.
- Reduccion de huella de memoria: el codificador pasa de 2,48 GB (fp32) y 1,39 GB (fp16) a 0,74 GB; en wl-dictate el uso de VRAM tras cargar es de 1506 MiB frente a 2526 MiB en fp16.
- No incluye capacidades de vision, audio generativo, tool calling, agents ni razonamiento multilingue.

## Casos de uso
- Dictado por voz en escritorio: es el proposito original del repo en el proyecto wl-dictate; la decodificacion de 16 ms para 2 s de audio permite dictado en tiempo casi real sin bloquear la interfaz.
- Servicios de subtitulado en tiempo real en ingles: la combinacion de WER bajo (1,64 % en clean) y baja latencia permite generar subtitulos con retardo minimo en streaming.
- Transcripcion de reuniones y notas de voz: el modelo procesa clips de 20 s en 59 ms en RTX 3090 y mantiene WER 2,29 % en audio de locucion larga, adecuado para actas automaticas.
- Asistentes de voz para aplicaciones de linea de comandos o editores: la integracion ligera en ONNX y el bajo consumo de VRAM (1,5 GiB) permiten empotrarlo en herramientas de escritorio.
- Procesamiento por lotes de archivos de audio en GPU: al ser un unico grafo ONNX con `MatMulNBits`, se puede ejecutar con ONNX Runtime o envoltorios basados en el mismo sin stack PyTorch.
- Pipelines de compatibilidad offline/embebida: la variacion fp16/q8 estandarizada y el formato ONNX facilitan desplegar en entornos con requisitos de memoria acotada (siempre que haya GPU para no perder latencia).
- Evaluacion comparativa de cuantizaciones en ASR: el repo incluye las metricas de fp32/fp16/int8/q8, util como referencia para estudios de compresion en modelos transducer.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 3090 con ONNX Runtime 1.32 sobre 320 clips de LibriSpeech (7.364 palabras), normalizador de ingles de Whisper:

| Metrica | fp32 | fp16 | int8 | q8 (este repo) |
|---|---|---|---|---|
| Tamano del codificador | 2,48 GB | 1,39 GB | 0,64 GB | 0,74 GB |
| WER clean (%) | 1,64 | 1,64 | 1,71 | 1,64 |
| WER other (%) | 3,05 | 3,05 | 3,12 | 3,05 |
| WER long (%) | 2,34 | 2,29 | 2,40 | 2,29 |
| Decodificar 2 s de audio | 14 ms | 14 ms | 175 ms | 16 ms |
| Decodificar 20 s de audio | 63 ms | 57 ms | 984 ms | 59 ms |

No se han publicado resultados de benchmarks adicionales (comparativas con Whisper, Conformer u otros modelo) en la informacion disponible.

## Requisitos de hardware
- VRAM: 1506 MiB tras la carga en wl-dictate con q8, frente a 2526 MiB con fp16; el consumo crece con clips largos.
- GPU: el autor recomienda esta variante para CUDA (ONNX Runtime con `CUDAExecutionProvider`); la medicion se realizo en una RTX 3090. Otras GPU NVIDIA compatibles con CUDA no estan documentadas.
- Uso en CPU: funciona, pero tarda aproximadamente un 75 % mas que fp16; para CPU el autor indica que se use el int8 del repo original.
- GPU de consumo: con ~1,5 GiB de VRAM cabe en cualquier GPU NVIDIA de gama media con CUDA (por ejemplo, RTX 3060), aunque el autor solo ha medido en RTX 3090.
- Despliegue: libreria `onnx-asr` (cargando con etiqueta `q8` y providers CUDA), ONNX Runtime en general y el proyecto wl-dictate.
- Latencia: 16 ms para 2 s y 59 ms para 20 s en RTX 3090; la primera decodificacion de cada nueva longitud de clip es mas lenta que con fp16.
- Throughput: no disponible; no consta un valor de factor de tiempo real medido de forma agregada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felledsequoia/parakeet-tdt-0.6b-v2-onnx-q8 (este) | 0,6 B | no disponible | WER 1,64 / 3,05 / 2,29 %; 16 ms para 2 s | CC-BY-4.0 | Hugging Face (repo ONNX) |
| istupakov/parakeet-tdt-0.6b-v2-onnx (base ONNX) | 0,6 B | no disponible | fp32: 1,64 / 3,05 / 2,34 %; 14 ms para 2 s; fp16: 14 ms; int8: 175 ms | CC-BY-4.0 | Hugging Face |
| int8 del repo base | 0,6 B | no disponible | WER 1,71 / 3,12 / 2,40 %; 175 ms para 2 s en GPU; funcionamiento aceptable en CPU | CC-BY-4.0 | Hugging Face |

No se dispone de comparativas con modelos de la misma categoria (por ejemplo, familias Whisper o Conformer de NVIDIA no exportados) en la informacion provided.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no se puede usar para transcripcion multilingue sin otro modelo.
- La licencia CC-BY-4.0 obliga a atribuir a NVIDIA y a Ilya Stupakov (exportador ONNX); revisar los terminos de la licencia del modelo base NVIDIA al redistribuir.
- El rendimiento en CPU es peor que con el int8 del repositorio original (~75 % mas lento que fp16), por lo que no es una opcion optima para despliegue sin GPU.
- La primera decodificacion de cada longitud de clip nueva es mas lenta que con fp16, lo que puede afectar a aplicaciones que varian el tamano de los clips.
- El consumo de memoria crece con clips largos; no consta la duracion maxima segura.
- La cuantizacion de las matrices `MatMul` es simetrica por bloque de 32; no se detalla la precision de otros operadores en el codificador ni el impacto con audio fuera de dominio de LibriSpeech.
- Repo sin descargas ni likes al momento de la ficha; el artefacto es experimental y su mantenimiento depende del proyecto wl-dictate.
- No se dispone de informacion sobre sesgos del modelo base, riesgo de alucinaciones o composicion del dataset de entrenamiento.

## Enlaces
- Repo del modelo: https://huggingface.co/felledsequoia/parakeet-tdt-0.6b-v2-onnx-q8
- Modelo ONNX base: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v2-onnx
- Modelo NVIDIA original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Proyecto wl-dictate: https://github.com/felledsequoia/wl-dictate
- Script de cuantizacion: https://github.com/felledsequoia/wl-dictate/blob/main/utils/parakeet_nbits.py
