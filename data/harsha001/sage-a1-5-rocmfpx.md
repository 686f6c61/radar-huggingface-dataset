# Harsha001/Sage-A1.5-ROCmFPX

## Resumen

Sage-A1.5-ROCmFPX es una cuantización del modelo Sage-A1.5, un modelo de mezcla de expertos (MoE) de 35.500 millones de parámetros desarrollado por Shanghai AI Laboratory (InternScience) y orientado a tareas agénticas. Esta versión concreta la publica el usuario Harsha001 y convierte los pesos originales a los formatos ROCmFPX, un fork de llama.cpp con tipos de peso de bajo bit optimizados para GPUs AMD mediante Vulkan y HIP/ROCm. El objetivo es hacer viable la inferencia del modelo en hardware AMD, en particular en APUs Strix Halo (gfx1151).

La relevancia de esta ficha es doble: por un lado documenta un modelo agéntico de 35B con arquitectura MoE; por otro, expone el estado de una técnica de cuantización experimental (ROCmFPX) cuyos ficheros solo cargan en una compilación específica de llama.cpp y que, según el propio autor, no se han probado todavía en hardware AMD real. Es, por tanto, material para evaluación temprana, no para producción sin validación previa.

El repositorio ocupa 116,5 GB e incluye varias recetas de cuantización (de 8 a 2 bits), un proyector de visión en F16 y métricas de calidad medidas contra el modelo BF16 de referencia (72 GB, perplejidad 6,2751 en WikiText-2). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, según etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (publicado como Q6_K_ROCMFPX), Q4_0_ROCMFP4_STRIX, Q4_0_ROCMFP4_FAST, Q2_0_ROCMFPX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX, requieren fork de llama.cpp); proyector de visión mmproj en F16 |

## Arquitectura y entrenamiento

El modelo base Sage-A1.5 emplea una arquitectura de mezcla de expertos con 35,5B parámetros totales, según los metadatos del repositorio. No se dispone en la información proporcionada de datos sobre el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO. Las etiquetas del repositorio lo clasifican como "agentic" y "conversational", lo que sugiere un ajuste orientado a uso conversacional y a tareas multi-paso con herramientas.

