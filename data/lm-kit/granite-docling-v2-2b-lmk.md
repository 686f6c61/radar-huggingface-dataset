# lm-kit/granite-docling-v2-2b-lmk

## Resumen

Granite Docling V2 2B es un modelo de visión-lenguaje (image-text-to-text) desarrollado por IBM, especializado en transcripción de documentos y análisis de maquetación (layout). Resuelve el problema de convertir imágenes de páginas —PDFs escaneados, capturas o fotos de documentos— en representaciones estructuradas: Markdown, texto plano, tablas HTML, fórmulas LaTeX y regiones categorizadas con sus coordenadas delimitadoras. Su formato de salida nativo es DocLang, un lenguaje intermedio orientado a la descripción de documentos.

La versión publicada por lm-kit es una cuantización GGUF del modelo original de IBM, empaquetada para su uso con el runtime LM-Kit (ecosistema .NET/C#). Incluye el decodificador en Q4_K_M y el proyector de visión en F16, con un total de 1.941.389.312 parámetros (aproximadamente 2B) y licencia Apache 2.0.

Es relevante para desarrolladores que necesitan integrar OCR estructurado y comprensión de maquetación en aplicaciones .NET sin depender de servicios en la nube, manteniendo el modelo en local gracias a la cuantización Q4_K_M y al tamaño reducido del decodificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (decodificador transformer con proyector de visión); detalles completos no disponibles |
| Parametros totales | 1.941.389.312 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (decodificador), F16 (decodificador y proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LMK (archivo propio de LM-Kit) |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo visión-lenguaje: un codificador/proyector de visión que transforma la imagen de la página en representaciones que consume un decodificador de lenguaje, encargado de generar la transcripción estructurada. La información disponible confirma la existencia de un "vision projector" separado (publicado en F16) y un decodificador de aproximadamente 2B parámetros, ambos empaquetados en la versión de LM-Kit.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO. La model card de lm-kit remite a la model card de IBM para los detalles técnicos del modelo base. La innovación destacable es la salida en DocLang, un formato intermedio que codifica regiones, categorías y cajas delimitadoras además del contenido textual, permitiendo tanto transcripción como análisis de maquetación en una sola pasada.

## Capacidades

- Transcripción de páginas de documentos a texto estructurado.
- Generación de Markdown a partir de imágenes de páginas.
- Extracción de tablas en formato HTML.
- Reconocimiento y conversión de fórmulas matemáticas a LaTeX.
- Análisis de maquetación: devuelve regiones categorizadas de la página con sus cajas delimitadoras (bounding boxes).
- Texto posicionado (positioned text), útil para reconstruir la disposición espacial del contenido.
- Salida en DocLang, accesible a través de `result.TextGeneration.Completion`.
- Procesamiento de PDFs página a página mediante la API `VlmOcr` de LM-Kit.
- No se documenta en la información disponible soporte de tool calling, agentes, ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos escaneados: procesar PDFs de facturas, contratos o expedientes página a página con `VlmOcr` y obtener texto normalizado listo para indexar, aprovechando la salida estructurada y las cajas delimitadoras.
- Extracción de tablas financieras: convertir tablas de balances o informes en HTML estructurado para su posterior parseo y carga en bases de datos.
- Conversión de documentación técnica a Markdown: transformar manuales con fórmulas y diagramas en Markdown con LaTeX embebido, adecuado para wikis o repositorios de documentación.
- Análisis de maquetación para pipelines de RPA: usar `LayoutAnalysis` para identificar regiones (encabezados, tablas, párrafos) y sus coordenadas, alimentando sistemas de extracción selectiva por zona.
- Procesamiento local en aplicaciones .NET: integrar OCR estructurado en aplicaciones de escritorio o servidores Windows sin enviar documentos sensibles a servicios externos, gracias a la cuantización Q4_K_M y al runtime LM-Kit.
- Extracción de fórmulas científicas: recuperar expresiones matemáticas de artículos o apuntes en LaTeX para su reutilización en editores o motores de cálculo.
- Enriquecimiento de bases documentales: generar representaciones DocLang que preserven estructura y posición, útiles para motores de búsqueda que necesitan contexto espacial además del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con decodificador Q4_K_M (aprox. 2B parámetros) y proyector F16, la huella de pesos ronda los 1,5-2 GB; sumando overhead de contexto y activaciones, se estima un uso de VRAM en el rango de 3-5 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles de forma oficial; por tamaño, una GPU consumer con 8 GB o más (RTX 3060, 4060, 4070, 4090) debería ser suficiente para el decodificador cuantizado.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 8 GB o más, dado el tamaño del decodificador en Q4_K_M.
- Opciones de despliegue: runtime LM-Kit (C#/.NET) con soporte para Granite Docling V2; los archivos GGUF del decodificador y del proyector permiten, en principio, su uso con runtimes compatibles con GGUF multimodal, aunque la información disponible solo documenta LM-Kit.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (lm-kit) | ~2B | no disponible | OCR y layout de documentos | Apache 2.0 | GGUF/LMK en HF |
| ibm-granite/granite-docling-v2-2b | ~2B | no disponible | OCR y layout de documentos | Apache 2.0 | Pesos originales en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de benchmarks ni de otros modelos de la misma categoría que permitan una comparación cuantitativa fiable. La comparación más directa es con el modelo base de IBM, del que esta versión es una cuantización para LM-Kit.

## Limitaciones y advertencias

- Al ser una cuantización Q4_K_M del decodificador, puede existir una pérdida de precisión respecto al modelo original en F16, especialmente en tablas complejas o fórmulas densas.
- La información disponible no detalla sesgos conocidos ni tasas de alucinación; en tareas OCR, el riesgo de transcribir caracteres o estructuras inexistentes es inherente y debe validarse en producción.
- No se documentan los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe más allá de lo que indique la model card de IBM.
- La longitud de contexto no está disponible; documentos con páginas muy densas podrían requerir segmentación.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar los términos del modelo base de IBM y del runtime LM-Kit por separado.
- El uso está orientado al runtime LM-Kit; la integración con otros motores de inferencia GGUF multimodales no está documentada en esta ficha.
- El repositorio registra 0 descargas y fue creado recientemente, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/granite-docling-v2-2b-lmk
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-2b
