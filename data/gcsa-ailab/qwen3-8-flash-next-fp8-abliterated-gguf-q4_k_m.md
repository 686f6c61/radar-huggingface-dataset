# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M

## Resumen

Qwen3.8-Flash-Next es un modelo multimodal experimental de Qwen (basado en la familia Qwen3.8) que prefigura la arquitectura de Qwen4. Emplea una mezcla de expertos (MoE) de 48 capas con atención dispersa que selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas, y una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 mediante YaRN. Analiza código entre documentos, interpreta gráficos y vídeo, y puede solicitar llamadas a herramientas; el nivel de esfuerzo de razonamiento es ajustable.

Esta ficha corresponde a una cuantización GGUF Q4_K_M publicada por el usuario comunitario GCSA-AiLab: **Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M**. Se trata de un derivado no oficial del checkpoint FP8 `Qwen/Qwen3.8-Flash-Next`, modificado con «Abliterix» para ajustar el comportamiento de rechazo, y exportado a un único archivo GGUF de unos 110,946 GiB. Es relevante porque permite ejecutar un MoE de este tamaño en llama.cpp con cuantización de 4 bits, aunque la versión actual no incluye proyector visual independiente, por lo que conviene empezar por texto y código.

El modelo acumula 1.782 descargas y 0 likes en el momento de la consulta (creado el 2026-12-16, actualizado el 2026-12-30).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) de 48 capas con atención dispersa; componentes separados de embeddings n-grama y predicción multi-token (MTP) |
| Parametros totales | 176.943.899.520 (metadatos del Hub); la tarjeta indica 125B en el backbone de lenguaje + 51B en embeddings n-grama + 4B en MTP |
| Parametros activos | 6B por token (según la tarjeta del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q4_K_M (única variante en este repositorio) |
| Idiomas soportados | Multilingüe (sin desglose de idiomas en la información disponible) |
| Licencia | Qwen Community License 1.0 (`qwen-community-license-1.0`) |
| Formato de pesos | GGUF (`Qwen3.8-Flash-Next-Abliterix-Direct-Q4_K_M.gguf`); el checkpoint fuente es FP8 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas: un backbone de lenguaje de 125B parámetros que activa 6B por token, más 51B adicionales para embeddings de n-grama y 4B para un módulo de predicción multi-token (MTP). Su rasgo técnico destacable es la atención dispersa con selección de pasajes en bloques pequeños, orientada a abaratar el procesamiento de entradas muy largas, y el esfuerzo de razonamiento ajustable. Soporta decodificación especulativa mediante MTP (requiere soporte `draft-mtp` en el runtime) y necesita un build de llama.cpp compatible con `qwen4exp`.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO, ya que la información proporcionada no los incluye. La variante aquí descrita fue modificada con «Abliterix» para alterar el comportamiento de rechazo (refusals) y luego cuantizada a Q4_K_M; la tarjeta no aporta tasas de rechazo ni puntuaciones de capacidad para estas versiones modificadas, y advierte de que las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo ajustable.
- Análisis de código entre documentos y comparación de versiones de APIs.
- Solicitudes de llamadas a herramientas (tool calling) emitidas por el modelo.
- Interpretación de gráficos y de vídeo (según la tarjeta del modelo base).
- Capacidades multilingües (sin listado detallado de idiomas disponible).
- Capacidades multimodales (vision-language, image-text-to-text) presentes en el pipeline y las etiquetas, pero la versión GGUF actual no incluye proyector visual separado: el uso práctico inmediato es texto y código.
- Decodificación especulativa vía MTP con un archivo sidecar opcional.

## Casos de uso

- Migración de código entre versiones: comparar dos versiones de la documentación de una API con varios clientes, listar parámetros obsoletos, sus reemplazos y las pruebas a añadir. Es un caso que el propio autor propone y que se beneficia del contexto de 262.144 tokens para cargar varios documentos a la vez.
- Revisión de código en pipelines de CI/CD: el modelo puede emitir solicitudes de llamada a herramientas para consultar el repositorio o ejecutar comprobaciones, integrándose en flujos automatizados de revisión.
- Atención al cliente con historial largo: la ventana de 262.144 tokens nativos permite mantener conversaciones multi-turno con transcripciones extensas sin recortes agresivos.
- Extracción de información de documentación técnica extensa: comparación de especificaciones, detección de discrepancias entre manuales y resúmenes de cambios entre releases.
- Generación de código asistida en local: al estar en GGUF Q4_K_M puede ejecutarse con llama.cpp o Ollama en estaciones de trabajo con GPU de gama alta, lo que resulta útil cuando la política de datos impide enviar el código a una API externa.
- Investigación sobre comportamiento y salvaguardas: el ajuste de rechazo con Abliterix lo hace útil para estudios controlados de robustez, siempre que se validen las salidas y se cumpla la licencia.
- Procesamiento de flujos documentales con carga repetida: con MTP activado se puede reducir la latencia en generaciones largas, útil en tareas por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que las puntuaciones oficiales aplican solo al modelo sin modificar y que no se han medido tasas de rechazo ni capacidades generales para esta variante modificada.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa unos 110,946 GiB en disco; en memoria, con pesos comprimidos y caché KV, un despliegue en GPU requiere del orden de 112-120 GiB más el espacio de la caché según la longitud de contexto. El consumo real depende del runtime y de la ventana configurada.
- Ajuste en GPU: no cabe en GPUs consumer individuales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) de una sola pieza. Es viable en configuraciones multi-GPU, en nodos de gama profesional/centro de datos (A100, H100, H200) o mediante descarga híbrida a RAM del sistema (offload), con la penalización de latencia correspondiente.
- Despliegue: llama.cpp (build con soporte `qwen4exp`), Ollama y cualquier front-end compatible con llama.cpp; no está indicado vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La tarjeta menciona decodificación especulativa con MTP (`draft-mtp`) como mecanismo opcional para acelerar la generación, pero no aporta cifras.
- Precaución de memoria: la tarjeta recuerda que el tamaño de descarga es espacio en disco y que la memoria en ejecución depende del runtime y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M (esta ficha) | ~177B totales, 6B activos | 262.144 nativos; 1M con YaRN | GGUF Q4_K_M | Qwen Community License 1.0 | HF, comunidad (GCSA-AiLab) |
| Qwen/Qwen3.8-Flash-Next-FP8 (checkpoint oficial) | ~177B totales, 6B activos | 262.144 nativos; 1M con YaRN | FP8 | Qwen Community License 1.0 | HF, oficial |
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M | ~177B totales, 6B activos | 262.144 nativos; 1M con YaRN | GGUF Q4_K_M con MTP | Qwen Community License 1.0 | HF, comunidad (GCSA-AiLab) |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive | ~177B totales, 6B activos | 262.144 nativos; 1M con YaRN | MLX cuantizado | Qwen Community License 1.0 | HF, comunidad (GCSA-AiLab) |

