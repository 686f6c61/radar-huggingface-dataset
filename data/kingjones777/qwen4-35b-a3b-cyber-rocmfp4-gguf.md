# kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF es una cuantización en formato GGUF publicada por el usuario kingjones777 sobre el modelo Qwen4-35B-A3B-Cyber de sergiogmn, que a su vez es una edición "Cyber" de un Qwen4-35B-A3B de arquitectura MoE. La particularidad del repositorio es que emplea el formato ROCmFP4, un esquema de 4 bits diseñado específicamente para GPUs AMD, y está optimizado para SoCs "Strix Halo" como el Ryzen AI Max+ 395 (gfx1151) con memoria unificada.

El modelo base es un MoE multimodal de aproximadamente 35 000 millones de parámetros totales con unos 3 000 millones activos, con soporte de visión (pipeline image-text-to-text), tool calling y decodificación especulativa mediante un borrador MTP opcional. La edición Cyber reduce deliberadamente la tasa de rechazo ante peticiones de seguridad técnico-ofensiva, orientándose a investigación en ciberseguridad autorizada.

Su relevancia actual está en ofrecer una vía de ejecución de un modelo MoE de gran tamaño en hardware AMD de memoria unificada, con rendimientos medidos por el autor de entre 118 y 127 tok/s de generación y más de 3 000 tok/s de procesamiento de prompt sobre una única máquina Strix Halo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas recurrentes y atención, con borrador MTP opcional |
| Parámetros totales | 35B (familia Qwen4-35B-A3B; recuento sin verificar en la model card) |
| Parámetros activos | 3B (según la denominación A3B) |
| Longitud de contexto | No disponible de forma explícita; se han medido prompts de hasta 26 831 tokens |
| Tipos de cuantización | ROCmFP4 (4,25-4,5 bits/peso), Q5_1, Q5_K, Q6_K, Q8_0, FP32; media de 4,97 bits/peso (~34,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (más overlay Q8_0, mmproj BF16 y drafter MTP Q8_0/ROCmFP4) |

Detalle de la mezcla de precisión declarada por el autor:

| Parte del modelo | Almacenamiento | Bits/peso | Tamaño |
|---|---|---:|---:|
| Expertos, atención, capas recurrentes, shared experts | ROCmFP4 | 4,25 a 4,5 | 17,90 GB |
| Embedding de entrada | Q5_1 | 6 | 15,36 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,42 GB |
| Atención y capas feed-forward | Q8_0 | 8,5 | 0,36 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,35 GB |
| Routers, capas recurrentes, normas y escalas | FP32 | 32 | 0,11 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con atención y capas recurrentes, como indican la descripción de la mezcla de precisión y las etiquetas `moe`, `mtp` y `vision`. La edición Cyber parte de un ajuste de rango 2 aplicado por el editor original sobre 84 de los 1 466 tensores BF16 del modelo Qwen4-35B-A3B base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica principal del repositorio es la cuantización ROCmFP4: un formato de 4 bits propiedad del autor para GPUs AMD que usa una escala por cada 32 pesos (4,25 bits/peso) o dos escalas por cada 32 pesos (4,5 bits/peso). Hugging Face no reconoce aún estos tipos de tensor, por lo que la etiqueta de la plataforma puede mostrar una cifra distinta a la real, que es la que se lee de las cabeceras de los ficheros GGUF. Además, el repositorio incluye un drafter MTP para decodificación especulativa y ficheros auxiliares (overlay de shared experts en Q8_0 y proyector multimodal mmproj en BF16).

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de gran tamaño con activación dispersa.
- Capacidades de visión: pipeline `image-text-to-text`, con proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf`.
- Tool calling / function calling, según las etiquetas del repositorio.
- Decodificación especulativa mediante borrador MTP (`mtp-Qwen4-35B-A3B-Q8_0-ROCmFP4-head.gguf`) y, en la versión 0.26.0 del motor Super Roc, doble borrador con DFlash2.
- Ejecución sobre GPUs AMD con ROCm: Strix Halo (gfx1151) de forma nativa y vista previa para RDNA 3, RDNA 3.5 y RDNA 4.
- Edición orientada a seguridad técnica: menor rechazo ante peticiones de ciberseguridad ofensiva en contextos autorizados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de modelos MoE grandes en hardware AMD de memoria unificada: el repositorio permite ejecutar un modelo de 35B con ~34,5 GB de pesos en un Ryzen AI Max+ 395 con 128 GiB de memoria unificada, algo imposible en GPUs de consumo con 16-24 GB de VRAM en cuantizaciones de menor precisión.
- Investigación en ciberseguridad autorizada: la edición Cyber reduce los rechazos ante peticiones de reproducción de exploits y análisis ofensivo en laboratorio, lo que la hace útil para pruebas de penetración con permiso y simulaciones aisladas.
- Ingeniería de detección y respuesta: el modelo puede asistir en la redacción de reglas de detección, análisis de tráfico y revisión de código vulnerable dentro de un flujo con supervisión humana.
- Reparación de código en pipelines de desarrollo: el autor ha medido específicamente una carga de "code repair" con seis prompts, obteniendo 121,6 tok/s de media con la versión 0.26.0 y `--recipe auto`, lo que lo hace viable para integraciones interactivas.
- Atención técnica con prompts largos: con ventanas medidas de hasta 26 831 tokens y más de 3 100 tok/s de prefill, puede gestionar conversaciones con documentación extensa o volcados de registros.
- Experimentación con decodificación especulativa: el drafter MTP incluido y la configuración de doble borrador permiten estudiar tasas de aceptación (75,2 % y 73,0 % en el test servido; 90,9 % en la petición larga) y su efecto en latencia.
- Análisis de imágenes en entornos locales: el proyector multimodal permite flujos de image-text-to-text sin salida a la nube, adecuado para datos sensibles.
- Portabilidad experimental a otras GPUs AMD: el build de vista previa permite probar RDNA 3, RDNA 3.5 y RDNA 4 con partición de capas en memoria del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas cifras proporcionadas son de rendimiento de inferencia medidas por el autor en un Ryzen AI Max+ 395 (gfx1151, 128 GiB de memoria unificada) con el motor Super Roc.

Petición única de 3 231 tokens, temperatura 0, caché fría, media de 2 rondas:

| Configuración | Prefill (tok/s) | Generación (tok/s) |
|---|---:|---:|
| Este fichero + overlay, Super Roc 0.25.0, drafter MTP | 3 401,9 | 111,6-111,7 |
| Qwen4 ROCmFP4 regular + overlay (referencia) | 3 398,5 | 106,1 |

Rendimiento con Super Roc 0.26.0 y `--recipe auto` (doble borrador DFlash2 + MTP, 256 tokens generados, temperatura 0, caché fría):

| Prompt | 0.25.0 (MTP, 2 tokens) prefill / generación | 0.26.0 `--recipe auto` prefill / generación |
|---|---:|---:|
| 1 576 tokens | 3 202,1 / 95,5 tok/s | 3 293,8 / 118,7 tok/s |
| 13 394 tokens | 3 126,2 / 91,7 tok/s | 3 216,6 / 127,3 tok/s |
| 26 831 tokens | 3 095,3 / 99,5 tok/s | 3 183,0 / 127,0 tok/s |
| Reparación de código (media de 6 prompts) | 97,6 tok/s | 121,6 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: los pesos ocupan unos 34,5 GB, más 0,9 GB del proyector BF16, 1,73 GB del drafter MTP y 0,16 GB del overlay. Conviene reservar al menos 40-48 GB de memoria total para pesos, caché KV y overhead del motor.
- GPU recomendada: Ryzen AI Max+ 395 / Strix Halo (gfx1151) con 128 GiB de memoria unificada, plataforma para la que están optimizados el motor Super Roc y estas cifras.
- Otras GPUs AMD: build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). No hay velocidades publicadas para estos chips.
- GPUs de consumo: no cabe en GPUs NVIDIA o AMD de consumo con 16-24 GB de VRAM en esta cuantización. Con GPUs con menos memoria que el modelo, el motor puede mantener capas en memoria del sistema a costa de velocidad.
- Opciones de despliegue: el motor Super Roc (repositorio kingjones30/superroc), con configuración `superroc-recipe.json` y `--recipe auto`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles con ROCmFP4.
- Latencia y throughput: 118,7-127,3 tok/s de generación tras prompts de 1,6K a 27K tokens, 121,6 tok/s en reparación de código y 3 183-3 294 tok/s de prefill en la máquina de referencia.
- Tasa de aceptación del drafter: 75,2 % / 73,0 % en el test servido y 90,9 % en la petición larga.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-Cyber ROCmFP4 GGUF) | 35B totales / 3B activos | No disponible (prompts medidos de 26 831 tokens) | 111,6-111,7 tok/s (0.25.0); 118,7-127,3 tok/s (0.26.0) en Ryzen AI Max+ 395 | Apache 2.0 | GGUF en Hugging Face, motor Super Roc |
| Qwen4-35B-A3B ROCmFP4 regular + overlay | 35B totales / 3B activos | No disponible | 106,1 tok/s en el mismo test | Apache 2.0 (según base) | GGUF en Hugging Face |
| Qwen4-35B-A3B-Cyber (modelo base de sergiogmn) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pesos completos en Hugging Face |
| Qwen4-35B-A3B-Cyber-GGUF (sergiogmn) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | GGUF estándar en Hugging Face |

No se dispone de datos de benchmarks de calidad ni de comparativas con modelos de otras familias (por ejemplo, alternativas MoE de tamaño similar), por lo que no se pueden establecer comparaciones de rendimiento más allá de las cifras de inferencia del propio autor.

## Limitaciones y advertencias

- Edición Cyber: el comportamiento de rechazo ante peticiones de seguridad técnica y ciberseguridad ofensiva está reducido de forma intencionada. No añade salvaguardas y no debe desplegarse sin filtrar ante usuarios finales no confiables.
- No se ha medido el comportamiento de rechazo de este fichero concreto ni se han ejecutado benchmarks de prompts dañinos. La equivalencia con el modelo del editor original solo se respalda con la comprobación de reconstrucción y la perplejidad en texto neutro.
- Responsabilidad de uso: el usuario asume toda la responsabilidad sobre el uso y las salidas; es necesario añadir capas propias de moderación y prevención de abuso antes de cualquier despliegue. El uso debe cumplir la licencia Apache 2.0 y la legislación aplicable.
- Riesgo de alucinación: no cuantificado; no hay benchmarks de fiabilidad publicados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no documenta cobertura multilingüe.
- Longitud de contexto: no declarada explícitamente; las mediciones llegan a 26 831 tokens, pero no se especifica el máximo soportado.
- Compatibilidad: ROCmFP4 no es un tipo de tensor reconocido por Hugging Face, por lo que las herramientas estándar de cuantización y los motores de inferencia convencionales pueden no cargar estos ficheros. El despliegue documentado depende del motor Super Roc, específico para AMD.
- Hardware restringido: las cifras de velocidad solo están verificadas en Strix Halo (gfx1151). En otras GPUs AMD el soporte es de vista previa sin mediciones publicadas, y en GPUs con menos memoria el rendimiento cae por la partición en memoria del sistema.
- Tamaño real: el repositorio ocupa 37,3 GB; la memoria necesaria supera ampliamente la de GPUs de consumo actuales.
- Recuento de parámetros sin verificar: el dato de 35B proviene de la denominación del modelo, no de una verificación del recuento de parámetros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen4-35B-A3B-Cyber-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- GGUF del editor original: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF (revisión `eeb1d06e86b4bbbbd9bef6eae76f38b1829cadd2`)
- Motor Super Roc: https://github.com/kingjones30/superroc
- Build de vista previa para otras GPUs AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Incidencias y reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
