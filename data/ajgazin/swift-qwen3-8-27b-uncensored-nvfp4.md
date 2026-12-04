# ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4

## Resumen

Swift-Qwen3.8-27B-Uncensored-NVFP4 es un checkpoint cuantizado en formato NVFP4 (W4A4) del modelo ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP, que a su vez es una variante "abliterated" (sin mecanismos de rechazo) del fine-tune de razonamiento eficiente Swift-Qwen3.8-27B de UkisAI, construido sobre Qwen3.8-27B de Alibaba. El autor de esta cuantizacion es ajgazin, y su proposito es permitir desplegar el modelo en GPUs Blackwell con kernels nativos de FP4 manteniendo la fidelidad numerica del original en BF16.

El modelo combina una arquitectura hibrida con proyecciones Gated DeltaNet (atención de estado lineal) y atención clasica, ademas de una torre de vision y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Con 18.164.649.200 parametros reales segun los safetensors (el nombre comercial "27B" no coincide con el conteo efectivo), el checkpoint ocupa 21,9 GB en un formato de precision mixta generado con NVIDIA ModelOpt: capas MLP y lm_head en NVFP4, proyecciones de atencion y DeltaNet en FP8 E4M3, y embeddings, normas, torre de vision y cabeza MTP en BF16.

Su relevancia actual es doble: por un lado demuestra una receta de cuantizacion mixta reproducible con perdida de NLL de solo +0,19% frente a BF16; por otro, la variante "uncensored" reduce los rechazos de 98/100 a 15/100 con una divergencia KL de 0,0634 respecto al modelo Swift original, lo que lo hace atractivo para casos donde el filtrado excesivo es un obstaculo, pero introduce consideraciones de seguridad relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atención lineal de estado) y atención clasica; torre de vision y cabeza MTP |
| Parametros totales | 18.164.649.200 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens en el ejemplo de despliegue (--max-model-len 32768); limite nativo del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, bloque 16) para 192 proyecciones MLP y lm_head; FP8 E4M3 para 144 proyecciones Gated DeltaNet y 64 de atencion; BF16 para embeddings, normas, tensores pequenos, torre de vision y cabeza MTP; KV cache sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Swift Open License v1.0 (license: other) |
| Formato de pesos | safetensors en formato de precision mixta NVIDIA ModelOpt; existe version GGUF separada (Dynamic-MTP-GGUF) para llama.cpp |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.8-27B de Alibaba, con una combinacion de capas de atencion clasica y capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas. Incorpora ademas una torre de vision (pipeline image-text-to-text) y una cabeza MTP que permite decodificacion especulativa auto-regresiva con el propio modelo como drafter. La cuantizacion se realizo con NVIDIA ModelOpt 0.47.0rc0 (commit 022767c) en una RTX PRO 6000 Blackwell, usando la receta de Swift con calibracion local-Hessian y barrido de escalas FP8 para NVFP4, y calibracion max para FP8.

El conjunto de calibracion consta de 2.048 muestras (6.450.474 tokens, hasta 4.096 por muestra) extraidas de los siete datasets Nemotron post-training v3 de NVIDIA, renderizadas con la plantilla de chat y semilla 42. Los scripts de seleccion de muestras de Swift no estan publicados, por lo que las muestras difieren de las originales. La validacion reporta una NLL en held-out (64 muestras disjuntas) de 2,93182 en BF16 frente a 2,93752 en la simulacion cuantizada, un incremento del 0,19%. Los 798 tensores BF16 (incluidos los 15 de la cabeza MTP) son identicos bit a bit al modelo fuente, y los recuentos de modulos NVFP4 (193) y FP8 (208) coinciden exactamente con la receta de Swift.

