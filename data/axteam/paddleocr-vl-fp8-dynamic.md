# axteam/PaddleOCR-VL-FP8-dynamic

## Resumen

PaddleOCR-VL-FP8-dynamic es una cuantización en FP8 del modelo PaddleOCR-VL original de PaddlePaddle, publicada por el usuario axteam. Se trata de un modelo de visión-lenguaje especializado en reconocimiento óptico de caracteres (OCR) y comprensión de documentos, que combina un codificador visual de estilo SigLIP con un backbone de texto denso basado en ERNIE-4.5. El resultado es un VLM capaz de extraer texto, tablas, fórmulas y estructura de layout a partir de imágenes de documentos.

La contribución principal de esta build es la cuantización post-entrenamiento W8A8 en FP8 (esquema `FP8_DYNAMIC` de compressed-tensors), que reduce el peso en disco a aproximadamente 1,7 GB manteniendo una fidelidad muy alta respecto al original en BF16: perplejidad de 1,1050 frente a 1,1059 y un 99,6% de coincidencia en el siguiente token top-1. El proceso es data-free, sin calibración ni reentrenamiento, y preserva en BF16 el torreón visual completo, el proyector visión-texto, los embeddings, la LM head y todas las RMSNorm (aproximadamente el 73% de los parámetros).

El modelo está pensado para servir con vLLM (versión ≥ 0.11.1, probado con 0.32.0) mediante una API compatible con OpenAI. Con 958,6 millones de parámetros totales y licencia Apache 2.0, es una opción ligera para pipelines de digitalización documental, pero conviene subrayar que no es un modelo conversacional general: su propósito es procesar imágenes, y el propio autor advierte de que el chat solo-texto produce respuestas degeneradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM denso: codificador visual estilo SigLIP + proyector + backbone de texto ERNIE-4.5 (transformer denso) |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 W8A8 dinámico: pesos FP8 E4M3 con escala por canal de salida, activaciones FP8 dinámicas por token; esquema `FP8_DYNAMIC` de compressed-tensors (`float-quantized`) |
| Idiomas soportados | no disponible (la evaluación interna usa un conjunto mixto inglés/coreano; la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; requiere `trust_remote_code` |

## Arquitectura y entrenamiento

La arquitectura es la del PaddleOCR-VL original: un codificador visual de tipo SigLIP que procesa la imagen, un proyector (`mlp_AR.*`) que alinea las representaciones visuales con el espacio del lenguaje, y un backbone de texto denso derivado de ERNIE-4.5 que genera la salida. No hay mezcla de expertos ni mecanismos de atención lineal: es un transformer denso convencional adaptado a entrada multimodal imagen-texto.

El entrenamiento del modelo base no se detalla en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). Lo que sí documenta esta build es el proceso de cuantización: PTQ sin reentrenamiento, sin datos de calibración, donde solo se cuantizan las proyecciones de atención y MLP del backbone de lenguaje. El torreón visual, el proyector, los embeddings de tokens, la LM head y todas las RMSNorm permanecen en BF16, de modo que la ruta OCR/visión queda intacta respecto al original. El tokenizador, la plantilla de chat y el procesador son idénticos a los del modelo base.

## Capacidades

- Extracción de texto de imágenes de documentos (OCR) en escenarios de digitalización.
- Reconocimiento de tablas, fórmulas matemáticas y estructura de layout documental, con prompts específicos por tarea descritos en la model card original.
- Comprensión imagen-texto conversacional mediante el pipeline `image-text-to-text`.
- Procesamiento de imágenes por URL o data URI a través de la API compatible con OpenAI de vLLM.
- Soporte de contexto largo de hasta 32.768 tokens, útil para documentos densos o múltiples páginas.
- Soporte multilingüe: no declarado explícitamente; la evaluación interna usa inglés y coreano, pero no hay lista oficial de idiomas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión adicional o audio: no disponible (solo visión como entrada no textual).

## Casos de uso

