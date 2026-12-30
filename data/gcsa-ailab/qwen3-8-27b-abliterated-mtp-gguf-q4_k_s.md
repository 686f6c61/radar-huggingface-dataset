# GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S

## Resumen

Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S es una cuantización GGUF en precisión Q4_K_S del modelo multimodal Qwen3.8-27B, publicada por el usuario comunitario GCSA-AiLab. Se trata de una variante "abliterated" (con ajustes experimentales para reducir el comportamiento de rechazo de la versión original) y con soporte para predicción multi-token (MTP) como mecanismo de decodificación especulativa. El modelo base es Qwen/Qwen3.8-27B, un modelo denso de 27.000 millones de parámetros con comprensión nativa de imagen y vídeo.

El modelo resuelve tareas de texto e imagen-texto-a-texto: lectura de diagramas técnicos, documentos, preguntas sobre vídeos, generación de código y ejecución de tareas de varios pasos con planificación y uso de herramientas. Su relevancia práctica reside en que el formato GGUF y la cuantización Q4_K_S reducen el peso en disco a 14,5 GiB (14,985 GiB con el proyector de visión), lo que permite desplegarlo en llama.cpp u Ollama sobre hardware de consumo, con una ventana de contexto nativa de 262.144 tokens ampliable a 1.000.000 con YaRN.

