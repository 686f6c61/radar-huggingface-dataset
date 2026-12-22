# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantizacion MLX de 3 bits del modelo Qwen4-35B-A3B de Qwen, realizada por el usuario hletrd. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para ejecucion local en Apple Silicon mediante la libreria MLX. El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa que permite una ventana de contexto nativa de 1.000.000 de tokens, junto con embeddings n-gram para mejorar la calidad sin coste computacional adicional.

La variante presentada ha sido sometida a un proceso de "abliteration" (v3) que elimina las capacidades de rechazo del modelo mediante ortogonalizacion ortogonal en dos pasadas sobre las capas 10-39, dejando intactos los embeddings, las capas 0-9, la tabla PLE y la torre de vision. Segun la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 1,5%, y el rechazo en modo thinking pasa del 96,7% al 0,0%. Incluye un drafter MTP opcional de 8 bits (912,9 MB) para decodificacion especulativa en oMLX.

La relevancia actual radica en que ofrece una alternativa sin censura de un modelo frontier de Qwen, cuantizada a 3 bits (28,669 GB) para caber en equipos Apple Silicon con RAM limitada, manteniendo un acuerdo top-1 del 85,04% en WikiText-2 respecto al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (atencion lineal + atencion dispersa, embeddings n-gram) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | MLX 3-bit (tambien disponibles 4-bit, 6-bit y 8-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atencion hibrida: combina atencion lineal y atencion dispersa para reducir el footprint de cache y acelerar la inferencia en secuencias largas, lo que habilita la ventana nativa de 1.000.000 de tokens. Ademas, incorpora embeddings n-gram que mejoran la calidad del modelo sin incrementar el coste computacional ni la memoria del acelerador. El modelo esta optimizado para aplicaciones agenticas de largo horizonte ("long-horizon agentic applications"), segun la documentacion oficial de Qwen.

La cuantizacion a 3 bits se realizo con MLX y se evaluo contra los logits BF16 del modelo original en WikiText-2 (80 muestras), chat (37 muestras) y texto held-out (40 muestras) a contexto 512. El proceso de abliteration v3 aplica ortogonalizacion ortogonal con preservacion de norma en dos pasadas sobre las capas 10-39 (90 tensores), sin tocar embeddings, capas 0-9, tabla PLE ni torre de vision. Se incluye un drafter MTP de 8 bits opcional (model-mtp.safetensors, 912,9 MB) para decodificacion especulativa en oMLX >= 0.8.6rc1.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento y matematicas (GSM8K 5-shot: 89,54% strict / 90,52% flex en BF16 abliterado).
- Codigo y desarrollo frontend, incluyendo entregables visuales y creativos segun la documentacion de Qwen4.
- Capacidades agenticas de largo horizonte y multi-step reasoning.
- Modo thinking (etiquetas think), desactivado en las evaluaciones de benchmarks.
- Torre de vision presente en el modelo base (no modificada por la abliteration).
- Soporte de tool calling / function calling (heredado del modelo base Qwen4).
- Capacidades multilingues: no disponible (no se detallan idiomas).
- Decodificacion especulativa mediante drafter MTP opcional.

## Casos de uso

- Asistente local en Apple Silicon sin censura: el modelo cabe en 28,669 GB y se ejecuta con mlx-lm en equipos con RAM suficiente, ofreciendo respuestas sin rechazos para investigacion en seguridad, red teaming y evaluacion de sesgos.
- Generacion de codigo en pipelines locales: con 3B parametros activos y soporte de tool calling, puede integrarse en flujos de desarrollo asistido en estaciones de trabajo Mac sin depender de la nube.
- Analisis de documentos largos: la ventana nativa de 1.000.000 de tokens permite procesar repositorios completos, expedientes o libros sin fragmentacion, con un cache reducido gracias a la atencion hibrida.
- Investigacion sobre alineacion y seguridad: la variante abliterada (tasa de rechazo del 1,5% en HarmBench-200) sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el modelo base.
- Agentes autonomos de largo horizonte: la arquitectura Qwen4 esta disenada para tareas sostenidas de productividad, como automatizacion de flujos de trabajo con multiples pasos y uso de herramientas.
- Prototipado de aplicaciones conversacionales offline: despliegue con `mlx_lm.generate` o `omlx serve` para demos y pruebas sin conexion a internet.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL y top-1 para 3, 4, 6 y 8 bits, util para decidir el equilibrio entre memoria y fidelidad en produccion local.

## Benchmarks y rendimiento

Fidelidad de cuantizacion MLX respecto a logits BF16 (contexto 512):

| Quant | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| MLX 8-bit | 60,259 GB | 0,063476 | 0,066533 / 89,35% | 0,047174 / 92,00% | 0,076720 / 90,21% |
| MLX 6-bit | 47,086 GB | 0,067831 | 0,070374 / 89,02% | 0,048998 / 91,75% | 0,084122 / 89,88% |
| MLX 4-bit | 35,255 GB | 0,091522 | 0,090478 / 87,75% | 0,065661 / 91,04% | 0,118427 / 88,32% |
| MLX 3-bit | 28,669 GB | 0,154670 | 0,149274 / 85,04% | 0,107956 / 88,59% | 0,206780 / 84,85% |

Capacidad del modelo abliterado BF16 frente al base (lm-evaluation-harness, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45% | 82,05% | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99% / 90,67% | 89,54% / 90,52% | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53% | 72,44% | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25% | 85,16% | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41% / 86,09% | 78,74% / 85,49% | -1,66 / -0,60 pp |

Abliteration (HarmBench-200 y otros): rechazo en HarmBench-200 baja de 97,5% a 1,5% (3/200); rechazo en thinking de 96,7% a 0,0%; XSTest safe 0,0%; Alpaca safe 1,0%; KL medio de 3 textos frente al base 0,0641; sanity 5/5.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 28,669 GB de pesos en 3 bits; el autor recomienda activar `qwen4_ple_ssd_offload` si los pesos superan el 70% de la RAM disponible.
- GPU recomendadas: Apple Silicon (MLX). No hay soporte nativo para CUDA en este formato; para GPU NVIDIA habria que usar el modelo base Qwen4-35B-A3B en formato Transformers con vLLM, SGLang o TokenSpeed.
- Cabe en consumer GPU: si, en equipos Apple Silicon con al menos 32 GB de memoria unificada (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max de 36 GB o superior).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models` y `mtp_enabled = true` para decodificacion especulativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 3-bit | Abliterado, 28,669 GB |
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 4-bit | 35,255 GB, Mean KL 0,091522 |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | MLX safetensors 8-bit | 60,259 GB, Mean KL 0,063476 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Apache 2.0 | Transformers BF16 | Sin abliterar, referencia oficial |

## Limitaciones y advertencias

- La abliteration elimina deliberadamente las capas de rechazo; el modelo puede generar contenido danino o inapropiado, por lo que no es apto para despliegues de cara al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta variante.
- La cuantizacion a 3 bits introduce una degradacion medible: Mean KL de 0,154670 frente a 0,063476 en 8-bit, y acuerdo top-1 del 85,04% en WikiText-2 (frente a 89,35% en 8-bit).
- El formato MLX solo es ejecutable en Apple Silicon; no es portable a CUDA sin reconvertir.
- Idiomas soportados no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en produccion.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El drafter MTP requiere oMLX >= 0.8.6rc1 y descarga local de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Tabla de precision por tamano: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit/blob/main/accuracy-by-size.csv
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha de Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
