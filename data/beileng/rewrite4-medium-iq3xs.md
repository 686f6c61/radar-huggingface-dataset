# beileng/rewrite4-medium-iq3xs

## Resumen

rewrite4-medium-iq3xs es una cuantización GGUF IQ3_XS del modelo rewrite4-medium, un modelo denso de 27 320 697 856 parámetros desarrollado por beileng sobre la base de Qwen/Qwen3.8-27B. Está especializado en la reescritura de texto en chino para eliminar el llamado "estilo AI" (八股, tics y estructuras repetitivas) en novelas chinas, web-novels y textos de roleplay, no en la creación desde cero ni en la continuación de historias.

El repositorio ocupa 12,2 GB y contiene un único archivo GGUF cuantizado a 3 bits con matriz de importancia v15 y receta de precisión mixta v2, e incluye una cabeza especulativa MTP embebida (`blk.64.nextn.*`) para intentar acelerar la inferencia en llama.cpp. Con unas 2 336 descargas, es la variante orientada a equipos con unos 12 GiB de VRAM, por lo que prioriza reducir el espacio a costa de un mayor riesgo de repeticiones o desviaciones de detalle.

La relevancia actual reside en que permite ejecutar localmente un modelo de 27B especializado en reescritura estilística en chino en GPUs de consumo, sin depender de APIs, y se integra con el backend open source bei-leng/rewrite para web, SillyTavern y API externa. El autor indica que la nueva generación rewrite4-flash (MoE de 35B totales y 3B activos) supera a este modelo en velocidad, facilidad de despliegue y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (27B dense según la model card), derivado de Qwen/Qwen3.8-27B, con cabeza especulativa MTP embebida |
| Parametros totales | 27 320 697 856 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ3_XS (esta variante); el autor publica también BF16, FP8, NVFP4, GGUF Q8_0, IQ4_XS, Q4_K_M y Q3_K_M |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 (con la advertencia del autor de que los términos de Qwen prevalecen) |
| Formato de pesos | GGUF (`rewrite4-medium-IQ3_XS.gguf`) para llama.cpp |

## Arquitectura y entrenamiento

Se trata de un ajuste (fine-tuning) del modelo denso Qwen/Qwen3.8-27B, entrenado por beileng sobre el dataset interno "v15" para la tarea específica de reescritura de novelas y textos de rol en chino. La model card cita dos fases de entrenamiento con "SVD layered ranks" —el documento técnico se titula literalmente "两次训练的 SVD 分层精准秩"— y trabajo de destilación de MTP, pero no detalla el número de tokens ni la composición del dataset en la información disponible. Tampoco se documenta el uso de RLHF o DPO en este repositorio; las referencias a GRM y BRPO (reinforcement learning online) corresponden a la generación rewrite4-flash, no a este medium.

Lo más destacable a nivel técnico es la cuantización: IQ3_XS a 3 bits generada con una matriz de importancia v15 y una receta de precisión mixta v2, que incluye la cabeza MTP (`blk.64.nextn.*`) para decodificación especulativa en llama.cpp. También existe una cabeza DFlash2 opcional externa de 3,6 GiB, aunque el autor advierte de que la aceleración que aporta es limitada. Los parámetros de muestreo recomendados apuntan a desactivar top_p (1.0), top_k (0) y las penalizaciones por repetición (repeat_penalty = 1.0, sin presence_penalty), lo habitual en modelos ajustados para reescritura determinista; la model card se corta en la frase sobre presencia y frecuencia, por lo que no consta el resto de recomendaciones.

## Capacidades

- Reescritura de texto en chino para eliminar tics y estructuras de "estilo AI" (去八股) en novelas, web-novels y textos de roleplay.
- Mantenimiento de la voz narrativa y de la consistencia de persona gramatical y hablante entre pasajes.
- Preservación sin pérdida de etiquetas HTML y barras de estado ("status bar") de interfaz, reforzada explícitamente en esta generación.
- Mejora declarada en registros y dominios periféricos (边缘领域) y en consistencia multilingüe dentro de textos chinos.
- Generación de texto conversacional y con seguimiento de instrucciones de sistema (requiere el system prompt específico del modelo).
- Integración con pipeline de reescritura del backend bei-leng/rewrite: localización de cuerpo (`locate`), puntuación a nivel de frase con `JEVnovel`, interfaz web, integración con SillyTavern y API HTTP.
- Habilidad de decodificación especulativa mediante la cabeza MTP embebida (solo en llama.cpp con soporte de MTP).
- No cubre, según la model card, creación desde cero ni continuación de relatos.

## Casos de uso