- Digitalización de facturas y albaranes: el modelo recibe la imagen del documento y extrae campos de texto y tablas; su ventana de 32.768 tokens permite procesar documentos extensos en una sola pasada y su cuantización FP8 reduce el coste de servir muchas peticiones concurrentes.
- Extracción de tablas financieras: con prompts específicos de tabla descritos en la model card original, convierte imágenes de hojas de cálculo o informes en texto estructurado para su volcado a bases de datos.
- Reconocimiento de fórmulas matemáticas: adecuado para digitalizar apuntes, papers o libros técnicos escaneados, ya que el torreón visual se mantiene en BF16 y conserva la fidelidad del original.
- Procesamiento por lotes de archivos escaneados: al pesar solo 1,7 GB, se pueden desplegar varias instancias en una sola GPU o usar tensor parallelism para repartir la carga; la API OpenAI de vLLM facilita integrarlo en colas de trabajo existentes.
- Análisis de layout documental: para clasificar y localizar bloques (títulos, párrafos, tablas) en imágenes de páginas, útil en pipelines de gestión documental y archivo.
- Servicio OCR interno de bajo coste: sobre GPUs consumer o de gama media con soporte FP8 (Ada, Hopper, Blackwell) o incluso en Turing/Ampere con FP8 solo de pesos, lo que abarata el despliegue frente al modelo en BF16.
- Enriquecimiento de bases de conocimiento: extracción de texto de capturas, PDFs renderizados o fotografías de documentos para alimentar índices de búsqueda o sistemas RAG.

## Benchmarks y rendimiento

| Metrica | Este modelo (FP8) | Original BF16 |
|---|---|---|
| Perplejidad (menor = más cercano) | 1,1050 | 1,1059 (-0,1%) |
| Coincidencia top-1 del siguiente token | 99,6% | 100,0% |

Medición interna del autor sobre 100 prompts mixtos inglés/coreano con scoring de siguiente token de texto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Pesos en disco y en VRAM: aproximadamente 1,7 GB.
- VRAM total: añadir la caché KV (crece con longitud de contexto y peticiones concurrentes) y unos pocos GB para activaciones y CUDA graphs; con contexto de 32.768 tokens y lotes grandes conviene reservar 8-16 GB según configuración.
- GPUs recomendadas: NVIDIA Turing (sm75, p. ej. T4) o superior. El cálculo FP8 nativo funciona en Ada, Hopper y Blackwell (sm89+); en Turing y Ampere vLLM cambia automáticamente a FP8 solo de pesos. V100 (sm70) no está soportado.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM para contextos moderados; el autor solo probó en B200, por lo que el rendimiento en consumer no está medido.
- Despliegue: vLLM ≥ 0.11.1 (probado con 0.32.0), con `trust_remote_code` obligatorio. Requiere Python 3.11-3.14, torch 2.13 (build CUDA 13.0), transformers ≥ 5.16.1,< 5.20 y compressed-tensors 0.17.0. No se encontró una configuración funcional de Transformers para este checkpoint; usar vLLM.
- Reducción de caché KV: opción `--kv-cache-dtype fp8` a nivel de servicio, que aproximadamente reduce a la mitad la memoria de caché KV.
- Latencia y throughput: no disponible (no medidos en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| PaddleOCR-VL-FP8-dynamic (este) | 958,6 M | 32.768 | Apache 2.0 | safetensors + compressed-tensors, vLLM | Cuantización FP8 W8A8, 1,7 GB |
| PaddleOCR-VL (original) | no disponible | no disponible | Apache 2.0 | safetensors, transformers/vLLM | Referencia en BF16; mayor peso en disco |
| Otros VLM OCR de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional general: el autor advierte de que las peticiones solo-texto producen respuestas degeneradas (repetición de una frase hasta el límite de tokens en coreano; respuesta incorrecta a "17 * 23" como "27"). Debe usarse con imágenes.
- Riesgo de alucinación en la extracción de texto, especialmente en documentos de baja calidad, manuscritos o layouts atípicos; conviene validar la salida en producción.
- Sesgos: no documentados en la información disponible.
- Idiomas: no hay lista oficial; la evaluación interna cubre inglés y coreano, por lo que el rendimiento en otros idiomas no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos originales y el procesador pertenecen a los autores de PaddlePaddle/PaddleOCR-VL; revisar los términos del modelo base.
- Dependencia estricta de vLLM y de versiones concretas de librerías (transformers y compressed-tensors fijados por vLLM); no se encontró una configuración funcional de Transformers nativo.
- Solo probado en B200 por el autor; el comportamiento en otras GPUs (especialmente consumer) no está medido.
- El contexto de 32.768 tokens es una configuración de servicio; no se confirma como máximo entrenado del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axteam/PaddleOCR-VL-FP8-dynamic
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
