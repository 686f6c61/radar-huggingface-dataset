# kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF

## Resumen

KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF del modelo KAT-Coder-V2.5-Dev de Kwaipilot, un modelo de mezcla de expertos (MoE) de 35.505.251.456 parámetros totales con nombre de checkpoint 35B-A3B (35.000 millones totales, 3.000 millones activos). Lo mantiene el usuario kingjones777 y parte del checkpoint abliterado de jakeroxs (`KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF`), que a su vez deriva del modelo base original de Kwaipilot.

Lo relevante de este repositorio no es el modelo en sí, sino la cadena de cuantización: formatos ROCmFP4 y ROCmFPX de 4 y 6 bits por peso pensados específicamente para GPU AMD, con atención a las gamas RDNA 3, RDNA 3.5 y RDNA 4 (el objetivo principal es Strix Halo, gfx1151, Ryzen AI Max+ 395 con 128 GB). Además, todos los ficheros conservan un bloque incorporado de predicción multi-token (MTP) utilizable para decodificación especulativa, algo poco habitual en cuantizaciones GGUF de terceros. El repositorio publica mediciones reales en hardware Strix Halo (1713,1 tok/s de preprocesado de prompt y 84,7 tok/s de generación).

Está pensado para desarrolladores que quieren ejecutar un modelo de código de 35B con 3B activos en un único equipo AMD con memoria unificada, con licencia Apache 2.0 y la etiqueta "abliterated/uncensored" aplicada sobre el checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque MTP (multi-token prediction) incorporado; capas recurrentes mencionadas en los ficheros |
| Parametros totales | 35.505.251.456 (metadatos del Hub, checkpoint 35B) |
| Parametros activos | 3.000.000.000 aproximadamente (denominacion A3B) |
| Longitud de contexto | 131.072 tokens (valor de ejemplo en el comando de servicio del repositorio) |
| Tipos de cuantizacion | ROCmFP4 (4,25 y 4,5 bits por peso), ROCmFPX 6 bits (6,5 bits), ROCmFPX 8 bits (8,25 bits), Q6_K y Q8_0 para capas concretas; routers en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (5 ficheros, repositorio de 121,3 GB en total) |

Variantes publicadas:

