# aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw

## Resumen

Qwen4-35B-A3B-FITQ-4.00bpw es una cuantización de 4.00 bits por peso (bpw) del modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Qwen. La cuantización la firma aktor-lab (Lasse "Maxrio9" y Niklas Lenz "Nipale-ai"), y utiliza el formato propietario FITQ (trellis) servido por el motor TensorFold. El objetivo es ofrecer el modelo base con la máxima velocidad de inferencia posible en GPUs NVIDIA Blackwell, manteniendo una fidelidad numérica prácticamente indistinguible del BF16.

El modelo está pensado como "tier de velocidad": en una RTX PRO 6000 alcanza los 457,5 tok/s en código en modo single-stream con el drafter DFlash2, y hasta 1.445,9 tok/s en código con concurrencia 8. La cuantización a 4.00 bpw reduce el peso a 40,01 GB, lo que permite que el trunk de texto (17,05 GiB) quepa en tarjetas de 24 GB, aunque el modelo completo requiere más memoria o descarga por capas.

Es relevante porque combina tres piezas poco habituales: un MoE de 35B parámetros totales con 3B activos, una cuantización trellis de 4 bits con pérdida de calidad medida (KL 0,03695 frente a BF16, 93,97 % de top-1 y PPL 3,807 frente a 3,813), y un motor de inferencia especializado (TensorFold) con decodificación especulativa DFlash2. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (el modelo base soporta al menos 128K segun pruebas de retrieval) |
| Tipos de cuantizacion | FITQ trellis 4.00 bpw (unico formato del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario TensorFold, 40,01 GB) |
| Tamano del repo | 40,0 GB |
| SHA-256 | 4067a98084a28a04bd5837f5b3384c4801297e12c8531ac223e850e24832be2a |
| Hardware objetivo | NVIDIA Blackwell sm_120 (RTX PRO 6000, RTX 50-series) y sm_121 (DGX Spark) |
| Motor de inferencia | TensorFold (rama qwen4-fitq) |
| Drafter recomendado | aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, lo que permite un coste computacional por token comparable a un modelo denso de 3B pese a la capacidad total de 35B. La cuantización FITQ aplica un esquema trellis con bloques Hadamard de entrada de hasta 4.096 elementos (pack r4096), aceptado por TensorFold sin modificaciones. El trunk de texto ocupa 17,05 GiB en formato card-resident.

La cuantización se realizó a 4.00 bpw y se valida contra BF16 con métricas de fidelidad: divergencia KL forward de 0,03695, 93,97 % de coincidencia top-1 y perplejidad de 3,807 frente a 3,813 del original. El repo incluye la cabeza MTP (multi-token prediction), que sirve exactamente pero es más lenta que la decodificación plana en TensorFold, por lo que se recomienda usar el drafter DFlash2 para decodificación especulativa. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de prosa (etiqueta conversational en el repo).
- Generación de código, con rendimiento medido superior al resto de categorías (457,5 tok/s single-stream en RTX PRO 6000).
- Generación estructurada (structured), con 408,5 tok/s single-stream.
- Recuperación de información en contexto largo: 6/6 exacto en retrieval a 32K y 128K, con 128K resuelto en 5,96–5,99 s.
- Decodificación especulativa mediante drafter DFlash2 (hasta 1.445,9 tok/s en código con c=8).
- Capacidad MoE con 3B parámetros activos, lo que reduce el coste por token.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de código de alta concurrencia: con 1.445,9 tok/s en código a c=8 en RTX PRO 6000, el modelo es adecuado para autocompletado o generación de parches en pipelines de CI/CD donde la latencia agregada importa más que la de un solo usuario.
- Asistente conversacional multi-turno con contexto largo: el retrieval exacto a 128K en menos de 6 s permite mantener conversaciones con documentos extensos adjuntos sin perder precisión en la recuperación.
- Generación estructurada de datos (JSON, formularios, extracción): la categoría structured alcanza 408,5 tok/s single-stream, adecuada para pipelines de extracción de información a gran escala.
- Despliegue en estaciones de trabajo con DGX Spark: con 341,5 tok/s de media a c=8 en GB10, el modelo sirve para prototipado y desarrollo local en hardware compacto.
- Inferencia en tarjetas de 24 GB: el trunk de texto de 17,05 GiB cabe en GPUs consumer de gama alta, permitiendo ejecutar el modelo en equipos de desarrollo sin infraestructura de centro de datos.
- Evaluación y benchmarking de motores de inferencia: el repo incluye receipts reproducibles (ABBA, soak tests, TTFT) que lo convierten en una referencia para comparar implementaciones de decodificación especulativa.
- Procesamiento por lotes de texto a gran escala: la cuantización de 4 bits y el throughput agregado lo hacen apto para tareas de clasificación, resumen o reescritura en lote.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia (throughput, TTFT, retrieval), no de benchmarks de calidad tipo MMLU o HumanEval. Se presentan a continuación.

