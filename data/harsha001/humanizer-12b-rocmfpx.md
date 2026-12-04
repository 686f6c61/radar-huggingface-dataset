# Harsha001/humanizer-12b-ROCmFPX

## Resumen

humanizer-12b-ROCmFPX es una recuantización en formato ROCmFPX del modelo jialinyyzz/humanizer v2, un fine-tune de Gemma 4 12B especializado en reescribir borradores generados por IA en inglés y chino para que suenen a escritura humana, preservando de forma estricta cifras, fechas, nombres y citas. El modelo original lo desarrolla el usuario jialinyyzz, mientras que esta variante la publica Harsha001 con el objetivo de ofrecer pesos de baja precisión optimizados para GPUs AMD mediante un fork de llama.cpp llamado ROCmFPX que añade tipos de peso de baja precisión para Vulkan y HIP/ROCm.

El modelo cuenta con 11.907.350.904 parámetros (aproximadamente 12B) y está pensado como herramienta de posprocesado de texto, no como un asistente conversacional: según la model card, el modelo hace completado de texto y no chat, y requiere un formato de prompt específico con la instrucción, una línea en blanco, el borrador y el sufijo `### Rewritten:`. Los idiomas soportados son inglés y chino, y la licencia es Apache 2.0.

La relevancia de esta ficha radica en dos factores: por un lado, documenta una tarea concreta y poco cubierta como es la humanización de texto con preservación de hechos; por otro, ilustra el ecosistema emergente de cuantizaciones específicas para hardware AMD (Strix Halo, gfx1151, RX 7900 con gfx1100), un terreno donde las herramientas estándar como llama.cpp, LM Studio u Ollama no cargan estos ficheros sin el fork correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Gemma 4 12B); detalles internos de atención no disponibles |
| Parametros totales | 11.907.350.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (12.3 GB), Q6_K_ROCMFPX con pesos Q6_0_ROCMFPX (9.8 GB), Q4_0_ROCMFP4_STRIX (6.7 GB), Q4_0_ROCMFP4_FAST (6.3 GB) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (variantes ROCmFPX con escalas por tensor) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only derivado de Gemma 4 12B, según indica la model card del autor del modelo base. No se dispone de información detallada sobre el número de capas, dimensión oculta, mecanismo de atención ni composición exacta del dataset de entrenamiento en la información proporcionada. El modelo base jialinyyzz/humanizer es un fine-tune orientado a una tarea de reescritura con restricciones de fidelidad factual (conservar cifras, fechas, nombres y citas), y la model card menciona que los autores publicaron ficheros con entrenamiento consciente de cuantización en 2, 3 y 4 bits.

La innovación técnica principal de esta variante es el esquema de escalas por tensor de ROCmFPX. ROCmFPX almacena una escala por bloque de pesos como float de 8 bits (UE4M3) con paso mínimo 2^-10; dado que los pesos de este modelo son pequeños (el valor máximo típico en un bloque de 32 está entre 0,02 y 0,04), una cuantización ROCmFPX plana hace que casi todos los bloques queden atrapados en la escala mínima y la precisión efectiva caiga al nivel de 6 bits. La solución aplicada multiplica cada matriz de pesos por una potencia de dos (2^7 a 2^10) antes de cuantizar y guarda la inversa como `<nombre>.scale`, que el fork vuelve a multiplicar tras el producto matricial. La matriz de embedding y salida compartida no admite esa escala, por lo que usa un tipo estándar de llama.cpp: Q8_0 en el fichero de 8 bits, Q6_K en el de 6 bits y en STRIX, y ROCmFP4 en FAST. El impacto medido es notable: la KL frente a BF16 baja de 0,0112 a 0,00024 en 8 bits, de 0,0080 a 0,0023 en 6 bits, de 0,053 a 0,040 en STRIX y de 0,064 a 0,047 en FAST.

