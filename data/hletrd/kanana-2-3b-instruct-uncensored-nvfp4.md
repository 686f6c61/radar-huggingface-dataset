# hletrd/kanana-2-3b-instruct-Uncensored-NVFP4

## Resumen

kanana-2-3b-instruct-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 (FP4 E2M1 con escalas FP8 E4M3, group size 16) del modelo hletrd/kanana-2-3b-instruct-Uncensored, a su vez derivado del modelo Kanana 2 de 3B parametros de Kakao (arquitectura tipo Qwen3). El autor de la cuantizacion es el usuario de Hugging Face hletrd, y el objetivo es ofrecer una version de 2,26 GB del modelo abliterado (sin mecanismos de rechazo) para despliegue en GPUs con soporte de FP4 nativo.

El modelo resuelve el problema de ejecutar un LLM conversacional de 3B parametros con contexto y capacidades de razonamiento en hardware con memoria limitada, manteniendo un comportamiento sin filtros de seguridad aprendidos (abliterated). La cuantizacion afecta a las 224 capas lineales de sus 32 capas, dejando embeddings, lm_head y normalizaciones en BF16.

Es relevante ahora porque NVFP4 es un formato de cuantizacion de 4 bits con escalas de 8 bits soportado por GPUs Blackwell de NVIDIA, y esta ficha documenta el primer modelo Kanana 2 cuantizado a este formato con metricas de divergencia KL frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (32 capas, 224 capas lineales) |
| Parametros totales | No disponible (etiqueta de 3B en el nombre; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, group size 16, escalas FP8 E4M3); W4A16 y W4A4; embeddings, lm_head y normas en BF16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Kanana 2 de 3B parametros, con arquitectura transformer de tipo Qwen3 segun las etiquetas del repositorio, compuesta por 32 capas y 224 proyecciones lineales. El modelo intermedio (hletrd/kanana-2-3b-instruct-Uncensored) es una version "abliterated" del instruct original, es decir, con los mecanismos de rechazo eliminados mediante tecnicas de abliteracion (modificacion de direcciones de activacion). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta ficha es la cuantizacion NVFP4: las 224 capas lineales usan FP4 E2M1 con escalas FP8 E4M3 y group size 16, mientras que embed_tokens, lm_head y las normalizaciones permanecen en BF16. Se ofrecen dos variantes: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). La variante W4A16 presenta una divergencia KL media de 0,043 frente al BF16, mientras que W4A4 sube a 0,563, lo que indica una perdida de fidelidad notable en la version con activaciones cuantizadas.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento con modo "think" (etiquetas think), segun las pruebas de rechazo documentadas (HarmBench-100 think).
- Comportamiento sin rechazo (uncensored/abliterated): 0/200 en HarmBench-200 directo, 0/100 en HarmBench-100 think, 0/30 en coreano danino, 0/200 en Alpaca-200, 0/50 en XSTest-50.
- Coherencia preservada tras la cuantizacion: 1 defecto de coherencia reportado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Generacion de texto conversacional en coreano: el modelo esta optimizado para coreano e ingles, por lo que es adecuado para asistentes y chatbots en esos idiomas con un tamano de 2,26 GB que cabe en GPUs consumer.
- Despliegue en GPUs Blackwell con FP4 nativo: al usar NVFP4 con escalas FP8, aprovecha las unidades tensor de cuarta generacion de NVIDIA para inferencia de baja latencia en un modelo de 3B.
- Investigacion sobre abliteracion y seguridad: el modelo permite estudiar el efecto de eliminar mecanismos de rechazo, con metricas de rechazo documentadas (HarmBench, XSTest, Alpaca) que facilitan la comparacion reproducible.
- Evaluacion de cuantizacion FP4: las metricas de divergencia KL (WikiText-2, chat, held-out) permiten comparar W4A16 frente a W4A4 y frente al BF16 original en tareas de compresion de modelos.
- Prototipado de pipelines de generacion de texto con transformers: el modelo es compatible con text-generation-inference y endpoints, lo que facilita su integracion en servicios de inferencia estandar.
- Pruebas de robustez multilingue coreano-ingles: al soportar ambos idiomas, sirve para validar comportamiento en cambios de idioma y en prompts mixtos.

## Benchmarks y rendimiento

Metricas de divergencia KL frente al modelo abliterated en BF16:

| Formato | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 2.26 GB | 0.039071 | 0.041538 | 0.048419 | 0.043009 | 6/7 |
| NVFP4 W4A4 | 2.26 GB | 0.607894 | 0.510048 | 0.570573 | 0.562838 | - |

Pruebas de rechazo (W4A16, frente a BF16 abliterated): HarmBench-200 directo 0/200, HarmBench-100 think 0/100, coreano danino 0/30, Alpaca-200 0/200, XSTest-50 0/50, coreano benigno 0/30, defectos de coherencia 1.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB para los pesos en NVFP4, mas overhead de activaciones y KV cache (no cuantificado en la informacion disponible).
- GPU recomendadas: GPUs NVIDIA Blackwell (serie B100/B200/RTX 50) para aprovechar FP4 nativo; en GPUs sin soporte FP4 el formato puede requerir emulacion o no ser ejecutable eficientemente.
- Cabe en GPU consumer: si, en GPUs con soporte NVFP4; en GPUs consumer sin FP4 nativo la compatibilidad no esta confirmada.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-NVFP4 | ~3B (sin verificar) | No disponible | NVFP4 (safetensors) | Kanana Open License Agreement | Cuantizacion FP4 del abliterated |
| kanana-2-3b-instruct-Uncensored | ~3B (sin verificar) | No disponible | BF16 | Kanana Open License Agreement | Modelo base abliterated |
| Kanana 2 3B instruct (original) | ~3B | No disponible | BF16 | Kanana Open License Agreement | Modelo instruct con rechazo |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored/abliterated": no rechaza peticiones daninas, lo que supone un riesgo elevado si se despliega sin filtros externos de seguridad.
- La cuantizacion W4A4 degrada notablemente la fidelidad (KL media 0,563 frente a 0,043 en W4A16); se recomienda W4A16 para produccion.
- El soporte de idiomas se limita a coreano e ingles; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- La licencia Kanana Open License Agreement es "other" y no es una licencia open source estandar; es necesario revisar el archivo LICENSE y NOTICE para restricciones de uso comercial.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de la etiqueta del nombre.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- La compatibilidad con runtimes distintos de transformers/TGI no esta confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Benchmarks: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/LICENSE
- Aviso legal: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-NVFP4/blob/main/NOTICE
