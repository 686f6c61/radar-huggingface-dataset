# aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. La versión aquí descrita es una cuantización de 5,00 bits por peso (bpw) realizada por aktor-lab mediante su técnica propietaria FITQ (trellis), empaquetada en el formato `model.fitq` y servida por el motor TensorFold. El modelo base cuenta con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que lo sitúa en la categoría de MoE eficiente en cómputo.

Esta cuantización está específicamente optimizada para GPUs NVIDIA Blackwell (arquitecturas `sm_120` y `sm_121`), incluyendo RTX 5090, RTX PRO 4500, RTX PRO 6000 y DGX Spark. El objetivo es hacer caber el modelo en tarjetas de 32 GB con un peso de 21,35 GiB residente en GPU para el tronco de texto, manteniendo paridad exacta con la decodificación greedy del modelo sin cuantizar (KL=0,0 en las pruebas publicadas).

La relevancia de esta ficha radica en que combina un modelo MoE de última generación con una cuantización de precisión mixta y decodificación especulativa (DFlash2), ofreciendo velocidades de decodificación superiores a 977 tok/s en DGX Spark y mejoras de hasta el 98% en copia de ventana en RTX 5090, según los receipts del autor. No se dispone de información sobre los idiomas soportados ni de benchmarks estándar en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35 mil millones (35B) |
| Parametros activos | 3 mil millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 5,00 bpw (trellis); también disponible DFlash2-FITQ 6,00 bpw para draft |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold, 44,17 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con capas Mixture-of-Experts, donde cada token activa aproximadamente 3 mil millones de parámetros de un total de 35 mil millones. La cuantización FITQ de aktor-lab aplica una transformada de Hadamard por bloques de entrada de hasta 4.096 elementos (pack r4096) y codifica los pesos en un retículo trellis de 5,00 bpw, con escalas FP16 finitas (193.320.832 escalas verificadas) y hashes de payload validados (32.672/32.672 PASS).

