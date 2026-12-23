# Integral-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF

## Resumen

`parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF` es una cuantización mixta en formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-unified-en-0.6b`, publicada por Integral-Inference. El modelo base es un FastConformer-RNNT de NVIDIA con 618.309.121 parámetros, 24 capas de encoder, `d_model=1024`, `d_ff=4096` y 8 cabezas de atención, entrenado para transcripción de inglés a 16 kHz con 128 bandas mel y un vocabulario de 1024 tokens BPE más blank.

La relevancia de este checkpoint reside en la estrategia de cuantización: combina capas en MXFP4 (4 bits), Q6_K y Q8_0 con GPTQ de segundo orden (Hessian Cholesky en `float64`) y búsqueda de escalas E8M0, logrando 4,835 bits por peso y un tamaño de 356,35 MiB (3,32x menor que FP16). Según la model card, iguala o supera ligeramente a FP16 en dictado, reuniones AMI con ruido y voz a -20 dB, con cero alucinaciones en segmentos no speech.

Está pensado para su uso en `transcribe.cpp` y en la aplicación Tacita (Windows, macOS, Linux, con soporte móvil en camino), lo que lo convierte en una opción práctica para transcripción local en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-RNNT (Unified), 24 capas de encoder, `d_model=1024`, `d_ff=4096`, 8 cabezas, predictor de 2 capas con 640 de dimensión oculta, vocabulario de 1024 BPE + blank |
| Parametros totales | 618.309.121 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio no especificada en la información) |
| Tipos de cuantizacion | MXFP4 (182 tensores, 486,54M params, 78,69%), Q6_K (82 tensores, 117,44M, 18,99%), Q8_0 (9 tensores, 13,12M, 2,12%), F32 (688 tensores, 1,20M, 0,19%); 4,835 bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | GGUF (archivo `parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-d10.gguf`, 373.661.696 bytes, 356,35 MiB) |

## Arquitectura y entrenamiento

El modelo base es un FastConformer-RNNT unificado de NVIDIA: un encoder Conformer con 24 bloques, `d_model=1024`, `d_ff=4096` y 8 cabezas de atención, acoplado a un predictor RNNT de 2 capas con dimensión oculta 640 y un decoder conjunto. La entrada es audio de 16 kHz con 128 bandas mel y la salida es texto tokenizado con 1024 BPE más blank. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo original.

La cuantización se realizó con GPTQ de segundo orden usando Hessians de entrada en `float64` (8,39 GB en 265 matrices) recolectados en una RTX 5090 mediante `cuBLAS Sgemm` sobre 300 enunciados disjuntos de GigaSpeech (34,1 min). Cada matriz MXFP4 se cuantizó con `cuSOLVER dpotrf` y `cuBLAS dtrsm`/`dgemm` en `float64`, compensación de error alineada a bloques MXFP4 de `B=32` y búsqueda de exponentes E8M0 de segundo orden sobre `{e0-1, e0, e0+1}`. Se aplicó damping de Tikhonov `--damp 0.10` para evitar sobreajuste al subespacio nulo limpio de calibración. La asignación de precisión es guiada por sensibilidad: `pred.*`, `joint.*` y `enc.pre_encode.*` en Q8_0; `attn.linear_out`, `attn.linear_pos` y `conv.pointwise2` de los 24 bloques más `ff1.linear2` y `ff2.linear2` de los bloques 16, 19, 21, 22 y 23 en Q6_K; el resto de capas lineales en MXFP4; normas, sesgos y convoluciones depthwise en F32.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz.
- Transcripción de dictado limpio, reuniones multihablante con ruido (AMI) y voz de baja intensidad (-20 dB).
- Salida en texto con tokenización BPE (1024 tokens + blank).
- Cero alucinaciones en segmentos no speech según la model card (18 pruebas).
- Inferencia local en CPU (W4A8 con activaciones Q8_0 en x86_64/ARM64), Apple Metal y AMD Vulkan (W4A16 con activaciones FP16).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Dictado local en escritorio: integrar el GGUF en `transcribe.cpp` o Tacita para transcripción en tiempo real en Windows, macOS y Linux con 356 MiB de pesos, sin necesidad de GPU dedicada.
- Reuniones multihablante con ruido: el checkpoint mantiene 8,80% WER en AMI-1000 (frente a 8,91% de FP16), lo que lo hace adecuado para diarización y transcripción de llamadas o reuniones grabadas.
- Subtitulado y transcripción offline en dispositivos móviles: el tamaño reducido y la paridad W4A8/W4A16 permiten desplegarlo en iOS y Android (soporte anunciado por Tacita).
- Procesado de audio de baja intensidad: útil para grabar voz a -20 dB (16,50% WER en W4A8), escenario típico de micrófonos lejanos o vigilancia.
- Pipelines de accesibilidad: transcripción de voz a texto en aplicaciones para personas con discapacidad auditiva en entornos con recursos limitados.
- Automatización de notas de voz: transcripción por lotes de grabaciones en servidores CPU x86_64/ARM64 usando activaciones Q8_0, con 4,835 bpw y sin GPU.
- Integración en asistentes de voz locales: como primer eslabón ASR en un pipeline que luego pase el texto a un LLM, aprovechando el bajo consumo de memoria.

## Benchmarks y rendimiento

Resultados de la model card (WER, menor es mejor):

| Modelo | Tamano | Activaciones | FLEURS (647) | Dict `stream0` (24) | Dict raw | AMI-1000 | -20 dB quiet | Non-speech (18) |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| Shipped ONNX int8 (`rqpw`) | 688 MB | INT8 | 3,60% | 4,28% | — | 8,90% | — | 0 |
| `F16-pw` (sin cuantizar) | 1.181,6 MiB | FP16 | 3,52% | 4,23% | 4,28% | 8,91% | 17,24% | 0 |
| `Q8_0-pw` | 629,9 MiB | W8A8 | 3,51% | 4,23% | 4,32% | 8,90% | 16,87% | 0 |
| `MXFP4-pw` (Blackwell CUDA) | 321,8 MiB | W4A4 | 3,70% | 5,07% | 6,55% | 9,85% | 20,26% | 0 |

Datos adicionales del checkpoint `UD-MXFP4-Q6-GPTQ-d10` en la model card: dictado 4,18% (W4A8) / 4,14% (W4A16) frente a 4,23% de FP16; AMI 8,80% (W4A8) / 8,82% (W4A16); -20 dB 16,50% (W4A8) / 16,73% (W4A16). La cuantización MXFP4 uniforme (RTN) empeoraba el dictado de 4,28% a 5,86% (+1,58 pp). El error relativo ponderado por Hessian bajó de 7,851% (RTN) a 4,743% (GPTQ), con reducción media de MSE del 63,5%.

## Requisitos de hardware

- VRAM estimada para inferencia: ~356 MiB de pesos más overhead de activaciones y buffers; inferior a 1 GB en la mayoría de configuraciones.
- GPU recomendadas: funciona en cualquier GPU con soporte Metal o Vulkan (W4A16) y en CPU x86_64/ARM64 (W4A8); la model card menciona pruebas en RTX 5090 para la calibración, no para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) y en iGPU con Metal/Vulkan.
- Opciones de despliegue: `transcribe.cpp`, Tacita (escritorio y móvil), y presumiblemente cualquier runtime GGUF compatible con MXFP4; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER dictado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF` (este) | 618,3M | No disponible | 4,18% (W4A8) / 4,14% (W4A16) | NVIDIA Open Model License | GGUF en HF |
| `nvidia/parakeet-unified-en-0.6b` (FP16) | 618,3M | No disponible | 4,23% | NVIDIA Open Model License | HF |
| `Q8_0-pw` (GGUF) | 618,3M | No disponible | 4,23% | NVIDIA Open Model License | GGUF en HF |
| `MXFP4-pw` (Blackwell CUDA, W4A4) | 618,3M | No disponible | 5,07% | NVIDIA Open Model License | GGUF en HF |
| Shipped ONNX int8 (`rqpw`) | 618,3M | No disponible | 4,28% | NVIDIA Open Model License | ONNX |

Las alternativas son variantes de cuantización del mismo modelo base; no se dispone de comparación con otros modelos ASR de distinto autor en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Licencia NVIDIA Open Model License: revisar términos antes de uso comercial; no es Apache 2.0 ni MIT.
- Riesgo de alucinación: la model card reporta cero alucinaciones en 18 pruebas no speech, pero no hay garantía general fuera de ese conjunto.
- En Blackwell con CUDA MMQ, las activaciones se cuantizan a FP4 (W4A4), lo que degrada el WER (5,07% en dictado, 9,85% en AMI); se recomienda forzar W4A8/W4A16 o usar CPU/Metal/Vulkan.
- La cuantización MXFP4 uniforme sin GPTQ degrada gravemente la precisión; no sustituir por variantes RTN.
- Dependencia de `transcribe.cpp` o Tacita para el formato GGUF con MXFP4; otros runtimes pueden no soportar este esquema.
- No hay datos de latencia, throughput ni consumo energético en la información disponible.
- El modelo es ASR puro: no hacer tool calling, agentes ni generación de texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/Integral-Inference/parakeet-unified-en-0.6b-UD-MXFP4-Q6-GPTQ-GGUF
- Modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Tacita: https://gitlab.com/integral-inference/tacita
