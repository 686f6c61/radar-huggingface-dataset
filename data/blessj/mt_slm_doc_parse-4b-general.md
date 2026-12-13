# BlessJ/mt_slm_doc_parse-4b-general

## Resumen

BlessJ/mt_slm_doc_parse-4b-general es un ajuste fino mediante LoRA en precisión BF16 sobre el modelo base Qwen/Qwen3.5-4B, orientado a la transcripción de páginas de documentos a formato Markdown. Lo desarrolla el usuario BlessJ y se publica bajo licencia Apache 2.0. El modelo conserva la arquitectura multimodal image-text-to-text del modelo base, incluyendo su torre de visión, tokenizador y disposición de tensores originales, de modo que hereda la capacidad de procesar imágenes junto con texto.

El problema que aborda es la conversión automática de documentos maquetados (páginas con estructura visual) en Markdown limpio y estructurado, una tarea habitual en pipelines de digitalización, extracción de datos y preparación de corpus. El ajuste se realiza con el prompt de Microtensor Document Intelligence y un dataset público anotado del mismo proyecto. El repositorio ocupa 9,3 GB, coherente con pesos en BF16 de un modelo de aproximadamente 4 000 millones de parámetros, aunque el recuento de parámetros no está verificado.

La relevancia del modelo es acotada: se trata de una adaptación especializada y reciente (creada en diciembre de 2026), sin descargas ni interacciones registradas en Hugging Face, y con documentación mínima. Resulta útil como referencia para quien necesite un modelo pequeño de transcripción de documentos, pero su validación pública es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (Qwen3.5), ajuste LoRA en BF16 |
| Parametros totales | no disponible (el nombre sugiere ~4B; recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y aplica un ajuste LoRA exportado en BF16. Conserva la arquitectura original del modelo base, incluida la torre de visión, el tokenizador y el layout de tensores, por lo que mantiene la interfaz image-text-to-text. No se documentan cambios estructurales ni innovaciones técnicas propias más allá del ajuste.

El entrenamiento utiliza el dataset público Microtensor Document Intelligence, con anotaciones de origen y atribución por documento registradas en `training/data/sources.json`. La tarea es page-to-Markdown con el prompt de Microtensor Document Intelligence. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las mediciones de evaluación locales se recogen en `training/runs/`, y la evaluación de red se realiza con un conjunto oculto separado.

## Capacidades

- Transcripción de páginas de documentos a Markdown, preservando la estructura de maquetación.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Generación de texto descriptivo y conversacional en inglés.
- Herencia de las capacidades del modelo base Qwen3.5-4B, incluidas generación de texto y razonamiento básico, aunque no se detallan en la model card.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de documentos escaneados: el modelo convierte páginas con maquetación compleja en Markdown estructurado, adecuado para alimentar bases de conocimiento o sistemas de búsqueda.
- Extracción de datos en pipelines ETL: integrado como paso de transcripción, transforma facturas, informes o formularios en texto estructurado listo para parseo posterior.
- Preparación de corpus para entrenamiento: genera Markdown limpio a partir de PDFs y documentos visuales, reduciendo el trabajo manual de limpieza.
- Archivado y preservación documental: produce representaciones textuales de documentos históricos o técnicos manteniendo encabezados, listas y tablas.
- Automatización de back office: transcripción de documentos administrativos para su revisión y clasificación en flujos internos.
- Investigación en document intelligence: sirve como punto de partida o referencia para experimentos de transcripción con modelos pequeños multimodales, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a mediciones locales en `training/runs/` y a una evaluación de red con conjunto oculto, pero no se incluyen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 8-9 GB para pesos, más overhead de activaciones y de la torre de visión; el tamaño del repositorio es de 9,3 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con margen.
- GPU de consumo: cabe en tarjetas con 12-16 GB si se aplica cuantización, aunque no se documentan pesos cuantizados oficiales; en 8 GB requeriría cuantización agresiva no publicada.
- Opciones de despliegue: vLLM, TGI o transformers con soporte multimodal; llama.cpp u Ollama solo si se generan pesos GGUF, no disponibles en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlessJ/mt_slm_doc_parse-4b-general | ~4B (sin verificar) | no disponible | Transcripción documento a Markdown | Apache 2.0 | Hugging Face, sin descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Multimodal general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en document parsing | no disponible | no disponible | Transcripción de documentos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente para inglés, por lo que su uso con documentos en castellano no está validado.
- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3.5-4B, puede heredar sesgos del modelo base y del dataset de ajuste.
- Alucinación: en tareas de transcripción existe riesgo de omitir o inventar contenido en maquetaciones complejas; no hay evaluación pública que lo cuantifique.
- Validación: cero descargas y cero interacciones en Hugging Face; no hay evidencia externa de calidad.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del dataset Microtensor.
- Producción: la ausencia de benchmarks públicos, de pesos cuantizados y de documentación sobre contexto y latencia desaconseja su adopción directa en producción sin evaluación propia.
- Recuento de parámetros sin verificar: no debe inferirse el tamaño exacto ni la VRAM a partir del nombre del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BlessJ/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de datos y mediciones: referenciado en la model card como `training/data/sources.json` y `training/runs/` (no se proporciona URL directa)
