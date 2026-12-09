# diarizeapp/granite-speech-5.0-470m-turboctc-onnx

## Resumen

Granite Speech 5.0 470M TurboCTC es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por IBM dentro de la familia Granite. Esta ficha cubre la versión publicada por el usuario `diarizeapp`, que redistribuye los pesos en formato ONNX Runtime optimizados para inferencia de baja latencia en tiempo real. El modelo emplea una arquitectura Conformer CTC de 470 millones de parámetros con 16 bloques Conformer, self-conditioning desde la capa intermedia y atención por chunks, lo que permite transcripción en streaming.

La relevancia de esta release radica en su empaquetado para despliegue práctico: incluye variantes FP16 e INT8 dinámica, un manifiesto de auto-enrutado por hardware (`quant_manifest.json`) y soporte para aceleración en NPU Qualcomm Hexagon HTP mediante el execution provider QNN de ONNX Runtime. Esto lo sitúa como una opción orientada a dispositivos de borde y portátiles ARM64 (Snapdragon X Elite), además de CPU y GPU NVIDIA.

El modelo trabaja exclusivamente en inglés, con una frecuencia de muestreo de 16 kHz y una salida CTC sobre un vocabulario de 16.384 tokens. Su licencia Apache-2.0, heredada de la release original de IBM, facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 bloques Conformer, self-conditioning desde capa intermedia, chunkwise attention) |
| Parámetros totales | 470 millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (atención por chunks, tamaño de chunk no especificado) |
| Tipos de cuantización | FP16, INT8 dinámica (W8A32); el manifiesto menciona además `fp8_e4m3fn`, `int4_w4a16_nbits`, `int8_qdq`, `w4a16_qnn_ctx`, `w8a16_qnn_ctx` como preferencias de auto-enrutado |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.fp16.onnx`, `model.int8.onnx`, con ficheros `.data` asociados); binarios QNN EPContext compilados por dispositivo |
| Frontend de audio | log-mel de 80 dimensiones, 16 kHz, delta features, frame stacking 2x (dimensión de entrada 320) |
| Vocabulario | 16.384 tokens (tokenizer BPE romanizado, blank en ID 0) |
| Tamaño de artefactos | FP16: 903,0 MiB; INT8: 525,8 MiB |

## Arquitectura y entrenamiento

El modelo es un Conformer CTC puro: 16 bloques Conformer que combinan atención multi-cabeza con convoluciones, self-conditioning a partir de la capa intermedia y atención por chunks para habilitar inferencia en streaming. La cabeza de salida es CTC sobre 16.384 tokens, con el token blank en la posición 0. El frontend acústico procesa log-mel de 80 dimensiones a 16 kHz con delta features y apilado de 2 frames, resultando en una entrada de dimensión 320.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO (no aplicables habitualmente en un CTC puro). La release de `diarizeapp` no reentrena el modelo: exporta los pesos de `ibm-granite/granite-speech-5.0-470m-turboctc` a ONNX y aplica cuantización. La variante INT8 usa cuantización dinámica de ONNX Runtime, que cuantiza los pesos MatMul del Conformer a INT8 firmado manteniendo activaciones en float32 y excluyendo la proyección final CTC, con el objetivo de preservar exactitud de transcripción y evitar colapso a blank. La innovación destacable es el enrutado automático por hardware descrito en `quant_manifest.json`.

## Capacidades

- Reconocimiento automático del habla en inglés con salida CTC (transcripción directa, sin decodificador autorregresivo).
- Inferencia en streaming gracias a la atención por chunks del Conformer.
- Ejecución en CPU (SIMD) mediante la variante INT8 dinámica.
- Ejecución en GPU NVIDIA (CUDA, TensorRT) y en DirectML con la variante FP16.
- Aceleración en NPU Qualcomm Hexagon HTP mediante binarios EPContext compilados con `onnxruntime-qnn` 2.x.
- Auto-selección de artefacto según hardware (SM de la GPU, EP disponible, SoC).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR, no un LLM conversacional.
- No dispone de capacidades de visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: el modelo Conformer CTC con atención por chunks y la variante INT8 de 525,8 MiB permiten dictado y subtitulado en vivo en CPU sin GPU dedicada.
- Subtitulado de reuniones y videollamadas: la naturaleza CTC no autorregresiva reduce la latencia frente a modelos encoder-decoder, adecuada para flujos de captioning continuo en inglés.
- Asistentes de voz en portátiles ARM64: los binarios QNN para Hexagon HTP habilitan inferencia en NPU en equipos Snapdragon X Elite, liberando CPU y GPU.
- Procesamiento por lotes de audio en servidores: la variante FP16 con ejes dinámicos `[batch_size, time, 320]` permite lotes de duración variable en CUDA o TensorRT.
- Integración en pipelines de transcripción offline: el formato ONNX con `onnxruntime` facilita el despliegue en contenedores sin dependencias de frameworks de deep learning pesados.
- Transcripción en dispositivos de borde con presupuesto de memoria reducido: el artefacto INT8 de ~526 MiB cabe en entornos con menos de 1 GB de RAM dedicada al modelo.
- Generación de transcripciones para indexación y búsqueda de audio en inglés: la salida CTC directa simplifica el postprocesado frente a pipelines con decodificador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de fidelidad de la cuantización frente a los pesos FP32:

| Artefacto | Precisión | Cosine vs FP32 | SNR (dB) | Tamaño |
|---|---|---|---|---|
| `model.fp16.onnx` | FP16 | 1,000000 | 70,22 | 903,0 MiB |
| `model.int8.onnx` | INT8 dinámica (W8A32) | 0,999076 | 26,62 | 525,8 MiB |

No se proporcionan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: la variante FP16 ocupa 903,0 MiB en disco; en memoria, el modelo de 470M parámetros en FP16 requiere del orden de 1 GB, más overhead de activaciones. La variante INT8 ocupa 525,8 MiB en disco.
- GPU recomendadas: NVIDIA con SM >= 7.5 para FP16 (Turing, Ampere, Ada, Blackwell); TensorRT EP preferido en Ada/Blackwell (SM >= 8.9), con fallback a INT8 QDQ o INT4 W4A16 en Turing/Ampere con VRAM ajustada (<= 8 GB).
- GPU de consumo: cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en iGPU vía DirectML.
- CPU: la variante INT8 dinámica está pensada para CPU SIMD; el tamaño reducido permite ejecución en portátiles convencionales.
- NPU: Qualcomm Hexagon HTP mediante `onnxruntime-qnn` 2.x; el binario EPContext es específico de cada dispositivo y debe compilarse localmente con `scripts/compile_qnn_granite.py`.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, TensorRT, QNN), con auto-enrutado mediante `quant_manifest.json`. No se mencionan vLLM, llama.cpp ni Ollama, no aplicables a un modelo CTC de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Granite Speech 5.0 470M TurboCTC (esta release) | 470M | chunkwise, no especificado | en | Apache-2.0 | ONNX (FP16, INT8) |
| `ibm-granite/granite-speech-5.0-470m-turboctc` (upstream) | 470M | chunkwise, no especificado | en | Apache-2.0 | pesos originales (formato no detallado) |
| Whisper (variantes small/base) | 244M–769M | 30 s por ventana | multilingüe | MIT | múltiples (incl. ONNX) |
| NVIDIA Parakeet CTC / Canary | no disponible | no disponible | en / multilingüe según variante | según release | NeMo, ONNX en algunos casos |

La comparación con Whisper es la más directa en tamaño y despliegue, aunque Whisper es encoder-decoder autorregresivo y multilingüe, mientras que este modelo es CTC monolingüe con menor latencia potencial. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo reconoce inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación: inherente a los sistemas ASR, especialmente en audio con ruido, acentos no representados o dominio fuera de distribución; un CTC puede producir transcripciones plausibles pero incorrectas.
- La cuantización INT8 dinámica conserva el cosine a 0,999076 frente a FP32, pero el SNR baja a 26,62 dB; conviene validar el WER en el dominio concreto antes de producción.
- Los binarios QNN EPContext no se incluyen en este repositorio: deben compilarse por dispositivo, lo que añade un paso de despliegue específico de hardware.
- El modelo no es un LLM: no soporta instrucciones, tool calling ni razonamiento; no debe usarse para tareas conversacionales.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento originales de IBM para cumplimiento normativo.
- Sesgos conocidos: no documentados en la información disponible; como todo ASR entrenado mayoritariamente en inglés, es probable un peor rendimiento en variedades dialectales y hablantes no nativos.
- El repositorio ocupa 13,0 GB, muy superior al tamaño de los artefactos listados, lo que sugiere la presencia de pesos adicionales o históricos no detallados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx
- Modelo upstream de IBM: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Release QNN para NPU Qualcomm: https://huggingface.co/diarizeapp/granite-speech-5.0-470m-turboctc-onnx-qnn
