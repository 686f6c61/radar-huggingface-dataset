# kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-ROCmFP4-GGUF es una cuantización de 4 bits en formato GGUF del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, publicado por el usuario kingjones777. El modelo base lo desarrolla el equipo Qwen (Alibaba) e incluye visión y soporte de tool calling. Esta build concreta está optimizada para máquinas AMD "Strix Halo", en particular el Ryzen AI Max+ 395 con GPU integrada gfx1151 y memoria unificada de 128 GiB.

El problema que resuelve es la falta de soporte de los tipos de tensor ROCmFP4 (tipos GGUF 100 y superiores) en llama.cpp estándar, lo que obliga a usar un runtime específico llamado Super ROC. La build emplea una importance matrix, tensores de hiperconexión en Q8_0, mezcla SSM en F32 y cabeza de salida en Q6_K, con un tamaño de archivo de 34,51 GB.

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 35B con visión y tool calling en hardware de consumo AMD con memoria unificada, con velocidades de generación en torno a 90-100 tokens por segundo medidas por el autor. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con componentes SSM (arquitectura GGUF `qwen4exp`), vision y MTP |
| Parametros totales | 35B (modelo base); el dato safetensors del repo indica 146.882.560 |
| Parametros activos | Aproximadamente 3B (MoE) |
| Longitud de contexto | No disponible (probado hasta 36.061 tokens en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 (tipos GGUF 100+), Q8_0 (hiperc), F32 (SSM), Q6_K (cabeza de salida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34,51 GB el archivo principal) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La arquitectura declarada en el GGUF es `qwen4exp` e incorpora componentes de tipo SSM (mezcla SSM en F32 en esta build), tensores de hiperconexión y una cabeza de salida separada. También incluye visión y un cabezal de decodificación especulativa MTP (multi-token prediction) que el runtime Super ROC explota con verificación exacta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización sí está documentada: se construyó a partir del GGUF BF16 y de la importance matrix publicados en el repositorio oficial de GGUF, aplicando una mezcla de tensores "STRIX_LEAN" orientada a la GPU gfx1151. La innovación técnica destacable es el uso de tipos de tensor ROCmFP4 específicos de AMD y el borrador MTP con verificación exacta, que acelera la generación sin alterar las respuestas.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Comprensión de imágenes (vision), con entrada de imagen en el servidor HTTP compatible con OpenAI.
- Tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Decodificación especulativa mediante cabezal MTP con verificación exacta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (thinking) conmutable: las mediciones se hicieron con thinking desactivado.

## Casos de uso

- Asistente local en estación de trabajo AMD: desplegar el modelo en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada permite tener un MoE de 35B con visión y tool calling sin GPU discreta, con generación en torno a 90-100 tok/s.
- Automatización de agentes con herramientas: el soporte de tool calling y el servidor HTTP compatible con OpenAI permiten integrarlo en frameworks de agentes que encadenan llamadas a funciones y razonamiento multi-paso.
- Análisis de documentos con imágenes: la capacidad de visión permite procesar capturas, diagramas o documentos escaneados junto con texto en un mismo flujo.
- Procesamiento de contextos largos: las mediciones hasta 36.061 tokens con velocidades de prompt de unos 3.000 tok/s lo hacen adecuado para resumir o consultar documentos extensos.
- Desarrollo de código asistido: tool calling y razonamiento permiten integrarlo en pipelines de CI/CD o editores para generación y revisión de código, siempre que el runtime soporte las herramientas.
- Prototipado e investigación en hardware AMD: sirve para evaluar cuantizaciones ROCmFP4 y el runtime Super ROC en cargas reales de inferencia.
- Servicio de chat multi-turno: la caché de prompt del servidor y el contexto amplio permiten conversaciones con historial largo manteniendo latencia baja.

## Benchmarks y rendimiento

Las cifras siguientes son mediciones del autor en un Ryzen AI Max+ 395 (gfx1151, ROCm 7.2.4, 128 GiB), release 0.22.8, thinking desactivado, 256 tokens generados, media de 2 ejecuciones.

| Prompt (tokens) | ROCmFP4 prompt (tok/s) | ROCmFP4 generación (tok/s) | Q4_K_M oficial prompt (tok/s) | Q4_K_M oficial generación (tok/s) |
|---:|---:|---:|---:|---:|
| 942 | 2.917,6 | 95,5 | 2.545,5 | 98,3 |
| 2.112 | 3.255,3 | 93,8 | 2.797,6 | 88,5 |
| 9.141 | 3.081,6 | 93,7 | 2.699,0 | 100,9 |
| 36.061 | 3.059,3 | 100,4 | 2.664,1 | 92,2 |

Perplejidad en el corpus long6k: 5,1271 (ROCmFP4 con ruta fused mixer) frente a 5,1037 con la ruta alternativa, y 5,0726 para el Q4_K_M oficial. Comparación con llama.cpp (prompt de 3.231 tokens, temperatura 0, caché fría): ROCmFP4 con Super ROC 0.22.1 logró 2.733 tok/s de prompt y 100,2 tok/s de generación; el Q4_K_M oficial con Super ROC, 1.616 y 72,6; con llama.cpp Vulkan, 801 y 66,5; con llama.cpp ROCm, 1.004 y 60,2.

## Requisitos de hardware

- VRAM/memoria: el archivo principal ocupa 34,51 GB; con memoria unificada de 128 GiB del Ryzen AI Max+ 395 hay margen amplio para contexto y caché.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (gfx1151) es el objetivo declarado. No hay datos para A100, H100 o RTX 4090.
- GPU de consumo: cabe en el hardware integrado Strix Halo con memoria unificada; no se documenta su funcionamiento en GPUs de consumo discretas.
- Despliegue: requiere el runtime Super ROC 0.22.7 o superior (servidor HTTP compatible con OpenAI, caché de prompt, tool calls, entrada de imagen, borrador MTP). llama.cpp estándar no reconoce los tipos ROCmFP4.
- Latencia/throughput: generación de 93-100 tok/s y prompt de 2.900-3.255 tok/s según el tamaño de entrada, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B ROCmFP4 (esta build) | 35B totales / ~3B activos | No disponible (probado a 36K) | 93-100 tok/s generación; perplejidad 5,1271 | Apache 2.0 | Hugging Face, requiere Super ROC |
| Qwen4-35B-A3B Q4_K_M oficial (ggml-org) | 35B totales / ~3B activos | No disponible | 88-101 tok/s generación; perplejidad 5,0726 | Apache 2.0 | Hugging Face, Super ROC o llama.cpp |
| Mismo modelo con llama.cpp (Vulkan/ROCm) | 35B totales / ~3B activos | No disponible | 60-66 tok/s generación; 801-1.004 tok/s prompt | Apache 2.0 | llama.cpp |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere el runtime Super ROC 0.22.7 o superior; llama.cpp estándar no soporta los tipos de tensor ROCmFP4.
- Las versiones anteriores a 0.22.6 podían calcular mal parte del prompt si otro programa usaba la GPU simultáneamente.
- Las mediciones son del autor en un hardware concreto (Ryzen AI Max+ 395); no son extrapolables a otras GPUs.
- La perplejidad es ligeramente superior a la del Q4_K_M oficial (5,1271 frente a 5,0726), lo que indica una pequeña pérdida de calidad por la cuantización.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El dato de parámetros totales del repo safetensors (146.882.560) no coincide con los 35B del modelo base; conviene tratarlo con cautela.
- Licencia Apache 2.0, que permite uso comercial, pero el runtime Super ROC tiene su propia licencia y condiciones.
- Los idiomas soportados no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
