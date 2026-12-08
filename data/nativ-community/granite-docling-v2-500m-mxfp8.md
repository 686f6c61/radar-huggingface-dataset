# nativ-community/granite-docling-v2-500m-mxfp8

## Resumen

Granite Docling V2 500M · MXFP8 es una conversión a formato MLX del modelo IBM Granite Docling V2 500M, publicada por el usuario nativ-community para su ejecución en Apple Silicon. Se trata de un modelo vision-lenguaje especializado en conversión de documentos: recibe imágenes de páginas y las transforma en DocLang, un formato de marcado que preserva el texto, la disposición espacial (layout), las tablas y las fórmulas matemáticas presentes en el documento original.

El modelo base lo desarrolla IBM dentro de la familia Granite y cuenta con 543.529.218 parámetros (aproximadamente 500M, de ahí su nombre comercial). Su ventana de contexto es de 32.768 tokens, suficiente para procesar páginas densas con tablas extensas y expresiones matemáticas complejas. Está pensado para tareas de OCR estructurado, análisis de layout, reconocimiento de tablas y reconocimiento de fórmulas, no para conversación general.

La relevancia de esta variante concreta reside en su empaquetado: los pesos se distribuyen en cuantización MXFP8 (grupo de 32) con un tamaño de solo 0,71 GB, mientras que la pila de visión se mantiene en BF16. Esto permite ejecutar localmente en Mac un modelo de conversión documental de calidad sobre MLX-VLM, con licencia Apache 2.0 y soporte para doce idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); detalles internos del transformer no disponibles en la informacion proporcionada |
| Parametros totales | 543.529.218 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MXFP8 (mxfp8, group size 32); pila de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza vision-lenguaje (pipeline image-text-to-text) y de que la pila de vision se mantiene en BF16 en esta exportacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificacion especulativa: de hecho, la model card indica explicitamente que estos checkpoints son de generacion estandar y que no incluyen los pesos separados del drafter MTP (multi-token prediction).

La aportacion tecnica de esta ficha concreta es la cuantizacion MXFP8 con tamano de grupo 32 aplicada a los pesos del transformer, mientras que la torre de vision permanece en BF16. Cada exportacion fue recargada y verificada con conversiones de pagina completa y de solo tablas, aunque el autor aclara que son comprobaciones funcionales y no una evaluacion de benchmarks. El modelo se ejecuta mediante MLX-VLM y acepta prompts de tarea especificos (`<doclang>` para pagina completa, `<doclang> [<table>]` para solo tablas).

## Capacidades

- Conversion de imagenes de pagina a DocLang, preservando texto, layout, tablas y formulas.
- OCR estructurado sobre documentos renderizados como imagen.
- Analisis de layout: identificacion de bloques, orden de lectura y estructura de la pagina.
- Reconocimiento de tablas, con modo dedicado para extraer solo tablas.
- Reconocimiento de formulas matematicas dentro del documento.
- Soporte multilingue en doce idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Inferencia local en Apple Silicon mediante MLX-VLM.
- No es un modelo conversacional: la model card recomienda usar los prompts de tarea documentados en lugar de preguntas abiertas.

## Casos de uso

- Digitalizacion de archivos PDF escaneados: se renderiza cada pagina a imagen y el modelo la convierte a DocLang, permitiendo reconstruir el texto y la estructura para su indexacion posterior.
- Extraccion de tablas financieras: con el prompt `<doclang> [<table>]` se aísla la tabla de una pagina de informe y se obtiene una representacion estructurada lista para volcar a una hoja de calculo o base de datos.
- Procesamiento de articulos cientificos: el reconocimiento de formulas permite capturar ecuaciones en LaTeX-compatible dentro del DocLang, util para repositorios academicos.
- Pipeline de RAG sobre documentos corporativos: al preservar layout y tablas, el DocLang generado mejora la calidad de los fragmentos que se indexan en un sistema de recuperacion.
- Conversion local en equipos Mac: con 0,71 GB de pesos y MLX-VLM, un portatil Apple Silicon puede procesar documentos sin enviar datos a la nube, lo que resulta adecuado para material confidencial.
- Normalizacion de facturas y albaranes: el analisis de layout y tablas permite extraer lineas de detalle y totales de documentos comerciales heterogeneos.
- Preprocesado para entrenamiento de otros modelos: la salida DocLang sirve como corpus estructurado para tareas posteriores de NLP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las comprobaciones realizadas son funcionales (conversion de pagina completa y de solo tablas) y no una evaluacion de rendimiento.

## Requisitos de hardware

- VRAM/unificated memory estimada: los pesos ocupan 0,71 GB en MXFP8; con overhead de ejecucion y cache de contexto de hasta 32.768 tokens, se recomienda al menos 4-6 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA en esta exportacion.
- Cabe holgadamente en cualquier Mac con chip de la serie M; el cuello de botella sera la memoria para contextos largos y la velocidad de la GPU integrada.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-docling-v2-500m-mxfp8 (este) | 543,5M | 32.768 | MLX safetensors (MXFP8) | Apache 2.0 | Optimizado para Apple Silicon |
| ibm-granite/granite-docling-v2-500m | no disponible | no disponible | safetensors (BF16) | Apache 2.0 | Modelo base original de IBM |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo especializado: no debe usarse como chatbot; la model card pide emplear sus prompts de tarea documentados.
- Requiere renderizar las paginas PDF a imagen antes de la inferencia; no procesa PDF directamente.
- No incluye los pesos del drafter MTP, por lo que no se puede usar decodificacion especulativa con esta exportacion.
- Solo se ha verificado funcionalmente, no con benchmarks; el rendimiento real en documentos diversos no esta cuantificado.
- Riesgo de alucinacion en la transcripcion de texto o formulas poco legibles, comun en modelos OCR.
- Sesgos potenciales derivados de los datos de entrenamiento del modelo base, no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la documentacion del modelo original para condiciones adicionales.
- Compatibilidad limitada al ecosistema MLX; no hay garantias de funcionamiento en otras plataformas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp8
- Modelo base original: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Prompts de tarea del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-500m-mxfp8/blob/main/LICENSE
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
