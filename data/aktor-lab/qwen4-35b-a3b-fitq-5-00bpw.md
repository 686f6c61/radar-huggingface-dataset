# aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw

## Resumen

El modelo `aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw` es una cuantización de 5.00 bits por peso (bpw) del modelo base `Qwen/Qwen4-35B-A3B`, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones de parámetros activos. La cuantización ha sido desarrollada por aktor-lab mediante su técnica propia FITQ (trellis quantization) y se distribuye en formato propietario `.fitq` para ser servida exclusivamente por el motor TensorFold, también de aktor-lab.

El objetivo de esta versión es reducir el peso del modelo a 21,35 GiB de pesos residentes en GPU, permitiendo su despliegue en tarjetas gráficas de 32 GB como la RTX 5090 o la RTX PRO 4500, así como en el DGX Spark de NVIDIA. Está específicamente optimizada para arquitecturas NVIDIA Blackwell (`sm_120` y `sm_121`) y se acompaña de un modelo drafter DFlash2 para decodificación especulativa, con garantía de paridad exacta en la generación greedy respecto a la decodificación plana.

La relevancia de esta ficha radica en que ilustra el ecosistema emergente de cuantizaciones especializadas para MoE de gran tamaño, donde el formato no estándar y la dependencia de un motor específico condicionan completamente las opciones de despliegue. La licencia Apache-2.0 del modelo base se mantiene en esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en transformer, modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 5.00 bpw (trellis quantization), formato `.fitq` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.fitq` (formato propietario de TensorFold; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es una arquitectura MoE de tipo transformer con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional de inferencia comparable a un modelo denso de 3.000 millones de parámetros. La cuantización FITQ aplicada por aktor-lab utiliza una técnica de cuantización trellis que reduce el peso a 5.00 bits por peso, con un empaquetado r4096 en el que cada bloque de entrada Hadamard es menor o igual a 4.096. El archivo `model.fitq` ocupa 44,17 GB en disco, con 21,35 GiB de pesos residentes en GPU para el tronco de texto.

La cuantización mantiene la cabeza MTP (Multi-Token Prediction) empaquetada en formato packed4 (528 t4 empaquetados más 13 exactos), aunque el autor indica que, aunque sirve con exactitud, es más lenta que la decodificación plana en TensorFold, por lo que recomienda usar el drafter DFlash2 (`aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw`) para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y matemáticas: capacidades inferidas del modelo base Qwen4, aunque no se detallan métricas concretas.
- Generación de código: no confirmado explícitamente en la documentación, pero esperable en la familia Qwen.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- Capacidades especiales: decodificación especulativa mediante el drafter DFlash2, con paridad exacta en generación greedy (156/156 secuencias de 400 tokens verificadas). La cabeza MTP está presente pero es más lenta que la decodificación plana en TensorFold. Se menciona soporte de visión en el release gate (JPEG+WebP `--vision` HTTP 200), lo que sugiere capacidades multimodales en el modelo base.

## Casos de uso

- Despliegue en tarjetas de 32 GB: el modelo cabe en una RTX 5090 o RTX PRO 4500 con 21,35 GiB de pesos residentes, lo que permite ejecutar un MoE de 35B en hardware de consumo profesional sin necesidad de múltiples GPU.
- Inferencia de baja latencia con decodificación especulativa: emparejado con el drafter DFlash2, el modelo acelera la generación manteniendo paridad exacta con la decodificación greedy, adecuado para aplicaciones interactivas donde la latencia importa.
- Servicio en DGX Spark: el modelo está optimizado para `sm_121` (DGX Spark), lo que permite desplegar el MoE en un dispositivo compacto de NVIDIA para prototipado y desarrollo.
- Evaluación de cuantizaciones trellis: investigadores que estudian técnicas de cuantización de MoE pueden usar este modelo como referencia para comparar FITQ frente a otras técnicas (GPTQ, AWQ, GGUF) en términos de calidad y rendimiento.
- Generación de texto conversacional: el pipeline `text-generation` y la etiqueta `conversational` indican uso en asistentes y chatbots, aunque la falta de datos de benchmarks impide cuantificar la calidad.
- Investigación en decodificación especulativa: el par modelo+ drafter DFlash2 con paridad exacta verificada sirve como banco de pruebas para estudiar técnicas de speculative decoding en arquitecturas MoE.
- Integración en pipelines de inferencia con TensorFold: equipos que ya usan el motor TensorFold pueden incorporar este modelo sin cambios en su infraestructura, aprovechando las optimizaciones para Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí incluye datos de rendimiento de inferencia verificados en el release gate: en RTX 5090 con `--parallel 1` y `req_max_proposed=127` se alcanzan 6.284,92 tok/s en modo copy; con `--parallel 2` y `req_max_proposed=31` se alcanzan 2.856,15 tok/s. En RTX PRO 6000 96 GB se reportan 219,742 tok/s en soak `c=4` con 20/20 ejecuciones. En DGX Spark GB10 se reporta una mejora del 2,663% en `code` con `plain c=1` respecto a un pack anterior. Estos datos corresponden a pruebas del motor TensorFold, no a benchmarks de calidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,35 GiB de pesos residentes en GPU para el tronco de texto (admitido por `tf-fitq-admit --card-cap 32` con 212 grupos y 0 rechazados). El archivo completo en disco ocupa 44,17 GB.
- GPU recomendadas: NVIDIA Blackwell `sm_120` (RTX PRO 6000, RTX PRO 4500, RTX 50-series) y `sm_121` (DGX Spark). El modelo está específicamente optimizado para estas arquitecturas.
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) y RTX PRO 4500 (32 GB). No se reporta compatibilidad con GPU de generaciones anteriores (Ampere, Ada) ni con ROCm.
- Opciones de despliegue: exclusivamente TensorFold (motor propietario de aktor-lab, rama `qwen4-fitq`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.fitq` no es estándar.
- Latencia y throughput estimados: en RTX 5090, 6.284,92 tok/s en modo copy con `--parallel 1` y `req_max_proposed=127`; 2.856,15 tok/s con `--parallel 2`. En RTX PRO 6000 96 GB, 219,742 tok/s en soak `c=4`. No se reportan cifras de latencia por token para generación real.
- Requisitos adicionales: el autor indica que TensorFold carga la carpeta completa, por lo que deben descargarse los 15 archivos del repositorio. El release gate activo (`3accfe344`) es Linux-only para decodificación en servidor; Windows está verificado solo por compilación cruzada y tests de host, sin claim de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | `.fitq` (TensorFold) | Hugging Face, motor propietario |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | safetensors (presumible) | Hugging Face, ecosistema estándar |
| aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | `.fitq` (TensorFold) | Hugging Face, drafter para speculative decoding |

