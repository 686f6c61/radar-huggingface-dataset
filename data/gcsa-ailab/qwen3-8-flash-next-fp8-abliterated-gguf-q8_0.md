# GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0

## Resumen

Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0 es una derivación comunitaria no oficial del modelo multimodal Qwen3.8-Flash-Next, publicada por GCSA-AiLab en formato GGUF cuantizado a Q8_0. El modelo base, desarrollado por el equipo Qwen, es un modelo experimental de mezcla de expertos (MoE) de 48 capas que previsualiza la arquitectura de Qwen4, con atención dispersa que selecciona pasajes relevantes en bloques pequeños para reducir el coste de procesar entradas largas.

La variante publicada aplica una modificación de comportamiento de rechazo mediante Abliterix sobre el checkpoint FP8 original y lo exporta a GGUF Q8_0 para su uso con llama.cpp. El repositorio contiene un único archivo de pesos de aproximadamente 175,281 GiB, sin proyector de visión separado, por lo que en la práctica está orientado a texto y código. Su relevancia radica en ofrecer una ventana de contexto nativa de 262.144 tokens (ampliable a 1.000.000 con YaRN) y soporte de decodificación especulativa mediante MTP, todo en un formato ejecutable localmente con llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 48 capas, con atención dispersa; componente separado de embeddings n-gram y componente MTP |
| Parametros totales | 176.943.899.520 (metadatos del Hub); desglose según model card: 125B en el backbone de lenguaje, 51B en embeddings n-gram y 4B en MTP |
| Parametros activos | 6B por token en el backbone de lenguaje |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.000.000 con YaRN |
| Tipos de cuantizacion | Q8_0 (única variante en este repositorio); existe un sidecar MTP opcional en Q8_0 |
| Idiomas soportados | Multilingüe (sin lista detallada en la información disponible) |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (archivo `Qwen3.8-Flash-Next-Abliterix-Direct-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas con atención dispersa que selecciona pasajes relevantes en bloques pequeños, lo que reduce el coste computacional en entradas largas. El backbone de lenguaje tiene 125B parámetros con 6B activos por token, y se complementa con un componente de embeddings n-gram de 51B parámetros y un componente de multi-token prediction (MTP) de 4B parámetros. El MTP habilita decodificación especulativa, disponible como archivo sidecar opcional en este repositorio.

Esta variante concreta es una derivación comunitaria que aplica ajustes experimentales de Abliterix sobre el comportamiento de rechazo del checkpoint FP8 original, y después lo cuantiza a Q8_0 para llama.cpp. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se publican tasas de rechazo comparables ni puntuaciones de capacidad general para esta versión modificada; las métricas oficiales del modelo base no son aplicables a esta derivación.

## Capacidades

- Generación de texto y código, con capacidad de analizar código a través de múltiples documentos.
- Interpretación de gráficos y vídeos en el modelo base (entrada de texto, imágenes y vídeo); sin embargo, esta exportación GGUF no incluye proyector de visión separado, por lo que en la práctica el uso multimodal no está operativo en este repositorio.
- Solicitud de llamadas a herramientas (tool calling / function calling).
- Razonamiento multi-paso y uso en agentes.
- Esfuerzo de razonamiento ajustable (reasoning effort configurable).
- Capacidades multilingües según los metadatos del modelo base.
- Decodificación especulativa mediante MTP (requiere soporte `draft-mtp` en el runtime).
- Comportamiento de rechazo modificado experimentalmente mediante Abliterix.

## Casos de uso

- Análisis de código entre documentos: el modelo puede comparar versiones de documentación de API y listar parámetros obsoletos, sus reemplazos y los tests a añadir, aprovechando la ventana de 262.144 tokens para incluir varios documentos en un mismo contexto.
- Asistencia a la revisión de código en pipelines de CI/CD: con soporte de tool calling, puede integrarse en flujos automatizados que consultan repositorios y generan informes de cambios.
- Procesamiento de entradas largas en local: la atención dispersa y la ventana ampliable a 1.000.000 tokens con YaRN permiten resumir o analizar documentos extensos en entornos con llama.cpp.
- Investigación sobre comportamiento de modelos: al ser una derivación con ajustes de rechazo, es adecuada para estudios de seguridad y evaluación autorizada de cambios en salvaguardas.
- Experimentación con decodificación especulativa: el sidecar MTP permite probar y medir aceleraciones de inferencia con `draft-mtp` en llama.cpp.
- Despliegue de chat conversacional multilingüe en local: el pipeline etiquetado como conversacional y los metadatos multilingües permiten usar el modelo como asistente de texto en varios idiomas.
- Evaluación de cuantización Q8_0: sirve para medir el impacto de la cuantización Q8_0 frente al checkpoint FP8 original en tareas de texto y código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones oficiales de benchmarks solo aplican al modelo sin modificar y que no se reportan tasas de rechazo comparables ni puntuaciones de capacidad general para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q8_0 ocupa aproximadamente 175,281 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto, por lo que se requiere hardware con capacidad de memoria igual o superior a esa cifra más el overhead del contexto.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del archivo, no cabe en GPUs de consumo habituales.
- ¿Cabe en consumer GPU? No, dado el tamaño de ~175 GiB del archivo Q8_0.
- Opciones de despliegue: llama.cpp con una build que soporte `qwen4exp`; el MTP requiere soporte `draft-mtp`. Descarga mediante `hf download`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0 (esta ficha) | 176,9B totales / 6B activos | 262.144 (1.000.000 con YaRN) | Qwen Community License 1.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3.8-Flash-Next-FP8 (modelo base) | 176,9B totales / 6B activos | 262.144 (1.000.000 con YaRN) | Qwen Community License 1.0 | Checkpoint FP8 oficial en Hugging Face |
| Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive | no disponible | no disponible | Qwen Community License 1.0 | Variante MLX en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es una derivación comunitaria no oficial; no es un lanzamiento del proveedor del modelo base.
- Incluye ajustes experimentales de comportamiento de rechazo que pueden alterar las salvaguardas del modelo base; la model card advierte de que una menor tasa de rechazo no implica mayor precisión ni capacidades sin cambios.
- No hay proyector de visión separado en esta exportación GGUF, por lo que las capacidades de imagen y vídeo del modelo base no están disponibles en este repositorio.
- Riesgo de alucinación y salidas inexactas; la model card recomienda validar los resultados en el entorno previsto.
- Los sesgos conocidos no están documentados en la información disponible.
- La licencia Qwen Community License 1.0 impone obligaciones de atribución y avisos de copyright al redistribuir; hay que consultar los términos originales.
- La cuantización Q8_0 y la modificación de Abliterix pueden degradar capacidades respecto al checkpoint FP8 original.
- El uso de MTP requiere soporte `draft-mtp` y una build de llama.cpp compatible con `qwen4exp`.
- No se deben usar para actividades ilegales ni para dañar a terceros, según la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base FP8: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8
- Configuración oficial: https://huggingface.co/Qwen/Qwen3.8-Flash-Next-FP8/blob/main/config.json
- Licencia Qwen Community License 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Sidecar MTP Q8_0: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-MTP-Q8_0
- Archivo GGUF original: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive
- Variante MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive
- Notas técnicas GGUF: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-GGUF-Original-Archive/blob/main/docs/technical-en.md#files
- Notas técnicas MLX: https://huggingface.co/GCSA-AiLab/Qwen3.8-Flash-Next-FP8-Abliterated-MLX-Archive/blob/main/docs/technical-en.md#mlx-quantization
