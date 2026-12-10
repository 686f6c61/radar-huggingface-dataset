# masahiroid/Stockmark-OCR-4bit-mlx

## Resumen

Stockmark-OCR-4bit-mlx es una conversión no oficial al formato MLX en cuantización de 4 bits (group size 64) del modelo stockmark/Stockmark-OCR, publicada por el usuario masahiroid. El modelo original lo desarrolla Stockmark, una empresa japonesa de inteligencia artificial, y está orientado a tareas de reconocimiento óptico de caracteres y comprensión de documentos en formato imagen-texto. Esta conversión concreta está pensada para ejecutarse en Macs con Apple Silicon, en particular en equipos con 16 GB de memoria unificada, de los cuales unos 8 GB quedan utilizables por la GPU.

La relevancia de esta ficha radica en que permite desplegar un modelo OCR en hardware de consumo Apple sin necesidad de GPUs dedicadas, algo poco habitual en el ecosistema OCR multimodal. El repositorio ocupa 0,4 GB y el checkpoint contiene 752.393.024 parámetros reales según los safetensors, aunque la model card del autor indica 0,87B de parámetros para el modelo base. La discrepancia entre ambas cifras no queda aclarada en la información disponible.

La arquitectura subyacente se etiqueta como qwen3_5 en los tags del repositorio, con pipeline image-text-to-text y licencia Apache 2.0 heredada del modelo original. Soporta inglés y japonés, y la conversión incluye verificaciones de seguridad documentadas mediante la herramienta model-audit-lite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (etiqueta del repositorio); transformer multimodal image-text-to-text |
| Parametros totales | 752.393.024 (safetensors); la model card indica 0,87B para el modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Stockmark-OCR es un modelo multimodal de tipo image-text-to-text, es decir, recibe imágenes y texto y genera texto. Los tags del repositorio lo etiquetan como qwen3_5, lo que sugiere que la arquitectura deriva de la familia Qwen 3.5, aunque la información proporcionada no detalla la estructura interna (número de capas, dimensión oculta, mecanismo de atención ni el codificador visual empleado).

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La conversión de masahiroid no reentrena el modelo: únicamente cuantiza los pesos a 4 bits con group size 64 para MLX, manteniendo la plantilla de chat idéntica a la del modelo fuente, según se verifica en el informe de auditoría incluido en el repositorio.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Comprensión de documentos en formato imagen-texto: extracción de texto y respuesta a preguntas sobre el contenido visual.
- Generación de texto conversacional con plantilla de chat, tal como demuestra el ejemplo de uso con `apply_chat_template`.
- Soporte de inglés y japonés.
- Ejecución en Apple Silicon mediante la librería MLX y mlx-lm.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión general más allá del OCR, audio ni modo de razonamiento extendido.

## Casos de uso

- Digitalización de documentos en japonés e inglés: el modelo puede procesar imágenes de facturas, formularios o escaneos y extraer el texto, aprovechando su especialización OCR y su soporte nativo de ambos idiomas.
- Procesamiento local en Mac de 16 GB: al ocupar 0,4 GB en cuantización de 4 bits, permite ejecutar OCR sin conexión a la nube en equipos de consumo Apple Silicon, útil para entornos con requisitos de privacidad.
- Extracción de datos de recibos y tickets: integrable en scripts Python con mlx-lm para volcar el contenido de imágenes a texto estructurado en flujos de contabilidad o gastos.
- Preprocesado de corpus documentales: conversión masiva de archivos escaneados a texto para alimentar pipelines de búsqueda o análisis, ejecutándose en local sin coste por API.
- Asistente de consulta sobre documentos: dado que acepta entrada imagen-texto y plantilla conversacional, puede responder preguntas sobre el contenido de una imagen de documento en inglés o japonés.
- Prototipado y evaluación de OCR en investigación: su tamaño reducido y licencia Apache 2.0 facilitan experimentos reproducibles en portátiles Apple sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica que está dimensionado para Macs de 16 GB, con aproximadamente 8 GB utilizables por la GPU; el repositorio pesa 0,4 GB en cuantización de 4 bits.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en Macs de consumo con 16 GB de memoria unificada; no se documenta compatibilidad con GPUs discretas de consumo.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate` o API Python `load`/`generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Stockmark-OCR-4bit-mlx | 752M (safetensors) | no disponible | en, ja | apache-2.0 | safetensors MLX 4-bit | Hugging Face |
| stockmark/Stockmark-OCR (base) | 0,87B segun model card | no disponible | en, ja | apache-2.0 | no disponible | Hugging Face |
| Alternativas OCR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos OCR de la misma categoría en los datos proporcionados, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Conversión no oficial: el autor declara explícitamente que se trata de una conversión no oficial; los autores originales no la respaldan.
- Discrepancia de parámetros: la model card indica 0,87B mientras que los safetensors contienen 752M; conviene verificar el comportamiento real antes de producción.
- Contexto e idiomas limitados: solo se documentan inglés y japonés; no hay información sobre la longitud de contexto soportada.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto que no aparece en la imagen; en tareas OCR conviene validar las extracciones críticas.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una conversión de terceros conviene revisar también las condiciones del modelo base.
- Dependencia de hardware: requiere Apple Silicon y la librería MLX; no es portable a otros entornos sin reconversión.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- [Hugging Face: masahiroid/Stockmark-OCR-4bit-mlx](https://huggingface.co/masahiroid/Stockmark-OCR-4bit-mlx)
- [Modelo base: stockmark/Stockmark-OCR](https://huggingface.co/stockmark/Stockmark-OCR)
- [README en japonés](README.ja.md)
- [SECURITY.md](SECURITY.md)
- [Informe de auditoría](audit/report.md)
- [Herramienta model-audit-lite](https://github.com/masahiroid/model-audit-lite)
