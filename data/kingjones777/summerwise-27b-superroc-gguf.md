# kingjones777/Summerwise-27B-SuperRoc-GGUF

## Resumen

Summerwise-27B-SuperRoc-GGUF es una cuantización en formato GGUF del modelo multimodal Pleochroic-Ltd/Summerwise-27B, publicada por el usuario kingjones777. Su propósito no es definir una arquitectura nueva, sino ofrecer una build optimizada con el formato de cuantización ROCm-FP4, diseñado específicamente para GPU AMD, y empaquetada para ejecutarse en Super Roc, un motor de inferencia local orientado al chip Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada.

El repositorio incluye dos ficheros: el modelo principal en GGUF MTP con cuantización híbrida ROCmFP4/Q6_K/Q8_0/FP32, de 15,3 GB, y un proyector multimodal mmproj en BF16 de 0,93 GB, lo que confirma que el modelo base es image-text-to-text. La build incorpora un cabezal de borrador (draft head) para decodificación especulativa con decodificación MTP, y el autor publica mediciones en hardware real: 587,6 tok/s de procesamiento de prompt, 26,12 tok/s de generación (50,98 tok/s con prompt de 8K) y 32,7 tok/s en generación de código, con una perplejidad de 5,29 sobre un documento técnico en inglés de 11K tokens.

Es relevante ahora porque demuestra que un modelo de ~27B con visión y ventana de 131.072 tokens puede ejecutarse íntegramente en un SoC APU con memoria unificada mediante cuantización de 4,48 bits por peso de media (4,25 bits en las capas principales), con una degradación mínima de calidad frente a Q4_K_M estándar (5,29 frente a 5,25 de perplejidad). El proyecto está licenciado bajo Apache 2.0 y lleva 1.116 descargas desde su creación en noviembre de 2026.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (el modelo base no se describe; se mencionan capas feed-forward, atención y capas recurrentes, lo que sugiere arquitectura híbrida, pero no se confirma) |
| Parámetros totales | No disponible; el alcance del recuento de parámetros no está verificado y no se debe inferir del nombre de 27B |
| Parámetros activos | No disponible |
| Longitud de contexto | 131.072 tokens (según el comando de ejecución publicado) |
| Tipos de cuantización | ROCmFP4 (4,25 bits/peso, 1 escala por cada 32 pesos), Q6_K (6,56 bits), Q8_0 (8,5 bits), FP32; media de 4,48 bits por peso |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal con MTP + proyector multimodal mmproj en BF16) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base Pleochroic-Ltd/Summerwise-27B. La única información estructural se deduce de la tabla de precisión del propio fichero: el modelo contiene capas feed-forward, capas de atención, capas recurrentes y lo que el autor llama "built-in draft head", un cabezal de borrador integrado que alimenta la decodificación especulativa MTP a través de Super Roc con profundidad 2 y un mínimo de un token de borrador. La presencia de capas recurrentes apunta a una arquitectura híbrida, pero no se dispone de datos para confirmarlo.

La única información de entrenamiento disponible se refiere al proceso de cuantización: las capas feed-forward, atención, recurrentes y el cabezal de borrador se almacenan en ROCmFP4 (4,25 bits/peso, 13,12 GB); el cabezal de salida y las embeddings de entrada en Q6_K (6,56 bits/peso, 2,09 GB); parte del cabezal de borrador y de las capas recurrentes en Q8_0 (8,5 bits/peso, 81 MB); y las capas recurrentes restantes, normas y escalas en FP32 (11 MB). El fichero se construyó con imatrix, según el nombre del fichero (FAST-imatrix). La cuantización ROCmFP4 es un formato de 4 bits creado por el equipo ROCmFPX para GPU AMD, con una escala compartida por cada 32 pesos; llama.cpp no reconoce todavía estos tipos de tensor, por lo que la etiqueta oficial de Hugging Face puede mostrar un valor distinto al real.

