# Harsha001/Sage-A1.5-ROCmFPX

## Resumen

Sage-A1.5-ROCmFPX es una colección de cuantizaciones GGUF de baja precisión del modelo InternScience/Sage-A1.5, un modelo de mezcla de expertos (MoE) de aproximadamente 35.500 millones de parámetros desarrollado por Shanghai AI Laboratory y orientado a tareas agénticas. La cuantización la ha realizado el usuario Harsha001 empleando los tipos de peso ROCmFPX, un fork de llama.cpp con formatos de baja precisión diseñados específicamente para GPUs AMD (Vulkan y HIP/ROCm), con especial atención a Strix Halo (gfx1151).

El interés de esta publicación radica en que permite ejecutar un modelo MoE de 35B en hardware AMD con requisitos de memoria muy reducidos: la variante recomendada Q4_0_ROCMFP4_STRIX ocupa 19,1 GB, frente a los 72 GB del modelo BF16 original, con una pérdida de calidad medida y documentada (perplejidad 6,4536 frente a 6,2751; KLD 0,0537; 88,81 % de coincidencia en el siguiente token). Es, por tanto, una opción práctica para desplegar modelos agénticos grandes en equipos con memoria unificada o GPUs de consumo AMD.

No obstante, conviene señalar que estos archivos solo cargan en una compilación ROCmFPX de llama.cpp, no son compatibles con llama.cpp estándar, LM Studio ni Ollama, y el propio autor indica que no se han probado todavía en hardware AMD real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), según etiquetas del repositorio; arquitectura interna no detallada |
| Parámetros totales | 35.505.251.456 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0_ROCMFPX, Q6_0_ROCMFPX (listado como Q6_K_ROCMFPX), Q4_0_ROCMFP4_STRIX, Q4_0_ROCMFP4_FAST, Q2_0_ROCMFPX; proyector de visión en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tipos ROCmFPX, requieren fork de llama.cpp) |
| Tamaño del repositorio | 116,5 GB |
| Modelo base | InternScience/Sage-A1.5 |
| Librería | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es InternScience/Sage-A1.5, descrito por el autor de la cuantización como un modelo de mezcla de expertos de 35B parámetros para uso agéntico procedente de Shanghai AI Laboratory. No se proporcionan detalles sobre el número de expertos, los parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación arquitectónica concreta más allá de la propia naturaleza MoE.

El proceso de cuantización sí está documentado con detalle: conversión del checkpoint a GGUF en BF16 mediante `convert_hf_to_gguf.py` (y del proyector de visión en F16 con `--mmproj`), cálculo de una matriz de importancia (imatrix) sobre el modelo BF16 en GPU usando el texto de calibración `calibration_datav3` en fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando el fork ROCmFPX (commit `fb08d7c` fusionado sobre llama.cpp upstream). La evaluación de calidad se realizó expandiendo cada cuantización de vuelta a F16 y midiendo perplejidad, KLD y coincidencia del siguiente token frente al BF16 de referencia sobre WikiText-2 (40 fragmentos de 512 tokens). El autor advierte de que los kernels CUDA del fork para estos tipos no son correctos en NVIDIA, por lo que la evaluación se hizo con kernels F16 estándar, y que los resultados en GPU AMD pueden diferir ligeramente por el orden de las operaciones en coma flotante.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Orientación agéntica declarada en las etiquetas (`agentic`), aunque no se detallan capacidades concretas de tool calling ni de razonamiento multi-paso.
- Soporte de visión mediante el proyector `mmproj-Sage-A1.5-F16.gguf`, convertido pero no probado según el autor.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del Hub).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un modelo MoE de 35B en equipos con GPU AMD y memoria limitada: la variante Q4_0_ROCMFP4_STRIX (19,1 GB) permite cargar el modelo completo en GPUs con 24 GB de VRAM o en sistemas Strix Halo con memoria unificada, manteniendo una fidelidad razonable respecto al BF16 (KLD 0,0537).
- Servidor de inferencia para aplicaciones conversacionales: el formato GGUF y la compatibilidad con `llama-server` permiten exponer una API HTTP local con plantilla Jinja (`--jinja`), adecuada para prototipos de asistentes conversacionales.
- Flujos agénticos en entornos de desarrollo: la etiqueta `agentic` del modelo base sugiere su uso en pipelines de agentes; la cuantización de 4 bits reduce el coste de memoria para mantener el modelo residente mientras se orquestan llamadas a herramientas.
- Evaluación y experimentación con cuantizaciones de baja precisión: el repositorio publica métricas de perplejidad, KLD y coincidencia del siguiente token para cada variante, lo que lo convierte en un material útil para estudiar el impacto de la cuantización en modelos MoE.
- Procesamiento de documentos con componente visual: el proyector de visión F16 (0,9 GB) habilita, una vez validado, casos de pregunta-respuesta sobre imágenes o capturas, aunque el autor indica que no está probado.
- Investigación sobre formatos ROCmFPX: los archivos sirven como referencia para desarrolladores que quieran validar el fork de llama.cpp en hardware AMD, comparando las métricas publicadas con mediciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica métricas de calidad de cuantización frente al modelo BF16 de referencia (perplejidad 6,2751 en WikiText-2, 40 fragmentos de 512 tokens):

