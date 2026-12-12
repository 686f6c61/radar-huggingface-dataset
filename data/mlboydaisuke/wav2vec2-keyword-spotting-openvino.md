# mlboydaisuke/wav2vec2-keyword-spotting-OpenVINO

## Resumen

`wav2vec2-keyword-spotting-OpenVINO` es una conversión y empaquetado del modelo `litert-community/wav2vec2-keyword-spotting` para su despliegue en hardware Intel (NPU, iGPU y CPU) mediante OpenVINO, además de versiones ONNX ejecutables con ONNX Runtime. El autor, mlboydaisuke, no entrena un modelo nuevo: parte de los pesos del modelo base en formato TFLite, los convierte a ONNX con tf2onnx 1.17.0 (opset 17) y genera grafos OpenVINO IR en fp32 y blobs precompilados para la NPU Intel AI Boost.

El modelo resuelve un problema de despliegue: llevar un clasificador de audio basado en wav2vec2 a aceleradores de bajo consumo (NPU de Intel Core Ultra, iGPU y CPU) con latencias de milisegundos. Se divide en dos grafos independientes, un frontend convolucional de ~18 MB y una cabeza de clasificación de ~360 MB, lo que permite cargar y ejecutar cada etapa por separado.

Es relevante para quienes necesitan keyword spotting (detección de palabras clave) en local, sin GPU dedicada, sobre portátiles con Core Ultra o dispositivos con NPU. Incluye una corrección de un bug de tf2onnx que eliminaba el sesgo de 24 capas FULLY_CONNECTED de la cabeza, con verificación de que las salidas coinciden con el `.tflite` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (frontend convolucional + cabeza de clasificación), exportada como dos grafos ONNX/OpenVINO |
| Parametros totales | no disponible (tamaño de pesos: frontend ~18 MB, cabeza ~360 MB en fp16/fp32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (OpenVINO IR), fp16 (ONNX y blobs NPU); no se documentan int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (opset 17), OpenVINO IR (.xml/.bin) y blobs precompilados para Intel NPU |

## Arquitectura y entrenamiento

El modelo base es un wav2vec2 para clasificación de audio (keyword spotting), es decir, un extractor convolucional de características sobre audio crudo seguido de una cabeza de clasificación. En este repositorio se separa en dos artefactos: `w2v2_frontend_fp16` (extractor de características, ~18 MB) y `w2v2_head_fp16` (cabeza de clasificación, ~360 MB). No se documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

La innovación técnica principal es la cadena de conversión y el empaquetado para Intel: conversión TFLite a ONNX con tf2onnx 1.17.0, parche de un handler que eliminaba el sesgo de 24 capas FULLY_CONNECTED, generación de OpenVINO IR y compilación de blobs para la NPU Intel AI Boost con OpenVINO 2026.4.1 y driver NPU 32.0.100.4841. Se verifica que las salidas ONNX coinciden con el `.tflite` original (coseno ≥ 0.9999 en todas las salidas).

## Capacidades

- Clasificación de audio para keyword spotting (detección de palabras clave en señal de voz).
- Ejecución en aceleradores Intel: NPU AI Boost, iGPU y CPU mediante OpenVINO.
- Ejecución en GPU NVIDIA mediante ONNX Runtime con CUDA EP.
- Ejecución en NPU Qualcomm (Snapdragon X2 Elite, Galaxy S26) vía Qualcomm AI Hub con QNN EP.
- Inferencia de baja latencia: 7,53 ms (frontend) y 6,87 ms (cabeza) por ejecución en NPU Intel.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües documentadas.

## Casos de uso

- Detección de palabras de activación en asistentes de voz locales: el frontend y la cabeza se ejecutan en la NPU del portátil en ~14 ms combinados, lo que permite un bucle de escucha continua con bajo consumo.
- Pulsar y hablar en aplicaciones de escritorio: integrar el par de grafos en una app Windows con OpenVINO para activar comandos por voz sin enviar audio a la nube.
- Domótica y dispositivos empotrados con Core Ultra: ejecutar el blob precompilado en la NPU para reconocer comandos concretos en local.
- Filtrado previo en pipelines de transcripción: usar el keyword spotting como etapa de activación antes de invocar un modelo ASR más pesado, reduciendo coste computacional.
- Prototipado en movilidad: desplegar los ONNX en Snapdragon vía Qualcomm AI Hub (11,32 ms en NPU X2 Elite) para validar la experiencia en dispositivos móviles.
- Investigación en eficiencia de inferencia: comparar latencias entre NPU Intel, iGPU, CPU y GPU NVIDIA con los mismos grafos, usando la tabla de mediciones del repositorio como referencia reproducible.
- Benchmarking de conversión de formatos: emplear el pipeline tf2onnx + OpenVINO como plantilla para portar otros modelos TFLite de audio a NPU Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (accuracy, F1) en la información disponible. Sí se documentan latencias de inferencia medidas:

| Componente | Procesador | Runtime | ms | Carga (s) | Verificación |
|---|---|---|---|---|---|
| frontend | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 7,53 | 0,01 | FAIL (cos 0,8997) |
| frontend | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | 9,61 | 1,82 | FAIL (cos 0,8999) |
| frontend | Intel iGPU | ONNX Runtime + OpenVINO EP | 4,26 | 0,35 | PASS |
| frontend | RTX 5080 Laptop (95 W) | ONNX Runtime CUDA EP (fp16) | 1,51 | 1,13 | PASS |
| frontend | Core Ultra 9 386H CPU | ONNX Runtime CPU EP | 12,05 | 0,05 | referencia |
| frontend | Snapdragon X2 Elite NPU | Qualcomm AI Hub (QNN) | 11,32 | 0,37 | no comparado |
| cabeza | Intel AI Boost NPU | OpenVINO 2026.4.1 (blob) | 6,87 | 0,11 | PASS |
| cabeza | Intel AI Boost NPU | ONNX Runtime + OpenVINO EP | 7,27 | 19,44 | PASS |
| cabeza | Intel iGPU | ONNX Runtime + OpenVINO EP | 6,72 | 2,89 | PASS |
| cabeza | RTX 5080 Laptop (95 W) | ONNX Runtime CUDA EP (fp16) | 7,52 | 1,24 | PASS |
| cabeza | Core Ultra 9 386H CPU | ONNX Runtime CPU EP | 17,71 | 0,47 | referencia |

## Requisitos de hardware

- VRAM/RAM: el frontend ocupa ~18 MB y la cabeza ~360 MB en fp32; los blobs NPU son 11,5 MB y 188 MB respectivamente. Cabe holgadamente en cualquier equipo moderno.
- GPU recomendadas: RTX 5080 Laptop (medido), cualquier GPU NVIDIA compatible con CUDA EP; iGPU Intel con OpenVINO EP.
- Consumer GPU: sí, cabe en cualquier GPU de consumo e incluso en CPU y NPU integradas.
- Despliegue: OpenVINO Runtime (IR y blobs NPU), ONNX Runtime (CPU EP, OpenVINO EP, CUDA EP, QNN EP), Qualcomm AI Hub para Snapdragon.
- Latencia: 7,53 ms + 6,87 ms en NPU Intel (total ~14,4 ms por inferencia completa); 12,05 ms + 17,71 ms en CPU; 1,51 ms + 7,52 ms en RTX 5080 con fp16.
- Limitación: los blobs NPU están compilados para OpenVINO 2026.4.1 y driver 32.0.100.4841; en otras versiones hay que recompilar el IR.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Latencia documentada | Licencia |
|---|---|---|---|---|
| Este modelo (OpenVINO) | ONNX, OpenVINO IR, blobs NPU | Intel NPU/iGPU/CPU, NVIDIA, Qualcomm | 7,53 ms + 6,87 ms (NPU Intel) | apache-2.0 |
| litert-community/wav2vec2-keyword-spotting | TFLite | CPU, LiteRT | no disponible | no disponible |
| Otros wav2vec2 de clasificación de audio en HF | PyTorch/safetensors | GPU/CPU genéricos | no disponible | variable |

No se dispone de datos de precisión comparables para establecer una comparativa de calidad frente a alternativas.

## Limitaciones y advertencias

- El frontend en NPU Intel no supera la verificación de salida (coseno ~0,90 frente a 0,99 exigido); puede degradar la precisión si se usa en ese acelerador.
- Los blobs NPU dependen de versiones concretas de OpenVINO y del driver; en otro entorno hay que recompilar el IR.
- No se documentan idiomas soportados ni el vocabulario de palabras clave del modelo base.
- No hay datos publicados de precisión (accuracy, F1) ni de sesgos; el riesgo de falsos positivos/negativos en producción no está cuantificado.
- La cabeza no tiene mediciones en Snapdragon porque Qualcomm AI Hub la midió antes del parche de sesgos.
- Aunque la licencia es apache-2.0, conviene verificar la licencia del modelo base original antes de uso comercial.
- Es un modelo de clasificación de audio, no un LLM: no genera texto ni soporta razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/wav2vec2-keyword-spotting-OpenVINO
- Modelo base: https://huggingface.co/litert-community/wav2vec2-keyword-spotting
- Repositorio con scripts y mediciones: https://github.com/john-rocky/windows-zoo