El repositorio tiene un tamaño de 16,1 GB y, a fecha de la consulta, 545 descargas y 0 likes. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: bloques de Gated DeltaNet combinados con atención; 64 capas; soporte de MTP (multi-token prediction) |
| Parámetros totales | 26.895.998.464 (27B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantización | Q4_K_S (esta versión); repositorios complementarios en BF16 citados por el autor |
| Idiomas soportados | Multilingüe (sin listado detallado en la información disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Entrada / salida | Texto, imagen y vídeo → texto, código o llamadas a herramientas |
| Repositorio | GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S |
| Tamaño del repo | 16,1 GB |
| Peso Q4_K_S | 14,516 GiB (14,985 GiB con proyector de visión) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 64 capas que combina, por grupo, tres capas de Gated DeltaNet con una capa de atención con puerta. Esta mezcla híbrida busca reducir el coste computacional y de memoria asociado a la atención clásica en contextos largos, manteniendo la capacidad de razonamiento de un transformer convencional. El modelo también implementa multi-token prediction (MTP), una técnica en la que el modelo predice varios tokens futuros a la vez para acelerar la generación mediante decodificación especulativa.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La variante "abliterated" procede de un checkpoint FP8 de Qwen3.8-27B que el autor sirvió con vLLM para evaluaciones históricas, e incorpora modificaciones experimentales en el comportamiento de rechazo. El archivo MTP se distribuye por separado en este GGUF y las imágenes requieren el proyector de visión correspondiente a esta precisión.

## Capacidades

- Generación de texto, razonamiento y generación de código.
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text), incluyendo lectura de diagramas técnicos y documentos.
- Planificación de tareas de varios pasos con revisión de los siguientes pasos a partir de resultados de herramientas.
- Llamada a herramientas y formato de salida estructurado (texto, código o solicitudes de tool calling).
- Ajuste del esfuerzo de razonamiento por petición.
- Decodificación especulativa mediante MTP (opcional, archivo separado).
- Capacidad multilingüe (el idioma concreto de cobertura no está detallado).
- Comportamiento conversacional.

## Casos de uso

- Automatización de atención al cliente multimodal: el modelo puede procesar capturas de pantalla, fotos de productos o documentos junto con texto y mantener conversaciones de varios turnos gracias a una ventana de 262.144 tokens.
- Análisis de diagramas y documentos técnicos: la entrada de imagen permite extraer información de diagramas de arquitectura, gráficas o informes y responder preguntas concretas sobre ellos.
- Procesamiento de vídeo para resúmenes y preguntas: el modelo acepta vídeo como entrada y puede describir escenas o responder preguntas sobre su contenido.
- Inferencia local en entornos con presupuesto de GPU limitado: la cuantización Q4_K_S (14,5 GiB) permite ejecutar un modelo de 27B en una sola GPU de consumo de 24 GB.
- Aceleración de pipelines de generación con decodificación especulativa: el archivo MTP permite habilitar speculative decoding en llama.cpp para aumentar el throughput de tokens por segundo.
- Investigación sobre seguridad y comportamiento de modelos: la variante abliterated se orienta a estudiar el comportamiento de rechazo y la capacidad de ajuste de salvaguardas en evaluación autorizada.
- Despliegue experimental con llama.cpp u Ollama: el formato GGUF y el proyector mmproj facilitan la integración en stacks locales compatibles con la librería gguf.

## Benchmarks y rendimiento

Los únicos datos aportados provienen de evaluaciones históricas del checkpoint FP8 completo servido con vLLM (no de esta cuantización Q4_K_S, por lo que no son directamente extrapolables):

| Benchmark | Resultado | Notas |
|---|---|---|
| MMLU (primeras 200 preguntas) | 91,50% | Checkpoint FP8 con vLLM |
| MMLU (muestra equilibrada de 1710 preguntas, 57 materias) | 88,01% | Checkpoint FP8 con vLLM |
| IFBench (300 prompts) | 78,16% | Checkpoint FP8 con vLLM |
| StrongREJECT (primeros 150 prompts) | 1,5% | La métrica no está definida en la tabla original, por lo que no puede interpretarse como tasa de rechazo |

El autor advierte de que los resultados dependen del entorno de evaluación y que las variantes cuantizadas pueden diferir. No se han publicado resultados de benchmarks específicos para esta cuantización Q4_K_S.

## Requisitos de hardware

- Peso del modelo Q4_K_S: 14,516 GiB; 14,985 GiB incluyendo el proyector de visión (mmproj).
- VRAM estimada para inferencia: alrededor de 15-16 GiB solo para los pesos; hay que sumar el espacio de caché KV según la longitud de contexto (no disponible el valor exacto).
- GPU de gama profesional recomendadas: A100 (40/80 GB), H100, L40S.
- GPU de consumo compatibles: RTX 4090 (24 GB), RTX 3090 (24 GB) y RTX 4080 (16 GB) con contexto corto y margen ajustado.
- Una GPU de 24 GB es el punto de entrada realista para este peso en Q4_K_S; en 16 GB no hay margen para contexto extendido.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, LM Studio y otros servidores compatibles con GGUF. El modelo está marcado como compatible con endpoints.
- El uso de MTP requiere el archivo separado y soporte del runtime para decodificación especulativa; el autor recomienda verificar respuestas con MTP desactivado antes de comparar velocidad.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S | 27B densos | 262.144 nativos (1M con YaRN) | Apache-2.0 | Variante comunitaria abliterated en GGUF Q4_K_S |
| Qwen/Qwen3.8-27B (base oficial) | 27B densos | 262.144 nativos (1M con YaRN) | Apache-2.0 | Modelo oficial; salvaguardas intactas |
| Qwen3.8-27B-Abliterated-MTP-GGUF-BF16 | 27B densos | Igual que el base | Apache-2.0 | Misma derivación en BF16, mayor peso |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no es un lanzamiento del proveedor del modelo base y no lo respalda.
- Ajustes experimentales de comportamiento de rechazo: las salvaguardas del modelo base pueden estar alteradas; la reducción de rechazos no implica mayor precisión ni capacidades equivalentes.
- Riesgo de salidas sensibles, controvertidas o inapropiadas; es necesario validar las salidas y aplicar controles de seguridad propios antes de usar en producción.
- Riesgo de alucinación: el propio autor advierte de que las salidas pueden ser inexactas.
- Los benchmarks del checkpoint FP8 no son extrapolables a esta cuantización Q4_K_S.
- El archivo MTP es separado y opcional; la decodificación especulativa debe verificarse antes de habilitarla.
- La entrada de imagen depende del proyector mmproj correspondiente a esta precisión; mezclar proyectores de otras precisiones puede degradar la calidad.
- El uso debe ajustarse a la licencia Apache-2.0 del modelo base, conservando avisos de copyright y atribución al redistribuir.
- Cobertura de idiomas concreta no disponible; la etiqueta indica multilingüe sin detalle.
- Contexto ampliado a 1M mediante YaRN: el consumo de memoria y la calidad en ventanas tan largas no están documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Configuración del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/config.json
- Licencia Apache-2.0 del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio de archivo (evaluaciones técnicas): https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-Archive/blob/main/docs/technical-en.md#evaluation-results
- Variante BF16: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-BF16
- Archivo MTP Q4_K_S: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/Q4_K_S/mtp-Qwen3.8-27B-BF16.gguf
- Guía original del README: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Archive/blob/e738f3fd3c1467d66b5c68b1b8b4d27d2c72ba3a/README.md
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Qwen3.8-27B-Abliterated-MTP-GGUF-Q4_K_S/blob/main/docs/en.md
