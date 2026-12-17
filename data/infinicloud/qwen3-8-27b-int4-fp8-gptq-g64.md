# InfiniCloud/Qwen3.8-27B-INT4-FP8-GPTQ-G64

## Resumen

Qwen3.8-27B-INT4-FP8-GPTQ-G64 es un checkpoint cuantificado de forma mixta (INT4 y FP8) del modelo multimodal Qwen/Qwen3.8-27B, publicado por InfiniCloud. La cuantizacion busca reducir el peso en memoria del modelo base manteniendo un equilibrio entre precision y compatibilidad de hardware: las capas MLP y parte de las capas Gated DeltaNet se almacenan en INT4 simetrico con grupos de 64 (W4A16, sin cuantizar activaciones), mientras que las capas de atencion y algunas capas Gated DeltaNet permanecen en FP8 E4M3 con activaciones dinamicas FP8.

El motivo principal de esta variante es la portabilidad: los kernels nativos NVFP4 de vLLM solo cubren GPUs de generacion Blackwell, por lo que InfiniCloud sustituyo las capas NVFP4 de su checkpoint hermano por INT4 con kernel Marlin, ejecutable en GPUs NVIDIA no Blackwell. El checkpoint serializado ocupa 19,708 GiB (18,917 GiB del modelo y 0,791 GiB de la cabeza MTP en BF16), frente a 51,01 GiB del BF16 y 28,42 GiB del FP8 oficial en memoria de carga segun la validacion del autor.

La relevancia actual es que permite desplegar un modelo multimodal de 27B con arquitectura hibrida (atencion + Gated DeltaNet) en GPUs de 24-48 GB con vLLM, manteniendo una calidad cercana al original en la unica prueba publicada (MGSM en japones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet y atencion completa; incluye torre de vision y cabeza MTP (multi-token prediction) |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: INT4 simetrico weight-only (grupos de 64) en MLP y Gated DeltaNet; FP8 E4M3 per-channel con activaciones dinamicas FP8 en atencion y capas Gated DeltaNet seleccionadas; BF16 en lm_head, embeddings, torre de vision, cabeza MTP, normas y parametros especificos de Gated DeltaNet |
| Idiomas soportados | No disponible en la model card (la evaluacion publicada usa japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, formato compressed-tensors para vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura hibrida que combina capas de self-attention clasica (16 capas, segun el plan de cuantizacion) con capas Gated DeltaNet (38 capas en los niveles intermedios), ademas de una torre de vision para entrada de imagenes y una cabeza MTP para decodificacion especulativa. El checkpoint cuantizado conserva esta estructura: las 192 matrices MLP (gate/up/down en 64 capas) y 114 matrices de Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj en 38 capas) se cuantizan a INT4 simetrico con un scale por grupo de 64; las 64 matrices q/k/v/o de atencion y 30 matrices de Gated DeltaNet en 10 capas concretas (0, 1, 2, 4, 5, 57, 58, 60, 61, 62) se cuantizan a FP8 E4M3. El resto (lm_head, embeddings, torre de vision, cabeza MTP, RMSNorm, in_proj_a/b, conv1d, A_log, dt_bias) permanece en BF16.

La cuantizacion se realizo con GPTQ post-entrenamiento mediante llm-compressor 0.14.0.1, con ordering de activaciones `weight` para INT4 y estatico por defecto para FP8. No se aplico destilacion (QAD). La calibracion uso 512 muestras de UltraChat (HuggingFaceH4/ultrachat_200k), hasta 2048 tokens, solo texto y con el modo thinking desactivado. El plan de capas 4-bit sigue el `hf_quant_config.json` de nvidia/Qwen3.8-27B-NVFP4-QAD, con la excepcion de mantener lm_head en BF16. Las 161 normas RMSNorm presentan una desviacion maxima de 0,0078125 respecto al modelo fuente por el manejo de `1 + weight` en BF16 durante la calibracion; el resto de tensores retenidos (638) coincide con el original.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline image-text-to-text).
- Entrada multimodal de imagen y texto (torre de vision en BF16).
- Modo thinking (etiquetas think), desactivado durante la calibracion y las pruebas.
- Decodificacion especulativa mediante cabeza MTP integrada (tasa de aceptacion del 90,0% en la prueba D del autor).
- Razonamiento aritmetico multilingue (evaluado en japones con MGSM).
- Tool calling / function calling: no validado segun la model card.
- Agentes y razonamiento multi-paso: no validado.
- Entrada de video: no validada.
- Contextos largos: no validados.

## Casos de uso