| Fichero | Cuantizacion | Bits por peso (media) | Tamano |
|---|---|---:|---:|
| `...-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 4 bits | 4,32 | 19,19 GB |
| `...-MTPq8-Q4_0_ROCMFP4_STRIX_LEAN.gguf` | 4 bits | 4,42 | 19,63 GB |
| `...-Q4_0_ROCMFP4_COHERENT.gguf` | 4 bits | 4,58 | 20,32 GB |
| `...-Q6_0_ROCMFPX_LEAN.gguf` | 6 bits | 6,52 | 28,92 GB |
| `...-Q6_0_ROCMFPX_AGENT.gguf` | mixta 6 y 8 bits | 7,47 | 33,16 GB |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia KAT-Coder-V2.5-Dev de Kwaipilot, un MoE de 35B con aproximadamente 3B de parámetros activos por token. Los ficheros GGUF describen explícitamente la presencia de expertos enrutados, expertos compartidos, capas de atención y capas recurrentes, además de un bloque de borrador MTP situado en las diez tensiones `blk.40`. Los enrutadores permanecen en FP32 para no degradar la selección de expertos.

La aportación de este repositorio es exclusivamente de cuantización y no de entrenamiento. Los ficheros se generan con `llama-quantize --output-tensor-type q6_K` sobre un GGUF BF16 intermedio, sin imatrix (cuantización "unweighted"), y aplicando los formatos ROCmFP4 y ROCmFPX definidos por el proyecto Super ROC: ROCmFP4 usa 4,25 bits por peso con una escala por cada 32 pesos y 4,5 bits con dos escalas por cada 32 pesos. La cadena de cuantización llama a estos formatos "ROCmFPX" cuando usa 6 u 8 bits. En el fichero nuevo `-MTPq8-`, las diez tensiones de cálculo del bloque `blk.40` se sustituyeron por su versión Q8_0 procedente del fichero no abliterado, tras comprobar que esos pesos no habían sido modificados por la abliteración; las otras 743 tensiones son idénticas byte a byte.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El proceso de abliteración que elimina las direcciones de rechazo tampoco está documentado en este repositorio: es trabajo de jakeroxs y se hereda tal cual.

## Capacidades

- Generación de texto y código: el checkpoint de origen está orientado a tareas de programación (`code`) y el repositorio incluye mediciones específicas de generación de código.
- Decodificación especulativa mediante el bloque MTP incorporado en los propios GGUF, con decodificación de hasta 3 tokens de borrador (`-d 3`, `--min-draft-tokens 1`).
- Uso de herramientas (tool calling / function calling): el autor publica una prueba de 7/7 llamadas correctas con `tool_choice` en modo `required` y 7/7 en modo `auto`.
- Modo think conmutable: el comando de servicio permite `--think off`, es decir, la etiqueta think del modelo puede desactivarse.
- Ejecución dual HIP (ROCm) y Vulkan desde un mismo binario, seleccionando backend en tiempo de ejecución con un flag.
- Geometría de red cuantizada en 4, 6 y 8 bits con degradación controlada (perplejidad de 7,57917 en el fichero MTPq8 frente a 7,5845 en llama.cpp).
- Multilingüismo: no disponible (el Hub no declara idiomas).
- Capacidad de visión o audio: no disponible; la etiqueta de pipeline es únicamente `text-generation`.

## Casos de uso

- Autocompletado y generación de código en equipos AMD: el fichero LEAN de 19,19 GB cabe en la memoria unificada de un Ryzen AI Max+ 395 y con el borrador MTP activo alcanza 107,3 tok/s de media en seis prompts de código, suficiente para asistentes interactivos en local sin GPU dedicada.
- Servidor de código autoalojado para un equipo pequeño: el ejemplo del repositorio expone el modelo con `superroc serve` en `127.0.0.1:8080` y contexto de 131.072 tokens, útil para indexar repositorios grandes y generar parches con ventanas amplias.
- Agentes con tool calling: la prueba de 7/7 llamadas correctas en modos `required` y `auto` indica que el bloque MTP y la cuantización no degradan el formato de llamada a herramientas, lo que permite integrarlo en pipelines de agentes que consulten APIs o ejecuten herramientas locales.
- Despliegue en hardware con memoria justa: las variantes Q4 (19,19 a 20,32 GB) permiten ejecutar el modelo en una GPU con menos memoria que el modelo manteniendo capas en memoria de sistema, aceptando la penalización de velocidad documentada por el autor.
- Evaluación de cuantizaciones de bajo bit para AMD: el repositorio replica un mismo modelo en 4, 6 y 8 bits con perplejidad medida, lo que sirve a investigadores que comparan la pérdida de calidad de ROCmFP4 frente a ROCmFPX 6 y 8 bits en un mismo hardware.
- Ajuste fino posterior o destilación: el checkpoint es Apache 2.0 y el proceso de abliteración está aplicado, lo que permite usarlo como base para entrenar asistentes de código sin restricciones de rechazo del modelo original, siempre que se asuman las implicaciones legales y éticas del término "uncensored".
- Inferencia en Vulkan sin ROCm: al soportar el backend Vulkan en el mismo binario, se puede desplegar en GPUs AMD RDNA 3, 3.5 y 4 con drivers Vulkan estándar; el autor informa de una mejora del 6,5 % por MTP en Vulkan frente al 8,9 % en ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas mediciones publicadas son de rendimiento de inferencia y de perplejidad:

| Medicion | Resultado |
|---|---:|
| Procesado de prompt, 1566 tokens | 1713,1 tok/s |
| Generación tras ese prompt (hasta 256 tokens) | 84,7 tok/s |
| Generación de código, 6 prompts, hasta 256 tokens, media (rango) | 107,3 tok/s (102,4-111,0) |
| Tokens de borrador aceptados en esos prompts | 927/1367 |
| Llamadas a herramienta correctas, `required` / `auto` | 7/7 / 7/7 |
| Perplejidad, contexto 4096, fichero MTPq8 | 7,57917 (idéntica antes y después del injerto Q8_0); 7,5845 en llama.cpp con build ROCmFPX |
| Mejora por MTP | +6,5 % en Vulkan, +8,9 % en ROCm |

Las mediciones se tomaron en un AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, una petición cada vez, temperatura 0 y caché de prompt fría.

## Requisitos de hardware

- VRAM/memoria estimada: 19,19 GB para Q4 ROCmFP4 LEAN, 19,63 GB con borrador MTP en Q8_0, 20,32 GB para Q4 COHERENT, 28,92 GB para Q6 ROCmFPX LEAN y 33,16 GB para Q6/Q8 AGENT. Hay que sumar la caché KV para el contexto elegido; con 131.072 tokens el espacio adicional puede ser considerable.
- Hardware de referencia: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 128 GB de memoria unificada.
- Otras GPU AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201); el autor no publica velocidades para esas tarjetas.
- GPU consumer: las variantes de 19-20 GB pueden caber en tarjetas con 24 GB si la caché KV se mantiene moderada; si la GPU tiene menos memoria que el modelo, este reparte capas en memoria de sistema con pérdida de velocidad. No hay mediciones en RTX 4090, A100 ni H100 en la información disponible.
- Opciones de despliegue: el repositorio está pensado para Super ROC (`superroc serve`), con backend HIP o Vulkan seleccionable. El autor menciona además una lectura válida en llama.cpp con build ROCmFPX. Al ser GGUF, es plausible su uso en otros motores compatibles, pero no está verificado en esta información.
- Latencia y throughput: los valores medidos son los de la tabla anterior. El primer token en una petición de 1566 tokens domina el coste de preprocesado a 1713,1 tok/s; la generación sostenida ronda 85 tok/s en texto libre y 107 tok/s en código.
- Advertencia de carga: el autor indica que el build actual de Super ROC rechaza las versiones de los ficheros anteriores que llevan el bloque borrador en 4 bits, por lo que esos ficheros sirven sin drafting; el fichero `-MTPq8-` es el que activa el borrador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (KAT-Coder-V2.5-Dev abliterado ROCmFP4) | 35,5B totales / ~3B activos | 131.072 (ejemplo de servicio) | 107,3 tok/s en código en Strix Halo; perplejidad 7,57917 | apache-2.0 | GGUF en HF, ejecución con Super ROC |
| `jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF` | 35B / 3B activos | no disponible | no disponible | no disponible en esta fuente | GGUF en HF |
| `Kwaipilot/KAT-Coder-V2.5-Dev` (base) | 35B / 3B activos | no disponible | no disponible | no disponible en esta fuente | checkpoint base en HF |
| Otras cuantizaciones GGUF genéricas del mismo base | 35B / 3B activos | no disponible | no disponible | apache-2.0 (heredada) | no disponible |

No se dispone de datos de benchmarks del modelo base Kwaipilot ni de otros modelos comparables de código (Qwen-Coder, DeepSeek-Coder, etc.) en la información proporcionada, por lo que no se puede establecer una comparativa de calidad.

## Limitaciones y advertencias

- Es una cuantización de terceros, no oficial: el propio autor declara que el trabajo del modelo es de Kwaipilot y la abliteración de jakeroxs, y que el repositorio solo añade la escalera de cuantización, el build dual y las mediciones.
- El estado "abliterated/uncensored" implica que las direcciones de rechazo se han eliminado del checkpoint: el modelo puede generar contenido que el base rechazaría. Es responsabilidad del despliegue aplicar filtros y políticas de contenido.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad, truthfulQA ni tasas de alucinación. El único indicador de calidad publicado es la perplejidad (7,57917 a contexto 4096), que no mide corrección factual ni de código.
- Los ficheros están cuantizados sin imatrix, lo que puede degradar capas sensibles respecto a cuantizaciones calibradas; la perplejidad medida no garantiza ausencia de degradaciones en tareas específicas.
- Idiomas soportados: no disponible. No se puede asumir buen rendimiento fuera del inglés sin verificación propia.
- Compatibilidad: los tipos de tensor ROCmFP4 y ROCmFPX no son reconocidos por el Hub ni por todos los motores; el propio autor advierte de que la etiqueta del repositorio en HF puede mostrar un número distinto. Solo están verificados Super ROC (HIP y Vulkan) y lectura en llama.cpp con build ROCmFPX.
- Las velocidades publicadas corresponden a un único equipo (Strix Halo) y a una sola petición concurrente; el rendimiento con batching o en otras GPU AMD no está medido.
- Los ficheros anteriores al 25 de octubre de 2026 no pueden usar el borrador MTP en el build actual de Super ROC; solo el fichero `-MTPq8-` lo habilita.
- Licencia Apache 2.0 heredada: permite uso comercial, pero al proceder de un checkpoint abliterado hay que revisar la licencia y los términos del modelo base original en Kwaipilot antes de redistribuir o usar en producción.
- No se declaran detalles de sesgo ni de composición del dataset de entrenamiento, por lo que no se puede evaluar el sesgo del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/KAT-Coder-V2.5-Dev-Abliterated-MTP-ROCmFP4-GGUF
- Checkpoint abliterado de jakeroxs: https://huggingface.co/jakeroxs/KAT-Coder-V2.5-Dev-35B-A3B-MTP-ABLITERATED-GGUF
- Modelo base de Kwaipilot: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev
- Perfil del autor de la abliteración: https://huggingface.co/jakeroxs
- Perfil del autor del base: https://huggingface.co/Kwaipilot
- Repositorio de inferencia Super ROC: https://github.com/kingjones30/superroc
- Release de vista previa para otras GPU AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencia para reportar resultados en otras GPU AMD: https://github.com/kingjones30/superroc/issues/4