No hay datos de rendimiento para estas variantes, por lo que la comparativa se limita a formato, licencia y disponibilidad. Otras alternativas de la categoría MoE multimodal no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El ajuste de rechazo con Abliterix puede degradar o alterar las salvaguardas del modelo base; la tarjeta advierte de que un rechazo reducido no implica mayor precisión ni capacidades intactas. Es obligatorio validar salidas en producción.
- Es un derivado no oficial de comunidad, no un lanzamiento de Qwen, y no dispone de puntuaciones de benchmark propias.
- La versión GGUF actual no incluye proyector visual separado: las capacidades de imagen y vídeo del modelo base no son utilizables de forma fiable con este archivo; conviene limitarse a texto y código.
- Riesgo de alucinación habitual en modelos generativos, sin mitigaciones documentadas: las salidas pueden ser inexactas.
- Licencia Qwen Community License 1.0: exige conservar avisos de copyright y atribución al redistribuir; las condiciones de uso comercial deben revisarse en el texto original enlazado.
- El tamaño de ~111 GiB descarta despliegue en una GPU consumer individual; en configuraciones multi-GPU o con offload a RAM el rendimiento depende fuertemente del runtime y de la ventana de contexto configurada.
- Requiere builds específicos de llama.cpp con soporte `qwen4exp` (y `draft-mtp` si se usa decodificación especulativa): no funciona en versiones antiguas.
- No se dispone de información sobre sesgos conocidos ni sobre el desglose de idiomas soportados.
- El campo de parámetros de los metadatos del Hub (176.943.899.520) no coincide exactamente con el desglose de la tarjeta (125B + 51B + 4B = 180B); conviene verificar en el checkpoint oficial.
- Uso prohibido para actividades ilegales o daño a terceros según la tarjeta; los archivos se ofrecen tal cual («AS IS»).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M
- Archivo GGUF principal: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M/blob/main/Qwen3.8-Flash-Next-Abliterix-Direct-Q4_K_M.gguf
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q4_K_M/blob/main/docs/en.md
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint oficial FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Variante MTP Q4_K_M: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q4_K_M
- Archivo MTP: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/3deccfdd8df37f1f1894cb9861286a1a06706124/Q4_KM/mtp-Qwen3.8-Flash-Next-Abliterix-Direct-Q4_K_M.gguf
- Archivo de origen GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Archivo de origen MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
- Guía original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/3deccfdd8df37f1f1894cb9861286a1a06706124/README.md
- Ficheros fuente (commit 3deccfdd): https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/tree/3deccfdd8df37f1f1894cb9861286a1a06706124