- Limpieza estilística de capítulos de web-novel: se pasa el borrador por el backend bei-leng/rewrite, que localiza el cuerpo con `locate` y puntúa frase a frase con `JEVnovel`; el modelo reescribe las frases marcadas eliminando clichés y estructuras repetitivas, conservando trama y personajes.
- Integración en SillyTavern: el backend expone un endpoint compatible que permite reescribir las respuestas del modelo de rol antes de mostrarlas, suavizando el tono "asistente" y las muletillas típicas de los LLM sin alterar el rol.
- Pasarela de API de reescritura para plataformas de escritura: al exponerse como servicio HTTP, se puede conectar a editores web o a herramientas de autores para ofrecer un botón de "humanizar el texto" sobre capítulos completos, siempre dentro del chino.
- Corrección de textos con HTML y barras de estado: en novelas interactivas o RPG generados programáticamente, el modelo preserva etiquetas y barras de estado, por lo que sirve para reescribir turnos sin romper la interfaz que consume el front-end.
- Ajuste de persona y congruencia entre personajes: el modelo refuerza la consistencia de persona gramatical y de hablantes, útil en proyectos con múltiples narradores o diálogos de varios personajes donde el original sufre cambios de voz.
- Experimento académico de cuantización extrema: por su condición de IQ3_XS con imatrix, es un caso práctico para medir la pérdida de calidad de 3 bits frente a BF16 o Q4_K_M en tareas de reescritura, comparando el mismo prompt con las variantes publicadas del autor.
- Despliegue en máquinas con 12 GiB de VRAM: como caso de equidad de acceso, permite servir localmente un 27B en una RTX 3060/4070 Ti de 12 GB para un escritor individual o un pequeño estudio, aceptando el riesgo de repeticiones y revisando manualmente los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `TECHNICAL_REPORT.md` para las evaluaciones, pero los valores no aparecen en los datos proporcionados.

## Requisitos de hardware

- Tamaño del archivo GGUF IQ3_XS: 11,4 GiB (12,2 GB de repositorio), pensado para equipos con 12 GiB de VRAM.
- VRAM estimada: 12 GiB con contexto corto; con ventanas largas el KV cache reduce el margen, por lo que la variante Q3_K_M (12,8 GiB) del autor apunta a "16G 显存大上下文余量档".
- GPUs recomendadas por variante del autor: FP8 (28,3 GiB) para 48 GB o más; NVFP4 (18,3 GiB) para GPUs Blackwell con vLLM; Q8_0 (27,1 GiB) para 32 GB o más; Q4_K_M (15,8 GiB) para 24 GB; IQ4_XS (13,4 GiB) para 16 GB; Q3_K_M e IQ3_XS para 16 y 12 GB respectivamente.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GiB como RTX 3060 12 GB o RTX 4070 Ti; en 24 GB como RTX 4090 se puede usar Q4_K_M o IQ4_XS con holgura.
- Opciones de despliegue: llama.cpp (formato nativo), vLLM solo con la variante NVFP4 en Blackwell, y el backend bei-leng/rewrite sobre llama.cpp para web, SillyTavern y API.
- Latencia y throughput: no disponibles. El autor menciona cabeza MTP para decodificación especulativa y una DFlash2 opcional de 3,6 GiB, advirtiendo de que la aceleración es limitada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-iq3xs (este) | 27,3B densos, IQ3_XS (11,4 GiB) | no disponible | Reescritura de novela china | Apache 2.0 | GGUF llama.cpp |
| rewrite4-flash (BRPO) | 35B totales / 3B activos MoE (Q4_K_M, Q3_K_M, NVFP4) | no disponible | Reescritura de novela china, RL online | no disponible en la informacion | GGUF y NVFP4 |
| Qwen/Qwen3.8-27B (base) | 27B densos | no disponible | Modelo general chino-inglés | Qwen (según autor) | Multiples formatos |
| rewrite3 (anterior en la familia) | no disponible | no disponible | Reescritura de novela china | Apache 2.0 | Compatible con el backend rewrite |

El autor señala explícitamente que rewrite4-flash supera a este medium en calidad de reescritura, consistencia de persona y hablante, estabilidad lógica, dominios periféricos y velocidad, y que es más desplegable en端侧 gracias al MoE con 3B activos y una tabla PLE de 20,5B en RAM del sistema. rewrite3, la generación previa, comparte backend pero exige un system prompt distinto.

## Limitaciones y advertencias

- Modelo restringido al chino (`zh`): para otros idiomas no hay garantía de calidad.
- Es una tarea de reescritura, no de generación creativa; no está entrenado para crear historias desde cero ni continuarlas.
- Cuantización IQ3_XS a 3 bits: el propio autor advierte que incrementa la probabilidad de repeticiones y deudaddesviaciones de detalle ("偶发复读或细节偏移"), y recomienda elegir muestras propias antes de usarlo en producción.
- Los sesgos y riesgos de alucinación heredan los del modelo base Qwen/Qwen3.8-27B; no hay evaluación específica publicada en la información disponible.
- La licencia es Apache 2.0, pero el autor indica que prevalecen los términos de Qwen, por lo que hay que revisar la licencia de Qwen3.8-27B antes de uso comercial.
- El uso declarado es de investigación ("solo para necesidades de investigación") y el autor pide no emplearlo para generación ilegal o contraria a las normas.
- Requiere el system prompt específico de rewrite4-medium; usar el de rewrite3 o el de flash produce resultados incorrectos.
- El muestreo debe funcionar con top_p = 1.0, top_k = 0 y sin penalizaciones; configuraciones estándar de inferencia pueden degradar la calidad.
- La model card está truncada en la sección de parámetros de muestreo y no incluye longitud de contexto ni evaluaciones; puede haber información adicional solo en el informe técnico enlazado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-iq3xs/blob/main/TECHNICAL_REPORT.md
- Backend open source: https://github.com/bei-leng/rewrite
- Colección rewrite4-medium (todas las precisiones): https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash con BRPO: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Variante BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- Variante FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- Variante NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Variante GGUF Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- Variante GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- Variante GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- Variante GGUF IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- Cabeza DFlash2 opcional: https://huggingface.co/beileng/rewrite4-medium-dflash2
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
