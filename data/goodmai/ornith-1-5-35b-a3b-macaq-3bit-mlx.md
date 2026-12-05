# goodmai/Ornith-1.5-35B-A3B-MACaQ-3bit-MLX

## Resumen

Ornith-1.5-35B-A3B-MACaQ-3bit-MLX es un checkpoint cuantizado a 3 bits del modelo ornith-ai/Ornith-1.5-35B-A3B-MLX, un transformer de tipo Mixture of Experts (MoE) de la familia qwen3_5_moe. Lo publica el usuario goodmai mediante Basalt, una herramienta de cuantizacion calibrada para Apple Silicon basada en el algoritmo MACaQ (Model Agnostic Calibrated Quantization, arXiv:2611.10649). El problema que resuelve es claro: comprimir un modelo MoE de 35B parametros totales (69,32 GB en BF16) hasta 15,36 GB para que pueda ejecutarse en Macs con 24 GB de memoria unificada, manteniendo la fidelidad de pesos mediante calibracion con activaciones.

La relevancia practica es que permite inferir un modelo MoE de gran tamano en hardware de consumo Apple, algo que con el checkpoint original en BF16 resultaria imposible en equipos de 24 GB. El checkpoint declara 26.256.990.848 parametros reales en safetensors y una arquitectura de 40 capas con 256 expertos y activacion A3B (aproximadamente 3B parametros activos por token). La cuantizacion combina 3 bits en los modulos MoE con 4 bits en embeddings y cabeza de salida.

