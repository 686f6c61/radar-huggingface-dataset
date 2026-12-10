# dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI

## Resumen

GLM-5.3-Flash-EXL3-2.66bpw-DankAI es una cuantización de precisión mixta (EXL3, 2,66 bits por peso) del modelo zai-org/GLM-5.3-Flash, un transformer híbrido de tipo mezcla de expertos (MoE) desarrollado originalmente por Z.ai (Zhipu AI). La cuantización la firma Dank AI, un laboratorio independiente de Chicago especializado en inferencia local sobre hardware NVIDIA DGX Spark, y su objetivo declarado es meter un modelo de 321.300 millones de parámetros (8 expertos activos de 288) en los 121 GB de memoria unificada de una única unidad GB10.

El resultado son 104 GB de pesos repartidos en 16 shards, con una ocupación residente de unos 114 GB sobre 121,7 GB disponibles. El modelo conserva la ventana de contexto completa de 262.144 tokens, y gracias a su arquitectura de atención híbrida (34 capas de atención lineal con estado constante más 11 capas MLA con latente de 512 dimensiones) el coste de caché KV es muy bajo: 0,32 GB para 127.019 tokens y unos 0,72 GB de reserva para el contexto completo.

Es relevante porque demuestra que un MoE de más de 300.000 millones de parámetros puede servirse con contexto largo en una sola máquina de escritorio de gama alta, algo impensable con cuantizaciones de 4 bits convencionales. La contrapartida es que no se ha publicado ninguna evaluación de calidad frente al modelo FP8 original: la evidencia disponible son pruebas de humo con respuestas coherentes hasta 261.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 34 capas de atención lineal (estado constante) + 11 capas MLA (latente 512, qk_rope_head_dim 0); 288 expertos, 8 activos |
| Parametros totales | 55.525.771.358 (según safetensors del repo cuantizado); 321.300 millones según la model card del autor para el modelo base |
| Parametros activos | 8 de 288 expertos (proporción exacta de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | EXL3 a 2,66 bpw con cabeza de 6 bits (-hb 6), promoción de capas de atención y expertos compartidos a 2 bits adicionales (-hq 2); sin Hessians por experto (-mae omitido) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT (heredada de zai-org/GLM-5.3-Flash) |
| Formato de pesos | safetensors en formato EXL3 versión 1.7.0, 16 shards, 104 GB; requiere exllamav3 ≥ 1.7.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina 34 capas de atención lineal, cuyo estado es constante y por tanto no crece con la longitud de la secuencia, con 11 capas de atención multi-head latente (MLA) de 512 dimensiones. Esta mezcla es la responsable de que el coste de caché KV sea excepcionalmente bajo: la model card mide 0,32 GB para 127.019 tokens, unas ocho veces menos de lo que predeciría una estimación ingenua basada en GQA denso. La componente MoE cuenta con 288 expertos de los que se activan 8 por token.

La cuantización se realizó con exllamav3 1.7.0 y torch 2.14.1+cu130 sobre sm_121, partiendo del checkpoint FP8 del modelo original. La receta usa un objetivo de 2,6 bpw con cabeza de 6 bits, promoción de las capas de atención y de los expertos compartidos (lo que añade 0,06 bpw y concentra buena parte de la fidelidad del MoE) y bloques de 8192. Se omitió deliberadamente el cálculo de Hessians por experto, que habría elevado el tiempo de conversión de unas 24 a unas 37 horas. El proceso completo tardó 24,4 horas en una única GB10.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF o DPO) en la documentación proporcionada. La model card del cuantizador tampoco incluye métricas de divergencia KL ni comparación con el checkpoint FP8 de origen.

## Capacidades

- Generación de texto conversacional en inglés y chino, con plantilla de chat que emplea `{% break %}` y requiere `jinja2.ext.loopcontrols` para renderizarse.
- Modo de razonamiento (thinking): el modelo emite etiquetas think dentro del turno del asistente; puede desactivarse con `reasoning_effort: low` o separarse del texto final cortando por la etiqueta de cierre.
- Contexto largo real de hasta 262.144 tokens, verificado con pruebas de humo a 8k, 32k, 127k y 261k tokens.
- Capacidad de mezcla de expertos con 8 expertos activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 262.144 tokens de contexto y un coste de caché KV de apenas 0,72 GB, el modelo puede ingerir contratos, informes anuales o expedientes completos en una sola pasada sobre una DGX Spark, sin fragmentar el texto ni recurrir a recuperación externa.
- Asistente de análisis de código en un repositorio mediano: la ventana completa permite cargar varios ficheros fuente y sus dependencias en el mismo prompt, útil para revisiones de código y explicación de arquitecturas en máquinas de desarrollo sin conexión a la nube.
- Generación de texto bilingüe inglés-chino: adecuado para equipos que trabajan con documentación o atención al cliente en ambos idiomas, con la salvedad de que no hay evaluación publicada de calidad por idioma.
- Inferencia de escritorio con soberanía de datos: al caber en una sola GB10 con licencia MIT, encaja en entornos donde los datos no pueden salir de la organización (sanidad, legal, sector público) y se necesita un modelo de gran capacidad sin dependencia de API externas.
- Prototipado de pipelines conversacionales con razonamiento: el modo thinking permite separar la cadena de razonamiento de la respuesta final, útil para construir sistemas que registren o auditen el proceso de decisión del modelo.
- Laboratorio de cuantización e investigación: la receta completa (comandos, parámetros, JSON de medidas) está publicada en el repositorio spark-quant-lab, lo que lo convierte en una referencia reproducible para estudiar el impacto de EXL3 a 2,66 bpw sobre un MoE grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que no hay evaluación: ni KLD ni comparación con el checkpoint FP8 de origen.

