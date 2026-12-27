# kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF

## Resumen

Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF es un repositorio de cuantizaciones GGUF en formatos ROCmFP4 y ROCmFPX del modelo MoE Ornith-1.5-35B-A3B en su variante "abliterated", es decir, con los mecanismos de rechazo del modelo original eliminados. Lo publica el usuario kingjones777 y su aportación se limita a la escalera de cuantizaciones, la compilación de doble backend (HIP/ROCm y Vulkan) y las mediciones; el modelo base es de ornith-ai, la abliteración de huihui-ai y el GGUF BF16 de partida de PocketAiHub.

El modelo tiene 34.660.610.688 parámetros en pesos completos, es de tipo mixture-of-experts con 3B de parámetros activos por token y soporta una ventana de contexto de 131.072 tokens. El repositorio ocupa 162,7 GB e incluye seis variantes que van de 18,64 GB (Q4_0 ROCmFP4) a 36,39 GB (Q8_0 ROCmFPX).

Su relevancia radica en que está optimizado para GPUs AMD, en concreto el Ryzen AI Max+ 395 / Radeon 8060S (gfx1151, Strix Halo), con un formato de 4 bits propio de ROCm que permite ejecutar un MoE de 35B en 18,6 GB de memoria. El autor reporta 1783 tok/s de prompt processing y 73,2 tok/s de generación en esa configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas recurrentes, atención y expertos compartidos; routers en FP32 |
| Parametros totales | 34.660.610.688 (~35B) |
| Parametros activos | 3B (según la nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 131.072 tokens (cargados y verificados en las mediciones) |
| Tipos de cuantizacion | ROCmFP4 4,25 bits (1 escala/32 pesos) y 4,5 bits (2 escalas/32 pesos); ROCmFPX 6,5 y 8,25 bits; Q6_K, Q8_0; router en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (6 ficheros de 18,64 a 36,39 GB) + mmproj F16 de 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura mixture-of-experts que combina capas de atención, capas recurrentes y expertos compartidos, con los routers manteniéndose en precisión completa FP32 durante la cuantización. Los ficheros de este repositorio distribuyen la precisión de forma heterogénea: en las variantes ROCmFP4 los expertos, la atención, el embedding de entrada, las capas recurrentes y los expertos compartidos se guardan a 4,25 o 4,5 bits, mientras que la cabeza de salida (y en COHERENT también el embedding de entrada) se mantiene en Q6_K a 6,56 bits. En las variantes ROCmFPX se emplean 6,5 y 8,25 bits según el tensor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base ornith-ai/Ornith-1.5-35B-A3B. La variante "abliterated" proviene de huihui-ai y consiste en la eliminación de la dirección de rechazo en los pesos del modelo original. Como innovación técnica destacable, este repositorio introduce los formatos ROCmFP4 y ROCmFPX para GPUs AMD y una compilación única de Super Roc que selecciona el backend HIP o Vulkan mediante un flag en tiempo de ejecución (`-dev`), sin recompilar.

## Capacidades

- Generación de texto conversacional en formato chat, con soporte de modo de razonamiento activable por petición mediante `chat_template_kwargs.enable_thinking` (el README lo denomina thinking, con etiquetas think).
- Tool calling y function calling: las mediciones del autor reportan 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Generación de código: 73,8 tok/s de media en dos prompts de código en el hardware de referencia.
- Caché de prompt entre turnos: en la segunda vuelta se reutilizaron 6962 de 6986 tokens.
- Capacidad multilingüe: no disponible en la información.
- Visión: el repositorio incluye el fichero `mmproj-Ornith-1.5-35B-A3B-Abliterated-F16.gguf`, pero la compilación de Super Roc utilizada no soporta visión según las mediciones publicadas.
- Comportamiento sin restricciones de rechazo (uncensored) por efecto de la abliteración.

## Casos de uso

- Inferencia local en AMD Strix Halo (Ryzen AI Max+ 395, 128 GB): el modelo cabe entero en la memoria unificada con la variante Q4_0 ROCmFP4 STRIX_LEAN (18,73 GB), dejando margen para el contexto de 131.072 tokens y otras cargas del sistema.
- Escritorio y portátiles con GPU AMD de menos memoria: las variantes de 4 bits (18,64–19,84 GB) permiten ejecutar el modelo desde Super Roc con backend Vulkan, que rinde entre un 8,6 % y un 14,4 % más en decodificación que ROCm en este modelo.
- Procesamiento de contextos largos (RAG por lotes, resumen de documentos extensos): el prefill de 1783 tok/s a 1K y 1847 tok/s a 8K con backend ROCm hace viable el reprocesado de prompts de decenas de miles de tokens.
- Asistentes conversacionales en conversaciones multi-turno: la caché de prompt reutiliza la práctica totalidad del prefijo (6962 sobre 6986 tokens en la segunda vuelta), lo que reduce el coste de cada turno.
- Flujos agénticos con tool calling: la tasa de 7/8 llamadas correctas en modo automático permite construir pipelines con herramientas externas sin bucle de reconsideración.
- Code assistant local: la velocidad de generación de código (73,8 tok/s en el hardware medido) es suficiente para asistencia interactiva de edición y autocompletado en un entorno de desarrollo local con GPU AMD.
- Investigación sobre seguridad y alineamiento: la eliminación de restricciones hecha por huihui-ai y las cuantizaciones aquí publicadas sirven para estudiar el impacto de la cuantización sobre el comportamiento "abliterated" y su coherencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento de inferencia en Ryzen AI Max+ 395, 128 GB, con Super Roc 0.20.0 y una petición a la vez, medidas el 2026-11-23:

| Metrica | Valor |
|---|---|
| Tiempo de carga | 20 s |
| Prompt tok/s (p1k) | 1783,0 |
| Prompt tok/s (p8k) | 1847,1 |
| Generación tok/s (p1k) | 73,2 |
| Generación tok/s (p8k) | 67,25 |
| Generación de código tok/s | 73,8 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 y 7/8 |
| Prefijo de prompt en caché (turno 2) | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | no soportada en esta build |
| Drafter (decodificación especulativa) | desactivado |

Comparación entre backends y cuantizaciones, según el autor: Vulkan rinde entre un 8,6 % y un 14,4 % más en decodificación que ROCm, mientras que ROCm rinde entre un 45 % y un 67 % más en prefill. Las tres variantes de 4 bits están entre sí a menos del 1,5 %, por lo que la elección de backend pesa aproximadamente 10 veces más que la de nivel de cuantización.

## Requisitos de hardware

- Memoria para inferencia: 18,64 GB (Q4_0 ROCMFP4 FAST), 18,73 GB (STRIX_LEAN), 19,84 GB (COHERENT), 32,27 GB (Q6_0 ROCMFPX AGENT), 35,83 GB (Q8_0 ROCMFPX) y 36,39 GB (Q8_0 ROCMFPX AGENT), más 0,9 GB si se carga el mmproj y espacio para la caché KV de hasta 131.072 tokens.
- Hardware de referencia y objetivo: Ryzen AI Max+ 395 con Radeon 8060S (gfx1151, Strix Halo) y 128 GB de memoria unificada. Es el único chip con velocidades publicadas.
- Otras GPUs AMD: preview build para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), publicado en el tag amd-preview-1 de Super Roc; sin velocidades publicadas, con petición de reportes en el issue #4.
- GPUs con menos memoria: el motor puede mantener algunas capas en memoria del sistema, a menor velocidad.
- Despliegue: Super Roc (servidor HTTP con `superroc serve`) y Lemonade (`lemonade pull Ornith-1.5-35B-A3B-Abliterated-ROCmFP4`). No se mencionan vLLM, llama.cpp estándar, Ollama ni TGI en la información disponible; el repositorio es compatible con endpoints conversacionales según los tags del Hub.
- Latencia y throughput: los valores de la tabla de la sección de benchmarks (73,2 tok/s de generación a 1K de contexto, 67,25 tok/s a 8K, 1783–1847 tok/s de prefill).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion minima | Licencia | Notes |
|---|---|---|---|---|---|
| Este repositorio (ROCmFP4 GGUF, abliterated) | 35B totales / 3B activos | 131.072 | 18,64 GB (4,3 bits/param) | Apache 2.0 | Optimizado para gfx1151; backend HIP y Vulkan |
| Ornith-1.5-35B-A3B (ornith-ai, base) | 35B totales / 3B activos | 131.072 | no disponible | no disponible | Modelo original con restricciones de rechazo |
| Huihui-Ornith-1.5-35B-A3B-abliterated (huihui-ai) | 35B totales / 3B activos | no disponible | no disponible | no disponible | Abliteración de origen, sin cuantizaciones ROCmFP |
| PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF | 35B totales / 3B activos | no disponible | BF16 según el README | no disponible | GGUF de partida que este repositorio cuantiza |

