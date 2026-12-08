# nativ-community/granite-docling-v2-500m-6bit

## Resumen

Granite Docling V2 500M en formato 6-bit es una cuantización del modelo multimodal de IBM `ibm-granite/granite-docling-v2-500m`, publicada por el usuario comunitario nativ-community. El modelo original convierte imágenes de páginas de documentos (PDF renderizado a imagen, escaneos, capturas) en DocLang, un formato de marcado estructurado que preserva el texto, la disposición espacial, las tablas y las fórmulas matemáticas. Esta versión concreta está pensada para ejecutarse en Apple silicon mediante la librería MLX-VLM.

La relevancia de esta ficha radica en que empaqueta un modelo de conversión documental de 543,5 millones de parámetros en 0,63 GB de pesos, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0, lo que permite ejecutar tareas de OCR estructurado y análisis de maquetación en local sin depender de servicios en la nube. El stack de visión se mantiene en BF16 mientras el resto de pesos se cuantiza a 6 bits con cuantización afín de tamaño de grupo 64.

Se trata de un checkpoint de generación estándar: no incluye los pesos del drafter MTP (multi-token prediction) que el modelo base podría usar para decodificación especulativa. La fecha de creación del repositorio es el 3 de diciembre de 2026 y el número de descargas registrado es de 44.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: IBM Granite Docling V2); stack de visión en BF16, resto cuantizado |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6-bit afín, group size 64; visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 0,63 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text diseñado específicamente para conversión de documentos. Recibe una imagen de página y genera una secuencia en DocLang que codifica la estructura del documento: bloques de texto, jerarquía de títulos, tablas y fórmulas. Esta versión 6-bit conserva el stack de visión en BF16 y aplica cuantización afín de grupo 64 al resto de los pesos, reduciendo el tamaño total a 0,63 GB.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documenta en esta ficha la existencia de decodificación especulativa activa: la model card indica explícitamente que los pesos del drafter MTP no están incluidos en este export. Las comprobaciones realizadas por el autor consisten en recargar cada export y verificar conversión de página completa y de solo tablas; se trata de pruebas funcionales, no de una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de páginas a DocLang con preservación de texto y estructura.
- Reconocimiento de maquetación (layout analysis): bloques, secciones y jerarquía del documento.
- Reconocimiento de tablas, incluyendo un modo específico de solo tabla mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas presentes en el documento.
- OCR multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Generación con temperatura configurable (la model card recomienda 0,0 para conversión determinista) y hasta 16.384 tokens de salida en el ejemplo de uso.
- Soporte de prompt de chat mediante `apply_chat_template` de MLX-VLM.
- No es un modelo conversacional: la model card advierte de que debe usarse con sus prompts de tarea documentados, no con preguntas abiertas.

## Casos de uso

- Digitalización de archivos PDF escaneados: se renderiza cada página a imagen y se invoca el modelo con el prompt `<doclang>` para obtener una representación estructurada que después puede convertirse a Markdown, HTML o JSON. El contexto de 32.768 tokens permite procesar páginas densas en una sola pasada.
- Extracción de tablas financieras o científicas: con el prompt `<doclang> [<table>]` el modelo se centra en la detección y reconstrucción de tablas, útil para pipelines de ingesta de informes anuales o papers.
- Procesamiento local en Mac con Apple silicon: al estar empaquetado para MLX-VLM con 0,63 GB de pesos, permite montar un pipeline de conversión documental en un portátil sin GPU dedicada ni conexión a la nube, relevante para documentos confidenciales.
- Indexación para RAG sobre documentación técnica: la salida DocLang conserva la estructura necesaria para trocear documentos por secciones y tablas antes de generar embeddings, mejorando la calidad de recuperación frente a OCR plano.
- Conversión de literatura científica con fórmulas: el reconocimiento de fórmulas permite preservar expresiones matemáticas al migrar papers a formatos editables o bases de conocimiento.
- Normalización de contratos y expedientes multilingües: el soporte de 12 idiomas cubre escenarios de digitalización de documentación en español, francés, alemán, árabe o japonés dentro de un mismo flujo.
- Preprocesado en pipelines de accesibilidad: la estructura extraída (títulos, tablas, orden de lectura) sirve para generar versiones accesibles de documentos PDF mal etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del export 6-bit indica únicamente que se realizaron comprobaciones funcionales de conversión de página completa y de solo tablas, sin evaluación comparativa de métricas.

## Requisitos de hardware

- VRAM/unified memory estimada: en torno a 0,63 GB para los pesos en 6 bits más el overhead del stack de visión en BF16, el procesador de imágenes y el KV cache para contextos de hasta 32.768 tokens; el consumo real dependerá de la longitud de la página y de `max_tokens`.
- Hardware objetivo: Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. La model card no documenta soporte para GPU NVIDIA ni ROCm en este export.
- Cabe holgadamente en equipos consumer de Apple con 8 GB o más de memoria unificada, siempre que se reserve espacio para el contexto.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en este repositorio, al ser pesos en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-6bit | 543,5 M | 32.768 | MLX safetensors 6-bit | Apache 2.0 | Este modelo; orientado a Apple silicon |
| ibm-granite/granite-docling-v2-500m | 543,5 M (aprox.) | no disponible en esta ficha | safetensors originales | Apache 2.0 | Modelo base sin cuantizar; incluye documentación de prompts de tarea |
| Alternativas de OCR/document AI de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

No se han encontrado en la información disponible comparativas de rendimiento con otros modelos de conversión documental.

## Limitaciones y advertencias

- El modelo no es conversacional: usarlo con preguntas abiertas en lugar de los prompts de tarea documentados produce resultados fuera de su dominio previsto.
- Requiere renderizar previamente las páginas de PDF a imagen; no acepta PDF directamente.
- No incluye los pesos del drafter MTP, por lo que no se puede aprovechar decodificación especulativa multi-token en este export.
- Las comprobaciones del autor son funcionales y no constituyen una evaluación de benchmarks; no hay garantías cuantitativas de precisión en tablas complejas o fórmulas.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar contenido en regiones de la página con baja calidad de imagen, ruido o tipografías inusuales.
- El soporte lingüístico se limita a los 12 idiomas declarados; otros idiomas pueden degradar la calidad del OCR.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base de IBM y mantener la atribución correspondiente.
- Dependencia exclusiva del ecosistema MLX y Apple silicon; no apto para despliegues en servidores con GPU NVIDIA sin reconvertir los pesos.
- Repositorio comunitario con 44 descargas y 0 likes en el momento de la consulta: menor validación externa que el modelo original de IBM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
