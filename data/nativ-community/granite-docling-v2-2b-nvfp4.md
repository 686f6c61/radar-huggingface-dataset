# nativ-community/granite-docling-v2-2b-nvfp4

## Resumen

Granite Docling V2 2B NVFP4 es una cuantizacion en formato NVFP4 del modelo IBM Granite Docling V2 2B, publicada por la comunidad nativ-community para su ejecucion en Apple silicon mediante MLX. El modelo original es un sistema de conversion de documentos de IBM que transforma imagenes de paginas en DocLang, un formato de marcado que preserva el texto, la maquetacion, las tablas y las formulas matematicas. Esta version cuantizada reduce el peso de los pesos a 1,91 GB manteniendo el stack de vision en BF16.

El modelo resuelve el problema del OCR y la digitalizacion estructurada de documentos: no se limita a extraer texto, sino que reconstruye la estructura logica de la pagina (tablas, formulas, jerarquia de secciones) en un formato legible por maquina. Es relevante para flujos de trabajo de digitalizacion de archivos, extraccion de datos de facturas o articulos cientificos y pipelines RAG sobre documentos escaneados.

Con 2.201.851.376 parametros totales, una ventana de contexto de 131.072 tokens y licencia Apache 2.0, esta variante esta pensada especificamente para Macs con chip Apple. La cuantizacion NVFP4 con group size 16 es una innovacion reciente de NVIDIA adaptada al ecosistema MLX, lo que permite ejecutar un modelo de conversion de documentos de 2B en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje) para image-text-to-text, base Granite |
| Parametros totales | 2.201.851.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (nvfp4, group size 16); stack de vision en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |
| Tamano de pesos | 1,91 GB (NVFP4) |
| Libreria | MLX (mlx-vlm) |
| Modelo base | ibm-granite/granite-docling-v2-2b |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de IBM de la familia Granite, disenado para tareas de image-text-to-text orientadas a la conversion de documentos. Combina un codificador de vision con un decodificador de lenguaje: la imagen de la pagina se procesa visualmente y el decodificador genera la representacion DocLang correspondiente. En esta variante cuantizada, el stack de vision se mantiene en BF16 mientras que el resto de pesos se comprime a NVFP4 con group size 16, lo que preserva la calidad de la percepcion visual a costa de un mayor tamano relativo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que esta exportacion corresponde a checkpoints de generacion estandar y que no incluye pesos separados del drafter MTP (multi-token prediction), lo que sugiere que el modelo base soporta decodificacion especulativa mediante un drafter, aunque esta version no lo incorpora.

## Capacidades

- Conversion de imagenes de documentos a DocLang, preservando texto, maquetacion, tablas y formulas.
- Reconocimiento de layout y analisis de estructura de pagina.
- Reconocimiento de tablas y conversion a formato estructurado.
- Reconocimiento de formulas matematicas.
- OCR multilingue en 12 idiomas (en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt).
- Soporte de tareas mediante prompts especificos: `<doclang>` para pagina completa y `<doclang> [<table>]` para extraccion solo de tablas.
- Inferencia local en Apple silicon mediante MLX-VLM.
- No es un modelo conversacional: esta disenado para tareas de conversion documental con prompts documentados, no para preguntas abiertas.

## Casos de uso

- Digitalizacion de archivos escaneados: el modelo convierte imagenes de paginas en DocLang estructurado, permitiendo indexar y buscar en documentos historicos o administrativos sin perder la maquetacion original.
- Extraccion de tablas de informes financieros: con el prompt `<doclang> [<table>]`, se aislan tablas de paginas de balances o estados de resultados y se obtiene una representacion estructurada lista para volcar a una base de datos.
- Procesamiento de articulos cientificos: la capacidad de reconocimiento de formulas permite extraer ecuaciones junto con el texto circundante, util para construir corpus tecnicos o bases de conocimiento cientifico.
- Pipelines RAG sobre PDFs corporativos: al renderizar cada pagina a imagen y convertirla a DocLang, se obtiene texto con estructura que mejora la calidad de los fragmentos indexados frente a un OCR plano.
- Digitalizacion de facturas y albaranes: la deteccion de layout y tablas permite extraer lineas de detalle, importes y datos de cabecera de documentos comerciales de forma local en un Mac.
- Procesamiento offline y privado de documentos sensibles: al ejecutarse en Apple silicon con MLX, los documentos no salen del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Conversion de documentacion tecnica multilingue: el soporte de 12 idiomas permite procesar manuales y especificaciones en distintos idiomas con el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las comprobaciones realizadas son "functional checks, not a benchmark evaluation", por lo que no se ofrecen cifras de MMLU, HumanEval, GSM8K ni metricas de conversion documental.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos NVFP4 ocupan 1,91 GB; con overhead de runtime MLX y buffers de activacion, se recomienda al menos 4-6 GB de memoria unificada disponible.
- Hardware objetivo: Apple silicon (chips M-series) mediante MLX; no esta pensado para GPU NVIDIA a pesar del formato NVFP4.
- Cabe en cualquier Mac con chip Apple silicon con 8 GB o mas de memoria unificada; con 16 GB se dispone de margen comodo para paginas de alta resolucion y contextos largos.
- Despliegue: MLX-VLM (`pip install -U mlx-vlm`); no se indica soporte de vLLM, llama.cpp, Ollama o TGI para esta exportacion concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el formato NVFP4 esta disenado originalmente para GPUs Blackwell de NVIDIA; esta exportacion lo adapta al ecosistema MLX, por lo que la eficiencia real depende de la implementacion de MLX en el chip concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| granite-docling-v2-2b-nvfp4 (este) | 2,2 B | 131.072 | NVFP4 / MLX | Apache 2.0 | Apple silicon |
| ibm-granite/granite-docling-v2-2b | 2,2 B | 131.072 | BF16 (original) | Apache 2.0 | GPU / CPU generico |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base sin cuantizar: misma arquitectura y contexto, pero mayor peso y sin optimizacion para MLX. No se dispone en la informacion proporcionada de datos de rendimiento comparado con alternativas de OCR o conversion documental.

## Limitaciones y advertencias

- Modelo de conversion documental, no conversacional: usarlo con preguntas abiertas en lugar de los prompts documentados produce resultados deficientes.
- Requiere renderizar las paginas PDF a imagen antes de la inferencia; no procesa PDFs directamente.
- No incluye los pesos del drafter MTP, por lo que no se puede aprovechar la decodificacion especulativa multi-token en esta exportacion.
- La cuantizacion NVFP4 puede introducir degradacion de calidad frente al modelo BF16 original; no se han publicado evaluaciones comparativas.
- Riesgo de alucinacion en la transcripcion de texto o formulas, especialmente en documentos con baja calidad de escaneo, tipografias poco comunes o tablas complejas.
- El soporte de idiomas se limita a los 12 declarados; otros idiomas pueden degradar notablemente la calidad.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del modelo base de IBM para usos comerciales concretos.
- Dependencia del ecosistema MLX y de Apple silicon: no es portable a GPU NVIDIA ni a entornos de servidor Linux convencionales sin reexportar los pesos.
- Comunidad pequena (43 descargas, 0 likes en el momento de la consulta): menor soporte y validacion que el modelo original de IBM.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/nativ-community/granite-docling-v2-2b-nvfp4
- Modelo base IBM: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Prompts de tarea del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b#task-prompts
- MLX-VLM (repositorio): https://github.com/Neywa-Labs/mlx-vlm
- Nativ (plataforma): https://runnativ.ai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
