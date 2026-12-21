# jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4

## Resumen

Qwen4-35B-A3B-Spark-UC-NVFP4 es una cuantizacion derivada del modelo Qwen4-35B-A3B de Qwen, en su variante "uncensored" de DealignAI, publicada por el usuario jnjn. Se trata de un modelo MoE de vision-lenguaje con 35B de parametros totales y 3B activos, orientado a servir inferencia nativa en paralelo con vLLM sobre DGX Spark (GB10) con un consumo reducido de memoria UMA y soporte de contexto de hasta 1M de tokens. La cuantizacion combina NVFP4 y GPTQ/ModelOpt con FP8 en escalas, disenada para la arquitectura Blackwell (SM121).

El modelo conserva las capacidades del base (razonamiento, codigo, tool-calling, vision y video) y anade soporte nativo de KV-cache en NVFP4, decodificacion especulativa DFlash2 y MTP (multi-token prediction). La version v0.5 (2026-12-20) refresca los pesos MTP a la ultima release oficial de Qwen y re-cuantiza los expertos MTP a NVFP4 W4A4. Segun las mediciones del autor, alcanza ~100 tok/s en decodificacion single-stream y 86,36% en GPQA Diamond, a 0,54 puntos porcentuales de la model card oficial en BF16.

Es relevante ahora porque demuestra que un MoE de 35B puede servirse con contexto de 1M en hardware de escritorio de gama alta (DGX Spark) manteniendo calidad casi identica al BF16 oficial, algo que hasta hace poco requeria multiples GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion dispersa (sparse attention), vision-lenguaje y modulo MTP para decodificacion especulativa |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos, GPTQ/ModelOpt, FP8 en escalas de bloque, BF16 en tensores no expertos |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | layered-dealignai-v0.3-apache-2.0-jnjn-additions (other) |
| Formato de pesos | safetensors (repo de 62,4 GB) |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parametros totales con 3B activos por token, derivado de Qwen4-35B-A3B. Incorpora atencion dispersa (sparse attention) y un modulo MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion es mixta: los expertos enrutados se cuantizan a NVFP4 W4A4 usando la receta canonica de ModelOpt (escalas de bloque FP8-E4M3 de grupo 16, redondeo FP4 E2M1 con tabla de umbrales, empaquetado de nibbles lo-first), mientras que los tensores no expertos se mantienen en BF16. Los pesos MTP se refrescaron en v0.5 a la release oficial del 2026-12-07 (commit e45bb95) con un error medio de de-cuantizacion de 0,0023, en el suelo de ruido de NVFP4.

El entrenamiento original corresponde a Qwen4-35B-A3B y a la variante uncensored de DealignAI, que elimina rechazos y restricciones de persona/estilo. La derivacion de jnjn no re-entrena: solo re-cuantiza y anade soporte para KV-cache NVFP4, DFlash2 y MTP. La decodificacion especulativa MTP fue verificada en v0.5 con una aceptacion acumulada del 65,1% (86% en salidas cortas/regulares, 56-60% en generaciones largas, longitud media de aceptacion 2,1-2,7 tokens/paso).

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas.
- Vision-lenguaje (pipeline image-text-to-text) y comprension de video.
- Tool calling y function calling.
- Razonamiento multi-paso y modo de razonamiento (etiquetas think).
- Capacidades multilingues en en, zh, ja, ko, de, fr, es.
- Contexto de 1M tokens para tareas de contexto largo.
- Decodificacion especulativa via DFlash2 (spec=3) y MTP (spec=2).
- Variante uncensored: sin rechazos y con persona/estilo sin restricciones.
- Soporte nativo de KV-cache en NVFP4 para reducir huella de memoria.

## Casos de uso

