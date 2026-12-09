# IteraCompute/prelude-base-NVFP4

## Resumen

prelude-base-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo base openeurollm/prelude-base, un transformer denso de arquitectura Qwen3 desarrollado por el consorcio OpenEuroLLM y publicado bajo licencia Apache-2.0. La cuantizacion la firma IteraCompute mediante la libreria compressed-tensors, con esquema W4A16, group_size de 16, escalas de bloque FP8-E4M3 y escalas globales compartidas en FP32 optimizadas para vLLM.

El objetivo del artefacto es reducir la huella del checkpoint de 16,94 GiB a 7,64 GiB (un 54,9% menos) manteniendo embeddings, lm_head y capas de normalizacion en BF16 nativo, de modo que el modelo pueda desplegarse en GPUs de consumo con 8-12 GB de VRAM. La reconstruccion lineal media alcanza 20,448 dB de SQNR (RMSE relativo de aproximadamente 9,50%), una cifra razonable pero no exenta de perdida frente al original en BF16.

El modelo cuenta con 9.093.567.488 parametros totales (unos 9,1 mil millones) y esta pensado para generacion de texto multilingue en el contexto del ecosistema OpenEuroLLM. Al ser un modelo base (no instruct), no incorpora alineamiento por RLHF ni plantillas de chat; su utilidad esta en el ajuste fino posterior o en tareas de continuacion de texto y evaluacion de la cuantizacion en hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3ForCausalLM (Qwen3) |
| Parametros totales | 9.093.567.488 (aproximadamente 9,1 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el quickstart de vLLM; no se especifica el maximo nativo del modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16), group_size=16, escalas de bloque FP8-E4M3 y escalas globales FP32; embeddings, lm_head y norms en BF16 |
| Idiomas soportados | multilingue (etiqueta generica; la lista concreta de idiomas no esta disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (nvfp4-pack-quantized), 2 shards, 903 tensores |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only denso de la familia Qwen3, con 9,1 mil millones de parametros. El modelo original openeurollm/prelude-base es un modelo base multilingue del consorcio OpenEuroLLM; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Al tratarse de un checkpoint base, es esperable que no haya alineamiento conversacional, aunque este extremo no se confirma en la model card.

La innovacion tecnica de este artefacto es la cuantizacion NVFP4: se cuantizan 252 matrices lineales del transformer (3,64 GiB en total) mientras se preservan 4,00 GiB en BF16 correspondientes a embed_tokens, lm_head y normalizaciones. El esquema usa escalas de bloque FP8-E4M3 con grupo de 16 elementos y escalas globales compartidas en FP32, un formato disenado para aprovechar las unidades de cuantizacion de las GPUs Blackwell y que vLLM consume directamente mediante el backend compressed-tensors. La integridad del export esta verificada con SHA256SUMS.

## Capacidades

- Generacion de texto autoregresiva y continuacion de secuencias, propia de un modelo base.
- Capacidad multilingue declarada por el autor (sin detalle de idiomas concretos).
- Razonamiento y codigo: no se documentan capacidades especificas ni evaluaciones en la model card; al ser un base model, el rendimiento dependera del ajuste fino.
- Tool calling / function calling: no disponible de forma nativa en un modelo base sin plantilla de herramientas.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo thinking: no documentado (las etiquetas think no aparecen en la informacion disponible).
- Vision o audio: no soportado; es un modelo exclusivamente de texto.

## Casos de uso

- Despliegue en GPUs de consumo: con 7,64 GiB de pesos, el modelo cabe en tarjetas de 8-12 GB de VRAM, lo que permite ejecutar un modelo de 9B en equipos de gama media para prototipado e inferencia local.
- Ajuste fino con QLoRA o LoRA: al ser un checkpoint base cuantizado en NVFP4, sirve como punto de partida para adaptaciones de dominio sobre hardware Blackwell, reduciendo el coste de memoria frente al BF16.
- Evaluacion de la cuantizacion: util para medir el impacto de NVFP4 (20,448 dB de SQNR) frente al modelo BF16 en tareas de perplejidad y generacion, comparando con el gemelo MXFP4 publicado por el mismo autor.
- Generacion de texto multilingue en produccion: con contexto de hasta 32.768 tokens y backend vLLM, adecuado para tareas de resumen o continuacion de documentos largos en varios idiomas.
- Servicio de inferencia de alto rendimiento: vLLM con --quantization compressed-tensors permite batcheo dinamico y paged attention, util para endpoints de generacion de texto con throughput moderado.
- Investigacion en cuantizacion de bajo bit: como referencia reproducible (SHA256SUMS, 903 tensores) para estudiar la degradacion W4A16 en modelos de 9B y validar recetas de escalas por bloque.
- Base para pipelines de destilacion o generacion de datos sinteticos: un modelo base multilingue de 9B cuantizado puede generar corpus de entrenamiento a bajo coste de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la calidad de reconstruccion de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR medio de reconstruccion lineal | 20,448 dB |
| SQNR minimo | 20,43 dB |
| RMSE relativo aproximado | 9,50% |
| Reduccion de tamano del checkpoint | -54,9% (16,94 GiB a 7,64 GiB) |
| Matrices lineales cuantizadas | 252 |
| Subsisistemas protegidos en BF16 | 4,00 GiB (embed_tokens, lm_head, norms) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB solo para pesos; con cache KV para 32.768 tokens y overhead de vLLM, se recomienda 10-12 GB.
- GPU recomendadas: NVIDIA Blackwell (B200, RTX 50xx) para aprovechar NVFP4 de forma nativa; en arquitecturas anteriores el formato puede requerir emulacion o no estar soportado por el kernel.
- GPU de consumo: cabe en tarjetas de 12 GB (por ejemplo RTX 4070/5070) y, con margen ajustado, en 8 GB reduciendo la longitud de contexto.
- Opciones de despliegue: vLLM con --quantization compressed-tensors (soporte oficial); llama.cpp y Ollama no se documentan para este formato NVFP4.
- Latencia y throughput: no disponibles; dependen del hardware y de la configuracion de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/prelude-base-NVFP4 | 9,1B | 32.768 (config. vLLM) | NVFP4 W4A16 | Apache-2.0 | Hugging Face |
| openeurollm/prelude-base (BF16) | 9,1B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| IteraCompute/prelude-base-MXFP4 | 9,1B | no disponible | MXFP4 | Apache-2.0 | Hugging Face |
| Qwen3 8B (referencia de arquitectura) | 8,2B | no disponible en esta ficha | multiples | Apache-2.0 | Hugging Face |

La comparacion con Qwen3 8B es orientativa por compartir arquitectura; no se dispone de datos de rendimiento del modelo base para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones ni mantiene conversaciones de forma fiable sin ajuste fino o plantilla adecuada.
- Perdida por cuantizacion: 20,448 dB de SQNR implica un RMSE relativo cercano al 9,50%; puede degradar tareas sensibles como matematicas o codigo frente al BF16.
- Dependencia de hardware Blackwell: NVFP4 esta optimizado para GPUs Blackwell; en otras arquitecturas el rendimiento o el soporte puede ser limitado.
- Riesgo de alucinacion: inherente a un modelo base sin RLHF; no se han publicado evaluaciones de fidelidad.
- Idiomas: la etiqueta multilingue no especifica la lista ni la calidad por idioma; no disponible.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las condiciones del modelo base original.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval o GSM8K para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/prelude-base-NVFP4
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Gemelo MXFP4: https://huggingface.co/IteraCompute/prelude-base-MXFP4
- Coleccion de cuantizaciones NVFP4 y MXFP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio del toolkit de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio de IteraCompute: https://iteracompute.com/
