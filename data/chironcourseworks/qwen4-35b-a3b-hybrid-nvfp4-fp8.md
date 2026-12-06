# ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8

## Resumen

Qwen4-35B-A3B-Hybrid-NVFP4-FP8 es una cuantización de precisión híbrida del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La cuantización la firma ChironCourseworks, un tercero no afiliado ni a Qwen ni a NVIDIA, y se ha construido con NVIDIA Model Optimizer aplicando NVFP4 a los expertos enrutados y FP8 a las capas densas y a la caché KV. El objetivo es hacer viable el despliegue del modelo en una sola GPU Blackwell, en concreto una DGX Spark con GB10, reduciendo el peso en disco de 105,84 GiB a 61,42 GiB y la memoria residente en GPU de unos 68 GiB a unos 21 GiB.

El modelo base es un MoE de 35B parámetros con aproximadamente 3B parámetros activos por token, 40 capas (30 de regla delta con compuerta y 10 de atención dispersa indexada) y 256 expertos enrutados con top-8 más un experto compartido. La cuantización no altera la arquitectura, el tokenizador, la plantilla de chat ni la torre de visión: solo cambia la precisión de los pesos y de la caché KV. Esto permite mantener las capacidades del original con una huella de memoria notablemente menor.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B puede servirse en hardware de consumo profesional con una degradación de calidad acotada (una media de -1,08 puntos en cuatro benchmarks con intervalo del 95 % de -2,04 a -0,10) y un aumento de throughput de 188,2 a 363,0 tokens/s de salida en la misma suite. Es, por tanto, una opción práctica para quien quiera evaluar Qwen4-35B-A3B sin disponer de un clúster de GPUs de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 gated delta-rule + 10 sparse indexed attention), cada una seguida de bloque MoE |
| Parametros totales | 56.823.261.843 (según safetensors); el autor lo describe como 35B |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible (el autor indica "as the base model") |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 (capas densas y caché KV), BF16 (embeddings, LM head, router, norms, torre de visión, cabeza MTP) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería vLLM) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen4-35B-A3B, sin modificaciones estructurales. Consta de 40 capas que combinan 30 capas de regla delta con compuerta (gated delta-rule) y 10 capas de atención dispersa indexada, cada una seguida de un bloque MoE. Cada bloque MoE tiene 256 expertos enrutados con activación top-8 por token más un experto compartido, con un tamaño oculto de 2048 y un vocabulario de 248.320 tokens. El checkpoint incluye además una torre de visión y una cabeza de predicción multi-token (MTP), ambas copiadas sin cambios en BF16.

La cuantización se aplica en post-entrenamiento con NVIDIA Model Optimizer. Los expertos enrutados pasan a NVFP4 con valores E2M1, bloques de 16 elementos, escalas de bloque FP8 (E4M3) y escala de tensor FP32, con escalas estáticas de peso seleccionadas por MSE. Las proyecciones de atención, las proyecciones gated-delta y el experto compartido pasan a FP8 E4M3 con escala por tensor. La caché KV también se cuantiza a FP8 con escalas calibradas almacenadas en el checkpoint. Los embeddings, el LM head, el router, las normas, la tabla de embeddings N-gram (PLE), la torre de visión y la cabeza MTP permanecen en BF16. No se ha realizado ningún entrenamiento adicional ni ajuste fino: es una cuantización pura de pesos.

## Capacidades

- Generación de texto y razonamiento multi-step, heredados del modelo base.
- Razonamiento matemático y resolución de problemas con cadena de pensamiento (GSM8K, MATH-500).
- Generación de código (HumanEval) e instrucciones complejas (IFEval).
- Tool calling y function calling, evaluado con BFCL V4 multi-turno.
- Capacidades de agente con conversaciones multi-turno y llamadas encadenadas a funciones.
- Procesamiento de visión gracias a la torre de visión conservada en BF16.
- Predicción multi-token (MTP) para decodificación especulativa, con la cabeza conservada en BF16.
- Soporte multilingüe limitado: la model card declara únicamente inglés.
- No se documentan capacidades de audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en una sola DGX Spark (GB10): el modelo cabe con unos 21 GiB de pesos residentes en GPU, lo que permite servir Qwen4-35B-A3B en un equipo de sobremesa profesional sin clúster.
- Servicio de inferencia de alto throughput: con 363,0 tokens/s de salida en la suite medida y 96 peticiones en vuelo, es adecuado para backends de chat o generación por lotes donde el coste por token importa.
- Atención al cliente automatizada: la caché KV en FP8 permite 1.360.236 tokens de capacidad en un pool de 20 GiB (frente a 827.170 en BF16), lo que habilita conversaciones multi-turno con contexto largo en un solo dispositivo.
- Agentes con tool calling: el soporte de BFCL V4 multi-turno y la cabeza MTP permiten construir asistentes que encadenan llamadas a funciones con estado verificable.
- Generación de código en pipelines: HumanEval con pass@1 de 91,2 y soporte de instrucciones lo hacen utilizable para autocompletado y revisión de código, aunque conviene validar en el dominio propio.
- Razonamiento matemático asistido: GSM8K de 94,9 y MATH-500 de 95,3 permiten usarlo en herramientas de tutoría o verificación de cálculos, con revisión humana.
- Evaluación y prototipado de Qwen4-35B-A3B: al ser una cuantización fiel con licencia Apache 2.0, sirve para comparar el comportamiento del modelo base en hardware modesto antes de invertir en GPUs mayores.
- Procesamiento de documentos con visión: la torre de visión intacta permite tareas de extracción de información de imágenes y PDF, siempre que el contexto lo permita.

