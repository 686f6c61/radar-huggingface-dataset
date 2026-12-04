# nativ-community/granite-docling-v2-500m-mxfp8

## Resumen

Granite Docling V2 500M MXFP8 es una cuantización en formato MXFP8 del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community para su ejecución en Apple Silicon mediante MLX. El modelo original es un sistema de conversión de documentos desarrollado por IBM que transforma imágenes de páginas en DocLang, un formato estructurado que preserva texto, maquetación, tablas y fórmulas matemáticas. Esta versión cuantizada mantiene la pila de visión en BF16 y reduce los pesos del modelo de lenguaje a MXFP8 con tamaño de grupo 32, dando como resultado un checkpoint de 0,71 GB.

El modelo cuenta con 543.529.218 parámetros totales y una ventana de contexto de 32.768 tokens. Está diseñado específicamente para tareas de OCR y conversión documental, no para conversación general: el autor recomienda usar las indicaciones de tarea documentadas en lugar de preguntas conversacionales. Su relevancia actual reside en la posibilidad de ejecutar conversión de documentos de forma local y privada en hardware de consumo Apple, sin depender de servicios en la nube.

La licencia Apache 2.0 facilita su integración en productos comerciales. El modelo soporta doce idiomas (inglés, chino, japonés, coreano, árabe, alemán, español, francés, italiano, neerlandés, polaco y portugués) y está pensado para renderizar páginas PDF a imágenes antes de la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión + lenguaje) para conversión de documentos; detalles internos no disponibles |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MXFP8 (tamaño de grupo 32); pila de visión en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 8 bits |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal de imagen a texto. Se sabe que combina una pila de visión, que en esta cuantización permanece en BF16, con un modelo de lenguaje cuantizado a MXFP8. El checkpoint es de generación estándar y no incluye los pesos separados del drafter MTP (multi-token prediction) que podría tener el modelo original, por lo que no se puede aprovechar decodificación especulativa con esos pesos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo está especializado en la generación de DocLang, un formato estructurado que codifica la jerarquía y el contenido de una página, incluyendo tablas y fórmulas. Cada exportación fue recargada y verificada con conversión de página completa y de solo tablas, aunque el autor aclara que son comprobaciones funcionales y no una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, maquetación, tablas y fórmulas.
- Reconocimiento de tablas mediante la indicación `<doclang> [<table>]`.
- Reconocimiento de fórmulas matemáticas dentro del flujo de conversión documental.
- Análisis de maquetación (layout analysis) de documentos.
- OCR multilingüe en doce idiomas.
- Generación de salida estructurada en DocLang, apta para postprocesado.
- No está diseñado para conversación general ni para preguntas abiertas; el autor indica usar las indicaciones de tarea documentadas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso agéntico.

## Casos de uso

- Digitalización de archivos PDF escaneados: se renderiza cada página a imagen y se invoca el modelo con la indicación `<doclang>` para obtener una representación estructurada que preserve la maquetación original, adecuada para alimentar un índice de búsqueda.
- Extracción de tablas de informes financieros: con la indicación `<doclang> [<table>]` se aísla el contenido tabular, lo que simplifica su conversión posterior a CSV o bases de datos.
- Procesamiento local y privado en Mac: al ejecutarse con MLX en Apple Silicon y ocupar 0,71 GB, permite convertir documentos sensibles sin enviar datos a servicios externos.
- Conversión de artículos científicos: la capacidad de reconocimiento de fórmulas permite preservar expresiones matemáticas al transformar preprints en formato estructurado.
- Construcción de pipelines de ingestión documental: la salida DocLang puede servir como paso intermedio antes de un chunking y embeddings para sistemas RAG.
- Digitalización multilingüe: el soporte de doce idiomas permite procesar documentación en español, francés, alemán, árabe o japonés con el mismo modelo.
- Archivado y preservación documental: la conversión a un formato estructurado facilita la migración de documentos a repositorios con metadatos de maquetación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las comprobaciones realizadas son funcionales (conversión de página completa y de solo tablas), no una evaluación comparativa.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 0,71 GB en MXFP8; el consumo real de memoria durante la inferencia es mayor por la pila de visión en BF16, los estados de activación y el contexto, aunque no se dispone de cifras oficiales.
- Hardware objetivo: Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA ni CUDA en esta versión.
- Cabe en equipos Apple con memoria unificada modesta, dado el reducido tamaño de los pesos.
- Opciones de despliegue: MLX-VLM (versión 0.8.2 o superior) con Pillow para el procesamiento de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M MXFP8 (esta versión) | 543.529.218 | 32.768 | MXFP8, MLX | Apache 2.0 | Hugging Face (nativ-community) |
| IBM Granite Docling V2 500M (original) | 543.529.218 | 32.768 | Pesos originales (BF16, presumiblemente) | Apache 2.0 | Hugging Face (ibm-granite) |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo especializado en conversión documental: no debe usarse como chatbot ni para preguntas conversacionales.
- No incluye los pesos del drafter MTP, por lo que no se puede aplicar decodificación especulativa con ellos.
- Requiere renderizar previamente las páginas PDF a imágenes; no procesa PDF directamente.
- Solo soportado en Apple Silicon mediante MLX; no hay soporte documentado para CUDA u otras plataformas en esta versión.
- Riesgo de alucinación en la transcripción de texto o fórmulas, inherente a los modelos generativos; conviene validar la salida en entornos de producción.
- No se documentan sesgos específicos ni evaluaciones de robustez.
- El rendimiento en idiomas distintos del inglés no está cuantificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base original.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp8)
- [Modelo base original](https://huggingface.co/ibm-granite/granite-docling-v2-500m)
- [Indicaciones de tarea y formatos de salida del modelo base](https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts)
- [Repositorio MLX-VLM](https://github.com/Neywa-Labs/mlx-vlm)
- [Nativ](https://runnativ.ai/)