| Metrica | RTX PRO 6000 (sm_120) | DGX Spark GB10 (sm_121) |
|---|---|---|
| Decodificacion plana c=1 | 232,8 tok/s (+22,48 %) | 58,5 tok/s (+5,82 %) |
| Decodificacion plana c=8 | 1.224,7 tok/s (+11,32 %) | no disponible |
| DFlash2 c=1 (codigo) | 457,5 tok/s (+45,15 %) | 131,6 tok/s (+4,35 %) |
| DFlash2 c=1 (prosa) | 291,6 tok/s | 93,1 tok/s |
| DFlash2 c=1 (conversacion) | 377,1 tok/s | no disponible |
| DFlash2 c=1 (estructurado) | 408,5 tok/s | no disponible |
| DFlash2 c=8 (media primaria) | 1.249,5 tok/s (+23,98 %) | 341,5 tok/s |
| DFlash2 c=8 (codigo) | 1.445,9 tok/s | 357,6 tok/s |
| Prefill 4K | 22.192 tok/s, TTFT -10,08 % | +13,31 %, TTFT -11,75 % |
| Prefill 32K | 21.708 tok/s, TTFT -8,94 % | no disponible |
| Soak c=64 | 1.114,3 tok/s (512/512) | no disponible |
| Retrieval 32K/128K | 6/6 exacto (128K en 5,96–5,99 s) | 4/4 exacto |
| Fidelidad vs BF16 | KL 0,03695, top-1 93,97 %, PPL 3,807 vs 3,813 | KL=0 en tests de exactitud |

Nota: las cifras de DGX Spark se obtuvieron con el reloj de GPU limitado a 2.200 MHz mediante `nvidia-smi -lgc`, no con relojes de fábrica.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 40,01 GB en disco; el trunk de texto card-resident ocupa 17,05 GiB. La inferencia completa requiere al menos 40 GB de VRAM o descarga por capas (offloading).
- GPU recomendadas: NVIDIA RTX PRO 6000 (sm_120), RTX 50-series (sm_120), DGX Spark GB10 (sm_121). El motor TensorFold está compilado específicamente para estas arquitecturas.
- Cabe en tarjetas consumer de 24 GB solo si se mantiene el trunk de texto en tarjeta y se descarga el resto, o mediante configuraciones parciales; no se detalla una receta completa para 24 GB.
- Opciones de despliegue: TensorFold (rama qwen4-fitq) es el motor oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato model.fitq es propietario y no es compatible con esos motores.
- Latencia y throughput: ver tabla de benchmarks. En RTX PRO 6000 se alcanzan 457,5 tok/s en código single-stream y 1.445,9 tok/s a c=8; en DGX Spark, 131,6 y 357,6 tok/s respectivamente.
- El drafter DFlash2-FITQ-6.00bpw es necesario para aprovechar la decodificación especulativa y debe desplegarse junto al modelo principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-4.00bpw | 35B totales / 3B activos | no disponible (≥128K probado) | model.fitq (TensorFold) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / 3B activos | no disponible | model.fitq (TensorFold) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada. La diferencia principal frente al BF16 es el tamaño (40,01 GB frente al peso completo en 16 bits) y el throughput, con una pérdida de fidelidad medida de KL 0,03695. Frente a la variante de 6.00 bpw, esta versión prioriza velocidad y menor huella de memoria a costa de algo de precisión.

## Limitaciones y advertencias

- El formato model.fitq es propietario de TensorFold y no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar; requiere el motor específico.
- El motor está compilado para NVIDIA Blackwell (sm_120 y sm_121); no funciona en GPUs Ampere, Ada Lovelace ni en hardware no NVIDIA.
- La cuantización a 4.00 bpw introduce pérdida de calidad medible (KL 0,03695, top-1 93,97 %), aceptable para la mayoría de tareas pero no idéntica al BF16.
- La cabeza MTP incluida es más lenta que la decodificación plana en TensorFold; usarla sin el drafter DFlash2 degrada el rendimiento.
- Las cifras de DGX Spark se obtuvieron con reloj limitado a 2.200 MHz, no con relojes de fábrica; el rendimiento real puede variar.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base en la documentación proporcionada.
- El repo tiene 0 likes y 1.522 descargas en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.
- Aunque la licencia es Apache-2.0, el uso comercial está sujeto a las condiciones del modelo base Qwen4-35B-A3B y del motor TensorFold, que deben verificarse por separado.
- El tamaño del repo (40 GB) y la necesidad de descargar un drafter adicional de 6.00 bpw incrementan los requisitos de almacenamiento y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-4.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter recomendado: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Perfil del autor en Hugging Face: https://huggingface.co/aktor-lab
- Receipt RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-0eb16f752-qualify-20261208/README.md
- Receipt DGX Spark GB10: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-rc-0eb16f752-qualify-20261208/README.md
- Receipt preset DGX Spark streams9: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-df2-plain-streams9-0eb16f752-20261208/README.md
- Receipt pin anterior RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-ff17165dc-qualify-20261208/README.md
- Receipt pin anterior DGX Spark: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-fitq-rc-ff17165dc-qualify-20261208/README.md
- X (Lasse): https://x.com/lasse_ai
- X (Niklas Lenz): https://x.com/niklaslenz_ai