## Capacidades

- Generación de texto y razonamiento, con modo "thinking" opcional activable por petición mediante chat_template_kwargs.enable_thinking (el comando publicado lo arranca desactivado con --think off).
- Generación de código: el autor mide 32,7 tok/s en generación de código, media de dos prompts de código.
- Comprensión de imágenes: el pipeline es image-text-to-text y el autor reporta "Vision: pass" con el proyector mmproj BF16.
- Tool calling / function calling: el autor reporta 7/8 en tool calls requeridas y 7/8 en automáticas.
- Procesamiento de contexto largo: carga 131.072 tokens, con caché de prompt que recuperó 6.961 de 6.986 tokens en el segundo turno.
- Decodificación especulativa MTP con cabezal de borrador integrado y prompt lookup.
- Capacidades multilingües: no disponibles (no se listan idiomas soportados).

## Casos de uso

- Asistente multimodal local en un equipo Strix Halo: con el proyector mmproj BF16 el modelo procesa imagen y texto y mantiene una ventana de 131.072 tokens, lo que permite analizar documentos largos con figuras, capturas o diagramas en una máquina de escritorio con 128 GB de memoria unificada y sin GPU discreta.
- Análisis de documentos técnicos extensos: el autor midió 5,29 de perplejidad sobre un documento técnico en inglés de 11K tokens con contexto de 4096, ligeramente por encima del Q4_K_M estándar (5,25); es adecuado para resúmenes y extracción de información sobre manuales largos donde una pérdida mínima de precisión es aceptable a cambio de caber en una APU.
- Generación de código asistida en local: 32,7 tok/s de generación de código en el Ryzen AI Max+ 395 permite completar funciones y revisar parches en un entorno sin conexión, útil por privacidad de código propietario.
- Agentes con tool calling: la tasa de 7/8 en tool calls requeridas y automáticas permite encadenar llamadas a herramientas en flujos de varios pasos, aunque con una tasa de fallo del 12,5 % que obliga a reintentos controlados.
- Servicio de chat multiusuario o por turnos con contexto largo mediante el endpoint HTTP de Super Roc (superroc serve en el puerto 8080), con caché de prompt que recupera casi toda la conversación previa: 6.961 de 6.986 tokens en el segundo turno, lo que reduce el coste de procesamiento en conversaciones multi-turno.
- Prototipado y evaluación en GPU AMD RDNA 3, RDNA 3.5 y RDNA 4: existe una build de vista previa (AMD Preview 1) para gfx1100, gfx1101, gfx1102, gfx1103, gfx1150, gfx1152, gfx1200 y gfx1201, por lo que sirve para validar el formato ROCmFP4 en otras GPU AMD aunque no haya velocidades publicadas.
- Integración en Lemonade: el flujo publicado (lemonade pull y lemonade chat) permite usarlo como modelo servido desde el gestor de modelos de AMD sin configurar manualmente el backend ROCm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones del autor en hardware Strix Halo con Super Roc 0.20.1:

| Métrica | Valor |
|---|---|
| Tiempo de carga | 14 s |
| Procesamiento de prompt (p1k) | 587,6 tok/s |
| Procesamiento de prompt (p8k) | 611,9 tok/s |
| Generación (p1k) | 26,12 tok/s |
| Generación (p8k) | 50,98 tok/s |
| Generación de código | 32,7 tok/s (media de 2 prompts) |
| Tool calls (requeridas / automáticas) | 7/8 / 7/8 |
| Caché de prompt, turno 2 | 6961 / 6986 tokens |
| Contexto cargado | 131.072 tokens |
| Visión | pass |
| Perplejidad (documento inglés de 11K, contexto 4096) | 5,29 (Q4_K_M del mismo modelo: 5,25) |

## Requisitos de hardware

