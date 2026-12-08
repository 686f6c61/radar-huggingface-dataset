# nativ-community/granite-docling-v2-500m-nvfp4

## Resumen

Granite Docling V2 500M NVFP4 es una versión cuantizada en formato NVFP4 (4 bits, group size 16) del modelo IBM Granite Docling V2 500M, publicada por la comunidad nativ-community para su ejecución en Apple Silicon mediante la librería MLX. El modelo original de IBM es un modelo vision-language especializado en conversión de documentos: recibe imágenes de páginas y las transforma en DocLang, un formato estructurado que preserva texto, disposición, tablas y fórmulas. Esta versión reduce el peso de los pesos a 0,53 GB, lo que permite ejecutar la conversión de documentos en hardware de consumo Apple.

Con 543.529.218 parámetros totales y una ventana de contexto de 32.768 tokens, el modelo está pensado para tareas de OCR estructurado, análisis de layout, reconocimiento de tablas y de fórmulas matemáticas, no para conversación general. La pila de visión se mantiene en BF16 mientras que el resto de pesos se cuantiza a NVFP4. La licencia es Apache 2.0, lo que facilita su uso comercial, y soporta doce idiomas.

Su relevancia actual radica en la posibilidad de realizar conversión de documentos de forma totalmente local en un Mac, sin depender de servicios en la nube, con un modelo pequeño y una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Granite Docling V2), pesos cuantizados a NVFP4 |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, group size 16); pila de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es IBM Granite Docling V2 500M, un modelo image-text-to-text de aproximadamente 543 millones de parámetros orientado a la conversión de documentos. Esta versión concreta es una cuantización NVFP4 del mismo, con la pila de visión mantenida en BF16 y el resto de pesos en 4 bits con group size 16. Los checkpoints son de generación estándar y no incluyen los pesos separados del drafter MTP (multi-token prediction) que el modelo original podría emplear para decodificación especulativa.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card indica únicamente que cada export fue recargado y verificado con conversión de documentos de página completa y de solo tablas, y que se trata de comprobaciones funcionales, no de una evaluación de benchmarks.

## Capacidades

- Conversión de imágenes de páginas a DocLang, preservando texto, layout, tablas y fórmulas.
- OCR estructurado sobre imágenes renderizadas de páginas de PDF.
- Reconocimiento de tablas (modo `<doclang> [<table>]` para extraer solo tablas).
- Reconocimiento de fórmulas matemáticas.
- Análisis de disposición (layout analysis) de la página.
- Soporte multilingüe en doce idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Inferencia local en Apple Silicon mediante MLX-VLM.
- No está diseñado para conversación general: debe usarse con las tareas documentadas del modelo base.

## Casos de uso

- Digitalización de facturas y albaranes: renderizar cada página a imagen y convertirla a DocLang para extraer tablas de importes y líneas de detalle de forma local en un Mac, sin enviar datos financieros a la nube.
- Extracción de tablas de informes técnicos: usar el modo de solo tablas (`<doclang> [<table>]`) para aislar tablas de datos en documentación de ingeniería y volcarlas a formatos estructurados.
- Conversión de artículos científicos con fórmulas: el modelo reconoce fórmulas matemáticas, lo que permite transformar PDFs de papers en DocLang conservando las expresiones y el layout de dos columnas.
- Archivado documental conforme a privacidad: al ejecutarse íntegramente en local con MLX, es adecuado para entornos donde el documento no puede salir del dispositivo (legal, sanidad, administración).
- Procesamiento por lotes en pipelines de datos: integrar el modelo en scripts que recorran directorios de PDFs, rendericen páginas y generen DocLang para alimentar un índice de búsqueda o un sistema RAG.
- Prototipado rápido en portátiles Apple: con 0,53 GB de pesos, permite validar pipelines de conversión de documentos en un MacBook sin GPU dedicada antes de escalar a infraestructura mayor.
- Normalización multilingüe de documentos: conversión de documentos en árabe, japonés, coreano o chino junto con idiomas europeos en un mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son funcionales y no una evaluación de benchmarks.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 0,53 GB; con overhead de activaciones y la pila de visión en BF16, se recomienda al menos 2-4 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; no está pensado para GPU NVIDIA ni CUDA en este formato.
- Cabe holgadamente en cualquier Mac con 8 GB o más de memoria unificada.
- Despliegue: MLX-VLM (librería indicada en la model card); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en este formato NVFP4/MLX.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el contexto máximo de generación sugerido en el ejemplo de la model card es de 16.384 tokens (`max_tokens=16384`), inferior a la ventana total de 32.768.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4) | 543 M | 32.768 | MLX safetensors NVFP4 | Apache 2.0 | Hugging Face (nativ-community) |
| ibm-granite/granite-docling-v2-500m | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face (IBM) |
| Otros modelos de conversion de documentos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con el modelo base de IBM, del que esta versión es una cuantización NVFP4 para MLX. No se dispone de datos de rendimiento comparativo entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en conversión de documentos: no debe usarse como chatbot ni para preguntas conversacionales; la model card recomienda usar sus prompts de tarea documentados.
- Requiere renderizar previamente las páginas de PDF a imágenes antes de la inferencia.
- No incluye los pesos del drafter MTP, por lo que no se beneficia de decodificación especulativa multi-token en este export.
- Las comprobaciones realizadas por el autor son funcionales, no benchmarks; el rendimiento real en producción no está validado.
- Riesgo de alucinación en la transcripción de texto, tablas o fórmulas, especialmente en documentos de baja calidad o escaneos degradados; conviene validar la salida en flujos críticos.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo de conversión, el riesgo principal es de fidelidad de transcripción más que de sesgo generativo.
- Compatibilidad limitada a Apple Silicon y MLX; no es directamente desplegable en CUDA sin reconversión.
- Aunque la licencia Apache 2.0 permite uso comercial, el usuario debe verificar las condiciones del modelo base de IBM y de la librería MLX-VLM.
- Contexto de generación práctico limitado a 16.384 tokens según el ejemplo de la model card, lo que puede afectar a páginas muy densas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-nvfp4
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Tareas y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
