# Harsha001/flint-ROCmFPX

## Resumen

Flint ROCmFPX es una cuantización del modelo RecursiveSI/flint, un modelo de mezcla de expertos (MoE) de 39.800 millones de parámetros totales y aproximadamente 2.500 millones de parámetros activos por token, desarrollado por Recursive y orientado a agentes de programación. Esta versión, publicada por Harsha001, convierte los pesos originales a formato GGUF empleando los tipos de bajo bit del fork ROCmFPX de llama.cpp, diseñados específicamente para GPUs AMD (Vulkan y HIP/ROCm), con especial atención al hardware Strix Halo.

La relevancia de esta ficha reside en su enfoque de cuantización: el autor mide la degradación frente al modelo BF16 con perplejidad y divergencia KL sobre WikiText-2, y demuestra que una receta selectiva —expertos enrutados a 4 bits y el resto de componentes a 8 bits— supera a un Q4_K_M estándar de llama.cpp en fidelidad y en tamaño. El archivo recomendado, Q4_0_ROCMFP4_Q8ATTN, ocupa 23,3 GB y obtiene una KLD de 0,1777 frente a 0,2449 del Q4_K_M convencional.

Conviene subrayar que estos archivos requieren un build concreto del fork ROCmFPX (commit b130d4995 o posterior) y que, según la model card, no se han probado todavía en hardware AMD real. No es una release oficial de Recursive.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 256 expertos pequeños por capa |
| Parametros totales | 39.785.323.896 (~39,8B) |
| Parametros activos | ~2,5B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0_ROCMFPX, Q6_0_ROCMFPX (etiquetado Q6_K), Q4_0_ROCMFP4_Q8ATTN, Q4_0_ROCMFP4_FAST_Q8ATTN; también Q3_0_ROCMFPX (no publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX, commit b130d4995 o posterior) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: cada capa contiene 256 expertos pequeños que concentran aproximadamente el 95% de los pesos. El resto de componentes —atención, experto compartido, dos capas densas iniciales y capa de salida— suma unos 2.000 millones de parámetros. Esta distribución es la que motiva la receta de cuantización selectiva: mantener la atención y las capas no expertas en 8 bits y reducir solo los expertos enrutados a 4 bits.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO. Sí se documenta el proceso de cuantización: conversión a GGUF BF16, generación de una importance matrix sobre calibration_datav3 con fragmentos de 512 tokens, y cuantización con `llama-quantize --imatrix` usando la variable `LLAMA_ROCMFPX_TENSOR_SCALE=1`, que introduce un factor de escala por tensor (potencia de dos) para compensar la pérdida de precisión de los bloques de Flint, cuyos pesos son unas 20 veces más pequeños que los habituales. La evaluación de calidad se realizó expandiendo cada cuantización a F16 y midiendo con kernels estándar en una GPU NVIDIA.

## Capacidades

