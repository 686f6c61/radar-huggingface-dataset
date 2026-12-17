# AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4

## Resumen

KTS-Bilge-9B-Reasoning-NVFP4 es la variante cuantizada en formato NVFP4 del modelo experimental de razonamiento KTS-Bilge-9B-Reasoning, desarrollado por el usuario independiente AlperKTS (KTS) sobre el modelo base BILGEM-AI/Bilge-9B-base. Se trata de un modelo de 9.000 millones de parametros orientado a generacion de texto en turco e ingles, con modos de razonamiento configurables (high, medium, low y off) y entrenado con una mezcla de datasets SFT y DPO mayoritariamente en turco.

La relevancia de esta ficha concreta reside en su cuantizacion: pesos FP4 E2M1 con escalas FP8 por bloques de 16, calibrados en turco y empaquetados con `compressed-tensors`, disenada especificamente para la arquitectura NVIDIA Blackwell (SM100/SM120, como RTX 5090/5080 y B200). Esto permite ejecutar un modelo de 9B con un footprint de pesos muy reducido (el repositorio ocupa 6,8 GB) en GPUs Blackwell de consumo, algo que en BF16 seria inviable en esas tarjetas.

El modelo no es una publicacion oficial de TUBITAK/BILGEM: el propio autor lo declara como una version comunitaria independiente y experimental, sin certificacion ni aprobacion de dichas instituciones, con licencia `bilge-community-1.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 9B (denominacion del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de despliegue usan `max-model-len 8192`) |
| Tipos de cuantizacion | NVFP4 (pesos FP4 E2M1 + escalas FP8 por bloque de 16, `lm_head` en BF16); el autor publica tambien BF16, GGUF, MLX 4-bit, MLX 8-bit y FP8 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | `bilge-community-1.0` (licencia "other") |
| Formato de pesos | safetensors (compatible con `compressed-tensors`) |

## Arquitectura y entrenamiento

El modelo se construye sobre BILGEM-AI/Bilge-9B-base, un transformer de 9B de la familia Qwen3 segun las etiquetas del repositorio, afinado por KTS para tareas de razonamiento e instruccion. La cuantizacion NVFP4 emplea pesos FP4 en formato E2M1 con escalas FP8 por bloques de 16 y calibracion realizada en turco; la capa de salida (`lm_head`) se mantiene en BF16. El paquete usa el formato `compressed-tensors` y esta pensado para motores que soporten FP4 nativo en Blackwell, como vLLM y TensorRT-LLM.

El afinado combina una mezcla amplia de datasets en turco orientados a SFT, CoT y DPO: MarulAI/Marul-SFT-TR, cisimcik/turkish-chat-max-25k, serhatkagans/turkish-chat-sft-v3, AlicanKiraz0/Turkce-Atlas-Instruct, Turkish-SFT-Dataset-v1.0 y Turkish-CoT-Instruct-Dataset, erythropygia/ThinkingData-200K-Turkish, yeniguno/turkish-university-entrance-exam-questions, husnu/tquad2, ademas de varios conjuntos DPO turcos (LFM3-1.7B-Turkish-DPO-Constraint-Following-Dataset, distilabel-intel-orca-dpo-pairs-tr, Turkish-STEM-DPO-Dataset y orca_dpo_pairs-tr). No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta por porcentaje.

La innovacion principal del modelo es la gestion del razonamiento mediante cuatro modos configurables (`high`, `medium`, `low` y `off`), controlados via `reasoning_effort` y `enable_thinking`. El autor recomienda hiperparametros de muestreo especificos por modo (por ejemplo, `temp 0.60`, `top_p 0.95`, `top_k 20`, `min_p 0.05`, `presence_penalty 0.50` y presupuesto de razonamiento de 1536 tokens para `high`). El modelo utiliza etiquetas think para separar el razonamiento interno de la respuesta final.

## Capacidades

- Generacion de texto en turco e ingles con registro conversacional e instructivo.
- Razonamiento multi-paso configurable mediante modos `high`, `medium`, `low` y `off`, con presupuestos de pensamiento ajustables.
- Razonamiento matematico y logico, con instrucciones del autor para verificar todas las condiciones antes de concluir.
- Generacion de codigo y resolucion de problemas STEM (el entrenamiento incluye Turkish-STEM-DPO y Turkish-CoT-Instruct).
- Escritura literaria, poesia y traduccion en turco, con recomendacion de usar el modo `low` para estos casos.
- Comprension lectora y QA en turco (dataset TQUAD2 incluido en el entrenamiento).
- Separacion explicita de razonamiento y respuesta final via `reasoning_content` en vLLM con `--reasoning-parser qwen3`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo gestiona conversaciones multi-turno con un prompt de sistema que fija tono y estilo; el modo `off` permite respuestas rapidas sin latencia de razonamiento, adecuado para chat de alto volumen.
- Tutoria academica y resolucion de examenes: el entrenamiento incluye preguntas de examen universitario turco y CoT; el modo `medium` con presupuesto de 1024 tokens es adecuado para problemas de matematicas y STEM.
- Generacion de codigo asistida: puede usarse en pipelines de desarrollo para explicar, generar y depurar codigo en turco o ingles, aprovechando el modo `high` para tareas de varios pasos.
- Traduccion y redaccion editorial en turco: el modo `low` (temp 0.45, 768 tokens de pensamiento) esta indicado por el autor para poesia, textos literarios y traduccion con estilo natural.
- Despliegue local en GPUs Blackwell de consumo (RTX 5090/5080): la cuantizacion NVFP4 permite servir el modelo de 9B en un unico dispositivo con vLLM o TensorRT-LLM, util para prototipado y aplicaciones privadas sin conexion a la nube.
- Evaluacion de modelos de razonamiento en turco: el conjunto de modos y presupuestos de pensamiento lo convierte en una base para comparar el impacto del esfuerzo de razonamiento en tareas de logica y matematica.
- Investigacion academica en PLN turco: el modelo y sus datasets asociados sirven como punto de partida para estudiar el efecto del SFT y DPO en turco sobre una base Qwen3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio de pesos ocupa 6,8 GB; con overhead de runtime y KV cache, el modelo cabe en GPUs Blackwell con 16 GB o mas (por ejemplo RTX 5080 de 16 GB o RTX 5090 de 32 GB). Para contextos largos (8192 tokens) se recomienda margen adicional.
- GPU recomendadas: NVIDIA Blackwell SM100/SM120 (RTX 5090, RTX 5080, B200). El autor indica explicitamente que para Hopper/Ada se use la variante FP8 y para uso local general la variante GGUF.
- Compatibilidad con GPU de consumo: si, en tarjetas Blackwell (RTX 5090/5080). No es compatible de forma nativa con generaciones anteriores sin recurrir a otras variantes del modelo.
- Opciones de despliegue: vLLM (`vllm serve ... --reasoning-parser qwen3 --max-model-len 8192`) y TensorRT-LLM (`trtllm-serve ... --backend pytorch --max_seq_len 8192`). Para otros entornos, el autor publica variantes GGUF, MLX 4-bit/8-bit y FP8.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| KTS-Bilge-9B-Reasoning-NVFP4 | 9B | No disponible (ejemplos usan 8192) | tr, en | bilge-community-1.0 | Cuantizacion NVFP4 para Blackwell; modos de razonamiento configurables |
| KTS-Bilge-9B-Reasoning (BF16) | 9B | No disponible | tr, en | bilge-community-1.0 | Version sin cuantizar del mismo modelo; mayor footprint de memoria |
| KTS-Bilge-9B-Reasoning-FP8 | 9B | No disponible | tr, en | bilge-community-1.0 | Variante FP8 para Hopper/Ada |
| KTS-Bilge-9B-Reasoning-GGUF | 9B | No disponible | tr, en | bilge-community-1.0 | Variante GGUF para uso local general (llama.cpp/Ollama) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a modelos de otros autores de tamano similar (por ejemplo, modelos Qwen3 de 8B o 14B); no disponible.

## Limitaciones y advertencias

- Modelo experimental y comunitario: el autor declara que no es una publicacion oficial de TUBITAK/BILGEM ni cuenta con certificacion o aprobacion de dichas instituciones.
- Uso desaconsejado para decisiones criticas: el autor indica explicitamente que no debe usarse para decisiones medicas, legales o financieras.
- Riesgo de alucinacion: al ser un modelo de razonamiento afinado sobre datos mayoritariamente turcos, puede generar contenido plausible pero incorrecto; no se han publicado evaluaciones de fiabilidad.
- Cobertura linguistica limitada: solo turco e ingles; el rendimiento en otros idiomas no esta documentado.
- Restricciones de licencia: `bilge-community-1.0` con archivos LICENSE, NOTICE y TRADEMARK.md; es necesario revisar las condiciones de uso comercial antes de desplegar en produccion.
- Dependencia de hardware: la cuantizacion NVFP4 solo es eficiente en GPUs NVIDIA Blackwell; en otras arquitecturas hay que usar las variantes FP8, GGUF o MLX.
- Longitud de contexto no especificada en la informacion disponible; los ejemplos de despliegue fijan `max-model-len 8192`, por lo que no hay garantia documentada de soporte de contextos mayores.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 9B procede de la denominacion del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-NVFP4
- Modelo base BF16: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning
- Variante GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-GGUF
- Variante MLX 4-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-MLX-8bit
- Variante FP8: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Reasoning-FP8
- Variante Sohbet: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet
- Variante Sohbet GGUF: https://huggingface.co/AlperKTS/KTS-Bilge-9B-Sohbet-GGUF
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
