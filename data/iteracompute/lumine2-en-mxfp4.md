# IteraCompute/Lumine2-EN-MXFP4

## Resumen

Lumine2-EN-MXFP4 es una cuantización de precisión mixta del modelo multimodal LumineResearch/Lumine2-EN, publicada por IteraCompute. Se trata de un modelo de tipo image-text-to-text orientado a tareas de agente generalista y, de forma específica, a agentes de juego que controlan teclado y ratón en tiempo real. La arquitectura subyacente se etiqueta como qwen3_5 e incorpora un codificador visual, capas Gated DeltaNet con estado recurrente y cabezas de decodificación especulativa multi-token (MTP). El checkpoint cuantizado conserva 9.653.104.368 parámetros totales y ocupa 8,53 GiB en pesos, frente a los 17,98 GiB de la versión BF16.

El interés de esta ficha reside en su empaquetado: es la primera build abierta en formato OCP MXFP4 con `compressed-tensors` (escalas E8M0, group_size 32) del modelo base, lo que reduce el peso un 52,6 % y habilita su despliegue tanto en GPUs Blackwell con kernels nativos W4A4 FP4 como en Ampere, Ada y Hopper mediante kernels Marlin W4A16, además de ROCm en AMD Instinct. La calibración por bloques con búsqueda MSE de tres candidatos alcanza un SQNR medio de 18,936 dB.

La licencia Apache 2.0 del modelo base se mantiene, y el autor publica artefactos de verificación (SHA256SUMS, `quantization-run.json`, script de validación estructural). El modelo está pensado para servir agentes en tiempo real en GPUs de consumo de 12 a 16 GB, un nicho donde las alternativas multimodales de este tamaño son escasas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con etiqueta qwen3_5, codificador visual, capas Gated DeltaNet y cabezas MTP de decodificación especulativa |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (W4A4 nativo en Blackwell, W4A16 Marlin en Ampere/Ada/Hopper), escalas E8M0 con group_size 32; núcleo protegido en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con esquema `compressed-tensors` `mxfp4-pack-quantized`, 2 shards y 975 tensores |

## Arquitectura y entrenamiento

El modelo base Lumine2-EN combina un codificador visual (333 tensores bajo `model.visual.*`, preservados íntegramente en BF16) con un backbone de lenguaje que incluye 24 puertas de estado recurrente Gated DeltaNet (`in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`), también en BF16. La build cuantizada aplica MXFP4 a 200 matrices del backbone de lenguaje, manteniendo en BF16 los embeddings, `lm_head`, RMSNorms y los 15 tensores `mtp.*` de decodificación especulativa. En total, 5,11 GiB de tensores protegidos frente a 3,42 GiB de tensores cuantizados y escalas.

La cuantización emplea una búsqueda MSE por bloque de 32 elementos con tres candidatos de exponente E8M0 para minimizar el error de reconstrucción cuadrático, con un RMSE aproximado del 11,30 % y un SQNR mínimo de 18,24 dB. El artefacto se generó a partir del commit fijado `6bad6ea536dd9464fdc27b0953f494fe3b519bbb` del modelo base e incluye validación estructural previa. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO).

## Capacidades