El modelo base es de tipo texto (pipeline text-generation) y la ficha se centra en el checkpoint cuantizado, ya que la informacion disponible proviene de la model card del autor de la cuantizacion. Los datos sobre el modelo original (entrenamiento, idiomas, benchmarks de calidad) no estan incluidos en la informacion proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, familia qwen3_5_moe (text), 40 capas, 256 expertos, A3B activos |
| Parametros totales | 26.256.990.848 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (indicado por el sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MACaQ 3-bit MoE (group_size=64, 256 expertos) + 4-bit en embeddings y cabeza; canal-balance alpha=0.75, Sylvester block-Hadamard B=64, refinamiento por descenso de coordenadas con Hessiano |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (14 shards), libreria MLX; runtime Basalt en Metal |
| Tamano del checkpoint | 15,36 GB (compresion 4,51x respecto a 69,32 GB en BF16) |
| Modulos cuantizados | 250 densos + 120 MACaQSwitchLinear apilados de 256 expertos (773.928.363 flips) |
| Hardware objetivo | Apple Silicon (Metal / MLX), probado en M4 Pro 24 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 40 capas y 256 expertos por capa, con activacion dispersa A3B (alrededor de 3B parametros activos por token sobre 35B totales). La model card no detalla los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion se considera no disponible.

La innovacion tecnica de este checkpoint es el proceso de cuantizacion MACaQ aplicado por Basalt. El pipeline consta de tres etapas: (1) balance de canales con p_j = std(W_:,j)^0.75 / rms(X_:,j)^0.25, que iguala los rangos dinamicos de outliers de pesos y activaciones antes de la rotacion por bloques; (2) marco de Sylvester Walsh-Hadamard con W' = (W diag(p)^-1) H_64 y H' = H_64^T (diag(p) H diag(p)) H_64; y (3) refinamiento de flips en rejilla discreta +-1 mediante descenso de coordenadas greedy monotono que minimiza tr(deltaW H' deltaW^T), con cribado de exponentes E8M0 ponderado por el Hessiano. El runtime emplea un kernel Metal nativo de Walsh-Hadamard sin barreras (macaq_single_simd_wht) y quantizedMM de Apple Silicon. La verificacion de integridad (basalt models inspect) reporta intact=true y quantizationMode=macaq, con un tiempo de cuantizacion de 5356,6 s en M4 Pro.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Ornith-1.5-35B-A3B.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; la familia declarada es text.
- Modo thinking: no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX y Basalt, con compresion 4,51x respecto a BF16.

## Casos de uso

- Inferencia local en Macs de 24 GB: el checkpoint de 15,36 GB permite ejecutar un MoE de 35B-A3B en un M4 Pro con 24 GB de memoria unificada, algo inviable con el BF16 de 69,32 GB. Adecuado para desarrolladores que quieren probar modelos grandes sin GPU dedicada.
- Prototipado de asistentes conversacionales en local: con 77,9 tok/s medidos y TTFT de 0,126 s en M4 Pro, sirve para iterar sobre prompts y flujos conversacionales sin coste de API ni envio de datos a la nube.
- Desarrollo de aplicaciones privadas con datos sensibles: al ejecutarse en hardware local con licencia Apache 2.0, permite procesar texto confidencial sin salir del equipo del usuario.
- Evaluacion comparativa de tecnicas de cuantizacion: util para investigadores que quieran medir el impacto de MACaQ 3-bit frente a BF16 en tareas de generacion, usando el mismo modelo base.
- Despliegue de demos interactivas en portatiles Apple: la integracion con Basalt (basalt serve) y el espacio de Hugging Face facilitan montar demos sin infraestructura de servidor.
- Generacion de texto por lotes en estaciones de trabajo Mac: el throughput estable (sigma de 0,391 tok/s en tres iteraciones) permite tareas de redaccion, resumen o clasificacion a pequena escala.
- Base para fine-tuning o adaptadores sobre un checkpoint compacto: el formato safetensors y la licencia permisiva facilitan experimentos posteriores, aunque el soporte de entrenamiento no esta documentado.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia en Apple M4 Pro 24 GB, no de calidad en tareas estandar (MMLU, HumanEval, GSM8K no estan publicados en la informacion proporcionada).

| Metrica | BF16 oficial | MACaQ 3-bit |
|---|---:|---:|
| Tamano del checkpoint | 69,32 GB | 15,36 GB (4,51x) |
| Arquitectura | qwen3_5_moe, 40 capas, 256 expertos, A3B | MACaQ 3-bit (B=64, alpha=0,75) + 4-bit embeddings/head |
| Modulos cuantizados | — | 250 densos + 120 MACaQSwitchLinear (773.928.363 flips) |
| Integridad | intact=true | intact=true, quantizationMode=macaq |
| TPS (media de 3 iteraciones) | no disponible | 77,899 tok/s (min 77,349, max 78,228, sigma 0,391) |
| TTFT | no disponible | 0,126 s de media (min 0,116, max 0,135) |
| Tiempo de generacion (80 tokens) | no disponible | 1,157 s de media |
| Memoria activa | no disponible | 14.623 MB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14.623 MB en activo medidos en M4 Pro 24 GB; el checkpoint ocupa 15,36 GB en disco.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (M4 Pro 24 GB verificado). No hay datos de rendimiento en GPUs NVIDIA u otras.
- Cabe en consumer GPU: si, en Macs de 24 GB o mas; no hay informacion sobre GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: Basalt (basalt serve) con runtime MLX/Metal; el formato es especifico de MLX, por lo que vLLM, llama.cpp, Ollama o TGI no estan documentados como compatibles.
- Latencia y throughput: 77,9 tok/s de media y TTFT de 0,126 s en M4 Pro 24 GB, con 80 tokens de generacion y 3 iteraciones.
- Tiempo de cuantizacion: 5356,6 s en M4 Pro para generar el checkpoint.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base ni de alternativas comparables en la informacion proporcionada. La comparacion se limita a caracteristicas estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Formato/hardware |
|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MACaQ-3bit-MLX | 26,26B reales (35B-A3B nominal) | no disponible | apache-2.0 | MLX/Basalt, Apple Silicon |
| Ornith-1.5-35B-A3B-MLX (BF16) | 35B-A3B | no disponible | apache-2.0 (segun base) | MLX, 69,32 GB |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce perdida de fidelidad respecto al BF16; no se han publicado evaluaciones de calidad que cuantifiquen esa degradacion.
- El formato es especifico de MLX y Basalt; no es portable a ecosistemas como vLLM, llama.cpp u Ollama sin conversion adicional no documentada.
- Requiere Apple Silicon con Metal; no hay soporte documentado para CUDA u otras plataformas.
- La model card no detalla sesgos, riesgos de alucinacion ni limitaciones de idioma del modelo base; se desconoce su comportamiento fuera del ingles en la muestra de generacion.
- El nombre comercial indica 35B-A3B, pero safetensors reporta 26,26B parametros reales; conviene verificar el conteo antes de dimensionar infraestructura.
- Aunque la licencia es Apache 2.0, deben respetarse las condiciones del modelo base ornith-ai/Ornith-1.5-35B-A3B-MLX.
- El checkpoint tiene 194 descargas y 0 likes en el momento de la consulta, lo que sugiere validacion comunitaria limitada.
- No hay informacion sobre soporte de tool calling, agentes o modo thinking; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Ornith-1.5-35B-A3B-MACaQ-3bit-MLX
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-MLX
- Paper MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio Basalt: https://github.com/goodmai/basalt
- Web de Basalt: https://bas-alt.vercel.app
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/goodmai/run-with-basalt?model=goodmai%2FOrnith-1.5-35B-A3B-MACaQ-3bit-MLX
