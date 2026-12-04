# nativ-community/granite-docling-v2-500m-8bit

## Resumen

Granite Docling V2 500M · 8-bit es una cuantización en 8 bits del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community y empaquetada en formato MLX para su ejecución nativa en Apple silicon. El modelo original es un modelo visión-lenguaje especializado en conversión de documentos: recibe imágenes de páginas (por ejemplo, PDF renderizados) y produce DocLang, un formato estructurado que preserva texto, maquetación, tablas y fórmulas matemáticas. No es un modelo conversacional de propósito general, sino una herramienta de extracción y estructuración documental.

La relevancia de esta variante radica en su tamaño reducido (543 millones de parámetros, 0,72 GB en 8 bits) y en su licencia Apache 2.0, que permite uso comercial sin restricciones adicionales. Al estar optimizada para MLX, puede ejecutarse localmente en equipos Mac con chip Apple, lo que facilita flujos de digitalización y procesamiento documental sin depender de servicios en la nube. Mantiene una ventana de contexto de 32.768 tokens, suficiente para páginas densas con tablas y fórmulas extensas.

La cuantización es afín de 8 bits con tamaño de grupo 64, mientras que la pila de visión permanece en BF16. El repositorio incluye pesos en safetensors y está etiquetado para la librería MLX. Soporta doce idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en IBM Granite (detalles de la pila de visión no disponibles) |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8 bits afín, tamaño de grupo 64; visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es IBM Granite Docling V2 500M, un modelo de imagen-a-texto orientado a conversión documental. La información disponible no detalla la arquitectura interna más allá de que combina una pila de visión con un modelo de lenguaje tipo Granite; la model card de esta cuantización indica que la pila de visión se mantiene en BF16 mientras el resto se cuantiza a 8 bits. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación principal de esta variante es la cuantización afín de 8 bits con tamaño de grupo 64, que reduce el peso a 0,72 GB manteniendo la pila de visión en BF16 para no degradar la percepción visual. Los checkpoints son de generación estándar; no se incluyen pesos separados de drafter MTP (decodificación especulativa). La model card indica que cada exportación fue recargada y verificada con conversión de página completa y solo de tablas, aunque se trata de comprobaciones funcionales, no de una evaluación de benchmarks.

## Capacidades

- Conversión de páginas de documentos a DocLang, preservando texto, maquetación, tablas y fórmulas.
- Reconocimiento de tablas mediante el prompt `<doclang> [<table>]` para extraer únicamente tablas.
- Reconocimiento de fórmulas matemáticas dentro del flujo de conversión.
- Análisis de maquetación (layout analysis) de la página.
- OCR multilingüe en doce idiomas.
- Entrada de imagen más texto (pipeline image-text-to-text).
- No está diseñado para preguntas conversacionales: debe usarse con los prompts de tarea documentados.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo convierte imágenes de documentos administrativos en DocLang estructurado, preservando tablas de importes y líneas de detalle, lo que facilita su posterior parseo a JSON o CSV.
- Extracción de tablas de informes financieros: usando el prompt de solo tablas, se aíslan las tablas de un PDF renderizado para alimentar pipelines de análisis de datos sin procesar el resto de la página.
- Conversión de artículos científicos a formato estructurado: reconoce fórmulas y maquetación de dos columnas, útil para construir corpus de investigación o bases de conocimiento.
- Procesamiento local en Mac: al ser una cuantización MLX de 0,72 GB, permite digitalizar documentos en un portátil Apple sin enviar datos sensibles a la nube, relevante para sectores con requisitos de privacidad.
- Automatización de archivo documental: integrado en un script que renderiza PDF a imágenes y llama al modelo, se puede convertir lotes de documentos históricos a DocLang para indexación y búsqueda.
- Extracción de datos de formularios multilingües: con soporte para doce idiomas, sirve para digitalizar documentación en entornos con varios idiomas oficiales, como administraciones públicas o empresas multinacionales.
- Preprocesado para RAG documental: la salida DocLang preserva la estructura de tablas y fórmulas, lo que mejora la calidad de los fragmentos que se indexan en un sistema de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las verificaciones realizadas son funcionales y no una evaluación de benchmarks.

## Requisitos de hardware

- VRAM/peso: 0,72 GB en 8 bits (tamaño del repo 0,7 GB).
- Hardware objetivo: Apple silicon con MLX; no se documentan requisitos de GPU NVIDIA.
- Cabe holgadamente en cualquier Mac con chip Apple de gama reciente; el cuello de botella será la memoria unificada disponible para el contexto de 32.768 tokens.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-500m-8bit | 543 M | 32.768 | MLX safetensors 8 bits | Apache 2.0 | Cuantización para Apple silicon |
| ibm-granite/granite-docling-v2-500m | 500 M (aprox.) | 32.768 | safetensors (BF16) | Apache 2.0 | Modelo base original de IBM |
| Alternativas de OCR/documento de propósito general | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional: formular preguntas abiertas en lugar de usar los prompts de tarea documentados produce resultados pobres.
- Requiere renderizar previamente las páginas de PDF a imágenes; no acepta PDF directamente.
- La cuantización a 8 bits puede introducir pequeñas degradaciones frente al modelo base en BF16, especialmente en tablas densas o fórmulas complejas.
- No incluye pesos de drafter MTP, por lo que no se dispone de decodificación especulativa en este export.
- Riesgo de alucinación en texto poco legible o imágenes de baja resolución; conviene validar las salidas en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo entrenado sobre documentos puede reflejar sesgos de los corpus utilizados.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución.
- La verificación realizada por el autor es funcional, no un benchmark; no hay garantías cuantitativas de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-8bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
