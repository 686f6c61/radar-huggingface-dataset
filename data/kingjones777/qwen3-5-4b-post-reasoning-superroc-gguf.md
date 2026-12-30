# kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF

## Resumen

Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF es una cuantización en formato GGUF del modelo richmondsin/Qwen3.5-4B-Post-Reasoning, un ajuste supervisado de Qwen/Qwen3.5-4B orientado a que el modelo enuncie primero la respuesta final y la justifique después. La publica el usuario kingjones777 y está pensada para ejecutarse con Super Roc, un motor de inferencia local optimizado para el chip AMD Strix Halo (Ryzen AI Max+ 395, gfx1151).

El repositorio ofrece tres variantes de peso con cuantización mixta ROCmFP4/ROCmFP5 (denominadas LEAN, FAST y COHERENT) de entre 2,4 GB y 2,9 GB, además de los archivos anteriores en Q4_0-ROCmFP4. Su relevancia radica en la velocidad reportada por el autor: hasta 4.117 tok/s de procesamiento de prompt y hasta 255 tok/s de generación en Strix Halo con 128 GB de memoria, manteniendo entre un 92,3 % y un 95,5 % de coincidencia en el siguiente token respecto al modelo base en precisión completa.

El modelo completo tiene 4.205.751.296 parámetros según los metadatos del Hub, una ventana de contexto de 131.072 tokens (indicada en el ejemplo de lanzamiento) y licencia Apache-2.0. No se especifican los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B; cuantización GGUF) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (según ejemplo de `--context` en la model card) |
| Tipos de cuantizacion | ROCmFP4 (4 bits), ROCmFP5 (5 bits), cuantización mixta con Q6_K en embeddings y Q8_0/FP32 en capas recurrentes; también Q4_0-ROCmFP4 en archivos anteriores |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivos `.recipe.json` asociados) |

## Arquitectura y entrenamiento

El modelo es una cuantización de richmondsin/Qwen3.5-4B-Post-Reasoning, que a su vez es un ajuste supervisado de tipo "Post-Reasoning" sobre Qwen/Qwen3.5-4B: el objetivo del ajuste es que el modelo emita la respuesta final primero y la justificación después. Según la model card, la comparación tensor a tensor con los pesos publicados del modelo base confirma que todos los pesos proceden del modelo original; solo se han reducido en precisión para Strix Halo.

La cuantización usa un formato mixto denominado ROCmFP4 (4,25 bits por peso con una escala por cada 32 pesos) y ROCmFP5, con embeddings almacenados en Q6_K y capas recurrentes en Q8_0/FP32. En la variante Q4_0-ROCmFP4 se reporta una media de 4,61 bits por peso. El motor Super Roc admite decodificación especulativa mediante el drafter de oneiron-dev (Qwen3.5-4B-DFlash2-GGUF, cuantización Q4_K_M). No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Capacidad de razonamiento post-hoc: el ajuste está orientado a emitir primero la respuesta final y justificarla después.
- Compatibilidad con endpoints estándar (`endpoints_compatible`).
- Ejecución local en GPU AMD Strix Halo mediante Super Roc; soporte de decodificación especulativa con el drafter DFlash2.
- Procesamiento de prompts largos (hasta 131.072 tokens configurados en el ejemplo de arranque).
- No se detallan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el modelo puede servir conversaciones multi-turno vía `superroc serve` con contexto configurable, aprovechando las velocidades de generación de hasta 255 tok/s reportadas en Strix Halo.
- Análisis de documentos técnicos largos: con 131.072 tokens de contexto configurable y un procesamiento de prompt de hasta 4.117 tok/s, resulta adecuado para ingerir manuales o código extenso en una sola pasada.
- Generación de código en local: en los benchmarks del autor, las tareas de código alcanzan tasas de generación superiores a las de prosa (por ejemplo, 112,3 tok/s frente a 84,5 tok/s en LEAN con prompt de 4K).
- Despliegue en estaciones de trabajo con GPU AMD de gama integrada: la variante LEAN de 2,4 GB permite ejecutar el modelo en chips con menos memoria, y el autor indica que es posible descargar capas a memoria del sistema a costa de velocidad.
- Prototipado de razonamiento con respuesta directa: útil en escenarios donde se quiere la conclusión primero (clasificación, extracción, resolución de dudas) y la justificación después.
- Evaluación de cuantizaciones: las tres variantes permiten comparar el compromiso tamaño/velocidad/fidelidad (92,3 % a 95,5 % de coincidencia en el siguiente token respecto al original), lo que facilita elegir una configuración según el presupuesto de memoria y latencia.
- Integración como endpoint local compatible con clientes OpenAI: la etiqueta `endpoints_compatible` y el servidor `superroc serve` permiten exponerlo en `127.0.0.1:8080` para herramientas que consumen APIs compatibles.

## Benchmarks y rendimiento

