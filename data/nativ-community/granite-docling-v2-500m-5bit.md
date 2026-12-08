# nativ-community/granite-docling-v2-500m-5bit

## Resumen

Granite Docling V2 500M · 5-bit es una versión cuantizada en MLX del modelo IBM Granite Docling V2 500M, publicada por el colectivo nativ-community para su ejecución en Apple Silicon. El modelo original de IBM es un modelo vision-language especializado en conversión de documentos: recibe imágenes de páginas (por ejemplo, PDF renderizados a imagen) y las transforma en DocLang, un formato estructurado que preserva el texto, el layout, las tablas y las fórmulas matemáticas. Esta versión concreta no es un modelo conversacional general, sino un checkpoint de conversión de documentos.

El interés de esta ficha reside en su empaquetado: un modelo de 543,5 millones de parámetros cuantizado a 5 bits (afín, tamaño de grupo 64) que ocupa solo 0,58 GB en disco, mantiene una ventana de contexto de 32.768 tokens y conserva la pila de visión en BF16. Esto lo hace apto para inferencia local en equipos Mac con memoria unificada modesta, algo relevante para pipelines de digitalización de documentos que no pueden enviar datos a la nube.

La relevancia actual es doble: por un lado, IBM continúa su línea Granite con modelos pequeños y especializados; por otro, la comunidad publica variantes MLX que democratizan su uso en hardware de consumo. La licencia Apache 2.0 facilita la integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (granite_docling; pila de visión en BF16 + decoder de lenguaje) |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 5-bit afín, tamaño de grupo 64 (pila de visión en BF16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es IBM Granite Docling V2 500M, un modelo image-text-to-text de la familia Granite orientado a la conversión de documentos. La arquitectura combina un codificador de visión (que en esta versión se mantiene en BF16 para preservar la calidad de la percepción) con un decoder de lenguaje de aproximadamente 500 millones de parámetros. El modelo no está pensado para diálogo abierto: su interfaz son prompts de tarea documentados, como `<doclang>` para una página completa o `<doclang> [<table>]` para extraer solo tablas, que producen salida en DocLang.

Sobre el entrenamiento del modelo original no se proporcionan en esta información detalles sobre número de tokens, composición del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en la model card de IBM. La innovación destacable de esta versión es el empaquetado MLX con cuantización de 5 bits y grupo 64, que reduce el peso a 0,58 GB manteniendo la pila de visión en BF16. La model card indica que no se incluyen pesos separados del drafter MTP (multi-token prediction), por lo que se trata de checkpoints de generación estándar. Cada export fue recargado y verificado con conversiones de página completa y de solo tablas, aunque el autor aclara que son comprobaciones funcionales, no una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de layout (layout-analysis) y segmentación de elementos de la página.
- Reconocimiento de tablas (table-recognition), incluyendo modo de solo tablas.
- Reconocimiento de fórmulas matemáticas (formula-recognition).
- OCR multilingüe en 12 idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Soporte de prompts de tarea específicos del dominio documental.
- No es un modelo conversacional general: no se debe usar con preguntas abiertas, sino con sus prompts documentados.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos PDF en local: se renderizan las páginas a imagen y el modelo las convierte a DocLang, lo que permite preservar estructura y tablas sin enviar documentos sensibles a servicios en la nube, gracias a su tamaño de 0,58 GB y su ejecución en Apple Silicon.
- Extracción de tablas de informes financieros: usando el prompt `<doclang> [<table>]` se obtiene solo la estructura tabular, útil para alimentar hojas de cálculo o bases de datos a partir de balances y estados de resultados escaneados.
- Conversión de artículos científicos con fórmulas: el reconocimiento de fórmulas permite transformar papers en formato DocLang manteniendo las expresiones matemáticas, adecuado para repositorios académicos que necesitan texto estructurado.
- Pipeline de ingesta documental en empresas: el modelo puede integrarse como paso de conversión previo a un sistema RAG, transformando contratos, facturas y manuales en DocLang con layout conservado y contexto de 32.768 tokens para páginas densas.
- Procesamiento multilingüe de documentación: con soporte para 12 idiomas, sirve para digitalizar expedientes en español, francés, alemán o árabe dentro de una misma organización sin cambiar de modelo.
- Digitalización de libros y publicaciones con maquetación compleja: la combinación de análisis de layout y OCR permite reconstruir la estructura de páginas con columnas, encabezados y notas al pie.
- Uso en estaciones de trabajo Mac para prototipado: investigadores pueden validar pipelines de conversión documental en un portátil con memoria unificada, sin GPU dedicada, antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada export fue recargado y verificado con conversiones de página completa y de solo tablas, y que se trata de comprobaciones funcionales, no de una evaluación comparativa.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el peso del modelo es de 0,58 GB; con overhead de activaciones y la pila de visión en BF16, se recomienda disponer de al menos 2-4 GB de memoria unificada para páginas estándar, y más para contextos largos cercanos a los 32.768 tokens.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; la librería declarada es mlx.
- GPU dedicadas: no se documenta soporte para CUDA en esta variante; para NVIDIA habría que usar el modelo base de IBM con otros runtimes.
- Cabe en GPU de consumo: sí, en equipos Mac con memoria unificada; no se garantiza en GPUs consumer tipo RTX por tratarse de un checkpoint MLX.
- Opciones de despliegue: MLX-VLM (librería recomendada en la model card); para otros entornos, usar el modelo base `ibm-granite/granite-docling-v2-500m`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/entorno | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-5bit | 543,5 M | 32.768 | Apache 2.0 | MLX, 5-bit | Variante cuantizada para Apple Silicon |
| ibm-granite/granite-docling-v2-500m | ~500 M | 32.768 | Apache 2.0 | safetensors (original) | Modelo base de IBM, sin cuantizar |
| Otros modelos de conversión documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas produce resultados pobres; debe emplearse con los prompts de tarea documentados (`<doclang>`, `<doclang> [<table>]`).
- Requiere renderizar previamente las páginas de PDF a imagen; no procesa PDF directamente.
- Riesgo de alucinación en texto OCR, especialmente en documentos de baja calidad, manuscritos o layouts atípicos; conviene validar la salida en producción.
- La cuantización a 5 bits puede degradar ligeramente la fidelidad respecto al modelo original en BF16; el autor no publica una comparación cuantitativa.
- No incluye los pesos del drafter MTP, por lo que no se beneficia de decodificación especulativa multi-token.
- Solo se ha verificado en el ecosistema MLX; el soporte en otros runtimes no está garantizado para esta variante.
- Sesgos conocidos: no se documentan en la información disponible; al ser un modelo derivado de datos multilingües, puede heredar sesgos del corpus original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base de IBM y citar adecuadamente.
- El número de descargas (42) y de likes (0) es bajo, lo que sugiere poca validación comunitaria hasta la fecha.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nativ-community/granite-docling-v2-500m-5bit)
- [Modelo base IBM Granite Docling V2 500M](https://huggingface.co/ibm-granite/granite-docling-v2-500m)
- [MLX-VLM (GitHub)](https://github.com/Neywa-Labs/mlx-vlm)
- [Nativ](https://runnativ.ai/)
- [Licencia Apache 2.0](https://huggingface.co/nativ-community/granite-docling-v2-500m-5bit/blob/main/LICENSE)