- Despliegue multimodal en GPUs no Blackwell: el checkpoint esta pensado para ejecutarse en H100, L4 u otras GPUs NVIDIA donde los kernels NVFP4 no estan disponibles, usando el kernel Marlin para las capas INT4 y Cutlass FP8 para las FP8.
- Servicio de chat con imagenes en produccion: al cargar en 19,17 GiB (20,04 GiB con MTP) en una RTX PRO 6000 Blackwell de 96 GB, deja margen amplio para KV cache y concurrencia; con KV cache FP8 y MTP se alcanzaron 770-855 tok/s de salida con 16 peticiones en paralelo.
- Evaluacion de calidad de cuantizaciones: util como referencia reproducible para comparar INT4/FP8 frente a BF16 y FP8 oficial en tareas de razonamiento aritmetico (MGSM japones, 250 preguntas).
- Prototipado de asistentes con razonamiento en japones: la unica evaluacion publicada es MGSM en japones, con 216-220 aciertos sobre 250, lo que respalda su uso en tareas aritmeticas y de razonamiento en ese idioma.
- Inferencia de bajo coste con vLLM: el pipeline image-text-to-text y la libreria vLLM permiten integrarlo en servidores OpenAI-compatible con `--kv-cache-dtype fp8` y configuracion MTP.
- Experimentacion con arquitecturas hibridas atencion + Gated DeltaNet: permite estudiar el comportamiento de modelos hibridos cuantizados sin necesitar GPUs Blackwell.
- Base para fine-tuning o destilacion posterior: al estar bajo Apache 2.0 y en safetensors, se puede usar como punto de partida en pipelines de investigacion, aunque el autor no valido el entrenamiento.

## Benchmarks y rendimiento

Unica evaluacion publicada: MGSM en japones, 250 preguntas, 0-shot, thinking desactivado, temperatura 0, maximo 1024 tokens generados, 16 peticiones en paralelo. Se puntua la ultima linea "respuesta: numero"; las respuestas truncadas a 1024 tokens cuentan como incorrectas. Cada valor es una pasada; las filas BF16, FP8 oficial y NVFP4/FP8 se midieron el 2026-12-16 y las de este checkpoint el 2026-12-17.

| Run | Checkpoint | KV cache | MTP | MGSM correctas / 250 | tok/s salida, 16 en paralelo |
|---|---|---|---|---|---|
| BF16 | BF16 source | BF16 | off | 214 | no medido |
| FP8 | Qwen/Qwen3.8-27B-FP8 | BF16 | off | 213, 212 | 477,2; 510,5 |
| NVFP4-B | hermano NVFP4/FP8 | BF16 | off | 213, 213, 221 | 525,5; 536,9 |
| NVFP4-D | hermano NVFP4/FP8 | FP8 | 1 token | 211, 212 | 773,7; 641,0 |
| B | este checkpoint | BF16 | off | 220, 219 | 608,6; 595,3 |
| D | este checkpoint | FP8 | 1 token | 218, 216 | 854,9; 770,0 |

El propio autor advierte que la variacion entre pasadas es de 211 a 221 aciertos, por lo que 250 preguntas no permiten ordenar las filas; no se observa degradacion clara frente a BF16 o FP8 oficial, pero un solo benchmark aritmetico no establece equivalencia general de calidad. Los tok/s provienen de respuestas MGSM completas en Blackwell y no separan prefill de decode. En la run D la tasa de aceptacion de MTP fue del 90,0% (38.902 de 43.211 tokens draft). La metodologia es propia y no es comparable con lm-eval ni con resultados publicados.

Verificacion numerica: error de dequantizacion relativo al modelo fuente del 3,33% de media y 4,02% maximo en FP8, y del 12,63% de media y 17,86% maximo en INT4 (ambos incluyen redondeo GPTQ). Los tensores retenidos coinciden con el fuente salvo las 161 normas mencionadas, y los token IDs del chat template son iguales.

## Requisitos de hardware