La innovación técnica de esta publicación no está en el modelo sino en la cuantización. El proceso fue: conversión a GGUF BF16 con `convert_hf_to_gguf.py`, generación de una matriz de importancia (imatrix) sobre el modelo BF16 en GPU con textos de calibración generales (`calibration_datav3`) en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando el fork ROCmFPX (commit `fb08d7c` sobre llama.cpp upstream). La validación de calidad se hizo expandiendo cada cuantización a F16 y evaluándola con kernels F16 estándar en una GPU NVIDIA, porque los kernels CUDA del fork para estos tipos no son correctos en NVIDIA. Como control, el método dio KLD 0,0050 para un modelo de 9B en Q8_0_ROCMFPX frente a 0,0054 del backend CPU.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational` del repositorio.
- Razonamiento agéntico y ejecución de tareas multi-paso, según la etiqueta `agentic`; no se detallan mecanismos concretos de planificación.
- Soporte de visión a través del proyector `mmproj-Sage-A1.5-F16.gguf`, convertido pero no probado según el autor.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integración con servidores compatibles con la API de llama.cpp.

## Casos de uso

- Evaluación de cuantizaciones de bajo bit en AMD: usar los ficheros Q4 y Q6 para medir perplejidad y KLD reales en una APU Strix Halo o una RX 7900 y comparar con las cifras publicadas (PPL 6,4536 y KLD 0,0537 para Q4_0_ROCMFP4_STRIX).
- Despliegue local de un modelo de 35B en hardware de consumo: el fichero Q4 de 19,1 GB permite cargar un MoE de 35B en equipos con 24-32 GB de memoria unificada o VRAM, algo inviable con el BF16 de 72 GB.
- Agentes autónomos en local: la orientación agéntica del modelo base encaja con flujos de trabajo que requieren varias llamadas encadenadas, siempre que se valide el soporte de tool calling en el fork.
- Prototipado de pipelines con entrada visual: el proyector mmproj F16 permite experimentar con tareas imagen-texto, aunque el autor advierte que no está probado.
- Investigación en formatos de cuantización: el repositorio sirve como banco de pruebas para comparar recetas ROCmFP4 (una escala por bloque, orientada a velocidad) frente a ROCmFPX (más fiel al BF16).
- Sustitución de modelos propietarios en entornos con requisitos de licencia permisiva: Apache-2.0 permite uso comercial, aunque la madurez del ecosistema ROCmFPX limita el despliegue en producción.

## Benchmarks y rendimiento

Las únicas métricas publicadas son de calidad de cuantización frente al BF16 de referencia, medidas en WikiText-2 (40 fragmentos de 512 tokens).

| Fichero | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| BF16 (referencia) | 72 GB | 6,2751 | 0 | 100% |
| Q8_0_ROCMFPX | 36,7 GB | 6,2945 | 0,0107 | 95,62% |
| Q6_0_ROCMFPX (Q6_K_ROCMFPX) | 29,4 GB | 6,2826 | 0,0115 | 95,05% |
| Q4_0_ROCMFP4_STRIX | 19,1 GB | 6,4536 | 0,0537 | 88,81% |
| Q4_0_ROCMFP4_FAST | 19,0 GB | 6,4873 | 0,0543 | 89,19% |
| Q2_0_ROCMFPX | 11,4 GB | 10,4152 | 0,5274 | 70,22% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 36,7 GB para Q8, 29,4 GB para Q6, 19,1 GB para Q4 y 11,4 GB para Q2, más overhead de contexto y del proyector de visión (0,9 GB) si se usa.
- GPUs objetivo: AMD con soporte Vulkan o HIP/ROCm; el autor menciona explícitamente Strix Halo (gfx1151) y RX 7900 (gfx1100). No hay requisitos publicados para NVIDIA más allá del método de validación.
- Cabe en GPU de consumo: el fichero Q4 (19,1 GB) es viable en APUs con memoria unificada de 32 GB o en GPUs de 24 GB, siempre que se use el fork ROCmFPX.
- Opciones de despliegue: exclusivamente compilaciones ROCmFPX de llama.cpp (`llama-server` con `-ngl 999 -fa on --jinja`). llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos.
- Latencia y throughput: no disponibles. El autor no ha probado los ficheros en hardware AMD, por lo que no hay cifras de rendimiento reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sage-A1.5-ROCmFPX (esta ficha) | 35,5B MoE | no disponible | GGUF ROCmFPX | Apache-2.0 | Solo fork ROCmFPX; sin probar en AMD |
| Sage-A1.5 (base) | 35,5B MoE | no disponible | safetensors BF16 | Apache-2.0 | Referencia oficial, 72 GB |
| Cuantizaciones GGUF estándar de Sage-A1.5 | 35,5B MoE | no disponible | GGUF estándar | Apache-2.0 | No verificadas en la información disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Los ficheros solo cargan en una compilación ROCmFPX de llama.cpp; no funcionan en llama.cpp estándar, LM Studio ni Ollama.
- El autor indica explícitamente que los ficheros no se han probado en hardware AMD, por lo que el comportamiento real en Strix Halo o RX 7900 es desconocido.
- El fichero de 8 bits no es tan fiel al BF16 como un Q8_0 estándar: las escalas de bloque ROCmFPX tienen un paso mínimo fijo y los bloques de pesos pequeños conservan menos de 8 bits (issue ROCmFPX#118).
- El fichero de 2 bits presenta una pérdida de calidad clara (PPL 10,4152 frente a 6,2751; same top 70,22%) y no debería usarse en tareas sensibles.
- El proyector de visión está convertido pero no probado; las capacidades multimodales no están validadas.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo base.
- Aunque la licencia Apache-2.0 permite uso comercial, la inmadurez del ecosistema ROCmFPX y la falta de validación en hardware real desaconsejan su uso en producción sin pruebas propias.
- El repositorio no es una release oficial de InternScience; la autoría del modelo corresponde a Shanghai AI Laboratory.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Sage-A1.5-ROCmFPX
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5
- Fork ROCmFPX usado: https://github.com/HarshaVardhan3002/ROCmFPX
- Proyecto ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Issue sobre precisión del 8 bits: https://github.com/charlie12345/ROCmFPX/issues/118
