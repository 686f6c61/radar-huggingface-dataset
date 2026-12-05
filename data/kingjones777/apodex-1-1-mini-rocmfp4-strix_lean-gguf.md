# kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF es una cuantización de 4 bits del modelo apodex/Apodex-1.1-mini, publicada por el usuario kingjones777. El modelo base es un MoE híbrido derivado de Qwen3.5, con 40 capas que combinan atención lineal y atención completa (una de cada cuatro capas), 256 expertos enrutados con 8 activos por token, un experto compartido y una ventana de contexto de 262.144 tokens. Este repositorio no contiene el modelo original, sino una conversión a formato GGUF optimizada para el runtime ROCmFPX sobre hardware AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395).

La relevancia de esta ficha es doble: por un lado documenta las características del modelo base (arquitectura, tamaño, contexto), y por otro expone las particularidades de una cuantización no estándar. El formato de tensor `Q4_0_ROCMFP4_STRIX_LEAN` es propietario del fork ROCmFPX de llama.cpp, por lo que el archivo no carga en llama.cpp estándar ni en la mayoría de herramientas de inferencia convencionales (Ollama, vLLM, TGI). Es, por tanto, un artefacto de nicho para un hardware y un runtime concretos.

El archivo resultante pesa 18.744.343.808 bytes (17,46 GiB) con 4,32 bits por peso, y conserva la cabeza LM (`output.weight`) en Q6_K como protección de calidad. El modelo base declara 34.660.610.688 parámetros totales en safetensors, licencia Apache 2.0 y capacidades conversacionales y de generación de texto. No se han publicado benchmarks, mediciones de perplejidad ni barridos de contexto en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_moe` (MoE híbrido: atención lineal con atención completa cada cuarta capa) |
| Parametros totales | 34.660.610.688 (modelo base, safetensors) |
| Parametros activos | 8 expertos enrutados de 256 + experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | `Q4_0_ROCMFP4_STRIX_LEAN` (ftype 106), 4,32 bpw; embedding en Q5_K; `output.weight` en Q6_K; histograma: Q4_0_ROCMFP4_FAST x380, F32 x301, Q4_0_ROCMFP4 x50, Q6_K x1, Q5_K x1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (733 tensores, 18.744.343.808 bytes, sha256 `e515d8b9bf3acb0937547c6ff35de775cbf70b0fbe088c1ae9ae4d1d726b553d`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE híbrido de la familia Qwen3.5, con 40 capas en el tronco. La innovación arquitectónica principal es la alternancia entre capas de atención lineal y capas de atención completa cada cuatro capas, lo que reduce el coste computacional y de memoria del KV cache en secuencias largas manteniendo capacidad de recuperación global. El componente MoE consta de 256 expertos enrutados, de los cuales 8 se activan por token, más un experto compartido siempre activo; este diseño mantiene un coste de inferencia por token muy inferior al de un modelo denso del mismo tamaño total.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no hay datos sobre número de tokens, composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineamiento. Tampoco se detalla la estrategia de enrutamiento (top-k, balanceo de carga, etc.) más allá del número de expertos activos.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` en modo `--outtype bf16 --no-mtp`, partiendo de 15 shards safetensors que suman 71.903.869.048 bytes y verificados byte a byte contra un manifiesto de la API de Hugging Face. La cuantización se ejecutó con `llama-quantize` a 16 hilos con `--output-tensor-type q6_K`. El autor indica explícitamente que la ruta de fusión MTP de su conversor falla en este checkpoint (tensores `mtp.layers.0.mlp.experts.*` de-fusionados), por lo que no se incluye cabeza MTP y no hay decodificación especulativa disponible desde este archivo. Tampoco se incluye torre de visión: el GGUF es solo texto y solo tronco.

## Capacidades

