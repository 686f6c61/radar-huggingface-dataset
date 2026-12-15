# kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-BF16PLE

## Resumen

Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-BF16PLE es una cuantizacion hibrida del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por kutup-project. Combina expertos MoE en MXFP4 (OCP, grupo de 32 con escalas e8m0), proyecciones de atencion en FP8 E4M3 por canal con activaciones dinamicas por token, escalas de KV cache calibradas para las capas QSA y las 128 shards de embeddings n-grama PLE mantenidas en BF16 exacto y descargadas a CPU. El resultado ocupa unos 64,9 GB en disco y reduce el peso en GPU a aproximadamente 23,9 GB en configuracion TP=2.

El modelo esta disenado para servir contextos largos (hasta 1.048.576 tokens) en GPUs AMD RDNA4 (`gfx1201`, Radeon AI PRO R9700) mediante el runtime kutup-inference, con decodificacion especulativa DFlash2. Su relevancia actual radica en que demuestra una via practica para ejecutar un MoE multimodal de ~40.654 millones de parametros totales con solo ~3.000 millones activos por token en hardware consumer/prosumer AMD, preservando fidelidad factual y de codigo al evitar cuantizar los embeddings PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (30x GatedDeltaNet + 10x Qwen Sparse Attention) con torre de vision y MTP |
| Parametros totales | 40.654.219.923 (~40,65 B) |
| Parametros activos | ~3 B (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion verificada (DFlash2, K=7) |
| Tipos de cuantizacion | MoE: MXFP4 (grupo 32, e8m0); atencion: FP8 E4M3 por canal; KV cache QSA: FP8 con escalas calibradas; PLE: BF16 exacto en CPU; resto (gates GDN, indexer QSA, HyperConnection, router MoE, torre de vision, lm_head, embed_tokens, mtp): BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido que alterna 30 capas de GatedDeltaNet (atencion lineal con estado recurrente) y 10 capas de Qwen Sparse Attention (QSA), con 256 expertos enrutados mas 1 experto compartido por capa, embeddings n-grama por capa (PLE) descargados a CPU en 128 shards, conexiones HyperConnection y una torre de vision para entrada image-text-to-text. Incluye cabezas MTP (multi-token prediction) que habilitan decodificacion especulativa.

La cuantizacion de kutup-project aplica MXFP4 solo a los expertos MoE (pesos estaticos, activaciones dinamicas), FP8 E4M3 por canal a 130 capas lineales de atencion (in_proj_qkv, in_proj_z, out_proj en GDN; q/k/v/o en QSA) con error relativo medio L2 de 0,0261, y escalas FP8 calibradas por capa en la KV cache QSA (recuperando hasta 64x de rango dinamico FP8 en capas tempranas frente a escala unitaria). Los gates de decaimiento y beta de GDN, el indexer QSA, los mixers HyperConnection y el router MoE permanecen en BF16 exacto. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes junto con texto (torre de vision en BF16).
- Razonamiento de codigo: los resultados verificados incluyen 5/5 tests en un planificador DAG de Python y 5/5 pruebas de sincronizacion atomica de directorios en Bash.
- Recuperacion factual precisa de n-gramas: 10/10 en suite de recall factual, gracias a los PLE en BF16 exacto.
- Contexto largo: hasta 1.048.576 tokens en la configuracion verificada con decodificacion especulativa DFlash2.
- Decodificacion especulativa con draft model Qwen4-35B-A3B-Dflash2-FP8 (K=7, longitud media de aceptacion 4,82).
- Capacidades de atencion lineal (GatedDeltaNet) para eficiencia en contextos extensos.
- Soporte de tool calling y agentes: no disponible explicitamente en la informacion proporcionada.

## Casos de uso

- Servicio de contexto largo en GPUs AMD RDNA4: el modelo esta optimizado para Radeon AI PRO R9700 con TP=2 y hasta 1.048.576 tokens, adecuado para tareas de analisis de documentos extensos y conversaciones multi-turno con historial amplio.
- Generacion de codigo en produccion: los resultados verificados en planificadores DAG Python y sincronizacion atomica Bash muestran fidelidad suficiente para pipelines de CI/CD y tareas de automatizacion de infraestructura.
- Asistentes multimodales image-text-to-text: la torre de vision en BF16 permite incorporar imagenes en flujos de preguntas y respuestas tecnicas (capturas de pantalla, diagramas, documentacion escaneada).
- Recuperacion factual de precision: el BF16 exacto en PLE elimina la deriva factual de n-gramas, util en dominios donde la exactitud de nombres, identificadores o codigos es critica.
- Despliegue en hardware con 128 GB de RAM y GPUs consumer/prosumer: el peso en GPU de ~23,9 GB en TP=2 cabe en dos R9700, con 41 GB de RAM de host dedicados a PLE.
- Evaluacion comparativa de cuantizaciones: sirve como variante de maxima fidelidad frente a las versiones FP8PLE (44,4 GB) y MXFP4 puro (66,2 GB) del mismo modelo base.
- Sistemas de agentes con contexto masivo: la combinacion de atencion lineal GDN, QSA dispersa y decodificacion especulativa DFlash2 permite throughput de 152 tok/s (pico 171 tok/s) en el caso verificado.

## Benchmarks y rendimiento

| Prueba | Resultado | Configuracion |
|---|---|---|
| N-gram / PLE factual recall (suite de 10 items) | 10/10 exacto | 2x R9700, TP=2, DFlash2 K=7 |
| Python CPM DAG scheduler | 5/5 tests, 152 tok/s (pico 171 tok/s) | 2x R9700, TP=2, DFlash2 K=7 |
| Bash atomic dir sync (5 torture tests) | 5/5 tests | 2x R9700, TP=2, DFlash2 K=7 |
| Longitud media de aceptacion DFlash2 | 4,82 | 2x R9700, TP=2, DFlash2 K=7 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos en GPU: ~23,9 GB en TP=2 con la cuantizacion de este repo.
- RAM de host: ~41,0 GB fijados para las 128 shards PLE en BF16; se recomienda un sistema con 128 GB o mas de RAM.
- Disco: 64,9 GB para el repositorio completo.
- GPU recomendadas: 1x o 2x AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4); no se documenta soporte para NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en dos R9700 (TP=2); no se confirma en una sola GPU consumer.
- Opciones de despliegue: kutup-inference (runtime propio con kernels `radiance_qsa.so` y `radiance_fp8_gemm.so`); libreria transformers; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 152 tok/s sostenidos y 171 tok/s de pico en el caso verificado con decodificacion especulativa DFlash2 K=7.

