# ciruai/M5-Ultra-512-CVQ-Ling-3.3-Flash

## Resumen

M5-Ultra-512-CVQ-Ling-3.3-Flash es una edición cuantizada del modelo Ling-3.3-flash de inclusionAI, publicada por el usuario ciruai y orientada a su ejecución local en un Apple M5 Ultra con 512 GB de memoria unificada. El modelo base es un MoE multimodal nativo de texto, imagen y vídeo con 560 000 millones de parámetros totales, 25 000 millones activos por token y una ventana de contexto de hasta 1 millón de tokens. Esta edición comprime las 68 capas MoE enrutadas a 4,00 bits por peso mediante el formato propietario CVQ v4.0 de Ciru, manteniendo en precisión nativa FP8 la atención y el tronco denso, así como la cabeza de salida en 8 bits con transformada de Hadamard.

Su relevancia radica en que permite servir un modelo de escala muy superior a la de los modelos abiertos habituales en hardware de consumo de gama alta (Mac), con el pack ocupando unos 272 GiB y un consumo residente medido de 301,1 GiB con 8 slots de concurrencia y 336,2 GiB con 128 slots más 1M de KV. El autor reporta métricas propias de decodificación especulativa, recuperación en contexto largo y un benchmark de código interno del 98,8 %.

No se dispone de ficha de modelo independiente para esta edición más allá de la model card; los datos de arquitectura del modelo base se toman de la propia model card y del identificador de arquitectura `bailing_moe_v3_vl`. El alcance del recuento de parámetros del repositorio no está verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), atención FP8 y tronco denso en precisión nativa; 68 capas MoE enrutadas |
| Parametros totales | 560 000 millones (según model card; recuento del repositorio sin verificar) |
| Parametros activos | 25 000 millones por token |
| Longitud de contexto | Hasta 1 048 576 tokens (rango operativo reportado: 262 144–1 048 576) |
| Tipos de cuantizacion | CVQ v4.0 a 4,00 bits/peso en capas MoE enrutadas; FP8 en atención y tronco denso; cabeza de salida 8-bit con Hadamard; existen etiquetas `8-bit` y `fp8`. Edición hermana de 256 GB a 2,58 bpw |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (con `custom_code`), pack auto-contenido de ~272 GiB en formato Ciru RCS |

## Arquitectura y entrenamiento

El modelo base, Ling-3.3-flash de inclusionAI, es un transformer de mezcla de expertos (MoE) multimodal nativo que procesa texto, imagen y vídeo, con 560 000 millones de parámetros totales y 25 000 millones activos por token, e incluye codificadores de visión y vídeo completos. Esta edición de ciruai no modifica la topología: reemplaza los pesos de las 68 capas MoE enrutadas por una representación CVQ v4.0 de 4,00 bits por peso, mientras conserva la atención y el tronco denso en FP8 nativo y la cabeza de salida en 8 bits con transformada de Hadamard. La fidelidad de la compresión se evalúa con divergencia KL media frente al modelo fuente de 0,0203 nats (holdout de 65K) y 0,0097 nats (holdout de 128K).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base se entrenó con RLHF o DPO. Tampoco se documentan innovaciones de arquitectura internas del modelo base más allá de la condición MoE multimodal. Sí se describe un mecanismo de decodificación especulativa híbrida apoyado en un drafter opcional de ~2,5 GiB (Ling-3.3-flash DSpark CVQ), que eleva la velocidad de decodificación en un solo flujo de 33,7 tokens/s a 47,7–54,9 tokens/s con `T=0`.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Comprensión y generación sobre entradas de imagen y vídeo (pipeline `image-text-to-text`), con codificadores de visión y vídeo completos.
- Procesamiento de contexto muy largo de hasta 1 millón de tokens, con recuperación verificada según el autor hasta 1,10 millones de tokens activos (21/21 PASS en pruebas de retrieval).
- Uso de herramientas (tool calling) y razonamiento multi-paso orientado a agentes, según la comprobación de capacidades del autor (18/18 PASS en herramientas, matemáticas, lógica, visión y NIAH).
- Generación de código con soporte de tareas complejas (98,8 % en un benchmark interno de 164 tareas del autor).
- Capacidad de concurrencia elevada: hasta 128 slots simultáneos.
- No se documenta soporte de audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistentes de código en local para desarrolladores con Mac de gama alta: el modelo cubre generación y revisión de código con 1M de contexto, lo que permite incluir repositorios completos en la ventana y mantener coherencia entre ficheros.
- Análisis de documentos largos y bases de conocimiento empresarial: con hasta 1 millón de tokens y recuperación verificada en contexto largo, es adecuado para consultar contratos, informes o corpus técnicos sin troceado agresivo.
- Procesamiento de imagen y vídeo en flujo conversacional: el pipeline image-text-to-text permite describir, resumir o responder preguntas sobre capturas, figuras y clips de vídeo en el propio escritorio del usuario.
- Agentes autónomos con llamadas a herramientas: la capacidad de tool calling y el rendimiento multi-paso permiten orquestar flujos de recogida de datos, ejecución de comandos y resúmenes intermedios.
- Servicio multiusuario local en Mac: con 128 slots y 216,6 tokens/s agregados en mezcla de prompts únicos (371 tokens/s en régimen estable), puede atender a un equipo pequeño sin salir del equipo.
- Prototipado de investigación multilingüe en inglés y chino: útil para experimentos de razonamiento y evaluación de modelos MoE grandes en entornos sin GPU de centro de datos.
- Evaluación de técnicas de cuantización: los datos de divergencia KL y las métricas comparativas permiten usar esta edición como referencia para estudiar el impacto de cuantizar MoE a 4 bpw.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la model card del autor, medidos en un Apple M5 Ultra con 512 GB mediante Ciru RCS, y son métricas propias, no comparables con benchmarks públicos estándar salvo indicación expresa del autor.