- Generación de texto conversacional multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Control de agente de juego mediante teclado y ratón en tiempo real, con la etiqueta game-agent del autor.
- Comportamiento de agente generalista multi-paso (generalist-agent).
- Decodificación especulativa multi-token (MTP) integrada para acelerar la inferencia.
- Soporte multilingüe limitado a inglés y chino.
- Capacidad de razonamiento visual a través del codificador de visión preservado en BF16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Agentes de juego en tiempo real: el modelo está diseñado para emitir acciones de teclado y ratón con baja latencia, y su huella de 8,53 GiB permite coejecutarlo junto a juegos AAA en GPUs de 24 a 32 GB.
- Automatización de escritorio: al controlar teclado y ratón, puede integrarse en pipelines de automatización de tareas GUI donde un agente generalista interpreta la pantalla y actúa.
- Servicio de agentes en GPUs de consumo: cabe en tarjetas de 12 a 16 GB (RTX 4070 Ti, 4080, 5070 Ti, 5080), lo que habilita despliegues locales de agentes dedicados sin infraestructura de centro de datos.
- Asistente multimodal conversacional: al aceptar imagen y texto, sirve para responder preguntas sobre capturas de pantalla o documentos visuales en inglés y chino.
- Investigación en agentes: su formato abierto y verificable (SHA256SUMS, script de validación) facilita la reproducibilidad en experimentos de agentes multimodales.
- Despliegue en clústeres AMD: la compatibilidad con ROCm permite servir el modelo en AMD Instinct, útil para entornos con hardware no NVIDIA.
- Evaluación comparativa de cuantizaciones: al existir una build gemela NVFP4, permite medir el impacto de MXFP4 frente a NVFP4 en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento publicados son métricas de fidelidad de cuantización:

| Metrica | Valor |
|---|---|
| Tamano de pesos BF16 | 17,98 GiB (19,31 GB) |
| Tamano de pesos MXFP4 | 8,53 GiB (9,15 GB) |
| Reduccion de VRAM | -52,6 % |
| SQNR medio (lineal) | 18,936 dB |
| SQNR minimo | 18,24 dB |
| RMSE aproximado | 11,30 % |
| SQNR medio de la build NVFP4 (referencia) | 20,469 dB |

## Requisitos de hardware

- VRAM estimada: 8,53 GiB solo de pesos; con caché KV y overhead de runtime, el autor la sitúa en el rango de 12 a 16 GB para servicio dedicado.
- GPUs recomendadas: Blackwell (RTX 5090 y SM100+) con kernels nativos W4A4 FP4; Ampere, Ada y Hopper (RTX 3090, 4090, A100, L40S, H100) mediante kernels Marlin W4A16; AMD Instinct con ROCm.
- Cabe en GPU de consumo: sí, en RTX 4070 Ti, 4080, 5070 Ti y 5080 según el autor, así como en RTX 3090 y 4090.
- Opciones de despliegue: vLLM es la librería indicada; el formato `compressed-tensors` es el estándar de vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-EN-MXFP4 | 9.653.104.368 | no disponible | MXFP4, 8,53 GiB | Apache 2.0 | Hugging Face, vLLM |
| Lumine2-EN-NVFP4 | 9.653.104.368 | no disponible | NVFP4, 8,73 GiB | Apache 2.0 | Hugging Face, vLLM |
| Lumine2-EN (BF16) | 9.653.104.368 | no disponible | BF16, 17,98 GiB | Apache 2.0 | Hugging Face |

Las tres variantes comparten arquitectura y parámetros; la diferencia está en el formato de cuantización, el tamaño y la fidelidad (18,936 dB en MXFP4 frente a 20,469 dB en NVFP4) y en la cobertura de hardware (MXFP4 abarca Blackwell, Ampere/Ada/Hopper y ROCm; NVFP4 se limita a Blackwell). No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La cuantización introduce pérdida de precisión (SQNR medio 18,936 dB, RMSE aproximado del 11,30 %), que puede afectar a tareas sensibles a la fidelidad numérica.
- No hay benchmarks de tareas publicados, por lo que el rendimiento real en razonamiento, código o matemáticas no está verificado.
- El soporte de tool calling y function calling no está confirmado en la información disponible.
- Las ventajas de W4A4 nativo solo aplican a Blackwell; en Ampere, Ada y Hopper se ejecuta como W4A16 Marlin, con menor aceleración.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero inherentes a modelos de lenguaje multimodales.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos derivados.
- El modelo está orientado a agentes de juego y control de interfaz; su uso en producción fuera de ese dominio requiere validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Lumine2-EN-MXFP4
- Modelo base: https://huggingface.co/LumineResearch/Lumine2-EN
- Build gemela NVFP4: https://huggingface.co/IteraCompute/Lumine2-EN-NVFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Repositorio de herramientas de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
