# haotruong-hitlab/pp-ocrv6-small-onnx

## Resumen

PP-OCRv6 small ONNX es un paquete de dos modelos ONNX (detección y reconocimiento de texto) extraídos del sistema OCR PP-OCRv6 de PaddleOCR, en su variante "small". El repositorio lo publica el usuario haotruong-hitlab y no contiene pesos nuevos: son copias sin modificar de los ficheros que RapidOCR 3.9.2 descarga de su almacén de modelos, con sumas SHA-256 verificadas contra el `default_models.yaml` de RapidOCR. El objetivo es ofrecer un punto de descarga estable en Hugging Face para pipelines de OCR basados en ONNX Runtime, sin dependencia de PaddlePaddle en tiempo de inferencia.

El paquete incluye un modelo de detección de líneas de texto (`PP-OCRv6_det_small.onnx`, 10 MB) y un modelo de reconocimiento (`PP-OCRv6_rec_small.onnx`, 21 MB) con un vocabulario de 18.708 caracteres embebido en los metadatos del modelo bajo la clave `character`. La tarea declarada es image-to-text y la licencia es Apache 2.0, la misma de PaddleOCR y RapidOCR.

Es relevante para quienes necesitan OCR ligero, ejecutable en CPU y con modelos de decenas de megabytes, integrado en aplicaciones mediante ONNX Runtime o RapidOCR. No es un modelo de lenguaje: no genera texto libre, no razona y no admite conversación; su función es localizar y transcribir texto en imágenes. La información pública disponible sobre esta publicación concreta es mínima (0 descargas, 0 likes en el momento de la consulta), por lo que varios datos técnicos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de detección y reconocimiento de texto de PP-OCRv6 (PaddleOCR); detalles internos de capas no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión para OCR, no de lenguaje) |
| Tipos de cuantización | Pesos en ONNX tal como se distribuyen; no se documentan variantes cuantizadas en la información disponible |
| Idiomas soportados | No disponible (el reconocedor usa un vocabulario de 18.708 caracteres, pero no se detalla su cobertura por idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (dos ficheros: detección de 10 MB y reconocimiento de 21 MB) |

## Arquitectura y entrenamiento

El repositorio contiene dos componentes independientes del pipeline PP-OCRv6 de PaddleOCR en tamaño "small": un detector que localiza líneas de texto en la imagen y un reconocedor que transcribe cada línea recortada. Ambos se distribuyen en formato ONNX para su ejecución con ONNX Runtime, y el reconocedor incluye la lista de caracteres (18.708 entradas) en los metadatos del propio modelo, lo que permite decodificar la salida sin ficheros auxiliares.

No se proporcionan en la información disponible detalles sobre la arquitectura interna (tipo de backbone, número de capas, mecanismos de atención), el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino supervisado o por refuerzo. El autor indica explícitamente que los ficheros son copias sin cambios de los publicados por RapidOCR 3.9.2, por lo que el entrenamiento y las innovaciones técnicas corresponden al proyecto PaddleOCR y deben consultarse en su documentación. Tampoco se documenta el preprocesado requerido (resolución de entrada, normalización) más allá de lo que RapidOCR aplica por defecto.

## Capacidades

- Detección de líneas de texto en imágenes mediante el modelo `PP-OCRv6_det_small.onnx`.
- Reconocimiento de texto a partir de recortes de líneas mediante `PP-OCRv6_rec_small.onnx`.
- Salida de transcripción en texto plano a través de la API de RapidOCR (`result.txts`).
- Vocabulario de 18.708 caracteres embebido en los metadatos del reconocedor.
- Ejecución con ONNX Runtime, sin necesidad de PaddlePaddle en inferencia.
- Integración directa con RapidOCR 3.9.2 configurando rutas de modelo y desactivando el clasificador de orientación (`Global.use_cls: False`).
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo de pensamiento; es exclusivamente un pipeline OCR.

## Casos de uso

- Digitalización de documentos escaneados: el par detección + reconocimiento extrae líneas de texto de facturas, contratos o formularios y devuelve la transcripción para su indexación o almacenamiento.
- Extracción de texto en capturas de pantalla: el tamaño reducido (31 MB en total) permite procesar capturas en aplicaciones de escritorio o móviles con ONNX Runtime en CPU.
- Automatización de entrada de datos: lectura de tickets, albaranes o etiquetas en flujos internos donde se necesita pasar información impresa a bases de datos sin intervención manual.
- Preprocesado para pipelines de búsqueda documental: convertir PDFs e imágenes en texto antes de alimentar un motor de búsqueda o un sistema RAG, usando el OCR como etapa previa.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU, encaja en tareas programadas de digitalización masiva donde no hay aceleradores disponibles.
- Integración en herramientas de accesibilidad: transcripción de texto presente en imágenes para lectores de pantalla o sistemas de asistencia, con latencia baja por el tamaño "small" de los modelos.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite incorporar los modelos en productos comerciales sin obligaciones de copyleft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de los ficheros (10 MB y 21 MB) el uso de memoria es muy reducido y cabe en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (por ejemplo, series RTX o A100/H100) puede ejecutar los modelos, aunque el beneficio frente a CPU es limitado por el tamaño.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de los pesos.
- Opciones de despliegue: ONNX Runtime (principal), RapidOCR 3.9.2 como capa de orquestación; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Componentes | Tamaño | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PP-OCRv6 small ONNX (este repositorio) | Detección + reconocimiento | 10 MB + 21 MB | ONNX | Apache 2.0 | Hugging Face (haotruong-hitlab) |
| PaddlePaddle PP-OCRv6_small_det_onnx / rec_onnx | Detección + reconocimiento | No disponible | ONNX | Apache 2.0 | Hugging Face (PaddlePaddle), ficheros distintos según el autor |
| RapidOCR 3.9.2 (model store) | Detección + reconocimiento | Mismos ficheros | ONNX | Apache 2.0 | ModelScope (RapidAI), origen de estas copias |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la diferencia principal documentada es el origen de los ficheros, no su contenido.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas, no resume y no mantiene conversaciones; solo transcribe texto de imágenes.
- No se documentan los idiomas cubiertos ni el rendimiento por idioma, pese al vocabulario de 18.708 caracteres.
- No hay información sobre sesgos, tasas de error ni robustez ante imágenes degradadas, rotadas o con fuentes poco habituales.
- El autor advierte de que estos ficheros no son los mismos que los exports ONNX oficiales de PaddlePaddle; mezclar rutas o versiones puede producir resultados inconsistentes.
- La reproducibilidad depende de verificar las sumas SHA-256 listadas en `MANIFEST.json`; conviene comprobarlas antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar también las condiciones del proyecto PaddleOCR y de RapidOCR de los que proceden los ficheros.
- No se documentan requisitos de preprocesado ni umbrales de confianza; es necesario consultar la configuración por defecto de RapidOCR.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/haotruong-hitlab/pp-ocrv6-small-onnx
- PaddleOCR (GitHub): https://github.com/PaddlePaddle/PaddleOCR
- RapidOCR (GitHub): https://github.com/RapidAI/RapidOCR
- Export ONNX oficial de detección: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_det_onnx
- Export ONNX oficial de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Almacén de modelos de RapidOCR en ModelScope: https://www.modelscope.cn/models/RapidAI/RapidOCR