- Servicio de inferencia en DGX Spark: el modelo esta disenado para servir con vLLM nightly en GB10, con `--gpu-memory-utilization 0.35` y KV-cache NVFP4, permitiendo contexto de 1M tokens en memoria unificada de escritorio.
- Atencion al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener historiales extensos y documentos de referencia sin truncar, con tool calling para consultar sistemas internos.
- Analisis de video y documentos visuales: el pipeline image-text-to-text y las capacidades de video permiten describir, resumir y extraer informacion de material audiovisual en flujos automatizados.
- Generacion de codigo en pipelines CI/CD: el soporte de tool calling y razonamiento multi-paso permite integrarlo como agente que ejecuta herramientas y valida cambios.
- Asistentes de investigacion con razonamiento profundo: el modo de razonamiento y el contexto de 1M tokens son adecuados para tareas de sintesis de literatura y analisis de documentos largos.
- Agentes autonomos multi-paso: la combinacion de tool calling, MTP/DFlash2 para latencia baja (~100 tok/s) y contexto largo permite agentes que encadenan muchas llamadas.
- Despliegue de bajo coste en hardware consumer Blackwell: la cuantizacion NVFP4 reduce la huella para servir un MoE de 35B en una sola GPU de gama alta.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| GPQA Diamond | 86,36% (temp=0, frequency_penalty=0,02 o repetition_penalty=1,17) | BF16 oficial Qwen4-35B-A3B: 86,9% |
| GPQA Diamond | 82,8% (repetition_penalty=1,1) | — |
| GPQA Diamond | 74,75% (sin penalizacion) | — |
| Decodificacion single-stream | 102,4 tok/s (DFlash2) | — |
| Aceptacion MTP spec=2 | 65,1% acumulada | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 62,4 GB en safetensors; con cuantizacion NVFP4 y KV-cache NVFP4 el autor recomienda `--gpu-memory-utilization 0.35` en DGX Spark (GB10), lo que indica un presupuesto de memoria unificada ajustado.
- GPU recomendadas: DGX Spark (GB10, Blackwell SM121) es el objetivo primario; se requiere arquitectura Blackwell para las instrucciones NVFP4.
- Cabe en GPU consumer: si, en Blackwell consumer (por ejemplo RTX 50xx) siempre que la memoria alcance para los 62,4 GB de pesos mas KV-cache; en GPUs no Blackwell no hay soporte nativo NVFP4.
- Opciones de despliegue: vLLM nightly (recomendado), sglang (libreria declarada), con `--kv-cache-dtype nvfp4`, `--max-num-batched-tokens 8192`, DFlash2 spec=3 o MTP spec=2.
- Latencia y throughput: ~102,4 tok/s single-stream con DFlash2; aceptacion MTP 65,1% acumulada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (oficial, BF16) | 35B totales / 3B activos | 1M | Qwen (oficial) | Hugging Face |
| dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4 | 35B / 3B | 1M | layered-dealignai-v0.3 | Hugging Face |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 | 35B / 3B | 1M | layered-dealignai-v0.3-apache-2.0-jnjn-additions | Hugging Face (672 descargas) |

La diferencia principal frente al oficial es la cuantizacion NVFP4 optimizada para Blackwell y DGX Spark, el soporte nativo de KV-cache NVFP4 y los pesos MTP refrescados. Frente a la variante uncensored de DealignAI, jnjn re-aplica el esquema de cuantizacion y anade las mejoras de runtime. No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia por capas (layered-dealignai-v0.3-apache-2.0-jnjn-additions): revisar `LICENSE.derivative.md` y la licencia de DealignAI antes de uso comercial; las condiciones pueden diferir de Apache 2.0 puro.
- Variante uncensored: sin rechazos ni restricciones de persona; requiere filtros y politicas de seguridad propias en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; el modo de razonamiento largo puede degradarse con decodificacion greedy (el autor recomienda temperature=1.0 y frequency_penalty=0,011).
- Requiere hardware Blackwell para NVFP4; en GPUs anteriores no funciona el camino nativo.
- El contexto de 1M tokens es nominal; el rendimiento real en contextos muy largos no esta medido en la informacion disponible.
- La cuantizacion NVFP4 introduce error de de-cuantizacion (0,0023 en MTP); la calidad en tareas sensibles puede diferir del BF16 oficial.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repo de 62,4 GB: requiere almacenamiento y ancho de banda considerables.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4/blob/main/LICENSE
- GitHub (scripts y recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
