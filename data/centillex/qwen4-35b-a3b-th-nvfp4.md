# centillex/Qwen4-35B-A3B-TH-NVFP4

## Resumen

Qwen4-35B-A3B-TH-NVFP4 es un ajuste quirurgico del checkpoint cuantizado RedHatAI/Qwen4-35B-A3B-NVFP4 realizado por centillex. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con vision y lenguaje (pipeline image-text-to-text) orientado a tareas conversacionales y agente en tailandes, ingles y chino. El ajuste se aplica mediante la herramienta Wisp v3.7, que modifica un unico tensor (`lm_head.weight`) en 11 filas para corregir fugas de escritura tailandesa, tokens pegados entre ingles y tailandes y bucles de repeticion durante el razonamiento extendido (etiquetas think).

La relevancia del modelo radica en que preserva byte a byte los tensores NVFP4, FP8 y MTP del checkpoint base, de modo que puede desplegarse con vLLM sobre GPUs Blackwell sin re-cuantizar y manteniendo el rendimiento del modelo original. El autor reporta una certificacion GOLD con 718/720 prompts superados en su suite de evaluacion propia.

El modelo esta publicado bajo licencia Apache-2.0, con un tamano de repositorio de 71,6 GB y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformers, qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 35B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, FP8, BF16 (cabeza `lm_head`) |
| Idiomas soportados | tailandes (th), ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards del modelo + `model_mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de RedHatAI/Qwen4-35B-A3B-NVFP4, un checkpoint cuantizado en NVFP4/FP8 de un modelo Qwen4 de 35B parametros totales con 3B activos por token (MoE). Incluye un modulo MTP (multi-token prediction) en FP8/BF16 que permite decodificacion especulativa en vLLM con `num_speculative_tokens=3`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El ajuste de centillex no reentrena el modelo: aplica una correccion en espacio de pesos (Rank-5 Ridge, Wisp v3.7) sobre 11 filas de `lm_head.weight`, anadiendo un canal Rank-1 (`ch4`, `anti_spiral`) calibrado con 14 prompts de razonamiento largo y agente. Las filas modificadas corresponden a la etiqueta de cierre de think (+9,0) y a 10 iniciadores de espirales de autoduda en ingles (`Wait`, `Actually`, `Hmm`, `Hold`, `Let`, -2,0). Los tensores NVFP4, FP8 y MTP no se tocan ni se re-cuantizan.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento extendido (etiquetas think).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Soporte de tool calling y function calling (parser `qwen4` en vLLM).
- Soporte de agentes y razonamiento multi-paso, con correccion especifica contra bucles de repeticion en contextos largos y ejecuciones agenticas de 24/7.
- Multilingue en tailandes, ingles y chino, con guardas especificas para evitar mezcla indebida de escritura tailandesa e inglesa.
- Decodificacion especulativa mediante MTP (multi-token prediction) con 3 tokens especulativos.
- Modo conversacional con correccion anti-repeticion incluso a `temperature=0.0` y `presence_penalty=0.0`.

## Casos de uso

- Atencion al cliente en tailandes: el modelo gestiona conversaciones multi-turno en tailandes con guardas que evitan fugas de escritura y tokens pegados entre ingles y tailandes, lo que reduce artefactos visibles al usuario final.
- Agentes autonomos de larga duracion: el canal anti-espiral (`ch4`) rompe bucles de repeticion en razonamiento extendido, adecuado para agentes que ejecutan tareas de 24/7 con muchas iteraciones.
- Generacion de codigo con tool calling: integrable en pipelines de CI/CD mediante el parser `qwen4` y `--enable-auto-tool-choice` de vLLM.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido visual en ingles, chino y tailandes.
- Asistentes multilingues para el sudeste asiatico: cubre tailandes, ingles y chino con evaluacion especifica de copia de entidades en chino (100% en la suite del autor).
- Despliegue de alto rendimiento en produccion: con vLLM, KV cache NVFP4, indexer FP8 y MTP=3 alcanza 2.087,6 tok/s agregados en la suite `full_suite` sobre RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

Los datos disponibles provienen de la suite de evaluacion propia del autor (`thai-script-guard/v1alpha1`, 720 prompts) sobre NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM 0.36:

| Criterio | Umbral Gold | Medido | Grado |
|---|---:|---:|---:|
| Natural Thai Clean | >= 99,80% | 100,00% (350/350) | GOLD |
| Glued EN-TH Rate | <= 1,00% | 0,00% (0/255) | GOLD |
| Thinking Glued Rate | <= 2,00% | 0,00% (0/100) | GOLD |
| Chinese Request Pass | >= 99,00% | 100,00% (50/50) | GOLD |
| Chinese Entity Copy | >= 100,00% | 100,00% (35/35) | GOLD |
| Chain-of-Thought Leak | <= 0,00% | 0,00% (0/720) | GOLD |
| Empty / Error Rate | <= 0,00% | 0,00% (0/720) | GOLD |
| Undeclared Tensor Edits | 0 | 0 | GOLD |

Resultados agregados: `full_suite` 500/500 (100,00%), `think_suite` 99/100, `fuzz_suite` 119/120, total 718/720 (99,72%). Tiempo de pared en 720 prompts: 376 s en la version anterior frente a 319 s en v3.7 (reduccion del 15%). Throughput: 2.087,6 tok/s agregados en `full_suite` y 1.815,5 tok/s globales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 71,6 GB en disco; el checkpoint base esta cuantizado en NVFP4/FP8, por lo que la inferencia requiere del orden de 40-70 GB de VRAM segun longitud de contexto y KV cache. No se dispone de una cifra oficial de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), utilizada en la evaluacion del autor. Se requiere soporte de NVFP4, por lo que GPUs Blackwell son el objetivo principal.
- GPU de consumo: no cabe en GPUs de consumo convencionales (24 GB o menos) en cuantizacion NVFP4 nativa; no se ha publicado una variante GGUF.
- Despliegue: vLLM 0.36 con `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y MTP=3. No se mencionan soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2.087,6 tok/s agregados en `full_suite` y 1.815,5 tok/s globales sobre RTX PRO 6000 Blackwell con MTP=3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| centillex/Qwen4-35B-A3B-TH-NVFP4 | 35B (3B activos) | no disponible | NVFP4/FP8/BF16 | Apache-2.0 | Ajuste Wisp v3.7 anti-repeticion y guarda de escritura tailandesa |
| RedHatAI/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4/FP8/BF16 | Apache-2.0 | Checkpoint base sin el ajuste de centillex |
| Qwen4-35B-A3B (base sin cuantizar) | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | Version original; no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste se aplica sobre `lm_head.weight`; cualquier cambio en el checkpoint base o en la cuantizacion invalida la correccion.
- La evaluacion es propia del autor (suite de 720 prompts) y no incluye benchmarks academicos estandar como MMLU o HumanEval.
- El modelo esta orientado a tailandes, ingles y chino; otros idiomas no estan evaluados.
- La cuantizacion NVFP4 requiere GPUs Blackwell; no hay variante GGUF ni soporte documentado en llama.cpp u Ollama.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos no documentados en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las limitaciones del checkpoint base RedHatAI/Qwen4-35B-A3B-NVFP4.
- El uso de `--trust-remote-code` en vLLM implica ejecutar codigo del repositorio; conviene auditar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-NVFP4
- Checkpoint base: https://huggingface.co/RedHatAI/Qwen4-35B-A3B-NVFP4
- Herramienta Wisp: https://centillex-labs.github.io/wisp/
- Certificado de evaluacion: ./certificate.wisp (en el repositorio del modelo)
- Script de ajuste: ./qwen4_thai_fix_v36.wisp (en el repositorio del modelo)
