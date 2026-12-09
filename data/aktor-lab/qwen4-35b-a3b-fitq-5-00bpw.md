# aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La variante aquí documentada, `aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw`, es una cuantización de 5.00 bits por peso realizada por aktor-lab (Lasse / Maxrio9 y Niklas Lenz / Nipale-ai) mediante su formato propietario FITQ (trellis) sobre el modelo base original. El resultado es un artefacto de 44,17 GB que ocupa 21,35 GiB en memoria de GPU, diseñado específicamente para tarjetas NVIDIA Blackwell de 32 GB.

La relevancia de esta ficha reside en que permite ejecutar un modelo MoE de 35B parámetros totales (con aproximadamente 3B activos por token, según la nomenclatura A3B) en hardware de consumo profesional como la RTX 5090 o la RTX PRO 4500, algo imposible con los pesos en BF16 originales. La cuantización FITQ no es un esquema estándar (no es GGUF ni GPTQ/AWQ) y requiere el motor propietario TensorFold, lo que limita su portabilidad.

El modelo base Qwen4-35B-A3B está pensado para generación de texto, conversación y tareas de razonamiento, con soporte multimodal implícito en el procesador (hay ficheros de preprocesado de vídeo e imagen en el repositorio). Esta cuantización conserva la cabeza MTP (multi-token prediction) empaquetada y está optimizada para decodificación especulativa con el drafter DFlash2 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), Qwen4, con atención GDN (gated delta network) y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base soporta al menos 128K según los tests de retrieval del autor) |
| Tipos de cuantizacion | FITQ (trellis) a 5.00 bpw; existe una variante DFlash2-FITQ a 6.00 bpw para decodificación especulativa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.fitq` (formato propietario TensorFold, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atención GDN (gated delta network), una variante de atención lineal con compuertas que reduce el coste computacional en contextos largos. La nomenclatura A3B indica aproximadamente 3B parámetros activos por token sobre un total de 35B. El modelo incluye una cabeza MTP (multi-token prediction) que en esta cuantización se conserva empaquetada (528 tensores t4 empaquetados + 13 exactos), aunque el autor advierte que en TensorFold es más lenta que la decodificación plana y recomienda usar el drafter DFlash2 en su lugar.

La cuantización FITQ aplica una transformada de Hadamard por bloques de entrada de hasta 4.096 elementos y cuantiza a 5.00 bits por peso con escalas FP16. El proceso de verificación reporta 32.672 hashes de payload correctos, 193.320.832 escalas FP16 finitas y cero expertos en `t2`/`t2p5` (frente a 111 + 697 en una revisión anterior), lo que indica una mejora en la calidad de la cuantización de los expertos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente en esta cuantización.
- Generación de código: los benchmarks del autor reportan throughput en código (`code 523.0 tok/s` en `df2_c1`), lo que sugiere uso intensivo en esta tarea.
- Procesamiento multimodal: el repositorio incluye `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json`, lo que indica soporte de imagen y vídeo en el modelo base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Decodificación especulativa: compatible con el drafter `aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`, con paridad exacta verificada (156/156 streams de 400 tokens con salida greedy idéntica a la decodificación plana).
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con RTX 5090 o RTX PRO 4500: el modelo ocupa 21,35 GiB en GPU, por lo que cabe en tarjetas de 32 GB y permite ejecutar un MoE de 35B en hardware de consumo profesional. Adecuado para prototipado y desarrollo local sin depender de la nube.
- Generación de código en local: el throughput medido en código (523 tok/s en `df2_c1` con el drafter DFlash2 en RTX PRO 6000) lo hace viable para asistentes de código autoalojados en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: los tests de retrieval a 32K y 128K del autor (exactos en 6/6 y con latencia de 5,27 s a 128K en RTX PRO 6000) indican que el modelo puede usarse para búsqueda y resumen sobre contextos extensos.
- Servicio de chat multi-turno: el tag `conversational` y la plantilla de chat incluida (`chat_template.jinja`) permiten montar un endpoint de conversación con vLLM o el motor TensorFold, aunque la cuantización FITQ exige este último.
- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de esquemas de cuantización no estándar (trellis vs. GGUF/AWQ) pueden usar este artefacto como referencia reproducible, dado que el autor publica receipts detallados con hashes y métricas.
- Inferencia en DGX Spark (sm_121, 48 SMs): el autor reporta qualificación exacta (`640/640` + `512/512` KL=0) en esta plataforma, lo que permite usar el modelo en dispositivos compactos de NVIDIA para edge computing profesional.
- Decodificación especulativa en producción: combinado con el drafter DFlash2-FITQ-6.00bpw, se obtienen ganancias de throughput de hasta +7,79% en conversación y +6,73% en salidas estructuradas en RTX PRO 6000, con paridad exacta de salida.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento del motor TensorFold con esta cuantización, no benchmarks de calidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

| Metrica | RTX PRO 6000 (sm_120, 188 SMs) | DGX Spark (sm_121, 48 SMs) | RTX PRO 4500 (sm_120, 82 SMs) |
|---|---|---|---|
| Prefill 4K | 26.230,1 tok/s (-12,50% TTFT) | -7,31% TTFT | -6,33% TTFT |
| Prefill 32K | 24.730,3 tok/s (-10,24% TTFT) | no disponible | no disponible |
| Retrieval 128K | 5,27 s (-10,6%) | no disponible | no disponible |
| Throughput df2_c1 prosa | 307,2 tok/s (+3,63%) | 95,5 tok/s | no disponible |
| Throughput df2_c1 código | 523,0 tok/s (+2,33%) | 121,2 tok/s | no disponible |
| Throughput df2_c1 conversación | 430,7 tok/s (+7,79%) | no disponible | no disponible |
| Throughput df2_c1 estructurado | 449,0 tok/s (+6,73%) | no disponible | no disponible |
| Soak c=64 | 1.115,3 tok/s | no disponible | no disponible |
| Paridad exacta | 640/640 + 512/512 KL=0 | 640/640 + 512/512 KL=0 | 640/640 KL=0 |

## Requisitos de hardware

- VRAM estimada: 21,35 GiB de pesos residentes en GPU (text trunk), según la admisión `tf-fitq-admit --card-cap 32` (212 grupos, 0 rechazados).
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000, RTX PRO 4500, RTX 5090) y `sm_121` (DGX Spark GB10). El motor TensorFold está compilado para estas arquitecturas.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y RTX PRO 4500 (32 GB). No se menciona compatibilidad con GPUs Ampere o Ada.
- Opciones de despliegue: exclusivamente el motor TensorFold (rama `qwen4-fitq`, commit `526fd92a`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.fitq` es propietario.
- Latencia y throughput: ver tabla de benchmarks. En RTX PRO 6000 se alcanzan 1.115,3 tok/s en soak c=64 y 26.230 tok/s de prefill a 4K. En DGX Spark el throughput baja a 95,5-121,2 tok/s en `df2_c1`.
- Almacenamiento: el repositorio completo ocupa 88,4 GB (incluye 15 ficheros; el peso principal `model.fitq` son 44,17 GB).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo base Qwen4-35B-A3B competiría con otros MoE de tamaño similar (por ejemplo, familias como Mixtral o DeepSeek MoE), pero no se han proporcionado datos de benchmarks que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ-5.00bpw (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | `.fitq` (TensorFold) | Hugging Face, 904 descargas |
| Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Hugging Face |
| Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / ~3B activos | no disponible | Apache 2.0 | `.fitq` (TensorFold) | Hugging Face (drafter complementario) |

## Limitaciones y advertencias

- Formato propietario: los pesos `.fitq` solo se cargan con el motor TensorFold en el commit fijado `526fd92a`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en pipelines estándar.
- Hardware restringido: el motor está compilado para NVIDIA Blackwell (`sm_120`/`sm_121`). No funciona en GPUs Ampere (A100), Ada (RTX 4090) ni Hopper (H100) según la información disponible.
- Riesgo de alucinación: no evaluado en esta cuantización; se desconoce el impacto de la cuantización a 5.00 bpw sobre la fidelidad factual del modelo base.
- Sesgos: no disponible. No se han publicado evaluaciones de sesgo para esta cuantización.
- Idiomas: no se especifican los idiomas soportados; la ficha del modelo base no se incluye en la información proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el formato FITQ y el motor TensorFold son desarrollos de aktor-lab con su propia licencia (no especificada en la información disponible); conviene verificar los términos del motor antes de un despliegue comercial.
- La cabeza MTP incluida es más lenta que la decodificación plana en TensorFold; el autor recomienda usar el drafter DFlash2 en su lugar, lo que añade una dependencia adicional (otro modelo de 6.00 bpw).
- El repositorio no incluye `fitq_stats.json`; el motor lo trata como opcional, pero algunas herramientas de inspección podrían requerirlo.
- Los benchmarks de rendimiento provienen del autor y están ligados a configuraciones concretas de reloj y potencia (por ejemplo, RTX 5090 a 450 W en lugar de 600 W), por lo que no son directamente extrapolables a otros entornos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit fijado del motor: https://github.com/aktor-lab/TensorFold/commit/526fd92a0de4b7255b836afa64086a6c57b8e934
- Receipt de paridad estricta: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-strict-parity-dd2cfe0a-20261205/README.md
- Receipt de verificación FITQ: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-547bafe7-refresh-20261208/README.md
- Receipt de admisión en tarjeta: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n5-fitq-5p00-r4096-mtp-serve-20261204/README.md
- Receipt de qualificación RTX PRO 6000: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/rtxpro6000-fitq-rc-526fd92a0-qualify-20261208/README.md
- Perfil del autor en X: https://x.com/lasse_ai y https://x.com/niklaslenz_ai
