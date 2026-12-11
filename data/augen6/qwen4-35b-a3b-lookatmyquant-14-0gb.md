# augen6/Qwen4-35B-A3B-LookAtMyQuant-14.0GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-14.0GB es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un transformer de arquitectura MoE (mixture of experts) publicado por Alibaba Qwen. El checkpoint lo distribuye el usuario independiente augen6 en Hugging Face y emplea el compilador de cuantizacion LookAtMyQuant v4, desarrollado por ShinMegamiBoson, junto con decodificadores trellis periodicos personalizados. No hay fine-tuning ni reentrenamiento: se comprime el modelo original de 69,06 GB de pesos transformer (111,04 GB incluyendo la tabla n-gram de 160 millones de filas y el embedding de entrada) a 14,02 GB en memoria de GPU y 21,94 GB en disco.

El problema que resuelve es el despliegue de un MoE de gran tamano en hardware de gama alta consumer o en una unica GPU profesional, manteniendo practicamente intacta la precision del modelo en 16 bits. Segun la model card, conserva el 99,75 % del rendimiento BF16 en una suite de razonamiento largo de 1.419 completaciones (AIME 2025, GPQA Diamond y LiveCodeBench v6), con una divergencia KL de 0,0459 nats por token frente al modelo sin tocar.

Es relevante ahora porque demuestra que la cuantizacion extrema (de 16 a aproximadamente 3,3 bits efectivos por peso) puede ser competitiva con los GGUF de referencia tipo IQ3_XXS de ISTA-DASLab, con menor huella de GPU y bastante menos disco. La contrapartida es que depende de un runtime propio (lookatmyquant) y no de las pilas de inferencia convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con decodificacion especulativa MTP nativa; cuantizacion trellis periodica |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible (la evaluacion usa max_tokens=128.000 en generacion, no se especifica la ventana de contexto del modelo) |
| Tipos de cuantizacion | LookAtMyQuant v4 (trellis periodico, ~14,02 GB en GPU); variante FullTable disponible; compatible con BF16 de referencia |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | Formato propio de lookatmyquant (runtime trellis); no safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos, segun la nomenclatura A3B. La model card menciona una tabla n-gram de 160 millones de filas en la capa 1, un embedding de tokens en BF16 de 16 bits y un cabezal de Multi-Token Prediction (MTP) nativo de 3 bits (373,6 MB) que se carga automaticamente con lookatmyquant >= 0.7.0 para decodificacion especulativa.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La cuantizacion en si no implica reentrenamiento: el autor indica explicitamente "zero fine-tuning or retraining". La innovacion tecnica destacable es el compilador LookAtMyQuant v4 con decodificadores trellis periodicos, que permite comprimir los pesos transformer a aproximadamente 3,3 bits efectivos manteniendo una divergencia KL baja (0,0459 nats/token) frente a BF16 en razonamiento largo de 4K tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matematico de nivel competicion: evaluado en AIME 2025 con 95,33 % avg@10.
- Razonamiento cientifico de posgrado: GPQA Diamond con 87,88 % pass@1.
- Generacion de codigo: LiveCodeBench v6 con 72,00 % pass@1.
- Modo de razonamiento largo ("thinking"): la API MLX expone el parametro thinking=True; la evaluacion usa reasoning_effort="xhigh" con hasta 128.000 tokens de salida.
- Decodificacion especulativa nativa mediante MTP, con paridad exacta de tokens en modo greedy (1,55 tokens por paso de verificacion).
- Capacidades de vision mencionadas en la model card (seccion "Native Speculative Decoding (MTP) and Vision"), aunque el detalle queda truncado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible de forma explicita; el modo thinking largo es compatible con flujos multi-paso.
- Capacidades multilingues: limitadas a ingles (language: en).

## Casos de uso

- Razonamiento matematico asistido: el modelo resuelve problemas de nivel AIME con un 95,33 % de acierto, por lo que es adecuado para tutoria avanzada, verificacion de demostraciones y generacion de problemas con solucion paso a paso.
- Investigacion cientifica asistida: con 87,88 % en GPQA Diamond, puede apoyar la revision de hipotesis y la resolucion de preguntas de nivel doctorado en fisica, quimica y biologia.
- Generacion y revision de codigo en produccion: su 72,00 % en LiveCodeBench v6 y el modo thinking largo permiten integrarlo en pipelines de revision de parches o generacion de tests, siempre que se valide la salida.
- Despliegue en una unica GPU consumer o estacion de trabajo: con 14,02 GB de VRAM en GPU y 21,94 GB en disco, cabe en tarjetas de 16 GB o superiores; util para prototipado local de un MoE de 35B sin infraestructura de centro de datos.
- Inferencia en Apple Silicon: el backend MLX alcanza 31,7 tokens/s en un M5 Max con 14,53 GB de pico, lo que permite asistentes locales de razonamiento en portatiles de gama alta.
- Servicio de razonamiento de alto rendimiento en H100: 60,9 tokens/s en decodificacion caliente con 15,03 GB de pico, adecuado para endpoints de un solo flujo con presupuesto de memoria ajustado.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible para medir la perdida de precision de esquemas trellis frente a GGUF IQ3_XXS en tareas de razonamiento.

## Benchmarks y rendimiento