## Benchmarks y rendimiento

| Benchmark | BF16 original | FP8 oficial de Qwen | Este modelo | Diferencia vs BF16 (IC 95%) | Preguntas |
|---|---|---|---|---|---|
| GSM8K (8-shot CoT) | 95,5 | 95,6 | 94,9 | -0,6 (-1,6, +0,4) | 1319 |
| MMLU-Pro (5-shot CoT) | 77,5 | 77,2 | 76,2 | -1,2 (-2,6, +0,1) | 2800 |
| IFEval (prompt-level strict) | 80,4 | 78,4 | 77,6 | -2,8 (-5,9, +0,4) | 541 |
| MATH-500 (boxed answer) | 95,0 | 94,5 | 95,3 | +0,3 (-1,4, +2,0) | 500 |
| HumanEval (pass@1) | 92,1 | 93,6 | 91,2 | -0,9 (-4,0, +2,1) | 164 |

Agregado sobre los cuatro benchmarks con compuerta (GSM8K, MMLU-Pro, IFEval, MATH-500): -1,08 puntos frente a BF16 (IC 95 % de -2,04 a -0,10). El suelo de ruido medido repitiendo la ejecución BF16 con semillas distintas fue de +0,5 en GSM8K, -0,3 en MMLU-Pro, -1,7 en IFEval, -0,8 en MATH-500 y +1,8 en HumanEval.

| Métrica de serving | BF16 original | FP8 oficial de Qwen | Este modelo |
|---|---|---|---|
| Tokens/s de salida en carga | 188,2 | 210,6 | 363,0 |
| Peticiones medias en vuelo | 43,2 | 43,2 | 43,2 |
| Tiempo total de la suite (s) | 9541 | 8600 | 5140 |

## Requisitos de hardware

- Pesos residentes en GPU al servir: aproximadamente 21 GiB (frente a unos 68 GiB en BF16).
- Checkpoint en disco: 61,42 GiB (frente a 105,84 GiB en BF16).
- GPU objetivo: Blackwell, en concreto una DGX Spark con GB10; los kernels empleados son FlashInfer FP8 scaled matmul y el fused-MoE de TRT-LLM.
- No se documenta compatibilidad con GPUs consumer tipo RTX 4090 (Ada) ni con generaciones anteriores; NVFP4 requiere soporte de Blackwell.
- Motor de despliegue: vLLM (librería declarada), con soporte de ModelOpt para NVFP4 y FP8.
- Caché KV: FP8, con capacidad de 1.360.236 tokens en un pool de 20 GiB.
- Throughput medido: 363,0 tokens/s de salida con 96 peticiones en vuelo en una GB10; latencia por petición no disponible.
- No se han publicado requisitos para despliegue multi-GPU ni para llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B (~3B activos) | no disponible | Apache 2.0 | safetensors | Referencia de calidad; ~68 GiB en GPU, 188,2 tok/s |
| Qwen4-35B-A3B FP8 oficial | 35B (~3B activos) | no disponible | Apache 2.0 | safetensors | 210,6 tok/s; pierde algo de calidad en IFEval |
| Este modelo (NVFP4+FP8) | 35B (~3B activos) | no disponible | Apache 2.0 | safetensors | ~21 GiB en GPU, 363,0 tok/s, -1,08 puntos de media |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- La cuantización introduce una degradación medible: -2,8 puntos en IFEval y -1,2 en MMLU-Pro, con un agregado de -1,08 puntos; en tareas sensibles a instrucciones estrictas conviene validar el comportamiento.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La longitud de contexto no se especifica en la información disponible y se remite a la model card del modelo base.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de veracidad específicas para esta cuantización.
- No se documentan sesgos conocidos ni evaluaciones de seguridad para esta versión cuantizada.
- Requiere hardware Blackwell y kernels específicos (FlashInfer, TRT-LLM fused-MoE); no es portable a GPUs sin soporte NVFP4.
- Es un derivado de terceros no afiliado a Qwen ni a NVIDIA; la licencia Apache 2.0 permite uso comercial, pero la responsabilidad de validación recae en el usuario.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.
- La model card está truncada en la sección de BFCL V4; no se dispone del resultado completo de la evaluación de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- NVIDIA Model Optimizer: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible en la información proporcionada
