# Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF es una compilacion cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con capacidad vision-lenguaje desarrollado originalmente por el equipo Qwen de Alibaba. La version que nos ocupa ha sido modificada por el usuario Abiray para eliminar los mecanismos de rechazo (abliteration) y cuantizada con las rejillas GSQ-RCO de ISTA-DASLab, incorporando una matriz de importancia (imatrix) para preservar la calidad en bits bajos.

El modelo parte de dos fuentes: la cuantizacion GSQ-RCO de ISTA-DASLab y el delta de abliteracion de rango 2 de OpenUncensored. La innovacion principal de esta ficha es que las ediciones de abliteracion se han horneado directamente en los pesos GGUF, de modo que los ficheros cargan en llama.cpp, KoboldCpp, LM Studio y Ollama estandar sin necesidad de forks ni vectores de control en tiempo de ejecucion. El resultado es un modelo de 20.480 millones de parametros reales (segun safetensors) con contexto nativo para vision y texto, empaquetado en cuatro cuantizaciones de 2 y 3 bits que ocupan entre 13,8 y 17,3 GB.

La relevancia actual radica en que ofrece una via practica para desplegar un MoE multimodal de gran tamano en hardware de consumo, con perdidas de perplejidad marginales respecto a las cuantizaciones stock y con un sesgo de rechazo reducido. El repo acumula 85.759 descargas y 46 likes, lo que indica una adopcion notable dentro de la comunidad de modelos sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion QSA y Gated DeltaNet (SSM), vision-lenguaje |
| Parametros totales | 20.480.458.752 |
| Parametros activos | no disponible (etiquetado A3B, ~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas (bloques 0 a 39) mas una cabeza MTP de decodificacion especulativa en el bloque 40. Combina capas de atencion QSA (6 proyecciones de salida en los bloques 11, 15, 19, 23, 27 y 31) con capas de estado recurrente Gated DeltaNet (20 proyecciones `ssm_out`), ademas de expertos enrutados y compartidos. La cabeza MTP (`blk.40.*`) se actualizo en diciembre de 2026 con los pesos de Qwen (commit `e45bb95`) para mejorar la aceptacion de `--spec-type draft-mtp --spec-draft-n-max 3`.

El proceso de construccion de esta ficha parte de los shards GSQ-RCO de ISTA-DASLab y aplica una interpolacion en BF16 de la forma `W_stock + alpha * (W_uncensored - W_stock)` sobre 78 de los 911 tensores (capas 8 a 33, escritores residuales). Los coeficientes son alpha=0.40 para las 6 proyecciones QSA (fuerza efectiva 0.60 frente a 1.50 del modelo OpenUncensored), y alpha=0.85 para las 20 proyecciones Gated DeltaNet, 26 proyecciones down de expertos compartidos y 26 proyecciones down de expertos enrutados. Los 833 tensores restantes se copian byte a byte desde ISTA-DASLab, verificado con SHA-256 por tensor. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento multi-paso con modo thinking: la model card menciona mediciones de rechazo con "Thinking Off" y "Thinking On", lo que implica soporte de etiquetas think.
- Codigo y matematicas: capacidades esperables en la familia Qwen4, aunque no se detallan en la informacion disponible.
- Tool calling y function calling: no confirmado explicitamente en la informacion proporcionada.
- Soporte de agentes: la cabeza MTP de decodificacion especulativa facilita flujos iterativos, pero no se documenta un modo agente nativo.
- Capacidades multilingues: no disponible.
- Modo sin censura: abliteracion aplicada con fuerza efectiva reducida (0.60 en QSA, 1.275 en GDN y MoE) respecto al modelo OpenUncensored original.
- Decodificacion especulativa: soporte de `--spec-type draft-mtp` con hasta 3 tokens de borrador.

## Casos de uso

- Despliegue local en GPU de consumo: las cuantizaciones IQ2_S (13,81 GB) e IQ3_S (17,34 GB) caben en tarjetas de 16 a 24 GB, permitiendo ejecutar un MoE multimodal de 20.480 millones de parametros en una RTX 4090 o similar con llama.cpp u Ollama.
- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como la abliteracion afecta a la perplejidad y a la tasa de rechazo con un control de alpha=0.0 documentado, util para papers sobre edicion de pesos.
- Generacion de descripciones de imagenes sin filtros: el pipeline image-text-to-text permite captioning y analisis visual en dominios donde los modelos alineados rechazan contenido (arte, medicina, ficcion adulta).
- Prototipado de asistentes conversacionales: la ventana de contexto y el modo thinking permiten conversaciones multi-turno, aunque la longitud exacta de contexto no esta documentada.
- Evaluacion comparativa de cuantizaciones: los datos de PPL y KLD publicados por el autor permiten reproducir experimentos sobre el impacto de mezclar tensores GSQ con `llama-quantize` estandar.
- Fine-tuning ligero sobre GGUF: aunque el formato no es ideal para entrenamiento, sirve como base para LoRAs aplicados sobre el modelo safetensors subyacente.
- Despliegue en entornos sin conectividad: al cargar en LM Studio o KoboldCpp sin dependencias de red, es adecuado para laboratorios aislados.

## Benchmarks y rendimiento

| Quant | Tamano fichero | GPU estimada | PPL stock | PPL este build | Delta PPL | KLD medio vs stock | Top-1 igual |
|---|---|---|---|---|---|---|---|
| IQ2_S | 13,81 GB | 11,92 GiB | 7,6046 | 7,5858 | -0,0189 | 0,10923 | 86,77% |
| Q2_K_XL | 15,39 GB | 13,39 GiB | 7,4028 | 7,2802 | -0,1226 | 0,10937 | 86,13% |
| IQ3_XXS | 16,34 GB | 14,27 GiB | 7,2937 | 7,1134 | -0,1803 | 0,10117 | 88,14% |
| IQ3_S | 17,34 GB | 15,20 GiB | 7,1670 | 7,1537 | -0,0133 | 0,08727 | 89,71% |

Control de abliteracion nula sobre IQ3_S (vs stock IQ3_S): PPL 7,2971, KLD medio 0,06491, Top-1 igual 90,98%. Delta neto de abliteracion: PPL -0,1434, KLD +0,02236, Top-1 -1,27%. La mayor parte del KLD bruto (0,06491) proviene de mezclar tensores IQ4_XS estandar con tensores GSQ IQ3_S en las 26 capas `ffn_down_exps` editadas.

## Requisitos de hardware

- VRAM estimada: entre 11,92 GiB (IQ2_S) y 15,20 GiB (IQ3_S) para el shard principal, excluyendo el embedding de tokens (1,02 GB en RAM) y anadiendo la cabeza MTP (~0,49 GB). El consumo real depende de la longitud de contexto y la precision del KV cache.
- GPU recomendadas: RTX 4090 (24 GB) para IQ3_S con contexto amplio; RTX 4080 o 3090 (16-24 GB) para IQ2_S e IQ3_XXS; A100 o H100 para despliegues con contexto largo o batching.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con las cuantizaciones de 2 y 3 bits.
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio y Ollama estandar. No requiere fork ni vector de control en tiempo de ejecucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Abiray) | 20,48B | no disponible | GGUF IQ2_S a IQ3_S | apache-2.0 | Abliterado, MTP, vision |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | GGUF GSQ-RCO | apache-2.0 | Base stock sin abliterar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | safetensors | apache-2.0 | Abliteracion a fuerza 1.50, 2/100 rechazos |
| mradermacher/Qwen4-35B-A3B-i1-GGUF | no disponible | no disponible | GGUF i1 | apache-2.0 | Fuente de la imatrix limpiada |

## Limitaciones y advertencias

- La abliteracion reduce la tasa de rechazo pero puede aumentar la probabilidad de generar contenido danino, sesgado o inexacto; no es apta para produccion sin moderacion externa.
- El KLD medio de 0,087-0,109 frente a las cuantizaciones stock indica una divergencia de distribucion no trivial; el Top-1 se mantiene entre el 86% y el 90%, por lo que hay degradacion medible.
- La mezcla de tensores IQ4_XS con GSQ IQ3_S en las 26 capas `ffn_down_exps` explica la mayor parte del KLD bruto; no es una cuantizacion GSQ pura.
- La longitud de contexto, los idiomas soportados y el rendimiento en benchmarks estandar (MMLU, HumanEval, GSM8K) no estan documentados en la informacion disponible.
- El repo requiere emparejar el shard 1 con un shard `00002-of-00002` renombrado o enlazado simbolicamente (engram shard) para cargar correctamente.
- Licencia apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede violar normativas locales o terminos de servicio de plataformas.
- La fecha de creacion (diciembre de 2026) y la referencia a Qwen4 indican un modelo muy reciente; la comunidad aun no ha publicado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo base GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante imatrix i1: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Fuente de imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-i1-GGUF