El proceso de cuantización incluye una cabeza MTP (Multi-Token Prediction) empaquetada en formato packed4 (528 tensores t4 + 13 exactos), aunque el autor indica que es más lenta que la decodificación plana en TensorFold, por lo que recomienda usar el draft DFlash2 de 6,00 bpw para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La innovación técnica destacable es el motor TensorFold con soporte para `widecopy-127` (ventanas de copia de sufijo de hasta 127 tokens draft), offload de expertos en frío (Cold-Expert Offload) y calibración adaptativa en `sm_121`.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y matemáticas (el receipt menciona modo "thinking" y pruebas de `code` con 152,01 tok/s).
- Generación de código (benchmark interno `code` reportado en receipts).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente.
- Capacidades multilingües: no disponible.
- Modo thinking: sí, mencionado en receipts (`+55,57%` en "thinking copy").
- Decodificación especulativa con DFlash2 (draft de 6,00 bpw) con paridad exacta greedy (156/156 streams de 400 tokens).
- Procesamiento de visión/vídeo: el repo incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`, lo que sugiere soporte multimodal, aunque no se detalla en la información disponible.

## Casos de uso

- Despliegue en GPUs de 32 GB: el modelo cabe en RTX 5090 o RTX PRO 4500 con 21,35 GiB de pesos residentes en GPU, permitiendo inferencia local de un MoE de 35B sin necesidad de múltiples GPUs.
- Servicio de chat de alta velocidad en DGX Spark: con decodificación especulativa DFlash2 se alcanzan 977,03 tok/s en copia verbatim y 788,54 tok/s en contexto de 171,7K, adecuado para asistentes conversacionales de baja latencia.
- Generación de código en producción: el receipt reporta 152,01 tok/s en tareas `code` con paridad exacta, útil para autocompletado y generación en pipelines de CI/CD.
- Razonamiento con modo thinking: el modelo soporta modo de razonamiento extendido, adecuado para tareas de análisis que requieren cadenas de pensamiento largas.
- Investigación en cuantización: el formato FITQ y los receipts de verificación (KL=0,0, hashes) lo convierten en referencia para estudiar cuantización trellis de 5 bpw en MoE.
- Evaluación de decodificación especulativa: el par modelo + draft DFlash2 permite medir ganancias de velocidad con paridad exacta, útil para benchmarking de técnicas de speculative decoding.
- Procesamiento multimodal (si se confirma): los ficheros de preprocesador de vídeo sugieren aplicaciones de descripción de imágenes o vídeo, aunque no se detalla en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento reportados son métricas de velocidad del motor TensorFold:

| Métrica | Hardware | Resultado |
|---|---|---|
| Copia verbatim (decode) | DGX Spark GB10 (sm_121, 2.200 MHz) | 977,03 tok/s (+51,92%) |
| Decode contexto 171,7K | DGX Spark GB10 | 788,54 tok/s (+41,31%) |
| Copia (decode) | RTX 5090 (450 W) | +26,29% a +98,0% |
| Decode 128K | RTX 5090 | +87,2% |
| Copia | RTX PRO 4500 (stock) | +40,38% |
| Thinking copy | RTX PRO 4500 (stock) | +55,57% |
| Copia 128K E2E | RTX PRO 6000 (stock) | +3,13% |
| Tarea `code` | DGX Spark GB10 (c=1) | 152,01 tok/s (+8,32%) |
| Paridad greedy | 156/156 streams de 400 tokens | KL=0,0 |

## Requisitos de hardware

- VRAM estimada: 21,35 GiB de pesos residentes en GPU para el tronco de texto (admitido por `tf-fitq-admit --card-cap 32` con 212 grupos, 0 rechazados).
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 4500, RTX PRO 6000) y `sm_121` (DGX Spark GB10).
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) y RTX PRO 4500 (32 GB).
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq`, commit pinneado `1b61bf0dae8deea58670991c32c2a4b65a233d6f`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: hasta 977,03 tok/s en DGX Spark (copia verbatim) y 152,01 tok/s en tarea `code`; en RTX 5090 mejoras de hasta +98% en copia y +87,2% en decode 128K.
- Buffer adicional: ~0,25 GiB para el buffer compartido `Wide` en `widecopy-127`.
- Offload de expertos en frío: disponible en `sm_120` (no en `sm_121`), con modos de 24 GB, 16 GB y 16 GB plain.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/Despliegue |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-5.00bpw (este) | 35B | 3B | no disponible | Apache-2.0 | TensorFold (Blackwell) |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache-2.0 | safetensors (presumible) |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B | 3B | no disponible | Apache-2.0 | TensorFold (draft) |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base publicadas por aktor-lab.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en GPUs NVIDIA Blackwell (`sm_120`/`sm_121`); no es compatible con arquitecturas anteriores ni con otros motores de inferencia.
- Formato propietario: el fichero `model.fitq` requiere el motor TensorFold en el commit exacto pinneado; no es un formato estándar (safetensors, GGUF).
- Dependencia de decodificación especulativa: la cabeza MTP incluida es más lenta que la decodificación plana; el rendimiento óptimo requiere el draft DFlash2 de 6,00 bpw adicional.
- Idiomas no especificados: no se dispone de información sobre cobertura multilingüe.
- Contexto no especificado: no se dispone de la longitud máxima de contexto del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo inherente a modelos de lenguaje.
- Sesgos: no documentados en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el motor TensorFold y el formato FITQ pueden tener sus propias restricciones no detalladas.
- Offload de expertos en frío no disponible en `sm_121` (DGX Spark): el flag `TF_FITQ_EXPERT_OFFLOAD=1` es rechazado con `rc=1`.
- Repo de 88,4 GB: requiere descargar los 15 ficheros completos; TensorFold carga la carpeta entera.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recipes y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor: https://github.com/aktor-lab/TensorFold/commit/1b61bf0dae8deea58670991c32c2a4b65a233d6f
- Receipt de paridad estricta: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-strict-parity-dd2cfe0a-20261205/README.md
- Receipt de verificación FITQ: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-547bafe7-refresh-20261208/README.md
- Receipt de widecopy-127: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-dualarch-widecopy-127-20261211/README.md
- Receipt de qmmf y offload: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-rc-c2211054-qmmf-offload-p2-20261210/README.md
- Perfil de autor en HF: https://huggingface.co/aktor-lab
- X de Lasse: https://x.com/lasse_ai
- X de Niklas Lenz: https://x.com/niklaslenz_ai