Evaluacion sobre la suite xhigh de 1.419 completaciones (max_tokens=128.000, temperature=1.0, top_p=0.95, top_k=20):

| Modelo | Memoria GPU (GB) | Disco (GB) | AIME 2025 (% avg@10) | GPQA Diamond (% pass@1) | LiveCodeBench v6 (% pass@1) | Media 3 tareas (%) |
|---|---:|---:|---:|---:|---:|---:|
| BF16 sin tocar (evaluacion del autor) | 69,06 | 111,04 | 96,67 | 87,37 | 71,81 | 85,28 |
| BF16 sin tocar (card de ISTA) | 69,06 | 111,04 | 95,33 | 88,72 | 70,86 | 84,97 |
| LookAtMyQuant v4 14,0 GB (este repo) | 14,02 | 21,94 | 95,33 | 87,88 | 72,00 | 85,07 |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 14,03 | 56,50 | 95,00 | 87,54 | 71,24 | 84,59 |
| ISTA-DASLab GSQ-RCO IQ3_S | 15,11 | 57,57 | 94,33 | 86,20 | 72,19 | 84,24 |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 12,96 | 55,42 | 92,67 | 87,54 | 68,95 | 83,05 |

Rendimiento medido (un solo flujo, bs=1, incluyendo busquedas n-gram desde SSD):

| Hardware | Backend | Memoria pico (GB) | Velocidad decodificacion caliente (tokens/s) |
|---|---|---:|---:|
| NVIDIA H100 80 GB | CUDA (runtime_cuda, con KV cache y drafter de 51,9 MB) | 15,03 | 60,9 |
| Apple M5 Max | Metal (runtime_mlx, carga caliente 4,56 s) | 14,53 | 31,7 |

Precision solo con completaciones terminadas: 96,30 % en AIME 2025, 88,62 % en GPQA Diamond y 80,77 % en LiveCodeBench v6. Divergencia KL frente a BF16 en 4K de razonamiento largo: 0,0459 nats por token.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,02 GB de pesos en GPU; 15,03 GB de pico medido en H100 con KV cache y drafter; 14,53 GB de pico en Apple M5 Max con backend MLX.
- Disco: 21,94 GB totales (incluye embedding BF16 de 1,02 GB residente en CPU y tabla n-gram de 6,88 GB transmitida desde SSD). Existe una variante FullTable con tabla de 40,96 GB en disco.
- GPU recomendadas: NVIDIA H100 80 GB (60,9 tokens/s medidos). No se han publicado mediciones para A100, RTX 4090 u otras tarjetas.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas de VRAM, aunque no hay cifras publicadas de throughput en esas tarjetas.
- Apple Silicon: soportado via MLX; medido en M5 Max con 31,7 tokens/s.
- Opciones de despliegue: exclusivamente el runtime lookatmyquant (>= 0.6.1 para MLX y CUDA; >= 0.7.0 para MTP y vision). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato trellis no es GGUF ni safetensors estandar.
- Decodificacion especulativa: drafter opcional de 51,9 MB con paridad exacta de tokens en modo greedy (1,55 tokens por paso de verificacion).

## Comparativa con modelos similares

| Modelo | Parametros | Memoria GPU (GB) | Disco (GB) | Media 3 tareas (%) | Formato | Licencia |
|---|---|---:|---:|---:|---|---|
| Este checkpoint (LookAtMyQuant v4) | 35B MoE (A3B) | 14,02 | 21,94 | 85,07 | Trellis propio | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B MoE (A3B) | 14,03 | 56,50 | 84,59 | GGUF | no disponible |
| ISTA-DASLab GSQ-RCO IQ3_S | 35B MoE (A3B) | 15,11 | 57,57 | 84,24 | GGUF | no disponible |
| ISTA-DASLab GSQ-RCO Q2_K_XL | 35B MoE (A3B) | 12,96 | 55,42 | 83,05 | GGUF | no disponible |

La ventaja principal frente a los GGUF de ISTA-DASLab es la reduccion de disco (34,6 GB menos que IQ3_XXS) con memoria de GPU equivalente y mejor media en las tres tareas. La desventaja es la dependencia de un runtime propietario y la ausencia de soporte en las pilas de inferencia habituales.

## Limitaciones y advertencias

- Dependencia total del runtime lookatmyquant: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni transformers estandar.
- Solo idioma ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de veracidad ni de sesgos.
- La evaluacion se realizo con un protocolo muy especifico (xhigh, 128K tokens de salida, temperature=1.0); el rendimiento puede diferir con otros parametros de muestreo.
- Se observaron 65 truncamientos por longitud en 1.419 completaciones, frente a 52 del BF16, lo que puede afectar a tareas que requieran razonamientos muy largos.
- El repositorio no tiene descargas ni likes y fue creado el 11 de diciembre de 2026; es un artefacto reciente sin validacion independiente de la comunidad.
- La model card esta truncada en la informacion disponible, por lo que las capacidades de vision y el detalle del MTP no pueden verificarse por completo.
- El rendimiento medido se limita a H100 y Apple M5 Max; no hay datos para A100, RTX 4090 u otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-14.0GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FullTable: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.0GB-FullTable
- Drafter para decodificacion especulativa: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Repositorio del compilador LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