- Generación de texto conversacional (etiqueta conversational en el repo).
- Programación y asistencia a agentes de código, según la orientación declarada del modelo base.
- Razonamiento agéntico multi-paso (etiqueta agentic).
- Integración con endpoints compatibles (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponible.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia a agentes de programación en local: el modelo base está orientado a tareas de código y agentes, y la cuantización de 23,3 GB permite ejecutarlo en estaciones de trabajo con GPUs AMD de gama alta, sin depender de APIs externas.
- Autocompletado y generación de código en IDE sobre hardware Strix Halo: los formatos ROCmFPX están pensados para iGPUs y APUs AMD, lo que habilita asistentes de código en equipos compactos con memoria unificada.
- Pipelines de revisión de código automatizada: con solo ~2,5B parámetros activos por token, el coste de inferencia por petición es bajo comparado con un modelo denso de tamaño similar, adecuado para procesar lotes de pull requests.
- Prototipado de agentes multi-paso: la etiqueta agentic del modelo base sugiere uso en bucles de razonamiento y llamada a herramientas; conviene validar el soporte real de tool calling antes de producción.
- Evaluación de cuantizaciones de bajo bit en AMD: el repo sirve como referencia metodológica (PPL, KLD, same-top) para quien quiera reproducir la receta selectiva en otros MoE.
- Despliegue en entornos con memoria limitada: la variante FAST (22,1 GB) reduce tamaño a costa de algo de fidelidad (KLD 0,2071), útil cuando el presupuesto de VRAM es ajustado.
- Investigación sobre cuantización de MoE: los datos de KLD por configuración permiten estudiar qué componentes concentran la pérdida de calidad al bajar de bits.

## Benchmarks y rendimiento

Mediciones del autor sobre WikiText-2 test, 40 fragmentos de 512 tokens. Referencia BF16: perplejidad 19,1433 (primera ejecución) y 19,2141 (segunda ejecución, usada para las filas de 4 bits; el suelo de la métrica KLD es 0,0284 para el propio BF16).

| Archivo | Tamano | PPL | KLD | Same top |
|---|---:|---:|---:|---:|
| flint-Q8_0_ROCMFPX.gguf | 41,1 GB | 19,1675 | 0,0747 | 91,02% |
| flint-Q6_K_ROCMFPX.gguf | 32,9 GB | 19,7449 | 0,0917 | 89,63% |
| flint-Q4_0_ROCMFP4_Q8ATTN.gguf | 23,3 GB | 18,891 | 0,1777 | 84,96% |
| flint-Q4_0_ROCMFP4_FAST_Q8ATTN.gguf | 22,1 GB | 18,722 | 0,2071 | 84,23% |
| Q4_K_M estándar de llama.cpp (referencia) | 23 GB | 19,92 | 0,2449 | 82,94% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 41,1 GB para Q8_0; 32,9 GB para Q6_0; 23,3 GB para el 4-bit recomendado; 22,1 GB para el 4-bit FAST.
- GPUs recomendadas: el formato está orientado a AMD (ROCm/HIP y Vulkan), con mención explícita a Strix Halo. No hay recomendaciones concretas de modelos de GPU en la información disponible.
- GPU de consumo: los archivos de 4 bits (22-23 GB) podrían caber en GPUs con 24 GB de VRAM, pero no se confirma compatibilidad ni rendimiento en hardware de consumo.
- Despliegue: exclusivamente mediante el fork HarshaVardhan3002/ROCmFPX (commit b130d4995 o posterior). llama.cpp estándar, LM Studio, Ollama y otros builds ROCmFPX no cargan estos archivos porque contienen tensores .scale adicionales.
- Latencia y throughput: no disponibles. La model card advierte que los archivos no se han probado aún en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Flint ROCmFPX (esta ficha) | 39,8B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF ROCmFPX | Requiere fork específico; no probado en AMD |
| RecursiveSI/flint (base) | 39,8B totales / ~2,5B activos | no disponible | Apache 2.0 | safetensors | Modelo original en BF16 |
| Flint Q4_K_M estándar | 39,8B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF llama.cpp | KLD 0,2449, same top 82,94%, 23 GB |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los archivos no se han probado en hardware AMD; el rendimiento real en ROCm o Vulkan está sin verificar.
- Requieren un build concreto del fork ROCmFPX (b130d4995 o posterior); cualquier otro runtime fallará al cargar los tensores extra.
- No es una release oficial de Recursive; el crédito del modelo corresponde a sus autores.
- La cuantización introduce degradación medible: incluso el mejor archivo de 4 bits tiene KLD 0,1777 y acierta el mismo token que BF16 en el 84,96% de los casos.
- Los archivos de 4 bits originales (STRIX y FAST, KLD ~0,54) quedaron obsoletos y no deben usarse.
- Q2_0_ROCMFPX no funciona con este modelo; Q3_0_ROCMFPX tiene KLD 0,5523, muy por detrás de los 4 bits.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; aplican los del modelo base.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no oficial añade riesgo de mantenimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harsha001/flint-ROCmFPX
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Fork ROCmFPX (build requerido): https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX original: https://github.com/charlie12345/ROCmFPX
- Issue sobre pérdida de precisión en Flint: https://github.com/charlie12345/ROCmFPX/issues/118