Los datos de licencia y cuantización de las dos últimas filas no están confirmados en la información disponible. La diferenciación del repositorio frente a sus antecesores es el formato ROCmFP4/ROCmFPX y las mediciones en Strix Halo; no hay diferencias de arquitectura ni de capacidades declaradas.

## Limitaciones y advertencias

- Modelo "abliterated": las restricciones de rechazo se han eliminado de forma deliberada, por lo que puede producir contenido que el modelo base rechazaría. Requiere evaluación de seguridad propia antes de cualquier despliegue público.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks de calidad; la cuantización a 4 bits añade degradación no medida frente al BF16.
- El modelo de 4 bits es el que presenta menor margen de seguridad de calidad: las variantes Q6/Q8 duplican el tamaño (32–36 GB) a cambio de presumiblemente mayor fidelidad, aunque el autor no publica comparativas de calidad entre niveles.
- Visión anunciada pero no operativa en la build medida: el mmproj existe pero el motor reporta visión no soportada.
- Idiomas soportados no documentados: no se puede asumir un rendimiento fiable fuera de los idiomas del entrenamiento original, del que no hay datos.
- Velocidades publicadas únicamente para gfx1151; en RDNA 3, RDNA 3.5 y RDNA 4 el soporte es de preview y sin mediciones, y en GPUs con menos memoria que el modelo se recurre a memoria del sistema con caída de rendimiento.
- Todo el rendimiento reportado es en un único shard de doble backend con una petición concurrente; no hay datos de concurrencia, throughput agregado ni batching continuo.
- Licencia Apache 2.0 declarada en el Hub, pero las licencias del modelo base y de la abliteración no aparecen en la información; conviene verificarlas antes de uso comercial.
- Los routers se mantienen en FP32 y el repositorio ocupa 162,7 GB por contener seis cuantizaciones; descargar el repo completo es innecesario para usar una sola variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ornith-1.5-35B-A3B-Abliterated-ROCmFP4-GGUF
- Modelo base de la cuantización: https://huggingface.co/PocketAiHub/Ornith-1.5-35B-A3B-Abliterated-GGUF
- Abliteración de origen: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Modelo original: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Motor de inferencia Super Roc: https://github.com/kingjones30/superroc
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Build preview para otras AMD: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Reportes de compatibilidad: https://github.com/kingjones30/superroc/issues/4
- Formatos ROCmFPX: https://github.com/charlie12345/ROCmFPX