| Archivo | Tamaño | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| Sage-A1.5-Q8_0_ROCMFPX.gguf | 36,7 GB | 6,2945 | 0,0107 | 95,62 % |
| Sage-A1.5-Q6_K_ROCMFPX.gguf | 29,4 GB | 6,2826 | 0,0115 | 95,05 % |
| Sage-A1.5-Q4_0_ROCMFP4_STRIX.gguf | 19,1 GB | 6,4536 | 0,0537 | 88,81 % |
| Sage-A1.5-Q4_0_ROCMFP4_FAST.gguf | 19,0 GB | 6,4873 | 0,0543 | 89,19 % |
| Sage-A1.5-Q2_0_ROCMFPX.gguf | 11,4 GB | 10,4152 | 0,5274 | 70,22 % |
| mmproj-Sage-A1.5-F16.gguf | 0,9 GB | no disponible | no disponible | no disponible |

La variante Q3_0_ROCMFPX (19,8 GB, PPL 6,6816, KLD 0,0741, same top 87,80 %) no se publica porque es más grande y está más lejos del BF16 que la Q4_0_ROCMFP4_STRIX. El autor también advierte de que el archivo de 8 bits no está tan cerca del BF16 como un Q8_0 estándar, porque las escalas de bloque de ROCmFPX tienen un paso mínimo fijo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB para las variantes de 4 bits, 29,4 GB para la de 6 bits, 36,7 GB para la de 8 bits y 11,4 GB para la de 2 bits, más overhead de contexto y del proyector de visión (0,9 GB).
- GPU recomendadas: AMD con soporte ROCm/HIP o Vulkan; el autor menciona explícitamente Strix Halo (gfx1151) y RX 7900 (gfx1100) como objetivos de compilación.
- Cabe en GPU de consumo: sí, la variante Q4_0_ROCMFP4_STRIX (19,1 GB) entra en GPUs AMD de 24 GB y en sistemas Strix Halo con memoria unificada de 128 GB; la de 2 bits (11,4 GB) es apta para GPUs de 12-16 GB.
- Opciones de despliegue: exclusivamente una compilación ROCmFPX de llama.cpp (`-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151`), ejecutando `llama-server -m <archivo> -ngl 999 -fa on --jinja`. No compatible con llama.cpp estándar, LM Studio ni Ollama.
- Latencia y throughput: no disponible. El autor indica que los archivos no se han probado en hardware AMD, por lo que no hay mediciones de rendimiento reales.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea). Se conocen únicamente referencias internas del propio repositorio:

| Alternativa | Relación | Datos disponibles |
|---|---|---|
| InternScience/Sage-A1.5 (BF16) | Modelo base sin cuantizar | 72 GB, PPL 6,2751, licencia Apache-2.0 |
| Sage-A1.5-Q8_0_ROCMFPX | Cuantización de 8 bits del mismo modelo | 36,7 GB, KLD 0,0107, same top 95,62 % |
| Sage-A1.5-Q2_0_ROCMFPX | Cuantización de 2 bits del mismo modelo | 11,4 GB, PPL 10,4152, KLD 0,5274 |

No se han encontrado comparaciones publicadas frente a otros modelos MoE de tamaño similar en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo cargan en una compilación ROCmFPX de llama.cpp; llama.cpp estándar, LM Studio y Ollama no reconocen estos tipos de peso.
- Sin validación en hardware AMD: el autor declara explícitamente que los archivos no se han probado todavía en GPUs AMD, y que los kernels CUDA del fork no son correctos en NVIDIA.
- Calidad de la cuantización de 8 bits: debido al paso mínimo fijo de las escalas de bloque de ROCmFPX, el archivo Q8_0 no está tan cerca del BF16 como un Q8_0 estándar.
- Pérdida de calidad en 2 bits: la variante Q2_0_ROCMFPX presenta un deterioro claro (PPL 10,4152 frente a 6,2751; same top 70,22 %), por lo que no es recomendable para producción.
- Proyector de visión no probado: el archivo mmproj está convertido pero no validado.
- Sesgos conocidos, riesgo de alucinación y limitaciones de idioma: no disponible; no se documentan en la información proporcionada.
- Licencia: Apache-2.0, la misma que el modelo base, lo que permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- No es una publicación oficial de InternScience; el crédito del modelo corresponde a sus autores.
- El repositorio incluye una referencia a otro modelo del mismo autor (DeepSeek-V4.1-Flash-1214 para Strix Halo) que no está probado; no forma parte de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Sage-A1.5-ROCmFPX
- Modelo base: https://huggingface.co/InternScience/Sage-A1.5
- Fork ROCmFPX (charlie12345): https://github.com/charlie12345/ROCmFPX
- Fork ROCmFPX usado para la cuantización (HarshaVardhan3002): https://github.com/HarshaVardhan3002/ROCmFPX
- Issue sobre las escalas de bloque en 8 bits: https://github.com/charlie12345/ROCmFPX/issues/118
- Modelo adicional mencionado en la model card: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