- Generación de texto conversacional multi-turno, con 262.144 tokens de contexto.
- Razonamiento y matemáticas: capacidades heredadas del modelo base, sin benchmarks publicados que las cuantifiquen.
- Generación de código: presumible por la familia Qwen3.5, no verificada en esta cuantización.
- Soporte de tool calling y function calling: no confirmado en la documentación de esta cuantización; existe una variante Q8_0-AGENT del mismo autor orientada a tool calling, lo que sugiere que el modelo base lo soporta, pero este archivo no lo declara.
- Capacidades de agente y razonamiento multi-paso: no documentadas para esta cuantización.
- Capacidades multilingües: no disponibles (el campo de idiomas no está poblado).
- Sin visión: el repositorio upstream es multimodal, pero este GGUF no incluye torre de visión ni archivo mmproj.
- Sin decodificación especulativa MTP: la cabeza MTP no se convirtió.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en AMD Strix Halo: el caso de uso principal y prácticamente exclusivo. Un Ryzen AI MAX+ 395 con memoria unificada puede cargar los 17,46 GiB del archivo con `-ngl 999 --no-mmap` y servir generación de texto a través de llama-server del fork ROCmFPX, con un rendimiento medido de 64,87 tok/s en generación greedy de 128 tokens.
- Asistente conversacional de contexto largo en estación de trabajo: los 262.144 tokens de ventana permiten mantener conversaciones o documentos extensos en memoria sin truncamiento, útil para análisis de documentación técnica o revisión de codebases completos en local.
- Procesamiento de documentos largos sin conexión: al ejecutarse íntegramente en hardware local, es adecuado para entornos con requisitos de privacidad donde no se puede enviar texto a APIs externas.
- Prototipado y evaluación de la familia Qwen3.5 MoE: sirve para explorar el comportamiento de la arquitectura híbrida de atención lineal en un equipo de sobremesa antes de comprometerse con despliegues mayores.
- Pruebas de cuantización y calidad: útil para comparar la degradación de la tier STRIX_LEAN frente a COHERENT (18,48 GiB) o Q8_0 (33,36 GiB) del mismo autor, todas ejecutables en el mismo hardware.
- Investigación sobre runtimes alternativos: caso de estudio de formatos de tensor personalizados y de las limitaciones de portabilidad que introducen en el ecosistema GGUF.
- Generación de texto por lotes en local: con 64,87 tok/s en decodificación greedy, es viable para tareas de resumen o reescritura de volumen moderado, siempre que el pipeline tolere la dependencia del fork ROCmFPX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no ha realizado barridos de benchmarks, barridos de contexto ni mediciones de perplejidad.

Los únicos datos de rendimiento publicados son de velocidad de generación, medidos en un Ryzen AI MAX+ 395 (Strix Halo, gfx1151, ROCm 7.2.4) con el modelo completamente en GPU (`-ngl 999`), generación greedy de 128 tokens:

| Build | Tamano | tok/s (offload completo) |
|---|---:|---:|
| STRIX_LEAN (esta ficha) | 17,46 GiB | 64,87 |
| COHERENT | 18,48 GiB | 63,30 |
| Q8_0 | 33,36 GiB | 45,05 |
| Q8_0-AGENT | 33,90 GiB | 32,54 |