El proceso de "abliteration" del modelo fuente aplica la direccion de rechazo de orcarouter/Qwen3.8-27B-Uncensored (metodo de Arditi et al. 2024, una unica direccion) sobre los pesos de Swift. La medicion de rechazos (15/100 frente a 98/100 de Swift) y la divergencia KL (0,0634) se realizaron con Heretic sobre el modelo fuente en BF16, no sobre este checkpoint cuantizado, ya que Heretic no puede cargar una exportacion ModelOpt.

## Capacidades

- Generacion de texto conversacional multi-turno con modo de razonamiento activado por defecto (el modelo "piensa" antes de responder).
- Razonamiento y resolucion de problemas en varios pasos, con parser de razonamiento qwen3 en vLLM.
- Generacion de codigo, con soporte de tool calling y function calling mediante el parser qwen3_coder.
- Entrada de imagenes (image-text-to-text): la torre de vision se mantiene en BF16 para preservar la calidad.
- Decodificacion especulativa auto-especulativa mediante la cabeza MTP integrada (2 tokens especulativos en la configuracion probada).
- Comportamiento "uncensored": responde a peticiones que el modelo base rechazaria en la mayoria de casos (15/100 rechazos frente a 98/100).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin soporte de audio ni otras modalidades segun la informacion disponible.

## Casos de uso

- Despliegue de inferencia de alto rendimiento en GPUs Blackwell: el checkpoint usa kernels nativos FP4 (CUTLASS via FlashInfer) y FP8, lo que permite servir el modelo con vLLM 0.29.0 o superior aprovechando el hardware de cuarta generacion de tensor cores. Adecuado para equipos con RTX 5090, RTX PRO 6000 o B200.
- Asistentes conversacionales con contexto largo: con 91.629 tokens de KV cache disponibles en 32 GB (sin MTP) o 43.194 con MTP, el modelo puede mantener conversaciones multi-turno extensas o procesar documentos largos en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling con parser qwen3_coder permite integrarlo en agentes que invocan funciones, consultan APIs o ejecutan comandos de build y test.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion y analisis documental.
- Investigacion sobre alineacion y seguridad: la variante abliterated con metricas publicadas de rechazo y KL sirve como objeto de estudio para analizar la eficacia y los efectos secundarios de las tecnicas de eliminacion de direcciones de rechazo.
- Evaluacion de tecnicas de cuantizacion: la receta reproducible (script check_recipe.py, build_calib.py, quantize_nvfp4.py, check_export.py) y los manifiestos incluidos permiten replicar el proceso y comparar perdidas de fidelidad en formatos NVFP4/FP8.
- Razonamiento eficiente en produccion: al ser un fine-tune de "reasoning-efficient", encaja en aplicaciones donde se busca reducir tokens de pensamiento manteniendo calidad, como clasificacion compleja, extraccion estructurada o resumen analitico.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros); indica explicitamente en la seccion "Not evaluated" que no se han evaluado benchmarks generales, ni los rechazos y KL del modelo cuantizado, ni la KV cache en FP8.

| Metrica | BF16 fuente | Cuantizado (simulacion ModelOpt) |
|---|---|---|
| NLL en held-out (64 muestras) | 2,93182 | 2,93752 (+0,19%) |
| Rechazos (Heretic, 100 prompts) | 15/100 (variante uncensored) | no medido en el checkpoint |
| Divergencia KL frente a Swift | 0,0634 | no medido en el checkpoint |
| Rechazos del modelo Swift original | 98/100 | - |

## Requisitos de hardware

