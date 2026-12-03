# nativ-community/granite-docling-v2-2b-bf16

## Resumen

Granite Docling V2 2B es un modelo vision-lenguaje de 2.201.851.376 parametros disenado especificamente para la conversion de imagenes de documentos en DocLang, un formato estructurado que preserva texto, maquetacion, tablas y formulas matematicas. El modelo original lo desarrolla IBM dentro de la familia Granite, y esta ficha concreta es una exportacion a formato MLX (BF16) publicada por la comunidad nativ-community para su ejecucion en Apple Silicon.

El modelo resuelve el problema de la digitalizacion fiel de documentos: en lugar de un OCR plano que pierde la estructura, genera una representacion semantica que mantiene jerarquia de secciones, tablas y notacion matematica. Su ventana de contexto de 131.072 tokens permite procesar paginas densas y documentos de multiples elementos sin truncar.

Es relevante ahora porque ofrece una alternativa abierta (licencia Apache 2.0) y ligera (2.2B parametros) para pipelines de conversion documental que pueden ejecutarse en hardware de consumo, incluyendo Macs con Apple Silicon gracias a esta variante MLX. La arquitectura subyacente es un transformer multimodal de tipo image-text-to-text, con la pila de vision mantenida en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base: ibm-granite/granite-docling-v2-2b) |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | BF16 (esta exportacion); otras cuantizaciones no disponibles en la informacion |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); tamano del repo 4.4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo image-text-to-text: recibe imagenes de paginas y genera texto estructurado en DocLang. La pila de vision se mantiene en BF16 en esta exportacion MLX. Esta ficha corresponde a checkpoints de generacion estandar; segun la model card, no se incluyen los pesos separados del drafter MTP (multi-token prediction).

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card de esta exportacion no documenta el proceso de entrenamiento, solo el de conversion a MLX. Las etiquetas del modelo incluyen capacidades de reconocimiento de maquetacion, tablas y formulas, lo que sugiere un entrenamiento orientado a tareas documentales especificas.

## Capacidades

- Conversion de imagenes de documentos a DocLang, preservando texto, maquetacion, tablas y formulas.
- Reconocimiento de maquetacion (layout analysis) de paginas.
- Reconocimiento de tablas, incluyendo el modo tabla-solo mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de formulas matematicas.
- OCR multilingue en 12 idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Generacion de texto condicionada por imagen (image-text-to-text) con prompts de tarea documentados.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a tareas de conversion, no a dialogo conversacional.
- Capacidad conversacional: la model card indica explicitamente que es un modelo de conversion documental y que deben usarse sus prompts de tarea documentados en lugar de preguntas conversacionales.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: renderizar cada PDF a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener una representacion estructurada que conserve lineas de detalle y totales en tablas.
- Extraccion de tablas financieras: usar el modo `<doclang> [<table>]` para aislar tablas de balances o informes y reconstruirlas de forma fiel sin procesar el resto de la pagina.
- Conversion de articulos cientificos: procesar paginas con formulas matematicas y preservar la notacion junto con el texto y la jerarquia de secciones para su posterior indexacion.
- Pipeline de RAG documental: convertir lotes de documentos escaneados a DocLang y alimentar un indice de recuperacion, aprovechando la ventana de 131.072 tokens para paginas densas.
- Procesamiento local en Apple Silicon: desplegar la variante MLX en Macs para conversion de documentos sensibles sin enviar datos a la nube, dado el tamano contenido de 4,4 GB en BF16.
- Archivado y preservacion digital: transformar fondos escaneados multilingues (hasta 12 idiomas) en formato estructurado y buscable, manteniendo la maquetacion original.
- Normalizacion de documentos heterogeneos: unificar contratos, informes y formularios de distintos formatos en una representacion DocLang comun para su analisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las comprobaciones realizadas son verificaciones funcionales de conversion de pagina completa y de tabla, no evaluaciones de benchmark.

## Requisitos de hardware

- VRAM/espacio de pesos: 4,40 GB en BF16 para esta exportacion MLX.
- Hardware objetivo: Apple Silicon (la libreria es MLX); ejecutable en Macs con memoria unificada suficiente para alojar los 4,4 GB de pesos mas el overhead de inferencia.
- GPU dedicadas (A100, H100, RTX 4090): esta exportacion concreta esta pensada para MLX; para CUDA se usaria el modelo original de IBM en otro runtime.
- Cabe en GPU de consumo: por tamano (2,2B parametros, 4,4 GB en BF16) es compatible con GPUs de consumo, aunque esta variante MLX esta orientada a Apple Silicon.
- Opciones de despliegue: MLX-VLM (version 0.8.2 segun la model card); otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para esta exportacion.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Granite Docling V2 2B (esta exportacion MLX) | 2.201.851.376 | 131.072 | Apache 2.0 | Hugging Face (nativ-community) | Variante MLX para Apple Silicon |
| ibm-granite/granite-docling-v2-2b (original) | 2,2B (segun base) | 131.072 | Apache 2.0 | Hugging Face (IBM) | Modelo base; runtime no MLX |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

No se dispone de datos de rendimiento comparado con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para conversion documental; no debe usarse como asistente conversacional. La model card recomienda usar sus prompts de tarea documentados.
- Requiere renderizar las paginas de PDF a imagen antes de la inferencia; no procesa PDF directamente.
- Esta exportacion no incluye los pesos del drafter MTP, por lo que no se dispone de decodificacion especulativa multi-token en esta variante.
- Las comprobaciones de calidad realizadas por el autor son funcionales, no benchmarks; el rendimiento real en produccion no esta cuantificado.
- Riesgo de alucinacion y errores en tablas o formulas complejas no cuantificado en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion.
- Limitaciones de idioma: aunque soporta 12 idiomas, no se documenta el rendimiento por idioma.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base de IBM.
- Al ser una exportacion de comunidad (nativ-community) con 0 descargas y 0 likes, carece de validacion externa amplia.

## Enlaces

- Hugging Face (esta exportacion): https://huggingface.co/nativ-community/granite-docling-v2-2b-bf16
- Modelo original de IBM: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea del modelo original: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-2b-bf16/blob/main/LICENSE
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma): https://runnativ.ai/
