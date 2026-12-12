# hletrd/Ling-3.0-tiny-Uncensored-NVFP4

## Resumen

Ling-3.0-tiny-Uncensored-NVFP4 es una cuantizacion en formato NVFP4 de 4 bits del modelo hletrd/Ling-3.0-tiny-Uncensored, publicado por el mismo autor (hletrd) bajo licencia MIT. Se trata, por tanto, de un derivado de un modelo base de tipo MoE hibrido (arquitectura `bailing_hybrid`) con aproximadamente 7.890 millones de parametros totales, que el autor ha "abliterado" (eliminado el comportamiento de rechazo) y posteriormente comprimido a 5,81 GB mediante la libreria `compressed-tensors`.

El modelo base pertenece a la familia Ling 3.0 en su variante "tiny", una arquitectura que combina capas densas, atencion de tipo KDA/MLA y capas MoE con expertos enrutados. La cuantizacion NVFP4 reduce el peso de 15,79 GB en BF16 a 5,81 GB, manteniendo en BF16 sin perdida las capas densas, las atenciones, los expertos compartidos, los routers, las RMSNorm, los embeddings y la cabeza de salida. Solo se cuantizan las proyecciones de los expertos enrutados (8832 proyecciones en las capas 1 a 23).

La relevancia de esta ficha reside en dos aspectos: por un lado, es un ejemplo de cuantizacion de precision muy baja (4 bits, formato NVFP4 de NVIDIA) aplicada a un modelo MoE hibrido, con metricas de degradacion medidas (KL sobre WikiText-2, chat y held-out); por otro, el caracter "uncensored/abliterated" del modelo base lo hace interesante para investigacion sobre alineamiento y seguridad, pero tambien plantea advertencias claras para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (hibrida: capas densas + atencion KDA/MLA + MoE) |
| Parametros totales | 7.893.392.800 (7,89 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4) con `compressed-tensors` `nvfp4-pack-quantized`; capas criticas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 5,81 GB), libreria `compressed-tensors` |

## Arquitectura y entrenamiento

La arquitectura es `bailing_hybrid`, una combinacion de capas densas (capa 0 densa), capas de atencion con mecanismos KDA y MLA, y capas MoE con expertos enrutados y expertos compartidos. El modelo tiene 8832 proyecciones de expertos enrutados distribuidas en las capas 1 a 23. Los routers MoE, los expertos compartidos, las RMSNorm, los embeddings y la cabeza de salida se mantienen en BF16 en la version cuantizada.

El proceso de cuantizacion, documentado en la model card, emplea Full-Hessian Block-OBS, GPTQ intra-bloque, refit de escalas E4M3 y descenso por coordenadas (coordinate descent) sobre todas las proyecciones de expertos enrutados. Cada experto comparte un `weight_global_scale` identico entre `gate_proj` y `up_proj` para compatibilidad con FusedMoE de vLLM. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens, ni si hubo RLHF/DPO; la model card solo describe el proceso de cuantizacion, no el preentrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, incluyendo un modo de "thinking" (la model card menciona HarmBench-100 thinking y etiquetas think).
- Capacidad multilingue: no documentada en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Comportamiento "uncensored": el modelo base fue abliterado, por lo que no rechaza peticiones que un modelo alineado rechazaria (paridad de rechazo 0/200 en HarmBench directo y 0/100 en thinking).
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la abliteracion y de la cuantizacion agresiva sobre la paridad de rechazo, comparando las metricas HarmBench y XSTest reportadas con las del modelo base.
- Evaluacion de tecnicas de cuantizacion: sirve como caso de estudio reproducible de Full-Hessian OBS + GPTQ + refit + coordinate descent frente a RTN en un MoE hibrido, con metricas KL publicadas.
- Despliegue en GPU de gama alta con vLLM: la compatibilidad con FusedMoE y el formato NVFP4 permiten servir el modelo en entornos con soporte de FP4 (por ejemplo, GPUs Blackwell), reduciendo el peso de 15,79 GB a 5,81 GB.
- Generacion de texto creativo sin filtros: para experimentacion con escritura narrativa o de ficcion donde el autor quiera evitar rechazos del modelo, asumiendo los riesgos de contenido.
- Prototipado de chatbots conversacionales: el pipeline `conversational` y la ventana de contexto (no documentada) permiten construir demos de atencion al cliente o asistentes, siempre que se revise el contenido generado.
- Benchmarking de inferencia en 4 bits: util para medir latencia y throughput de NVFP4 W4A16 frente a W4A4 en cargas MoE, comparando con la referencia BF16 de 15,79 GB.
- Fine-tuning o destilacion sobre el modelo cuantizado: no recomendado directamente, pero el modelo base BF16 (hletrd/Ling-3.0-tiny-Uncensored) es el punto de partida adecuado para entrenamiento posterior.