No se dispone de información sobre modelos comparables de otros autores en la misma categoría (MoE de ~35B con ~3B activos cuantizado a 5 bpw) en la documentación proporcionada. La comparativa se limita a las variantes del mismo modelo base publicadas por aktor-lab.

## Limitaciones y advertencias

- Dependencia total de TensorFold: el formato `.fitq` no es compatible con vLLM, llama.cpp, Ollama, TGI ni ninguna otra herramienta estándar. El modelo solo puede servirse con el motor propietario de aktor-lab, lo que limita la portabilidad y la integración en infraestructuras existentes.
- Restricción de hardware: optimizado exclusivamente para NVIDIA Blackwell (`sm_120` y `sm_121`). No hay soporte reportado para GPU Ampere, Ada, ROCm ni CPU.
- Estado de Windows: el release gate activo es Linux-only para decodificación en servidor; Windows solo está verificado por compilación cruzada y tests de host, sin claim de velocidad.
- Cabeza MTP más lenta: aunque la cabeza MTP packed4 está presente y sirve con exactitud, es más lenta que la decodificación plana en TensorFold, por lo que el autor recomienda usar el drafter DFlash2.
- Sin benchmarks de calidad: no se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible, lo que impide evaluar la degradación de calidad introducida por la cuantización a 5.00 bpw.
- Idiomas no especificados: la model card no detalla los idiomas soportados, lo que supone un riesgo para despliegues multilingües.
- Riesgo de alucinación: no cuantificado; al ser una cuantización agresiva (5.00 bpw) de un MoE, la degradación en tareas de razonamiento y generación factual no está medida.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia: Apache-2.0, permisiva para uso comercial, pero la dependencia del motor TensorFold (cuyas condiciones de licencia no se detallan en la información disponible) puede condicionar el uso comercial en producción.
- Tamaño del repositorio: 88,4 GB en total, con 15 archivos que deben descargarse completos; el archivo `model.fitq` por sí solo ocupa 44,17 GB.
- Estado de madurez: el modelo fue creado el 5 de diciembre de 2026 y actualizado el 12 de diciembre de 2026, con 1.490 descargas y 0 likes, lo que sugiere una adopción limitada y un ecosistema todavía incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-FITQ-5.00bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/aktor-lab/Qwen4-35B-A3B-DFlash2-FITQ-6.00bpw
- Repositorio de recetas y receipts: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ
- Motor TensorFold (rama qwen4-fitq): https://github.com/aktor-lab/TensorFold/tree/qwen4-fitq
- Commit del motor: https://github.com/aktor-lab/TensorFold/commit/ce031fa2f7de1328e130b5156f2ced8bc6040b49
- Perfil de aktor-lab en Hugging Face: https://huggingface.co/aktor-lab
- Receipt de paridad estricta: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-strict-parity-dd2cfe0a-20261205/README.md
- Receipt de verificación FITQ: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/fitq-5p00-547bafe7-refresh-20261208/README.md
- Receipt de admisión en tarjeta de 32 GB: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/gb10-n5-fitq-5p00-r4096-mtp-serve-20261204/README.md
- Receipt del release gate en Blackwell: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-windows-suffix-3accfe344-20261212/README.md
- Receipt del release gate `plain8_u1`: https://github.com/aktor-lab/Qwen4-TensorFold-FITQ/blob/main/receipts/blackwell-fitq-plain8-u1-pdl-qtr-8eb4bb5cd-20261212/README.md