## Comparativa con modelos similares

| Modelo | VRAM GPU (pesos) | RAM host / disco | Enfoque | Licencia |
|---|---:|---:|---|---|
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-BF16PLE (este) | ~23,9 GB | 64,9 GB | Maxima fidelidad factual y de codigo con atencion FP8 | apache-2.0 |
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE | ~23,9 GB | 44,4 GB | Huella compacta para equipos con 64 GB de RAM | apache-2.0 |
| Qwen4-35B-A3B-Quark-MXFP4 | ~25,1 GB | 66,2 GB | Atencion y PLE en BF16 exacto | apache-2.0 |
| Qwen/Qwen4-35B-A3B (modelo base) | no disponible | no disponible | Pesos sin cuantizar | apache-2.0 |

## Limitaciones y advertencias

- El modelo depende de kernels especificos (`radiance_qsa.so`, `radiance_fp8_gemm.so`) para las escalas FP8 calibradas de QSA y el decode FP8 de M bajo; sin ellos, el rendimiento y la precision pueden degradarse.
- Requiere 128 GB o mas de RAM de host para mantener los PLE en BF16 con calidad completa; en equipos de 64 GB debe usarse la variante FP8PLE.
- No se documenta soporte de idiomas; la lista de idiomas no esta disponible en la informacion proporcionada.
- La cuantizacion FP8 en atencion introduce un error relativo medio L2 de 0,0261 respecto a BF16; aunque verificado en las pruebas publicadas, puede afectar tareas sensibles a precision numerica.
- No hay benchmarks academicos publicados (MMLU, HumanEval, GSM8K), por lo que la comparacion con otros modelos de tamano similar no puede establecerse con datos.
- El despliegue esta orientado a AMD RDNA4; el uso en NVIDIA u otras arquitecturas no esta documentado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de los terminos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-BF16PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante MXFP4 base: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Variante FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Draft model DFlash2: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Dflash2-FP8
- Runtime de inferencia: https://github.com/kutup-project/kutup-inference