Rendimiento medido por el autor en Ryzen AI Max+ 395 (gfx1151), 128 GB, perfil de potencia "performance" (~140 W en carga), temperatura 0, una petición a la vez, caché de prompt vacía y 128 tokens generados:

| Variante | Tamano | Procesamiento de prompt (hasta) | Generacion (hasta) | Misma siguiente palabra que el original |
|---|---:|---:|---:|---:|
| LEAN (ROCmFP4-w3) | 2,4 GB | 4.117 tok/s | 255 tok/s | 92,3 % |
| FAST (ROCmFP5-w3) | 2,7 GB | 3.709 tok/s | 226 tok/s | 94,2 % |
| COHERENT (ROCmFP5-w3) | 2,9 GB | 3.665 tok/s | 193,0 tok/s | 95,5 % |

Desglose por tipo de texto (prompt/generación, tok/s):

| Texto | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| LEAN | 4.101 / 84,5 | 4.117 / 112,3 | 3.234 / 73,4 | 2.929 / 93,4 |
| FAST | 3.695 / 92,0 | 3.709 / 118,4 | 2.936 / 71,5 | 2.696 / 89,1 |
| COHERENT | 3.665 / 79,2 | 3.636 / 108,0 | 2.853 / 70,6 | 2.643 / 94,7 |

Datos adicionales reportados: perplejidad de 9,51 en un documento técnico en inglés de 11K tokens con contexto 4096 (Q4_K_M estándar del mismo modelo: 9,47). En la release anterior de Super Roc (0.20.3) se medía 3.218,7 tok/s de procesamiento de prompt, 67,37 tok/s de generación y 68,0 tok/s en código.

La métrica "misma siguiente palabra" se calculó sobre 10.341 posiciones de prosa en inglés, código y conversaciones, comparando contra el modelo original en precisión completa.

## Requisitos de hardware

- Memoria: las variantes LEAN, FAST y COHERENT ocupan 2,4 GB, 2,7 GB y 2,9 GB respectivamente; el contexto configurable afecta a la memoria adicional necesaria.
- Hardware principal: Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB, objeto de optimización del motor Super Roc. No hay datos de velocidad publicados para el resto de GPUs.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.
- GPU NVIDIA: no se indica soporte ni se publican velocidades.
- Motor de despliegue: Super Roc 0.28.1 o superior (repositorio github.com/kingjones30/superroc). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Componente opcional: drafter qwen3.5-4b-dflash2-Q4_K_M.gguf de oneiron-dev para decodificación especulativa.
- Latencia/throughput: los datos de la tabla de benchmarks corresponden a una sola petición y caché de prompt vacía; el rendimiento real depende del texto y del límite de potencia del chip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| richmondsin/Qwen3.5-4B-Post-Reasoning | ~4,2B | no disponible | no disponible | safetensors (pesos completos) | Modelo base sin cuantizar del que derivan estos archivos |
| kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF | 4.205.751.296 | 131.072 (configurado) | Apache-2.0 | GGUF ROCmFP4/ROCmFP5 | Optimizado para Strix Halo; 2,4–2,9 GB |
| Qwen/Qwen3.5-4B | no disponible | no disponible | Apache-2.0 (según la model card del repositorio) | no disponible | Modelo original de Qwen |
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF | no disponible | no disponible | no disponible | GGUF Q4_K_M | Drafter para decodificación especulativa, complementario |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Toda la fidelidad cuantificada depende del formato propietario ROCmFP4/ROCmFP5: las herramientas estándar de GGUF no reconocen estos tipos de tensor, por lo que el motor Super Roc es prácticamente obligatorio para ejecutar estos archivos.
- La pérdida de fidelidad respecto al original es medible: entre un 4,5 % y un 7,7 % de discrepancias en el siguiente token según la variante, por lo que LEAN puede degradar la coherencia en tareas sensibles.
- Las cifras de rendimiento se han medido en una única configuración (Ryzen AI Max+ 395, 128 GB, una petición simultánea, temperatura 0) y no garantizan el comportamiento bajo carga concurrente ni en otras GPUs.
- No hay soporte ni datos de rendimiento documentados para GPU NVIDIA; otras GPUs AMD están en vista previa.
- No se publican resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) ni datos de sesgo o alucinación del modelo base.
- El modelo es un ajuste "Post-Reasoning" que prioriza respuestas directas; no está documentado como un modelo de razonamiento paso a paso con modo thinking.
- La licencia declarada es Apache-2.0, pero no se detalla si los pesos del modelo base Qwen3.5-4B imponen términos adicionales.
- No se especifican idiomas soportados; la evaluación del autor se realizó sobre textos en inglés, código y conversaciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-4B-Post-Reasoning-SuperRoc-GGUF
- Modelo base: https://huggingface.co/richmondsin/Qwen3.5-4B-Post-Reasoning
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter DFlash2: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Motor Super Roc (release 0.28.1): https://github.com/kingjones30/superroc/releases/tag/v0.28.1
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes de otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Strix Benchmarks (prompts utilizados): https://github.com/JohannesBertens/strix-benchmarks
