# Integral-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

`parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF` es una cuantizacion mixta en formato GGUF del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-unified-en-0.6b`, publicada por Integral-Inference. El modelo base es un FastConformer-RNNT unificado de 618 millones de parametros disenado por NVIDIA para transcripcion de audio en ingles a 16 kHz (entrada de 128 mel), con 24 capas de encoder, `d_model=1024`, `d_ff=4096`, 8 cabezas de atencion y un predictor de 2 capas con 640 unidades ocultas que emite tokens BPE (1024 + blank).

El checkpoint aplica una estrategia de precision mixta guiada por sensibilidad: 182 matrices lineales (78,69% de los parametros) se cuantizan a MXFP4, 82 proyecciones sensibles se mantienen en Q6_K (18,99%) y 9 tensores criticos (`pred.*`, `joint.*`, `enc.pre_encode.*`) permanecen en Q8_0 (2,12%). El resultado pesa 356,35 MiB (4,835 bits por peso, 3,32 veces menor que FP16) y esta pensado para motores como transcribe.cpp y Tacita.

Su relevancia practica es que, segun el autor, iguala o supera ligeramente al modelo FP16 sin cuantizar en dictado limpio, reuniones ruidosas AMI y voz a -20 dB, con cero alucinaciones en segmentos no verbales, y mantiene paridad entre ejecucion W4A8 (CPU) y W4A16 (Metal/Vulkan). Es una de las primeras cuantizaciones MXFP4 con GPTQ de segundo orden (Hessian en float64) disponibles para Parakeet en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT unificado (24 capas de encoder, `d_model=1024`, `d_ff=4096`, 8 cabezas, predictor de 2 capas con 640 unidades ocultas, 1024 BPE + blank, 128 mel a 16 kHz) |
| Parametros totales | 618.309.121 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (182 tensores, 486,54M params, 78,69%), Q6_K (82 tensores, 117,44M, 18,99%), Q8_0 (9 tensores, 13,12M, 2,12%), F32 (688 tensores, 1,20M, 0,19%); 4,835 bits por peso |
| Idiomas soportados | Ingles (`en`) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | GGUF (archivo `parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-d10.gguf`, 373.661.696 bytes) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNNT unificado: un encoder convolucional-aumentado con atencion (24 bloques, `d_model=1024`, `d_ff=4096`, 8 cabezas) seguido de un predictor RNN-T de 2 capas con 640 unidades ocultas y un joint network que produce 1024 tokens BPE mas el token blank. La entrada de audio se representa como 128 caracteristicas mel a 16 kHz. El checkpoint no es un reentrenamiento, sino una cuantizacion del modelo oficial de NVIDIA.

La cuantizacion se realizo con GPTQ de segundo orden usando Hessians de entrada en `float64` (265 matrices, 8,39 GB) calculadas sobre 300 enunciados disjuntos de GigaSpeech (34,1 minutos, sin solapamiento con los conjuntos de test). Cada una de las 182 matrices MXFP4 se resolvio con Cholesky (`dpotrf`) y `dtrsm`/`dgemm` en `float64`, con compensacion de error alineada a bloques MXFP4 de B=32 y busqueda de exponente E8M0 de segundo orden en `{e0-1, e0, e0+1}`. Se aplico un damping Tikhonov de `--damp 0.10`, que reduce el sobreajuste al subespacio nulo de calibracion limpia y mejora el rendimiento en audio ruidoso frente a `--damp 0.01`. El autor reporta 0 fallbacks de Cholesky y un residuo inverso maximo de `2,76e-13`; el error relativo ponderado por Hessian bajo de 7,851% (RTN) a 4,743% (GPTQ), con una reduccion media de MSE del 63,5% (hasta -91,9% en `enc.blocks.17.ff1.linear2`).

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto con tokens BPE).
- Manejo de audio limpio, reuniones ruidosas con multiples hablantes (AMI) y voz de baja amplitud (-20 dB).
- Cero alucinaciones en segmentos no verbales segun las pruebas del autor (18 clips no verbales evaluados).
- Inferencia en CPU (x86_64 y ARM64 con NEON, W4A8) y en GPU (Metal y Vulkan, W4A16).
- Integracion con los motores transcribe.cpp y Tacita mediante formato GGUF.
- No dispone de tool calling, modo thinking, vision, audio generativo ni capacidades de agente; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de dictado en aplicaciones de escritorio: el checkpoint esta optimizado para dictado limpio (4,14-4,18% WER segun el autor, por debajo de FP16 a 4,23%) y cabe en 356 MiB, lo que permite ejecutarlo en portatiles sin GPU dedicada.
- Actas de reuniones multihablante: el modelo mantiene 8,80-8,82% WER en AMI-1000, por debajo del modelo FP16 (8,91%), lo que lo hace apto para transcripcion de reuniones ruidosas en local.
- Subtitulado y transcripcion offline en dispositivos con recursos limitados: con 4,835 bpw y soporte W4A8 en ARM64 (NEON), puede desplegarse en Raspberry Pi o moviles para procesar audio sin conexion.
- Procesado de audio de baja amplitud: el modelo mantiene 16,50-16,73% WER a -20 dB, mejor que FP16 (17,24%), util para grabaciones de vigilancia o entrevistas con microfonos lejanos.
- Integracion en pipelines de transcripcion masiva en servidor: al ejecutarse en transcribe.cpp con cuantizacion MXFP4, reduce el consumo de memoria y ancho de banda frente a ONNX int8 (688 MB) y FP16 (1.181,6 MiB).
- Transcripcion en tiempo real en aplicaciones de accesibilidad: el bajo peso del modelo y la paridad entre backends permiten streaming de audio en CPU o GPU integrada sin depender de servicios en la nube.
- Evaluacion y prototipado de tecnicas de cuantizacion: el checkpoint incluye documentacion detallada del proceso (Hessians, GPTQ, E8M0) y sirve como referencia reproducible para investigadores que estudien cuantizacion de modelos ASR.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (WER, menor es mejor):

| Modelo | Tamano | Activaciones | FLEURS (647) | Dict `stream0` (24) | Dict raw | AMI-1000 | -20 dB quiet | Non-speech (18) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| ONNX int8 (`rqpw`) | 688 MB | INT8 | 3,60% | 4,28% | no disponible | 8,90% | no disponible | 0 |
| `F16-pw` (sin cuantizar) | 1.181,6 MiB | FP16 | 3,52% | 4,23% | 4,28% | 8,91% | 17,24% | 0 |
| `Q8_0-pw` | 629,9 MiB | W8A8 | 3,51% | 4,23% | 4,32% | 8,90% | 16,87% | 0 |
| `MXFP4-pw` (Blackwell CUDA) | 321,8 MiB | W4A4 | 3,70% | 5,07% | 6,55% | 9,85% | 20,26% | 0 |
| `MXFP4-pw` (RTN ciego) | 321,8 MiB | W4A8 | 3,56% | 4,37% | 5,86% | 9,28% | 18,54% | 0 |
| `MXFP4-GPTQ-pw` (`d=0.01`) | 321,9 MiB | W4A8 | 3,57% | 4,14% | 4,37% | 9,28% | 17,98% | 0 |
| `UD-MXFP4-Q6-GPTQ-d10` (este) | 356,35 MiB | W4A8 | no disponible | 4,18% | no disponible | 8,80% | 16,50% | 0 |
| `UD-MXFP4-Q6-GPTQ-d10` (este) | 356,35 MiB | W4A16 | no disponible | 4,14% | no disponible | 8,82% | 16,73% | 0 |

Notas: la tabla de la model card esta parcialmente truncada en la fuente; los valores de FLEURS y dictado raw para el checkpoint final no aparecen completos. El autor indica que el checkpoint supera a FP16 en dictado, AMI y -20 dB, y que W4A8 y W4A16 difieren en 0,02-0,05 puntos porcentuales.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 356 MiB para los pesos en GGUF; con overhead de runtime y buffers de audio, se puede ejecutar en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan (AMD, Intel, NVIDIA) para W4A16; en NVIDIA Blackwell (`sm_120`) el path CUDA MMQ de `ggml` fuerza W4A4, lo que degrada la precision segun el autor.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU consumer con mas de 1 GB de VRAM (RTX 3060, RTX 4090, Apple M1/M2/M3, Steam Deck, entre otras).
- Despliegue: transcribe.cpp y Tacita; tambien es compatible con runtimes GGUF que soporten MXFP4, Q6_K y Q8_0.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER dictado | WER AMI | Licencia | Formato |
|---|---|---|---|---|---|---|
| `Integral-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF` | 618M (4,835 bpw) | no disponible | 4,14-4,18% | 8,80-8,82% | NVIDIA Open Model License | GGUF |
| `nvidia/parakeet-unified-en-0.6b` (FP16) | 618M | no disponible | 4,23% | 8,91% | NVIDIA Open Model License | safetensors/ONNX |
| `Q8_0-pw` (mismo modelo base) | 618M (8-bit) | no disponible | 4,23% | 8,90% | NVIDIA Open Model License | GGUF |
| ONNX int8 (`rqpw`) | 618M (INT8) | no disponible | 4,28% | 8,90% | NVIDIA Open Model License | ONNX |

Todas las alternativas comparten el mismo modelo base; la diferencia esta en el formato y la precision. La cuantizacion MXFP4+Q6+Q8 reduce el tamano a la mitad respecto a Q8_0 y a un tercio respecto a FP16, con WER igual o ligeramente inferior.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Es un modelo ASR puro: no genera texto libre, no admite tool calling ni razonamiento multi-paso.
- La licencia NVIDIA Open Model License impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- En NVIDIA Blackwell (`sm_120`), el path CUDA MMQ de `ggml` ejecuta W4A4 y degrada la precision (5,07% en dictado frente a 4,14-4,18% con W4A8/W4A16); se recomienda forzar W4A8 o W4A16 si el hardware lo permite.
- El checkpoint se construyo con 300 enunciados de GigaSpeech como calibracion; el rendimiento en dominios muy alejados (acentos no vistos, audio telefonico de baja calidad) no esta documentado.
- La model card esta parcialmente truncada en la fuente, por lo que faltan algunos valores de benchmark (FLEURS y dictado raw del checkpoint final).
- No se dispone de datos sobre latencia, throughput ni consumo energetico.
- El modelo puede alucinar en audio con ruido extremo o segmentos ambiguos, aunque el autor reporta cero alucinaciones en los 18 clips no verbales evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/Integral-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Motor Tacita: https://gitlab.com/integral-inference/tacita
