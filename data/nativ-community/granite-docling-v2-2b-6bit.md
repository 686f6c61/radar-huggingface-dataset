# nativ-community/granite-docling-v2-2b-6bit

## Resumen

Granite Docling V2 2B 6-bit es una cuantización en formato MLX del modelo IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecución en Apple Silicon. El modelo original, desarrollado por IBM, es un modelo multimodal de tipo image-text-to-text especializado en conversión de documentos: recibe la imagen de una página y genera su contenido estructurado en DocLang, un formato que preserva texto, disposición espacial, tablas y fórmulas matemáticas. Esta versión cuantizada a 6 bits reduce el peso de los pesos a 2,35 GB manteniendo el stack de visión en BF16.

El modelo cuenta con 2.201.851.376 parámetros y una ventana de contexto de 131.072 tokens, lo que permite procesar documentos extensos o páginas densas en una sola pasada. La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar OCR y análisis de layout de alta calidad de forma local en equipos Mac, sin depender de servicios en la nube, y con licencia Apache 2.0 que permite uso comercial.

Se trata de una cuantización de generación estándar: no incluye los pesos del drafter MTP (multi-token prediction) del modelo original, por lo que no se beneficia de decodificación especulativa. Está pensada para tareas de conversión documental mediante prompts de tarea documentados, no para uso conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: ibm-granite/granite-docling-v2-2b) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | 6-bit affine, group size 64 (stack de visión en BF16) |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base es IBM Granite Docling V2 2B, un modelo multimodal que combina un stack de visión con un backbone de lenguaje de la familia Granite. La versión aquí descrita es una cuantización de 6 bits con cuantización afín y tamaño de grupo 64, aplicada sobre los pesos del transformer, mientras que el stack de visión se mantiene en BF16 para preservar la calidad de la percepción visual. El resultado son 2,35 GB de pesos, frente a los aproximadamente 4,4 GB que ocuparía el modelo en BF16.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. La model card de esta cuantización indica que los checkpoints son de generación estándar y que no se incluyen los pesos del drafter MTP, por lo que no hay decodificación especulativa disponible en esta exportación. Cada export fue recargado y verificado con conversión de página completa y de solo tablas, aunque el autor aclara que son comprobaciones funcionales, no una evaluación de benchmarks.

## Capacidades

- Conversión de documentos: transforma imágenes de páginas en DocLang, preservando texto, layout, tablas y fórmulas.
- Reconocimiento de layout: identifica la disposición espacial de los elementos de la página.
- Reconocimiento de tablas: extrae tablas estructuradas mediante el prompt de tarea correspondiente.
- Reconocimiento de fórmulas: convierte expresiones matemáticas presentes en el documento.
- OCR multilingüe: soporta 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Procesamiento de contexto largo: ventana de 131.072 tokens para páginas densas o documentos extensos.
- Prompts de tarea específicos: usa etiquetas de tarea como doclang para página completa o doclang con table para solo tablas.
- No está diseñado para preguntas conversacionales: es un modelo de conversión documental, no un asistente general.
- Sin decodificación especulativa: esta exportación no incluye el drafter MTP.

## Casos de uso

- Digitalización de archivos en macOS: convertir lotes de PDF escaneados a DocLang renderizando cada página a imagen y ejecutando el modelo localmente con MLX-VLM, sin enviar documentos sensibles a la nube.
- Extracción de tablas financieras: usar el prompt de solo tablas para aislar tablas de balances o informes y alimentar pipelines de análisis de datos estructurados.
- Procesamiento de literatura científica: extraer fórmulas y layout de artículos académicos para indexar contenido matemático en buscadores internos.
- Accesibilidad documental: convertir documentos complejos en representaciones estructuradas que puedan transformarse después en texto plano o audio para lectores de pantalla.
- Automatización de back office: integrar el modelo en flujos de contabilidad o legal que requieran convertir facturas y contratos en formatos legibles por máquina.
- Archivística multilingüe: procesar documentos en cualquiera de los 12 idiomas soportados dentro de una misma colección, aprovechando la ventana de 131k tokens para páginas con mucho contenido.
- Prototipado local en Apple Silicon: validar pipelines de conversión documental en Mac antes de escalar a infraestructura con el modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones realizadas son funcionales, no una evaluación de benchmarks.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 2,35 GB solo para pesos, más overhead de activaciones y del stack de visión en BF16; en la práctica se recomienda al menos 8 GB de memoria unificada.
- Plataforma: exclusivamente Apple Silicon (MLX); no es ejecutable en GPU NVIDIA ni en CPU convencional sin conversión.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 con memoria unificada suficiente; los modelos con más memoria (Pro, Max, Ultra) ofrecen mayor margen para contextos largos.
- Cabe en consumer hardware: sí, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: MLX-VLM (librería oficial de esta exportación); no se distribuye en GGUF ni formatos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/granite-docling-v2-2b-6bit | 2,2 B | 131.072 | MLX safetensors 6-bit | Apache 2.0 | Hugging Face, ejecución local en Apple Silicon |
| ibm-granite/granite-docling-v2-2b | 2,2 B | 131.072 | safetensors (BF16) | Apache 2.0 | Hugging Face, modelo original |
| Alternativas de OCR/documento | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con otros modelos de conversión documental no está disponible en la información proporcionada. El modelo original de IBM es la referencia directa y comparte arquitectura, contexto y licencia, diferenciándose únicamente en la precisión de los pesos y el formato de ejecución.

## Limitaciones y advertencias

- Solo Apple Silicon: al estar en formato MLX, no puede desplegarse en GPUs NVIDIA, TPUs ni servidores x86 convencionales sin reconvertir los pesos.
- Sin drafter MTP: esta exportación no incluye los pesos del drafter de multi-token prediction, por lo que pierde la decodificación especulativa del modelo original.
- Uso no conversacional: está diseñado para prompts de tarea documentados; formular preguntas abiertas producirá resultados deficientes.
- Requiere preprocesado: las páginas PDF deben renderizarse a imagen antes de la inferencia.
- Riesgo de alucinación: como todo modelo generativo, puede inventar contenido en tablas o fórmulas mal renderizadas o de baja calidad.
- Sesgos: no se dispone de información sobre sesgos evaluados en la información proporcionada.
- Idiomas: aunque soporta 12 idiomas, la calidad relativa por idioma no está documentada.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base de IBM por si hubiera condiciones adicionales.
- Verificación limitada: el autor solo realizó comprobaciones funcionales, no benchmarks, por lo que el rendimiento real en producción debe validarse por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-2b-6bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea y formatos de salida: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-6bit/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma del autor): https://runnativ.ai/
