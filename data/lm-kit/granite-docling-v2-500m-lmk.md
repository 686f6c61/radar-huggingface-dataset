# lm-kit/granite-docling-v2-500m-lmk

## Resumen

Granite Docling V2 500M es un modelo compacto de visión-lenguaje desarrollado por IBM, especializado en transcripción de páginas y análisis de maquetación de documentos. El modelo original se distribuye bajo licencia Apache 2.0 y está diseñado para tareas de OCR estructurado, conversión a Markdown, extracción de tablas y fórmulas, y comprensión de layout de página. La versión aquí descrita es una cuantización publicada por lm-kit, orientada a su runtime propietario y a despliegues ligeros en entornos .NET.

El modelo base cuenta con 419.676.160 parámetros (aproximadamente 420 millones), lo que lo sitúa en la gama ultraligera de modelos visión-lenguaje. Esta escala permite ejecución en hardware modesto, incluyendo GPUs de consumo, y lo hace adecuado para pipelines de digitalización documental de alto volumen donde el coste por página es un factor crítico.

La relevancia actual de esta ficha radica en que lm-kit ofrece una ruta de despliegue empaquetada (decoder Q4_K_M más proyector visual Q8_0) con prompts de tarea DocLang entrenados por IBM, lo que simplifica la integración en aplicaciones de extracción documental sin necesidad de orquestar manualmente el pipeline multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal con proyector visual); detalles internos del backbone no disponibles |
| Parametros totales | 419.676.160 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (decoder), Q8_0 (proyector visual), F16 (decoder standalone) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LM-Kit archive (.lmk) |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje compacto de IBM orientado a transcripción de documentos. La distribución de lm-kit separa el decodificador (cuantizado en Q4_K_M) del proyector visual (cuantizado en Q8_0), e incluye explícitamente el enrutador de densidad y ambas rutas de detalle visual del modelo original. Según la model card, el proyector en Q8_0 conservó mejor la separación de regiones de texto en la página de validación dispersa, motivo por el que se eligió esa precisión frente a alternativas más agresivas.

El modelo utiliza los prompts de tarea DocLang entrenados por IBM para producir salidas estructuradas (Markdown, texto plano, tablas HTML, fórmulas LaTeX, texto posicionado y layout de página). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Transcripción de páginas de documento a Markdown estructurado.
- Extracción de tablas en formato HTML.
- Reconocimiento de fórmulas matemáticas en LaTeX.
- Extracción de texto plano y texto con posicionamiento.
- Análisis de maquetación de página (layout).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Soporte de conversación multi-turno (etiqueta conversational en el repo).
- Generación de DocLang, accesible mediante `result.TextGeneration.Completion` en el runtime de lm-kit.
- No se ha documentado soporte de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Digitalización masiva de facturas y albaranes: el modelo transcribe cada página a Markdown o HTML estructurado, permitiendo extraer campos tabulares con un coste computacional bajo gracias a sus ~420 M de parámetros.
- Conversión de documentación técnica a Markdown: útil para migrar manuales con fórmulas y tablas a wikis o repositorios, aprovechando la salida LaTeX y HTML nativa.
- Extracción de tablas financieras: la capacidad de generar tablas HTML permite alimentar pipelines de análisis de datos a partir de informes en PDF escaneado.
- Procesamiento de artículos científicos: la combinación de fórmulas LaTeX y texto posicionado facilita la reconstrucción de contenido académico preservando la estructura.
- Automatización de archivo documental: el análisis de layout permite clasificar y segmentar páginas antes de aplicar OCR específico por región.
- Integración en aplicaciones .NET: mediante el runtime de lm-kit y la API `VlmOcr`, se puede incorporar OCR estructurado en servicios C# sin dependencias de Python.
- Preprocesado para RAG documental: la salida Markdown limpia sirve como entrada para indexación y recuperación aumentada en bases de conocimiento corporativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador Q4_K_M más el proyector Q8_0 ocupan del orden de 300-400 MB en pesos, por lo que la VRAM necesaria es inferior a 2 GB incluyendo overhead de activaciones y contexto.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son compatibles, aunque el modelo está claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: runtime de lm-kit (nativo, vía `LM.LoadFromModelID("granite-docling-v2:500m")`); los GGUF standalone (Q4_K_M y F16) y el proyector Q8_0 permiten su uso con llama.cpp y derivados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite Docling V2 500M (lm-kit) | ~420 M | No disponible | Apache 2.0 | GGUF, LM-Kit |
| Granite Docling V2 500M (IBM original) | ~420 M | No disponible | Apache 2.0 | Pesos originales en HF |
| Otros VLM de OCR compactos | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en transcripción documental; no debe esperarse un rendimiento generalista en tareas de razonamiento abierto, código o matemáticas fuera del contexto de OCR.
- Riesgo de alucinación en regiones de baja calidad, texto manuscrito o layouts atípicos; la model card menciona validación sobre una única página dispersa, lo que sugiere cobertura de pruebas limitada.
- No se han publicado datos sobre sesgos, composición del dataset ni cobertura idiomática, lo que impide evaluar su comportamiento multilingüe.
- La longitud de contexto no está documentada; páginas muy densas o de alta resolución podrían exceder la ventana efectiva del modelo.
- La distribución de lm-kit está empaquetada para su runtime propietario; el uso fuera de él requiere manejar manualmente el decodificador GGUF y el proyector Q8_0.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene verificar los términos del runtime de lm-kit, que es un componente separado del modelo.
- El tamaño del repositorio (2,7 GB) incluye múltiples variantes de pesos; el despliegue real solo necesita un subconjunto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lm-kit/granite-docling-v2-500m-lmk
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Pesos standalone en el repo: `granite-docling-v2-500m-Q4_K_M.gguf`, `granite-docling-v2-500m-F16.gguf`, `granite-docling-v2-500m-mmproj-Q8_0.gguf`