La model card incluye una tabla de velocidad con el campo de generación reportada por el servidor marcado con un guion, pendiente de medición en una máquina inactiva. El autor indica que no publica cifras de offload parcial porque medirían streaming de pesos por CPU, no la ruta ROCm.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 17,46 GiB solo para los pesos; con overhead de contexto y runtime, se recomienda un mínimo de 20-24 GiB de memoria disponible. Para contexto completo de 262.144 tokens, el KV cache de un modelo de 40 capas exige bastante más, aunque la atención lineal reduce su crecimiento frente a un transformer denso equivalente.
- GPU objetivo: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151). El formato `Q4_0_ROCMFP4_STRIX_LEAN` está diseñado para esta arquitectura y su receta de calidad de K/V.
- GPU NVIDIA: no compatible de forma nativa; el formato de tensor no existe en llama.cpp estándar ni en las herramientas convencionales del ecosistema CUDA.
- GPU de consumo: no cabe en GPUs de 8, 12 o 16 GB. En 24 GB (RTX 3090/4090) no se puede usar por incompatibilidad de formato, no por tamaño.
- Despliegue: exclusivamente mediante el fork ROCmFPX de llama.cpp (árbol `rocmfpx-dspark-halo`, commit 4eca07e) o el motor Super Roc del mismo autor. Comando de referencia: `llama-server -m apodex-1.1-mini-Q4_0_ROCMFP4_STRIX_LEAN.gguf -dev ROCm0 -fa on -ngl 999 -c 8192`.
- vLLM, TGI, Ollama y llama.cpp upstream: no soportados.
- Throughput: 64,87 tok/s en generación greedy de 128 tokens con offload completo en Strix Halo. Latencia de primer token no disponible.
- Almacenamiento: 18,7 GB de repositorio; se recomienda descarga verificada por sha256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apodex-1.1-mini STRIX_LEAN (esta ficha) | 34,66 B totales, 8/256 expertos activos | 262.144 | GGUF ROCmFP4 propietario | Apache 2.0 | Solo ROCmFPX / Super Roc en gfx1151 |
| Apodex-1.1-mini COHERENT (mismo autor) | 34,66 B totales, 8/256 activos | 262.144 | GGUF ROCmFP4, embedding Q6_K | Apache 2.0 | Solo ROCmFPX; 18,48 GiB, 63,30 tok/s |
| Apodex-1.1-mini Q8_0 (mismo autor) | 34,66 B totales, 8/256 activos | 262.144 | GGUF ROCmFPX 8 bits | Apache 2.0 | Solo ROCmFPX; 33,36 GiB, 45,05 tok/s |
| Apodex-1.1-mini base | 34,66 B totales, 8/256 activos | 262.144 | safetensors | Apache 2.0 | Hugging Face; requiere runtime compatible con `qwen3_5_moe` |

No se dispone de datos de benchmarks que permitan comparar rendimiento de calidad frente a modelos de otras familias con parámetros similares. La comparación se limita a las variantes del mismo modelo publicadas por el mismo autor.

## Limitaciones y advertencias

- Incompatibilidad de runtime: el archivo no carga en llama.cpp estándar, Ollama, vLLM ni TGI. Requiere el fork ROCmFPX, un proyecto de terceros con sus propios términos de uso.
- Dependencia de hardware: el formato está optimizado para gfx1151 (Strix Halo). No hay garantía de funcionamiento en otras GPUs AMD ni en NVIDIA.
- Sin visión: aunque el modelo upstream es multimodal, este GGUF es solo texto y no incluye mmproj.
- Sin MTP: no hay decodificación especulativa disponible, lo que limita el throughput frente a lo que permitiría el modelo base con su cabeza MTP.
- Sin benchmarks ni perplejidad: no hay evidencia publicada de la degradación de calidad introducida por la cuantización de 4,32 bpw frente al modelo base o frente a la tier Q8_0.
- Sin medición de contexto largo: no se ha verificado el comportamiento real a 262.144 tokens; las pruebas de velocidad usan 128 tokens de generación y el ejemplo de servidor arranca con `-c 8192`.
- Idiomas no declarados: se desconoce la cobertura multilingüe real de esta cuantización.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación publicada específica para este artefacto.
- Sesgos: no documentados en la información disponible.
- Tool calling no confirmado en este archivo: para trabajo con herramientas el autor publica una variante Q8_0-AGENT separada.
- Licencia: Apache 2.0 permite uso comercial de los pesos, pero el runtime ROCmFPX se rige por sus propios términos, que no se detallan en la model card.
- Madurez: 225 descargas y 0 likes en el momento de la consulta; proyecto de un único autor sin validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/Apodex/Apodex-1.1-mini
- Variante COHERENT: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFP4-COHERENT-GGUF
- Variante Q8_0: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFPX-Q8_0-GGUF
- Variante Q8_0-AGENT: https://huggingface.co/kingjones777/Apodex-1.1-mini-ROCmFPX-Q8_0-AGENT-GGUF
- Runtime ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
- Motor Super Roc: https://github.com/kingjones30/superroc
