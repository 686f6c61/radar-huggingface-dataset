# abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw es una cuantización mixta en formato EXL3 (ExLlamaV3) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un modelo híbrido de tipo Mezcla de Expertos (MoE) con 95.000 millones de parámetros totales y 7.000 millones activos por token. La cuantización la publica el usuario abliter8-ai sobre la conversión de mrfakename del checkpoint original de Mistral, y usa una asignación de bits guiada por sensibilidad por capa (GSQ-RCO) con un presupuesto almacenado de 3,0207 bits por peso (bpw) y una media ponderada de lectura activa de 3,4262 bpw.

El checkpoint concentra la precisión en los expertos enrutados con más tráfico (3,5–4,0 bpw), reduce los expertos especialistas fríos a 2,0–2,5 bpw, mantiene el tronco denso y las proyecciones compartidas entre 5 y 8 bpw y conserva la cabeza `lm_head` a 8,0 bpw. Incluye, además, una cabeza de predicción multi-token (MTP) calibrada en BF16 (`s125`) integrada en el propio formato, pensada para decodificación especulativa en ExLlamaV3.

El modelo tiene pipeline `image-text-to-text` (entrada de imagen y texto), etiquetas de decodificación especulativa (`dflash2`, `mtp`), soporte de llamada a herramientas y un tamaño de repositorio de 41,0 GB, lo que lo sitúa en el rango de presupuestos de VRAM de 40 GiB. Es relevante porque demuestra cómo una cuantización de precisión mixta dirigida por sensibilidad puede reducir la VRAM residente sin degradar la calidad frente a una cuantización uniforme de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (denominación NemoChonk de Mistral), con cabeza MTP integrada |
| Parametros totales | 95B (según la model card; el recuento disponible no está verificado) |
| Parametros activos | 7B |
| Longitud de contexto | 1M (metadatos de contexto máximo según la model card) |
| Tipos de cuantizacion | EXL3 mixta GSQ-RCO a 3,02 bpw almacenados; expertos activos en 3,43 bpw; expertos almacenados en 2,92 bpw; tronco denso 5–7 bpw; `lm_head` 8,0 bpw; `embed_tokens` en BF16; cuantizador Hadamard + trellis `mul1` + LDLQ de ExLlamaV3 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | EXL3 (safetensors) para la biblioteca exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95B de parámetros totales y 7B activos. El checkpoint cuantizado no modifica la arquitectura del modelo original: aplica una asignación de precisión por capa y por experto derivada de una campaña de cuantización GSQ-RCO, en la que perturbaciones de Gumbel-Softmax informan de precios KL por peso bajo una optimización con restricciones riemannianas. El resultado es un mapa de sensibilidad que distribuye 3,5–4,0 bpw a los expertos enrutados calientes y sensibles a la profundidad, 2,0–2,5 bpw a los especialistas fríos, 5–7 bpw al tronco denso y compartido, 8,0 bpw a `lm_head` y BF16 para `embed_tokens`.

La cuantización se compila con el cuantizador nativo de ExLlamaV3 (Hadamard + trellis `mul1` + LDLQ). La cabeza MTP calibrada en BF16 (`s125`) se integra en los pesos para habilitar decodificación especulativa de forma nativa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base recibió RLHF/DPO; esta información no está disponible.

## Capacidades

- Generación de texto multilingüe en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Entrada de imagen y texto (pipeline `image-text-to-text`), con razonamiento multimodal.
- Razonamiento y generación de código (la model card cita un resultado de 8/10 en Python para la variante de 3,16 bpw).
- Llamada a herramientas y function calling, con hasta 260,8 tok/s en escenarios de tool calling según la model card.
- Razonamiento en varios pasos y cargas de trabajo agénticas, con trazas de agente/tool usadas para la evaluación KLD.
- Decodificación especulativa con cabeza MTP integrada (`mtp`, `dflash2`).
- Ventana de contexto de 1M según los metadatos del modelo.

## Casos de uso