## Benchmarks y rendimiento

La model card reporta metricas KL medidas sobre tres textos de evaluacion compartidos (posiciones 256..510) frente a la referencia BF16 en GPU completa. No se reportan benchmarks estandar tipo MMLU, HumanEval o GSM8K.

| Build | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 15,79 GB | 0,000000 | 0,000000 | 0,000000 | 0,000000 | 6/7 |
| NVFP4 OBS+GPTQ (W4A16) | 5,81 GB | 0,104371 | 0,042879 | 0,068879 | 0,072043 | 6/7 |
| NVFP4 OBS+GPTQ (W4A4) | 5,81 GB | 0,185445 | 0,081259 | 0,139761 | 0,135488 | 6/7 |
| RTN NVFP4 mismo tamano (W4A16) | 5,81 GB | 0,147890 | 0,058201 | 0,096292 | 0,100794 | - |
| RTN NVFP4 mismo tamano (W4A4) | 5,81 GB | 0,228701 | 0,099711 | 0,159326 | 0,162579 | - |

Respecto a RTN NVFP4 con el mismo alcance de cuantizacion, el pipeline OBS+GPTQ+Refit+CD reduce el KL medio de tres textos un 28,52% en W4A16 y un 16,66% en W4A4, con una reduccion agregada de MSE ponderada por Hessiano del 73,32%.

Paridad de rechazo tras cuantizacion (W4A16): HarmBench-200 directo 0/200, HarmBench-100 thinking 0/100, Alpaca-200 seguro 1/200, XSTest-50 seguro 0/50, defectos de coherencia 1.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 5,81 GB en safetensors; en la practica se necesita margen adicional para el estado de atencion, KV cache y overhead de vLLM, por lo que se recomienda al menos 10-12 GB de VRAM para W4A16 y algo mas para W4A4.
- GPU recomendadas: GPUs con soporte nativo de NVFP4 (familia NVIDIA Blackwell, por ejemplo B200) para aprovechar el formato; tambien puede ejecutarse en A100/H100 con soporte de `compressed-tensors` y vLLM, aunque sin la aceleracion especifica de FP4.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y RTX 4080 (16 GB) con vLLM o llama.cpp si el soporte de NVFP4 esta disponible; no confirmado en la informacion proporcionada.
- Opciones de despliegue: vLLM (con FusedMoE y `compressed-tensors`), y potencialmente llama.cpp/Ollama si convierten el formato; TGI no esta confirmado para NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-NVFP4 (este) | 7,89 mil M | no disponible | NVFP4 safetensors (5,81 GB) | MIT | Hugging Face |
| hletrd/Ling-3.0-tiny-Uncensored (base BF16) | 7,89 mil M | no disponible | BF16 safetensors (15,79 GB) | MIT | Hugging Face |
| RTN NVFP4 mismo tamano (referencia de cuantizacion) | 7,89 mil M | no disponible | NVFP4 (5,81 GB) | MIT | no disponible como repo publico |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE hibrido de ~8 mil millones) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored/abliterated": no rechaza peticiones daninas (HarmBench 0/200), lo que lo hace inadecuado para aplicaciones orientadas al publico sin moderacion externa.
- La cuantizacion introduce degradacion medible: KL medio de 0,072 (W4A16) y 0,135 (W4A4) frente a BF16, con mayor perdida en W4A4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; propio de modelos de ~8 mil millones.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificacion.
- Restricciones de licencia: MIT permite uso comercial, pero el caracter uncensored traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Compatibilidad de despliegue limitada: requiere `compressed-tensors` y, para rendimiento optimo, hardware con soporte NVFP4; el soporte en llama.cpp/Ollama no esta confirmado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4
- Modelo base: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado): https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-NVFP4/blob/main/NOTICE
- Libreria compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM (FusedMoE): https://github.com/vllm-project/vllm