- Peso serializado: 19,708 GiB (18,917 GiB del modelo + 0,791 GiB de la cabeza MTP en BF16). No es el minimo de VRAM: KV cache y workspace requieren memoria adicional.
- Memoria de carga en GPU medida por el autor: 19,17 GiB sin MTP y 20,04 GiB con MTP en vLLM 0.32.0 sobre RTX PRO 6000 Blackwell Max-Q 96 GB. Para comparar: FP8 oficial 28,42 GiB y BF16 51,01 GiB con la misma configuracion.
- GPU recomendadas: el autor solo valido en RTX PRO 6000 Blackwell (96 GB). H100, L4 y otras GPUs no fueron validadas, aunque el kernel Marlin esta pensado para GPUs NVIDIA no Blackwell.
- Cabe en GPU consumer: si el modelo carga en ~20 GiB, es viable en RTX 4090 (24 GB) solo con margen muy ajustado para KV cache y sin validacion publicada; en GPUs de 32-48 GB (RTX 5090, A6000, L40S) habria mas margen, pero no esta verificado.
- Opciones de despliegue: vLLM 0.32.0 con compressed-tensors 0.17.0, Transformers 5.16.1, PyTorch 2.13.0, CUDA 13.0, driver 580.178.04. El autor indica que la carga ordinaria con Transformers no fue validada. Script de arranque: `bash reproduce/serve.sh InfiniCloud/Qwen3.8-27B-INT4-FP8-GPTQ-G64`; anadir `--kv-cache-dtype fp8` para KV cache FP8 y `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'` para MTP.
- Latencia y throughput: 608,6 y 595,3 tok/s de salida con 16 peticiones en paralelo sin MTP, y 854,9 y 770,0 tok/s con KV cache FP8 + MTP, medidos en Blackwell. No se separo prefill de decode.
- Kernels seleccionados por vLLM: MarlinLinearKernel para INT4 y CutlassFP8ScaledMMLinearKernel para FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| InfiniCloud/Qwen3.8-27B-INT4-FP8-GPTQ-G64 (este) | No disponible | No disponible | INT4 + FP8 + BF16 (safetensors) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Validado solo en RTX PRO 6000 Blackwell; 19,17 GiB de carga |
| Qwen/Qwen3.8-27B (BF16) | No disponible | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) | 51,01 GiB de carga; MGSM 214/250 |
| Qwen/Qwen3.8-27B-FP8 | No disponible | No disponible | FP8 con bloques 128x128 | Apache 2.0 | Hugging Face (oficial) | 28,42 GiB de carga; MGSM 212-213/250 |
| InfiniCloud/Qwen3.8-27B-NVFP4-FP8-GPTQ | No disponible | No disponible | NVFP4 + FP8 + BF16 | Apache 2.0 | Hugging Face (hermano) | Solo kernels NVFP4 (Blackwell); MGSM 211-221/250 |
| nvidia/Qwen3.8-27B-NVFP4-QAD | No disponible | No disponible | NVFP4 con QAD | No disponible | Hugging Face | Referencia del plan de capas 4-bit |

No se dispone de datos de parametros, contexto ni benchmarks comparables de otros modelos de la misma categoria fuera del ecosistema Qwen3.8-27B.

## Limitaciones y advertencias

- La validacion se limito a una RTX PRO 6000 Blackwell Max-Q 96 GB; el arranque y la velocidad en H100, L4 u otras GPUs no se comprobaron.
- No se validaron la carga ordinaria con Transformers, la entrada de video, el function calling, los contextos largos, el razonamiento largo en japones, RAG ni el rendimiento separado de prefill y decode.
- La calidad solo se evaluo con un benchmark aritmetico (MGSM japones, 250 preguntas); no hay evidencia de equivalencia general de calidad con BF16 o FP8 oficial.
- La varianza entre pasadas (211-221 aciertos) impide extraer conclusiones finas de las diferencias observadas.
- La cuantizacion INT4 introduce un error de dequantizacion medio del 12,63% (maximo 17,86%) y FP8 del 3,33% (maximo 4,02%), ambos incluyendo redondeo GPTQ.
- Las 161 normas RMSNorm difieren del modelo fuente hasta 0,0078125 por el manejo en BF16 durante la calibracion.
- La precision del estado recurrente de Gated DeltaNet la decide vLLM y no depende de este checkpoint.
- El modelo base es multimodal, pero la cuantizacion se calibro solo con texto y thinking desactivado; el comportamiento con imagenes y modo thinking esta poco verificado (solo una peticion de imagen y una de thinking en el smoke test).
- El recuento de parametros del repo esta sin verificar; no debe inferirse tamano ni VRAM a partir de el.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.8-27B debe cumplir su propia licencia (Apache 2.0 segun la informacion disponible).
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los riesgos generales de los modelos de lenguaje cuantizados.
- El checkpoint no tiene descargas ni likes en el momento de la consulta (0/0), lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/InfiniCloud/Qwen3.8-27B-INT4-FP8-GPTQ-G64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (revision fijada 37561816e66b5b9153b1b64c10968c18c1e6f4a0)
- Checkpoint hermano NVFP4/FP8: https://huggingface.co/InfiniCloud/Qwen3.8-27B-NVFP4-FP8-GPTQ
- Referencia del plan de cuantizacion: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Metodologia y limitaciones: evaluation/methodology.md (en el repositorio del checkpoint)
- Resultados del smoke test: evaluation/smoke.json (en el repositorio del checkpoint)
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