- Atención al cliente multi-turno: con una ventana de 1M tokens y soporte de function calling, el modelo puede encadenar conversaciones largas y llamar a APIs internas de pedidos, devoluciones o CRM sin truncar el historial.
- Automatización de agentes de código: la combinación de tool calling y decodificación especulativa con cabeza MTP permite ciclos de edición-compilación-ejecución con latencias bajas (203–260 tok/s en una RTX PRO 6000 Blackwell WS).
- Procesamiento de documentos con imagen: el pipeline `image-text-to-text` cubre extracción de información de facturas, formularios o capturas de pantalla, adecuado en despliegues con presupuesto de 40 GiB de VRAM.
- Asistentes multilingües en producción: el soporte de 10 idiomas cubre atención y generación en mercados europeos y asiáticos sin cambiar de modelo.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir KLD frente a WikiText-2, PPL (6,7038 en el hermano de 3,16 bpw) y trazas de agente/tool en pipelines de interpretación de LLM.
- Generación aumentada por recuperación (RAG) con contexto extenso: la ventana de 1M tokens permite inyectar corpus completos en lugar de fragmentos, útil para búsqueda jurídica o documental.
- Despliegue en estaciones de trabajo con 40 GiB de VRAM: al residir en 40,00 GiB según la model card, es viable en tarjetas de gama profesional con presupuesto justo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Media de KLD en trazas de agente/tool (mediana, held-out) | -8,3% frente a turboderp exl3 `sc_3.12bpw` | Cuantización uniforme de turboderp |
| Media de KLD en WikiText-2 (mediana) | -4,6% frente a turboderp exl3 `sc_3.12bpw` | Cuantización uniforme de turboderp |
| Perplejidad WikiText-2 | 6,7038 (variante 3,16 bpw) | Variante 3,16 bpw del mismo autor |
| Evaluación de código Python | 8/10 (variante 3,16 bpw) | Variante 3,16 bpw del mismo autor |
| VRAM residente | 40,00 GiB | 41,00 GiB en turboderp `sc_3.12bpw` |
| Velocidad de decodificación especulativa | 203,9–260,8 tok/s | 1× RTX PRO 6000 Blackwell WS; +4,2% a +14,2% frente a la referencia |
| Velocidad en modo plano (sin MTP) | 138,9 tok/s | Misma GPU |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 40,00 GiB residentes según la model card para este checkpoint de 3,02 bpw; el repo ocupa 41,0 GB en disco.
- GPUs recomendadas: RTX PRO 6000 Blackwell WS (mediciones publicadas de 138,9 a 260,8 tok/s); cualquier GPU con 40+ GiB de VRAM.
- Gama consumer: la model card indica que para 16–32 GiB (RTX 3090, RTX 4090, RTX 5070 Ti, RTX 5060 Ti 16 GB) se use la variante de 2,18 bpw; este checkpoint de 3,02 bpw no cabe en esas tarjetas.
- Opciones de despliegue: biblioteca `exllamav3` (ExLlamaV3) como runtime principal; soporte ROCm (etiqueta `amd-rocm`); TensorFold para aceleración CUDA. No consta soporte GGUF, llama.cpp, vLLM, TGI ni Ollama para este formato.
- Latencia y throughput: 138,9 tok/s en modo plano, 203,9–260,8 tok/s con decodificación especulativa mediante la cabeza MTP, y hasta 260,8 tok/s en tool calling, medidos en una RTX PRO 6000 Blackwell WS.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / bit | Contexto | Licencia | VRAM residente |
|---|---|---|---|---|---|
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw | 95B / 7B activos | EXL3, 3,02 bpw | 1M | Mistral 5 Open Weight | 40,00 GiB |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw | 95B / 7B activos | EXL3, 3,16 bpw | 1M | Mistral 5 Open Weight | 48+ GiB (recomendado) |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw | 95B / 7B activos | EXL3, 2,18 bpw | 1M | Mistral 5 Open Weight | 16–32 GiB |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (`sc_3.12bpw`) | 95B / 7B activos | EXL3 uniforme, 3,12 bpw | 1M (modelo base) | Mistral 5 Open Weight | 41,00 GiB |

La diferencia clave entre este checkpoint y la cuantización uniforme de turboderp es la asignación de bits por capa y la cabeza MTP integrada: este modelo gasta 1,00 GiB menos de VRAM y reduce la KLD mediana en trazas de agente/tool un 8,3% y en WikiText-2 un 4,6%.

## Limitaciones y advertencias

- El recuento de parámetros (95B totales / 7B activos) no está verificado según la model card; no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La licencia es `mistral-5-ecosystem-open-weight-license`, con campo `license: other`; las restricciones comerciales deben consultarse en el archivo LICENSE.md del repo antes de su uso en producción.
- Formato EXL3 exclusivo de exllamav3: no hay versiones GGUF, quantizadas para llama.cpp ni para vLLM/TGI en esta publicación.
- Al tratarse de una cuantización agresiva (2,0–2,5 bpw en expertos fríos, 3,5–4,0 bpw en expertos activos), el comportamiento en tareas de razonamiento largo o generación JSON estricta puede degradarse frente al modelo base en BF16; la comparación publicada es frente a una cuantización uniforme, no frente al original.
- El checkpoint no incluye el modelo base en BF16; la evaluación de calidad frente al original no está disponible.
- Riesgo de alucinación y sesgos inherentes al modelo base de Mistral: no se publican evaluaciones de seguridad, sesgo ni robustez en la información disponible.
- El tamaño de contexto de 1M proviene de los metadatos de la model card; no se detallan método de extensión de contexto ni calidad de recuperación a larga distancia.
- Las mediciones de velocidad (138,9–260,8 tok/s) son específicas de una RTX PRO 6000 Blackwell WS y no son extrapolables a otras GPUs.

## Enlaces

- Hugging Face (checkpoint): https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.02bpw
- Modelo base en Hugging Face: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante 3,16 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-3.16bpw
- Variante 2,18 bpw: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-2.18bpw
- Cuantización uniforme de comparación: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Página del autor: https://huggingface.co/abliter8-ai
- Runtime TensorFold: https://huggingface.co/TensorFold
- Papers citados en los tags: arxiv:2604.18556 y arxiv:2605.00649 (sin detalle disponible en la información consultada)