Las únicas métricas publicadas son de rendimiento de inferencia sobre una DGX Spark (GB10):

| Contexto | TTFT | Prefill | Decode |
|---|---|---|---|
| Corto | no disponible | no disponible | 19,3 tok/s |
| 8,2k | 12,4 s | 665 tok/s | 19,0 tok/s |
| 32,9k | 34,0 s | 970 tok/s | 16,2 tok/s |
| 127k | 168,9 s | 752 tok/s | 17,2 tok/s |
| 261k | 361,0 s | 723 tok/s | 15,3 tok/s |

Datos adicionales medidos: carga del modelo en unos 60 s, pesos de 104 GB en 16 shards, ocupación residente de aproximadamente 114 GB sobre 121,7 GB, y caché KV de 0,32 GB para 127.019 tokens. Solo se midió decodificación de un único flujo; el rendimiento con batching no se ha medido.

## Requisitos de hardware

- VRAM/unified memory: aproximadamente 114 GB residentes sobre los 121,7 GB de una NVIDIA DGX Spark (GB10). No cabe en GPUs de consumo con 24 o 48 GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10) es el objetivo declarado y el único hardware con medidas publicadas. Cualquier GPU con al menos 115-120 GB de memoria (A100 80 GB no basta; H100 80 GB tampoco; se necesitarían H200 141 GB, B200 o configuraciones multi-GPU) podría en teoría alojarlo, pero no hay mediciones.
- GPU de consumo: no cabe en ninguna RTX 4090, 5090 ni similar por tamaño de memoria.
- Despliegue: exclusivamente exllamav3 ≥ 1.7.0. vLLM y SGLang no pueden leer el formato EXL3. El comando de referencia es `python -m exllamav3.examples.chat -m GLM-5.3-Flash-EXL3-2.6bpw -gs 115 -cs 262144`; sin el split explícito de GPU los módulos caen a CPU y la inferencia se ralentiza unas diez veces.
- Latencia y throughput: 15-19 tok/s de decodificación en un solo flujo, prefill de 665-970 tok/s y TTFT de 12,4 s a 8,2k tokens y 361 s a 261k tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| GLM-5.3-Flash-EXL3-2.66bpw (este) | 321,3B totales, 8 expertos activos | 262.144 | EXL3 2,66 bpw | MIT | DGX Spark GB10, ~114 GB |
| zai-org/GLM-5.3-Flash (base) | 321,3B totales, 8 expertos activos | 262.144 | FP8 | MIT | No disponible |
| Alternativas de mismo tamaño en EXL3 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay KLD, ni benchmarks, ni comparación con el FP8 de origen. La afirmación de calidad se basa en pruebas de humo con respuestas coherentes; no debe asumirse que la cuantización sea casi sin pérdida.
- Solo decodificación de un único flujo: el rendimiento con batching no se ha medido, lo que impide planificar despliegues multiusuario con cifras fiables.
- Dependencia de software muy específica: exllamav3 ≥ 1.7.0, formato de fichero versión 1.7.0, torch 2.14.1+cu130 y sm_121. vLLM y SGLang no son compatibles.
- Errores de integración documentados que cuestan horas: `tokenizer.encode()` es batched y `len(ids)` devuelve el tamaño del lote, no el número de tokens; la plantilla de chat necesita `jinja2.ext.loopcontrols`; el modo thinking emite etiquetas think que hay que separar; y sin `-cs 262144` la caché por defecto es mucho menor que la ventana real.
- Riesgo de alucinación: no cuantificado en la información disponible, pero al no haber evaluación no puede descartarse que la cuantización a 2,66 bpw degrade la fidelidad factual.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Sesgos: no documentados en la información proporcionada.
- Licencia MIT heredada del modelo base, lo que permite uso comercial sin restricciones adicionales conocidas, aunque conviene verificar los términos del modelo original por si el autor upstream añadiese condiciones no reflejadas aquí.
- Cuantizador independiente: Dank AI no tiene relación con Z.ai; los problemas deben reportarse en la pestaña Community del repositorio, no al autor original.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/dank02/GLM-5.3-Flash-EXL3-2.66bpw-DankAI
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de recetas y JSON de medidas: https://github.com/dank0296/spark-quant-lab
- Perfil del autor en X: https://x.com/dank0296
