# alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF

## Resumen

Sundance-26B-A4B-it-qat-DPO-GGUF es la distribucion en formato GGUF del modelo de narrativa y roleplay Sundance-26B-A4B-it-qat-DPO, publicado por el autor independiente alphawolfdev el 18 de diciembre de 2026 y actualizado el 25 de diciembre del mismo ano. Se trata de un ajuste fino orientado a escritura creativa, con especial afinidad por escenarios de frontera del siglo XIX, y redactado para conversar de forma natural en ingles y castellano.

El modelo parte de una mezcla de expertos (MoE) Gemma de 26.000 millones de parametros totales (concretamente 25.233.142.046 parametros segun los metadatos del Hub) y 4.000 millones activos por token, segun la nomenclatura A4B. Sobre esa base se ha aplicado un proceso de cuantizacion durante el entrenamiento (QAT) y una posterior alineacion con DPO, construida en el repositorio a partir de tres colecciones literarias de 4.000 muestras cada una: Timberline (literatura de frontera), Penny (Irish Penny Journal del siglo XIX) y Nifty (literatura adulta).

Su relevancia actual reside en que combina una arquitectura MoE relativamente eficiente (solo activa ~4.000 millones de parametros por token) con una ventana de contexto amplia, lo que permite desplegarlo en GPUs de consumo de 16 GB mediante cuantizacion Q4_0. Dos advertencias importantes: la licencia no esta declarada y el modelo incorpora contenido para adultos y sin filtros (NSFW), por lo que su uso comercial o en productos orientados a publico general no puede darse por permitido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de gemma-26B-A4B-it-qat |
| Parametros totales | 25.233.142.046 (segun metadatos del Hub; el nombre comercial indica 26B) |
| Parametros activos | 4.000 millones (según la nomenclatura A4B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_0 (~14,4 GB) y Q4_0 con capas narrativas en Q8_0 (~15,4 GB), segun el autor |
| Idiomas soportados | Ingles y espanol |
| Licencia | no disponible |
| Formato de pesos | GGUF (inferencia con llama.cpp / llama-server) |
| Tamano del repositorio | 60,2 GB |
| Modelo base | alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2 |
| Descargas / likes | 5.103 descargas, 3 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es Gemma 4 en variante MoE de 26B parametros totales y 4B activos, integrada en un flujo de "quantization-aware training" (QAT) sobre una base cuantizada a Q4_0 de forma previa a su reconstruccion a precision completa ("unquantized"). Sobre ese backbone se aplico una alineacion DPO (Direct Preference Optimization) orientada a escritura creativa y roleplay.

Los datos de ajuste detallados en la model card son tres conjuntos de 4.000 muestras: Timberline (libros de frontera del siglo XIX en ingles y espanol), Penny (articulos del Irish Penny Journal del siglo XIX) y Nifty (literatura adulta en ingles y espanol). El modelo conserva el modo de razonamiento paso a paso (chain of thought, mediante etiquetas think). El autor recomienda muestreo con temperatura 1,0, top-k 64, top-p 0,95, min-p 0,05, repeat penalty 1,05 y DRY desactivado (0) mientras el razonamiento previo este activo, para evitar penalizar repeticiones del texto que el modelo ha redactado dentro de sus propios pensamientos. Tambien indica usar `--n-cpu-moe 3` o `4` en llama-server para GPUs de 16 GB, lo que confirma que la arquitectura permite derivar expertos a CPU.

## Capacidades

- Generacion de texto narrativo y prosa creativa con registro de epoca, especialmente en escenarios de frontera del siglo XIX.
- Roleplay multi-personaje con tracking de motivaciones y coherencia de escena gracias al razonamiento previo (etiquetas think).
- Conversacion multi-turno en ingles y espanol.
- Redaccion de generos variados: misterio, drama gotico, aventura, romance y ficcion contemporanea o especulativa.
- Escritura de cartas, diarios y documentos con estilo del siglo XIX.
- Tematicas adultas y conflictos abiertos sin rechazos frecuentes (NSFW, bajo aviso de contenido maduro).
- Capacidad de asociacion al razonamiento paso a paso, util para planificar tramas antes de redactar.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Capacidades de vision o audio: no disponible en la informacion.

## Casos de uso

- Roleplay narrativo con personajes persistentes: el modelo conserva voz y motivaciones entre turnos gracias al razonamiento previo, adecuado para apps de ficcion interactiva en ingles o castellano.
- Generacion de ficcion periodica del Oeste: novelas por entregas, diarios de explorador o cartas entre personajes con ambientacion del siglo XIX, gracias al ajuste sobre el corpus Timberline.
- Narrativa adulta y romance para plataformas para mayores de edad: el ajuste sobre literatura adulta permite generar escenas intimas sin rechazos rigidos, advertencia de contenido maduro mediante.
- Diálogos bilingues en videojuegos o novelas visuales: el registro en ingles y castellano permite doblar escenas sin retraduccion, aunque la calidad en castellano debe medirse con pruebas locales.
- Asistentes de escritura para autores: continuaciones de escena, variantes de diálogo y ambientacion descriptiva con un tono unificado, usando el sampler recomendado por el autor para evitar repeticiones.
- Escritura con estilo victoriano en ingles: el corpus Penny aporta prosa, folklore y articulismo del siglo XIX, util para campanas de games de terror o ficcion gotica.
- Generacion por lotes en pipelines de contenido: el GGUF Q4_0 entra en GPUs de 16 GB con `--n-cpu-moe`, lo que permite desplegarlo en un servidor modesto con llama.cpp y servir varias peticiones en paralelo, siempre que el contenido adulto este permitido por la politica de la plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor ofrece dos GGUF, Q4_0 (~14,4 GB) y Q4_0+Q8_0 (~15,4 GB); ambos requieren al menos 15-16 GB de VRAM para cargarse completos en GPU.
- GPUs recomendadas: no hay datos del autor sobre rendimiento con A100, H100 o RTX 4090; por tamano de arquitectura MoE de 4B activos, caben en RTX 4090 (24 GB), RTX 3090 (24 GB) y GPUs de 16 GB como RTX 4080 o 5080 con precision reducida.
- En GPUs de 16 GB: el autor recomienda activar `--n-cpu-moe 3` o `4` en llama-server para liberar entre 1,2 y 1,6 GB de memoria y dejar espacio a contextos largos y conversaciones multi-turno, con perdida de velocidad practicamente inapreciable segun su nota.
- Despliegue: llama.cpp y llama-server son las opciones documentadas; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Sundance-26B-A4B-it-qat-DPO-GGUF | 25,2B totales, 4B activos | no disponible | no disponible | GGUF | Ajuste DPO para ficcion fronteriza; NSFW; ingles y espanol |
| Base: gemma-4-26B-A4B-it-qat | 26B totales, 4B activos | no disponible | no disponible | safetensors y GGUF | Sin el ajuste literario DPO; comportamiento generalista |
| Sundance-26B-A4B-it-qat-DPO-DPO (version completa) | 25,2B totales, 4B activos | no disponible | no disponible | safetensors | Mismo ajuste del autor sin cuantizacion GGUF |
| Otros modelos de roleplay en GGUF de 8-30B | no disponible | no disponible | variable | GGUF | No hay datos verificables en la informacion proporcionada |

Solo se dispone de la comparativa interna del propio autor entre la version completa y las variantes GGUF; no hay datos de modelos externos para una comparativa rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no es posible confirmar si se permite uso comercial, modificacion o redistribucion del modelo.
- Contenido para adultos (NSFW) y etiqueta `not-for-all-audiences`: no es apto para publico general ni para productos sin filtrado de contenido.
- Entrenado parcialmente con literatura adulta y "uncensored", lo que puede reducir la tasa de rechazos en prompts sensibles y producir respuestas que las politicas de la plataforma destino consideren inapropiadas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; en un modelo orientado a ficcion conviene no confiar en datos historicos exactos.
- Idioma: solo ingles y espanol; la calidad relativa en castellano no esta medida y probablemente sea inferior a la del ingles.
- Razonamiento previo (etiquetas think): si se deja DRY activado con razonamiento habilitado, el modelo puede penalizar su propia respuesta; el autor recomienda DRY en 0.
- Rendimiento en GPU de 16 GB con expertos parcialmente en CPU (`--n-cpu-moe`): el valor de 1,2-1,6 GB liberados es una nota del autor sin medicion publicada.
- Sin resultados de benchmarks ni longitud de contexto oficial: dificil justificar el modelo en productos expuestos a auditoria.
- Versionado caotico en el nombre del repositorio y de las variantes (sufijos DPO y GGUF duplicados en los enlaces del README), lo que aumenta el riesgo de descargar artefactos equivocados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-GGUF
- Modelo base: https://huggingface.co/alphawolfdev/gemma-4-26B-A4B-it-qat-q4_0-unquantized-uncensored-heretic-v2
- Version completa (nombre exacto en la model card, con sufijo DPO-DPO): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO
- Version GGUF referenciada en el README (con sufijo GGUF-DPO-DPO-DPO): https://huggingface.co/alphawolfdev/Sundance-26B-A4B-it-qat-DPO-DPO-DPO-GGUF
- Paper, blog o demo: no disponible en la informacion proporcionada.
