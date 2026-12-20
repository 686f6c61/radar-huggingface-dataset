# firelzrd/Inkling-2-Mini-HIA-GGUF

## Resumen

Inkling-2-Mini-HIA-GGUF es una cuantización en formato GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario firelzrd. Su particularidad no reside en los pesos —que no se modifican respecto al original— sino en que está pensada para ejecutarse con HIA (Hierarchical Indexed Attention), una técnica de atención dispersa (sparse attention) sin entrenamiento que acelera la generación en contextos largos dentro de llama.cpp sobre CUDA.

El modelo tiene 26.070.390.272 parámetros según los metadatos del Hub (aproximadamente 26,07 mil millones) y está orientado a generación de texto con ventanas de contexto muy extensas: la model card demuestra ejecuciones a 131k, 262k y hasta 1.038k tokens. La cuantización incluida en el repositorio es `Inkling-2-Mini-UD-IQ4_XS.gguf`, copia exacta de la publicada por unsloth/Inkling-2-Mini-GGUF.

Es relevante ahora porque propone una vía práctica para servir modelos de ~26B con contextos de un millón de tokens en GPUs de consumo o de gama profesional antigua (RTX 3090), manteniendo una tasa de acierto alta en tareas de recuperación de información oculta en el contexto. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; la model card no detalla la arquitectura interna) |
| Parametros totales | 26.070.390.272 (~26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.038k tokens en las pruebas del autor (configuración `-c 262144` en el ejemplo de uso) |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (incluida en el repo); compatible con cuantizaciones GGUF de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna ni el proceso de entrenamiento del modelo base thinkingmachines/Inkling-2-Mini; esa información no está disponible en los datos proporcionados. Lo que sí se detalla es el mecanismo de inferencia: HIA (Hierarchical Indexed Attention), una atención dispersa sin entrenamiento (training-free) implementada en el motor hiattn, un fork de llama.cpp. Los pesos no se modifican; HIA opera a nivel de motor y, en un llama.cpp sin HIA, el modelo funciona con atención completa convencional.

La innovación técnica destacable es la combinación de HIA con cuantización IQ4_XS y caché KV en q8_0, lo que permite mantener contextos de un millón de tokens en una sola GPU con 23,6 GB de VRAM y 16 GB de RAM en el caso de 1.038k tokens. La técnica requiere `-np 1` (una sola secuencia en caché) y se configura mediante variables de entorno (`HIATTN=1`, `HIATTN_PP=1`, `HIATTN_REST=2`, `HIATTN_READ=1216`, `HIATTN_PLANES=1`). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Procesamiento de contextos muy largos: hasta 1.038k tokens en las pruebas publicadas, con atención dispersa HIA.
- Recuperación de información en contexto largo: en las pruebas del autor encontró 160 de 160 códigos ocultos a 256k tokens y 79 de 80 a 1.038k tokens.
- Ejecución en llama.cpp con soporte CUDA y atención flash (`-fa on`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de visión: la model card indica que el proyector de visión está en el repositorio fuente, pero esta cuantización GGUF es solo de texto.
- Tool calling, agentes, razonamiento multi-paso, matemáticas y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar libros completos, informes o expedientes de cientos de miles de tokens en una sola pasada gracias a su ventana de hasta 1.038k tokens con HIA, evitando técnicas de chunking y recuperación externa.
- Búsqueda de agujas en un pajar (needle-in-a-haystack) en producción: las pruebas del autor muestran una tasa de acierto de 160/160 a 256k y 79/80 a 1.038k, lo que lo hace adecuado para localizar datos concretos dentro de corpus masivos.
- Asistentes de código sobre repositorios completos: con contextos de cientos de miles de tokens, el modelo puede recibir varios ficheros y el historial de un proyecto para responder preguntas o generar parches sin perder referencias cruzadas.
- Resumen y extracción de información de actas o transcripciones largas: reuniones de varias horas o transcripciones de cientos de miles de palabras caben en una única ventana, reduciendo la pérdida de contexto entre fragmentos.
- Servicio de inferencia en GPU de gama profesional antigua: el autor demuestra 70,1 tokens/s a 262k y 50,5 tokens/s a 1.038k en RTX 3090, lo que permite desplegar contextos largos sin GPUs de última generación.
- Evaluación de técnicas de atención dispersa: investigadores pueden comparar HIA frente a atención completa usando el mismo checkpoint y medir impacto en calidad y throughput en tareas de recuperación en contexto largo.
- Chat conversacional con memoria extensa: el tag `conversational` y la ventana de contexto permiten mantener historiales de conversación muy largos sin truncar.

## Benchmarks y rendimiento

La model card incluye mediciones de velocidad de generación (tokens/s) en RTX 3090, medidas una sola vez cada una:

| Contexto | Atención completa, q8_0 | Atención completa, f16 | HIA (1 GPU, q8_0) |
|---|---|---|---|
| 131k | 54,1 | 53,7 | 71,7 |
| 262k | 37,1 | 28,2 (2 GPUs) | 70,1 |
| 1.038k | no cabe en 2 GPUs | no cabe | 50,5 |

Resultados de recuperación en contexto largo: a 256k tokens, HIA y atención completa encontraron 160 de 160 códigos ocultos; a 1.038k tokens, HIA encontró 79 de 80 en una sola GPU, con 23,6 GB de VRAM y 16 GB de RAM.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la cuantización UD-IQ4_XS de un modelo de ~26B ocupa del orden de 14-16 GB en pesos; el repo completo pesa 15,7 GB. Con caché KV en q8_0 y HIA, el autor reporta 23,6 GB de VRAM a 1.038k tokens en una sola GPU.
- GPU recomendadas: RTX 3090 (mediciones publicadas); GPUs con 24 GB o más de VRAM son el objetivo principal. Para atención completa a 262k se necesitaron 2 GPUs en f16.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) y tarjetas equivalentes o superiores; en tarjetas de 16 GB probablemente solo con contextos reducidos (no confirmado en la información disponible).
- Opciones de despliegue: llama.cpp con el fork hiattn (build propio) y `llama-server`; en llama.cpp estándar funciona con atención completa sin las ventajas de HIA.
- Latencia y throughput: 71,7 tokens/s a 131k, 70,1 tokens/s a 262k y 50,5 tokens/s a 1.038k con HIA en RTX 3090; con atención completa, 54,1 tokens/s a 131k y 37,1 tokens/s a 262k en q8_0.
- RAM: 16 GB reportados en la prueba de 1.038k tokens.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card referencia el modelo base thinkingmachines/Inkling-2-Mini y la cuantización de unsloth/Inkling-2-Mini-GGUF, pero no incluye comparativas de rendimiento con otros modelos. No disponible.

## Limitaciones y advertencias

- La cuantización IQ4_XS introduce pérdida de precisión respecto al modelo base en f16/bf16; no se han publicado evaluaciones de calidad de esta cuantización concreta.
- HIA requiere `-np 1` (una sola secuencia en caché); no es compatible con procesamiento por lotes de múltiples peticiones simultáneas en el mismo proceso.
- HIA solo acelera en llama.cpp sobre CUDA; en CPU u otros backends no se aplica la optimización.
- Esta cuantización es solo de texto: el proyector de visión del modelo base no está incluido.
- Los benchmarks de velocidad se midieron una sola vez cada uno, por lo que pueden variar según el sistema.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específicos del modelo base en los datos disponibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base thinkingmachines/Inkling-2-Mini por si añade restricciones adicionales.
- El repositorio tiene 161 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Inkling-2-Mini-HIA-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantización de referencia: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Código de hiattn: https://github.com/firelzrd/hiattn
- Paper (inglés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_en.pdf
- Paper (japonés): https://github.com/firelzrd/hiattn/releases/download/v1.0/hia_ja.pdf
- Documentación de HIA: https://github.com/firelzrd/hiattn/blob/hia/docs/hiattn.md