| Metrica | Resultado |
|---|---|
| Decodificacion en un solo flujo (plana) | 33,7 tokens/s |
| Decodificacion especulativa hibrida (7K -> 907K) | 47,7 -> 54,9 tokens/s (`T=0`); 43,3–47,0 tokens/s (`T=1,0`) |
| Procesamiento de prompt (2K / 16K / 472K) | 1 635 / 1 290 / 1 016 tokens/s |
| Decodificacion de alta concurrencia (128 slots) | 216,6 tokens/s mezcla (~371 tokens/s en regimen estable) |
| Recuperacion en contexto largo (hasta 1,10M tokens activos) | 21 / 21 PASS |
| Comprobacion multicapacidad (herramientas, matematicas, logica, vision, NIAH) | 18 / 18 PASS |
| Benchmark de codigo interno (164 tareas, `T=1,0`) | 98,8 % (160/162 completadas a 160,6 tokens/s) |
| Divergencia KL media frente al modelo fuente (65K / 128K holdout) | 0,0203 / 0,0097 nats |
| Memoria residente (8 slots / 128 slots + 1M KV) | 301,1 GiB / 336,2 GiB |

No se han publicado resultados de benchmarks públicos estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: un único Apple M5 Ultra con 512 GB de memoria unificada, Metal 4.1 y macOS 27.2 o posterior. No se documenta ejecución en GPU de centro de datos.
- Almacenamiento: descarga de aproximadamente 272 GiB más el drafter opcional de ~2,5 GiB.
- Memoria en uso: 301,1 GiB con 8 slots de concurrencia y 336,2 GiB con 128 slots más 1M de caché KV.
- No cabe en GPU de consumo de 16–48 GB (RTX 4090, RTX 5090, etc.), dado el tamaño del pack y la memoria residente requerida.
- No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI; la única vía descrita es Ciru RCS for Mac.
- Rendimiento: 33,7 tokens/s en decodificación plana de un solo flujo, hasta 54,9 tokens/s con decodificación especulativa híbrida, y de 1 016 a 1 635 tokens/s en procesamiento de prompt según longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| M5-Ultra-512-CVQ-Ling-3.3-Flash | 560B totales, 25B activos | 1M | MIT | Hugging Face (ciruai) | Requiere Apple M5 Ultra 512 GB y Ciru RCS |
| Ling-3.3-flash (inclusionAI) | 560B totales, 25B activos | 1M | no disponible en la informacion | Hugging Face | Modelo fuente sin cuantizar; pesos en precisión nativa |
| M5-Ultra-256-CVQ-Ling-3.3-Flash | 560B totales, 25B activos | hasta 1M | MIT | Hugging Face (ciruai) | Edición hermana a 2,58 bpw para 256 GB |

No se dispone de datos de benchmarks públicos ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; el modelo base solo cubre inglés y chino, lo que limita su uso en otros idiomas.
- Alucinación: todas las métricas son autoevaluaciones del autor; no hay validación independiente ni benchmarks públicos que cuantifiquen la tasa de alucinación.
- Dependencia de formato propietario: los pesos usan el formato CVQ v4.0 y requieren Ciru RCS for Mac; no hay soporte documentado en stacks estándar (vLLM, llama.cpp, Ollama, TGI).
- Restricciones de plataforma: solo Apple M5 Ultra 512 GB con Metal 4.1 y macOS 27.2 o superior; no es ejecutable en GPU NVIDIA ni en Mac de menor memoria.
- Licencia MIT heredada del modelo base; conviene verificar la licencia de inclusionAI/Ling-3.3-flash antes de uso comercial, ya que no está confirmada en la información disponible.
- Alcance del recuento de parámetros sin verificar: los 560B se toman de la model card y no están confirmados.
- Fidelidad de cuantización: la divergencia KL frente al fuente (hasta 0,0203 nats en 65K) implica diferencias medibles en las salidas respecto al modelo original.
- Advertencia sobre el origen del repositorio: autor individual y sin descargas ni valoraciones; conviene validar los checksums (`SHA256SUMS`) antes de usarlo.
- La búsqueda web no devolvió información relacionada con el modelo; los únicos datos disponibles provienen de la model card y de los metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Ling-3.3-Flash
- Ficheros y checksums: https://huggingface.co/ciruai/M5-Ultra-512-CVQ-Ling-3.3-Flash/tree/main
- Edición hermana de 256 GB (2,58 bpw): https://huggingface.co/ciruai/M5-Ultra-256-CVQ-Ling-3.3-Flash
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
