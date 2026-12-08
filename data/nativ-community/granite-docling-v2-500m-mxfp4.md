# nativ-community/granite-docling-v2-500m-mxfp4

## Resumen

Granite Docling V2 500M MXFP4 es una conversión cuantizada del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community. Se trata de un modelo de visión-lenguaje especializado en conversión de documentos: recibe imágenes de páginas (renderizadas desde PDF) y genera DocLang, un formato estructurado que preserva el texto, la disposición espacial, las tablas y las fórmulas matemáticas. No es un modelo conversacional de propósito general, sino una herramienta de extracción documental.

El modelo base lo desarrolla IBM dentro de la familia Granite, con 543,5 millones de parámetros totales y una ventana de contexto de 32.768 tokens. Esta versión concreta está empaquetada para MLX, el framework de Apple para ejecución en silicio de Apple (chips de la serie M), con pesos cuantizados en MXFP4 (grupo de 32) que ocupan aproximadamente 0,52 GB, mientras que la pila de visión se mantiene en BF16.

Su relevancia práctica reside en que permite ejecutar OCR y análisis de estructura documental de forma completamente local en un Mac, sin GPU dedicada ni conexión a servicios en la nube, con licencia Apache 2.0 que facilita el uso comercial. Está pensado para pipelines de digitalización, extracción de tablas y conversión de PDF a formatos estructurados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) basada en Granite; pila de visión en BF16, transformer de lenguaje cuantizado |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MXFP4 (mxfp4, tamano de grupo 32); vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria mlx); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo base IBM Granite Docling V2 500M es un modelo de imagen-a-texto que combina un codificador visual con un decodificador de lenguaje de la familia Granite. La tarea se formula como conversión de documentos: la entrada es una imagen de página y la salida es DocLang, una representación que codifica texto, orden de lectura, estructura de layout, tablas y fórmulas. Esta exportación mantiene la pila de visión en BF16 y cuantiza el resto de pesos a MXFP4 con tamaño de grupo de 32, lo que reduce el peso a aproximadamente 0,52 GB.

Según la model card, se trata de checkpoints de generación estándar y no incluyen los pesos separados del drafter MTP (multi-token prediction) para decodificación especulativa. No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Cada exportación fue recargada y verificada mediante conversión de página completa y de tabla, pero el autor indica explícitamente que son comprobaciones funcionales y no una evaluación con benchmarks.

## Capacidades

- Conversión de imágenes de página a DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de layout y orden de lectura en documentos complejos.
- Reconocimiento de tablas mediante el prompt de tarea `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas dentro del flujo de conversión.
- OCR multilingüe en doce idiomas: inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués.
- Ejecución local en Apple silicon mediante MLX-VLM.
- No es un modelo conversacional: la model card indica que deben usarse sus prompts de tarea documentados en lugar de preguntas abiertas.
- No se documenta soporte de tool calling ni de razonamiento agéntico multi-paso.

## Casos de uso

- Digitalización de archivos PDF: renderizar cada página a imagen y convertirla con el prompt `<doclang>` para obtener texto estructurado con orden de lectura correcto, adecuado para corpus de investigación y archivos históricos.
- Extracción de tablas financieras: usar el prompt de tabla para aislar tablas de informes anuales y balances, reduciendo el ruido del texto circundante.
- Conversión de documentación técnica con fórmulas: artículos científicos y manuales con ecuaciones se transforman en DocLang conservando la notación matemática.
- Pipelines locales de privacidad: al ejecutarse en un Mac sin enviar documentos a la nube, encaja en flujos con datos sensibles (contratos, expedientes) donde no se permite salida a servicios externos.
- Preprocesado para RAG documental: la salida DocLang alimenta la fragmentación y la indexación de un sistema de recuperación, manteniendo la estructura de secciones y tablas.
- Procesamiento multilingüe por lotes: documentos en cualquiera de los doce idiomas soportados se convierten con el mismo prompt, útil en organizaciones con corpus mixtos.
- Herramientas de escritorio en macOS: integración en aplicaciones nativas que aprovechan MLX para conversión de documentos bajo demanda sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la exportación indica que las comprobaciones realizadas son funcionales (conversión de página completa y de tabla) y no una evaluación comparativa.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 0,52 GB de pesos en MXFP4 más la pila de visión en BF16 y el estado de activaciones; en la práctica, un margen de 2 a 4 GB de memoria unificada es suficiente para contexto moderado.
- GPU recomendadas: chips de Apple silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para GPU NVIDIA en este formato.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple silicon; el tamaño reducido lo hace viable incluso en equipos con 8 GB de memoria unificada.
- Opciones de despliegue: MLX-VLM (documentado en la model card). Para GPU no Apple habría que usar el modelo base IBM en otro formato, no disponible en esta información.
- Latencia y throughput: no disponibles. La generación con `max_tokens=16384` y temperatura 0,0 sugiere salidas largas por página; el rendimiento dependerá del chip y del tamaño de la página.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 500M MXFP4 (este) | 543,5 M | 32.768 | MLX, MXFP4 | Apache 2.0 | Cuantizado para Apple silicon; sin drafter MTP |
| IBM Granite Docling V2 500M (base) | 500 M aprox. | 32.768 | safetensors (formato original) | Apache 2.0 | Modelo de referencia sin cuantizar; multiplataforma |
| Otros modelos OCR/VLM de documentos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo conversacional: usarlo con preguntas abiertas en lugar de los prompts de tarea documentados produce resultados no fiables.
- Requiere renderizar previamente las páginas de PDF a imágenes; no procesa PDF directamente.
- Riesgo de error en tablas complejas, fórmulas poco comunes y layouts atípicos; las comprobaciones del autor son funcionales y no cuantifican la precisión.
- Posibles sesgos heredados del modelo base y de sus datos de entrenamiento, no documentados en la información disponible.
- La cuantización MXFP4 puede degradar ligeramente la fidelidad respecto al modelo base en BF16; no se aportan métricas de esa diferencia.
- Dependencia de la plataforma: los pesos MLX solo se ejecutan en Apple silicon con MLX-VLM.
- No incluye los pesos del drafter MTP, por lo que no se puede usar decodificación especulativa con esta exportación.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar las condiciones del modelo base de IBM antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp4
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea y formatos de salida: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp4/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
