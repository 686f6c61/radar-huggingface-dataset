# nativ-community/granite-docling-v2-500m-6bit

## Resumen

Granite Docling V2 500M · 6-bit es una cuantización en formato MLX del modelo multimodal ibm-granite/granite-docling-v2-500m, desarrollado originalmente por IBM y adaptado por la comunidad nativ-community para su ejecución en Apple Silicon. El modelo resuelve un problema muy concreto: convertir imágenes de páginas de documentos (PDF renderizados, escaneos) en DocLang, un formato estructurado que preserva el texto, el layout, las tablas y las fórmulas matemáticas. No es un modelo conversacional generalista, sino una herramienta especializada de conversión de documentos.

La arquitectura combina una pila de visión con un modelo de lenguaje de tipo transformer, con 543.529.218 parámetros totales (aproximadamente 500M) y una ventana de contexto de 32.768 tokens. La cuantización de 6 bits con cuantización afín y tamaño de grupo 64 reduce el peso a 0,63 GB, mientras que la pila de visión se mantiene en BF16 para preservar la calidad de la extracción visual. El resultado es un modelo que cabe holgadamente en la memoria unificada de cualquier Mac moderno.

Su relevancia actual radica en que permite ejecutar localmente, sin conexión y con licencia Apache 2.0, un pipeline de conversión de documentos con reconocimiento de tablas, layout y fórmulas, algo que tradicionalmente requería servicios en la nube o GPUs dedicadas. Está pensado para integrarse en flujos de digitalización y extracción documental sobre hardware de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pila de visión + modelo de lenguaje), base ibm-granite/granite-docling-v2-500m |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits afín, tamaño de grupo 64; pila de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), formato de cuantización 6-bit |

## Arquitectura y entrenamiento

El modelo base es granite-docling-v2-500m de IBM, un modelo image-text-to-text diseñado específicamente para conversión de documentos. Combina un codificador visual con un modelo de lenguaje de aproximadamente 500M de parámetros, y su salida no es texto libre sino DocLang, un lenguaje de marcado estructurado que representa el contenido del documento (texto, jerarquía de layout, tablas y fórmulas). La versión publicada por nativ-community es una cuantización, no un reentrenamiento: los pesos se han convertido a 6 bits con cuantización afín de grupo 64 para MLX, manteniendo la pila de visión en BF16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. Tampoco se incluyen los pesos del drafter MTP (multi-token prediction) para decodificación especulativa: los checkpoints publicados son de generación estándar. La innovación principal de esta exportación es la propia cuantización MLX, que permite ejecutar el modelo en Apple Silicon con un peso de 0,63 GB.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de layout y estructura jerárquica del documento.
- Reconocimiento de tablas, incluyendo el modo de solo tablas mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas.
- OCR multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- No está diseñado para preguntas conversacionales: debe usarse con los prompts de tarea documentados (por ejemplo, `<doclang>` para página completa).

## Casos de uso

- Digitalización de archivos PDF: se renderizan las páginas a imágenes y el modelo las convierte a DocLang, lo que permite reconstruir el contenido estructurado de contratos, informes o artículos sin servicios en la nube, ejecutándose en un Mac.
- Extracción de tablas de documentos financieros: usando el prompt de solo tablas (`<doclang> [<table>]`), se aíslan tablas de balances o extractos para su posterior procesamiento en pipelines de datos.
- Conversión de artículos científicos: el reconocimiento de fórmulas y layout permite transformar papers en un formato estructurado que conserva ecuaciones y secciones, útil para bases de conocimiento internas.
- Procesamiento por lotes en local: al pesar 0,63 GB y requerir poca memoria, se pueden procesar lotes de páginas en un Mac sin coste por API ni envío de datos sensibles a terceros.
- Digitalización multilingüe: con soporte para 12 idiomas, es adecuado para organizaciones con documentación en español, francés, alemán, árabe o japonés que necesiten un pipeline único de conversión.
- Integración en aplicaciones de escritorio para macOS: al usar MLX y mlx-vlm, puede embeberse en herramientas nativas de Apple para previsualizar o exportar documentos convertidos a DocLang.
- Archivado y búsqueda documental: la salida DocLang estructurada facilita indexar el contenido de escaneos para motores de búsqueda internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son funcionales (conversión de página completa y de solo tablas), no una evaluación de benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint pesa 0,63 GB; con overhead de ejecución, cabe en menos de 2 GB de memoria unificada en la práctica.
- Hardware recomendado: cualquier Mac con Apple Silicon (M1 o posterior); el modelo está pensado para MLX, no para CUDA.
- Cabe en GPU de consumo: sí, en el sentido de que se ejecuta en la memoria unificada de los chips Apple; no está orientado a GPUs NVIDIA.
- Opciones de despliegue: MLX-VLM (versión 0.8.2 o superior) con la librería `mlx-vlm`; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-6bit | 543,5M | 32.768 | MLX 6-bit | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m | ~500M | 32.768 (según model card del original) | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Otros modelos de conversión documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base de IBM, del que esta versión es una cuantización: misma arquitectura y licencia, pero menor peso (0,63 GB frente al checkpoint completo) y orientada a Apple Silicon. No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es un modelo conversacional: formular preguntas libres en lugar de usar los prompts de tarea documentados produce resultados no fiables.
- Requiere renderizar previamente las páginas de PDF a imágenes; no procesa PDF directamente.
- No incluye los pesos del drafter MTP, por lo que no se puede usar decodificación especulativa con esta exportación.
- La cuantización a 6 bits puede introducir degradación en la precisión de OCR, tablas o fórmulas frente al modelo original en BF16; la model card no cuantifica esta pérdida.
- Riesgo de alucinación y de errores de reconocimiento en documentos con baja calidad de escaneo, layouts complejos o idiomas poco representados.
- El soporte multilingüe declarado no garantiza la misma calidad en todos los idiomas; no se aportan métricas por idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM por si añade requisitos adicionales.
- Depende del ecosistema MLX y de mlx-vlm 0.8.2; la compatibilidad con otras herramientas de inferencia no está documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-6bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-500m-6bit/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