- VRAM estimada: 21,9 GB de pesos en disco; en inferencia con `--gpu-memory-utilization 0.88` ocupa 18,9 GiB de pesos sin MTP (91.629 tokens de KV cache) y 19,7 GiB con MTP (43.194 tokens de KV cache).
- GPU probada: RTX 5090 de 32 GB con vLLM 0.29.0, con capas NVFP4 sobre el kernel CUTLASS FP4 de FlashInfer (W4A4) y capas FP8 sobre el kernel FP8 de FlashInfer; texto, decodificacion MTP e imagen funcionan.
- GPU recomendadas: Blackwell (RTX 5090, RTX PRO 6000, B200) para aprovechar los kernels FP4 nativos; en GPUs sin soporte FP4 el rendimiento sera inferior o requerira conversion.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB; en GPUs de 24 GB el margen para KV cache es limitado y habria que reducir `--max-model-len`.
- Opciones de despliegue: vLLM (probado, requiere soporte de precision mixta ModelOpt, sin flag `--quantization`) y SGLang; para llama.cpp existe la version GGUF separada Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF. Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. La cabeza MTP permite decodificacion especulativa con 2 tokens especulativos, lo que en teoria incrementa el throughput, pero no se publican cifras.
- Cuantizacion del proceso: aproximadamente 60 GB de VRAM y una hora para reproducir la receta completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen3.8-27B-Uncensored-NVFP4 (este) | 18,16 B | 32.768 (config. ejemplo) | NVFP4 + FP8 + BF16 mixta | Swift Open License v1.0 | Abliterated, vision, MTP, solo Blackwell para FP4 |
| ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP (fuente) | 18,16 B | no disponible | BF16 | Swift Open License v1.0 | Misma funcionalidad sin cuantizar; requiere mas VRAM |
| ukisai/Swift-Qwen3.8-27B | no disponible | no disponible | BF16 (existe version NVFP4) | Swift Open License v1.0 | Fine-tune de razonamiento eficiente sin abliteration; 98/100 rechazos |
| ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4 | no disponible | no disponible | NVFP4 | Swift Open License v1.0 | Version 1.5 de la misma familia |
| Qwen/Qwen3.8-27B | no disponible | no disponible | BF16 | no disponible | Modelo base de Alibaba |

La comparacion con alternativas de otros fabricantes (Llama, Mistral, Gemma) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" elimina gran parte de los mecanismos de rechazo (15/100 frente a 98/100), lo que implica un riesgo elevado de generar contenido danino, sesgado o inapropiado; no es adecuada para aplicaciones de cara al publico sin filtros externos.
- La medicion de rechazos y KL se hizo sobre el modelo fuente en BF16, no sobre este checkpoint cuantizado; el efecto de la cuantizacion sobre el comportamiento de rechazo no esta evaluado.
- No se han publicado benchmarks generales de calidad, razonamiento o codigo; no hay evidencia cuantitativa de rendimiento frente a otros modelos.
- La KV cache no esta cuantizada y el checkpoint carece de escalas KV, por lo que no se puede usar KV cache en FP8.
- Requiere una version de vLLM con soporte de precision mixta ModelOpt (probado en 0.29.0) y kernels FP4 de Blackwell; en hardware anterior el despliegue puede fallar o degradarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo de razonamiento por defecto aumenta la latencia y el consumo de tokens.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Licencia Swift Open License v1.0: es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- El proceso de abliteration puede degradar capacidades generales (la KL de 0,0634 indica un cambio no trivial en la distribucion de salida), aunque no se han publicado evaluaciones al respecto.
- El nombre comercial "27B" no coincide con los 18,16 mil millones de parametros reales del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-NVFP4
- Modelo fuente (BF16): https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-MTP
- Version GGUF para llama.cpp: https://huggingface.co/ajgazin/Swift-Qwen3.8-27B-Uncensored-Dynamic-MTP-GGUF
- Version Swift 1.5: https://huggingface.co/ajgazin/Swift-1.5-Qwen3.8-27B-Uncensored-NVFP4
- Modelo Swift original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen3.8-27b
- Version NVFP4 de Swift: https://huggingface.co/ukisai/Swift-Qwen3.8-27B-NVFP4
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Direccion de rechazo utilizada: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Heretic (herramienta de medicion de rechazos): https://github.com/Vinay-Umrethe/heretic
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Paper de referencia sobre direcciones de rechazo (Arditi et al. 2024): https://arxiv.org/abs/2406.11717