El proceso de creación consistió en partir del GGUF BF16 de los autores (verificado por sha256), generar una importance matrix con el texto de calibración general `calibration_datav3` en fragmentos de 512 tokens, y ejecutar `llama-quantize --imatrix` con `LLAMA_ROCMFPX_TENSOR_SCALE=1` usando el fork HarshaVardhan3002/ROCmFPX. El tokenizador, la plantilla de chat y los valores de muestreo por defecto se conservan sin cambios respecto al GGUF original.

## Capacidades

- Reescritura de texto: transforma borradores escritos por IA en inglés y chino para que lean como escritura humana.
- Preservación de hechos: mantiene cifras, fechas, nombres propios, años, importes y citas textuales; la model card reporta una prueba con cinco hechos (fecha, recuento, nombre, año e importe) superada por todos los ficheros con decodificación greedy en CPU.
- Completado de texto: el modelo no opera en modo chat; requiere el formato de prompt con instrucción, línea en blanco, borrador y el sufijo `### Rewritten:`.
- Generación de texto bilingüe inglés-chino.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking en la información disponible.
- No se documentan capacidades de código o matemáticas más allá de la preservación de cifras en el texto reescrito.

## Casos de uso

- Posprocesado de contenido editorial generado por IA: integrar el modelo al final de un pipeline de generación para reescribir borradores antes de publicar, manteniendo intactos los datos verificables (fechas, cifras, nombres) gracias a su comportamiento de preservación factual.
- Localización de marketing en inglés y chino: reescribir textos promocionales traducidos automáticamente para eliminar el tono artificial, con la ventaja de que los importes y nombres de producto no se alteran.
- Reescritura de correos y comunicaciones internas: pasar borradores generados por asistentes a una versión con tono más natural antes de enviarlos, usando el modelo en modo completado con el prompt estructurado.
- Humanización de artículos para SEO: procesar textos largos en fragmentos y aplicar la reescritura para reducir la detección de contenido generado por IA, conservando estadísticas y citas del original.
- Despliegue en estaciones de trabajo AMD: ejecutar el modelo en GPUs AMD con el fork ROCmFPX (Vulkan o HIP/ROCm), por ejemplo en equipos con Strix Halo (gfx1151) o RX 7900 (gfx1100), usando el fichero Q4_0_ROCMFP4_STRIX de 6,7 GB para ajustarse a la VRAM disponible.
- Evaluación de cuantizaciones de baja precisión: usar los cuatro ficheros con sus métricas KL y de coincidencia de token superior para estudiar el compromiso entre tamaño, velocidad y fidelidad en hardware AMD.
- Prototipado de herramientas de escritura: incorporar el modelo en un editor o servicio de reescritura que reciba un borrador y devuelva la versión humanizada, con la salvedad de que el modelo no es conversacional y requiere el formato de prompt exacto.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas estándar (MMLU, HumanEval, GSM8K, etc.). Sí aporta métricas de fidelidad de cuantización medidas con `llama-perplexity --kl-divergence` frente al BF16 de los autores, sobre 40 fragmentos de 512 tokens de wikitext-2 en inglés, tras expandir cada fichero a F16:

| Fichero | Tamano | KL a BF16 | Mismo token superior |
|---|---:|---:|---:|
| Q8_0_ROCMFPX | 12,3 GB | 0,00024 | 99,3% |
| Q6_K_ROCMFPX (pesos Q6_0_ROCMFPX) | 9,8 GB | 0,0023 | 97,8% |
| Q4_0_ROCMFP4_STRIX | 6,7 GB | 0,040 | 91,9% |
| Q4_0_ROCMFP4_FAST | 6,3 GB | 0,047 | 90,8% |

Comparación con los ficheros estándar de llama.cpp del mismo modelo, medidos de la misma forma:

| Fichero estándar | Tamano | KL a BF16 | Mismo token superior |
|---|---:|---:|---:|
| Q8_0 | 12,7 GB | 0,00064 | 98,8% |
| Q6_K | 10,0 GB | 0,0026 | 97,8% |
| Q4_K_M | 7,4 GB | 0,0186 | 94,1% |