- VRAM o memoria unificada: el fichero principal ocupa 15,31 GB (15.309.796.896 bytes) y el proyector mmproj 0,93 GB (931.145.760 bytes); el total de pesos más proyector es de unos 16,2 GB, al que hay que añadir la caché KV para contextos largos (el ejemplo carga 131.072 tokens, lo que exige bastante más memoria).
- Hardware de referencia medido: Ryzen AI Max+ 395 con 128 GB de memoria, chip Strix Halo (gfx1151), con Super Roc 0.20.1.
- Otras GPU AMD con build de vista previa: RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- Si la GPU tiene menos memoria que el modelo, Super Roc puede mantener algunas capas en memoria del sistema, con menor velocidad.
- GPU de consumo: no se aportan mediciones para GPU de consumo NVIDIA o AMD de escritorio; el formato ROCmFP4 es específico de AMD y llama.cpp no reconoce esos tipos de tensor todavía, por lo que el desprendimiento a llama.cpp, Ollama o vLLM no está documentado en la información disponible.
- Opciones de despliegue: Super Roc (comando superroc serve publicado), Lemonade (lemonade pull / lemonade chat) y la build de vista previa para otras GPU AMD.
- Latencia y throughput: los medidos arriba en el Ryzen AI Max+ 395 con una petición a la vez (2026-11-23); 26,12 tok/s con prompt de 1K y 50,98 tok/s con prompt de 8K.

## Comparativa con modelos similares

No se han proporcionado datos de otros modelos de la misma categoría en la información disponible. La única comparación disponible es interna al propio modelo:

| Variante | Perplejidad (documento inglés 11K, ctx 4096) | Tamaño |
|---|---|---|
| Summerwise-27B-MTP-Q4_0-ROCmFP4-FAST-imatrix (esta build) | 5,29 | 15,31 GB (4,48 bits/peso de media) |
| Q4_K_M estándar de Summerwise-27B | 5,25 | no disponible |

No se dispone de comparativas con otros modelos 27B multimodales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no disponibles; no se documenta ninguna evaluación de sesgos en la ficha ni en la información disponible.
- Riesgo de alucinación: no se documenta; la perplejidad de 5,29 en un documento técnico indica un comportamiento razonable en inglés pero no cuantifica alucinación.
- Idiomas: no se listan idiomas soportados; las mediciones publicadas son exclusivamente en inglés, por lo que no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Tool calling: la tasa reportada es 7/8, es decir, un 12,5 % de fallos tanto en modo requerido como automático; en producción conviene validar y reintentar las llamadas.
- Contexto: aunque carga 131.072 tokens, no hay mediciones de calidad a esa longitud; la perplejidad publicada se midió con contexto 4096.
- Licencia: Apache 2.0 en el repo de la cuantización; la licencia del modelo base Pleochroic-Ltd/Summerwise-27B no se detalla en la información proporcionada y conviene verificarla antes de un uso comercial.
- Formato propietario del motor: ROCmFP4 es un formato de GPU AMD no reconocido por llama.cpp; las etiquetas de precisión de Hugging Face pueden ser incorrectas, y el despliegue fuera de Super Roc, Lemonade o la build de vista previa no está documentado.
- Precisión: se pierde calidad respecto a Q4_K_M estándar (5,29 frente a 5,25 de perplejidad); es una diferencia pequeña pero real.
- Velocidad: las cifras están medidas con una sola petición simultánea; no se publica throughput concurrente ni comportamiento en servidor multi-cliente.
- Soporte de otras GPU AMD: es una vista previa sin velocidades publicadas, y el autor pide que se reporten fallos en el issue #4 del repositorio.
- Recuento de parámetros: el alcance del recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM del nombre "27B".

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Summerwise-27B-SuperRoc-GGUF
- Modelo base: https://huggingface.co/Pleochroic-Ltd/Summerwise-27B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue #4 (reportes de compatibilidad GPU AMD): https://github.com/kingjones30/superroc/issues/4
- Guía de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX: https://github.com/charlie12345/ROCmFPX