Según el autor, el fichero de 8 bits ROCmFPX es más fiel que un Q8_0 estándar y el de 6 bits iguala a un Q6_K, ambos algo más pequeños; en 4 bits, un Q4_K_M estándar (o el Q4_K_M consciente de cuantización de los autores) se mantiene más cerca del modelo completo que los ficheros ROCmFP4, que priorizan velocidad en GPUs AMD. No se publican datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 12,3 GB para el fichero Q8_0_ROCMFPX, 9,8 GB para el Q6_K_ROCMFPX, 6,7 GB para Q4_0_ROCMFP4_STRIX y 6,3 GB para Q4_0_ROCMFP4_FAST, más el espacio de contexto y de caché KV.
- GPU recomendadas: GPUs AMD con soporte ROCm o Vulkan; la model card menciona Strix Halo (gfx1151) y RX 7900 (gfx1100) como objetivos de compilación. No se documentan requisitos para NVIDIA ni Apple Silicon.
- Cabida en GPU de consumo: los ficheros de 4 bits (6,3-6,7 GB) podrían caber en GPUs de consumo con 8 GB o más de VRAM, y el de 6 bits en GPUs de 12 GB o más; el de 8 bits requiere al menos 12,3 GB solo para pesos. No se aportan pruebas de funcionamiento en hardware concreto.
- Opciones de despliegue: exclusivamente el fork HarshaVardhan3002/ROCmFPX compilado a partir del 23 de octubre de 2026 o posterior, con `-DGGML_VULKAN=ON` o `-DGGML_HIP=ON -DAMDGPU_TARGETS=gfx1151` (o gfx1100). llama.cpp estándar, LM Studio, Ollama y otras builds de ROCmFPX pueden no cargar estos ficheros.
- Latencia y throughput: no disponibles. La model card advierte además que estos ficheros no se han probado todavía en hardware AMD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| humanizer-12b-ROCmFPX (esta ficha) | 11,9B | no disponible | Reescritura humanizadora en y zh, cuantizado para AMD | Apache 2.0 | GGUF ROCmFPX |
| jialinyyzz/humanizer (base) | 11,9B | no disponible | Reescritura humanizadora en y zh | Apache 2.0 | BF16 y GGUF estándar |
| jialinyyzz/humanizer-GGUF | 11,9B | no disponible | Igual, con cuantizaciones conscientes de cuantización en 2, 3 y 4 bits | Apache 2.0 | GGUF estándar (llama.cpp) |

No se dispone de información sobre otros modelos comparables de la misma categoría (humanización de texto) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- No es un modelo conversacional: la model card indica explícitamente que hace completado de texto y no chat; usarlo fuera del formato de prompt documentado (instrucción, línea en blanco, borrador, `### Rewritten:`) puede producir resultados incorrectos.
- Dependencia de un fork no oficial: los ficheros requieren HarshaVardhan3002/ROCmFPX compilado desde el 23 de octubre de 2026; llama.cpp estándar, LM Studio y Ollama pueden no cargarlos.
- Sin probar en hardware AMD: la model card advierte que estos ficheros no se han probado todavía en GPUs AMD, por lo que el rendimiento real y la estabilidad en producción están sin verificar.
- Fidelidad en 4 bits: los ficheros ROCmFP4 son menos fieles al BF16 (KL 0,040-0,047) que un Q4_K_M estándar (KL 0,0186); para máxima calidad deben usarse el 8 o el 6 bits.
- Limitación de idioma: solo inglés y chino; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación: aunque el modelo está diseñado para preservar hechos, no se publican métricas de fidelidad factual más allá de la prueba de cinco hechos con decodificación greedy; en producción conviene validar los datos críticos.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones del modelo original y de Gemma 4 12B, que no se detallan en la información proporcionada.
- El repositorio no es una release oficial de humanizer; el crédito del modelo corresponde a sus autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/humanizer-12b-ROCmFPX
- Modelo base: https://huggingface.co/jialinyyzz/humanizer
- GGUF oficiales de los autores: https://huggingface.co/jialinyyzz/humanizer-GGUF
- Fork ROCmFPX usado: https://github.com/HarshaVardhan3002/ROCmFPX
- Repositorio ROCmFPX referenciado en la model card: https://github.com/charlie12345/ROCmFPX
