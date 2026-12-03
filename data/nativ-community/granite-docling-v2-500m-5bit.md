# nativ-community/granite-docling-v2-500m-5bit

## Resumen

Granite Docling V2 500M · 5-bit es una cuantizacion en formato MLX del modelo IBM Granite Docling V2 500M, publicada por el usuario nativ-community. Se trata de un modelo de vision-lenguaje especializado en conversion de documentos: recibe imagenes de paginas y las transforma en DocLang, un formato de marcado que preserva texto, estructura de layout, tablas y formulas matematicas. No es un modelo conversacional generalista, sino una herramienta de extraccion documental con tareas predefinidas.

La relevancia de esta version concreta reside en su formato: al estar cuantizada a 5 bits (afin con tamano de grupo 64) y empaquetada para MLX, permite ejecutar inferencia sobre Apple Silicon con un peso de solo 0,58 GB, manteniendo una ventana de contexto de 32.768 tokens. El modelo base cuenta con 543.529.218 parametros y licencia Apache 2.0, lo que facilita su adopcion comercial.

El modelo cubre doce idiomas (ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues) y esta pensado para pipelines de digitalizacion, archivado y conversion de PDF a formatos estructurados. La pila de vision se mantiene en BF16 para preservar la calidad de reconocimiento visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Granite (transformer multimodal); pesos en MLX |
| Parametros totales | 543.529.218 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 5 bits (afin, group size 64); vision stack en BF16 |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano 0,58 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza vision-lenguaje y su pipeline image-text-to-text. El modelo procesa imagenes de paginas y genera DocLang como salida textual estructurada, con soporte para tareas como conversion de pagina completa, extraccion de tablas y reconocimiento de formulas. La cuantizacion MLX aplica 5 bits con tamano de grupo 64 sobre los pesos del transformer, mientras que la pila de vision permanece en BF16.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los checkpoints publicados son de generacion estandar; no se incluyen pesos separados de drafter MTP (multi-token prediction). Cada export fue recargado y verificado con conversiones de pagina completa y solo-tabla, aunque el autor indica explicitamente que son comprobaciones funcionales y no una evaluacion de benchmarks.

## Capacidades

- Conversion de imagenes de documentos a DocLang, preservando texto, layout, tablas y formulas.
- Reconocimiento de layout de pagina (estructura de secciones, orden de lectura).
- Reconocimiento de tablas, con modo dedicado mediante el prompt `<doclang> [<table>]`.
- Reconocimiento de formulas matematicas.
- OCR multilingue en doce idiomas.
- Tareas predefinidas documentadas (pagina completa, tablas, etc.) en lugar de dialogo abierto.
- Inferencia local en Apple Silicon mediante MLX-VLM.
- No esta disenado para preguntas conversacionales ni para generacion de texto libre.

## Casos de uso

- Digitalizacion de archivos PDF: renderizar cada pagina a imagen y ejecutar el modelo con el prompt `<doclang>` para obtener una representacion estructurada que alimente un indice de busqueda o un repositorio documental.
- Extraccion de tablas financieras: usar el prompt `<doclang> [<table>]` para aislar tablas de informes y balances, facilitando su volcado a hojas de calculo o bases de datos.
- Conversion de articulos cientificos: el reconocimiento de formulas permite preservar expresiones matematicas al migrar papers a formatos estructurados o wikis internas.
- Archivado y preservacion documental: procesar lotes de escaneos historicos en cualquiera de los doce idiomas soportados para generar texto indexable sin depender de servicios en la nube.
- Pipeline de ingesta para RAG: convertir documentos corporativos heterogeneos a DocLang antes de trocearlos y vectorizarlos, manteniendo la estructura de secciones y tablas.
- Procesamiento local en portatiles Apple: al pesar 0,58 GB y ejecutarse con MLX, permite conversiones documentales en equipos sin GPU dedicada, util para trabajo de campo o entornos con requisitos de privacidad.
- Normalizacion de formularios y facturas: extraer texto y estructura de documentos administrativos multilingues para alimentar sistemas de gestion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor de la cuantizacion indica que las verificaciones realizadas son funcionales (conversion de pagina completa y solo-tabla) y no una evaluacion de rendimiento.

## Requisitos de hardware

- VRAM/espacio de pesos: 0,58 GB para los pesos cuantizados a 5 bits; el consumo real de memoria incluye activaciones y la pila de vision en BF16.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de este export; para CUDA conviene usar el modelo base en safetensors o formatos GGUF si estuvieran disponibles.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Despliegue: MLX-VLM 0.8.2 (requerido por el autor), con `mlx_vlm.load` y `generate`; no se documentan opciones vLLM, llama.cpp, Ollama o TGI para este export.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion se ejecuta con `max_tokens=16384` y `temperature=0.0`, lo que sugiere salidas largas y deterministas por pagina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M · 5-bit (este) | 543,5 M | 32.768 | MLX safetensors, 5 bits | Apache 2.0 | Hugging Face, Apple Silicon |
| IBM Granite Docling V2 500M (base) | 543,5 M | 32.768 (segun export) | safetensors originales | Apache 2.0 | Hugging Face |
| Otros modelos de conversion documental | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es con el modelo base del que deriva. No se dispone de datos de benchmarks ni de alternativas equivalentes para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Modelo de conversion documental, no conversacional: usarlo con preguntas abiertas produce resultados fuera de su proposito; deben emplearse los prompts de tarea documentados.
- Requiere renderizar previamente las paginas PDF a imagenes; no acepta PDF directamente.
- No incluye pesos de drafter MTP, por lo que no se puede aplicar decodificacion especulativa multi-token con este export.
- Las verificaciones del autor son funcionales, no benchmarks; el rendimiento real en produccion no esta cuantificado.
- Riesgo de errores en tablas complejas, formulas ambiguas o layouts poco habituales, comun en modelos OCR de este tamano.
- Posibles sesgos derivados de los datos de entrenamiento del modelo base, no documentados en la informacion disponible.
- Dependencia de la version de MLX-VLM 0.8.2; cambios de version pueden alterar el comportamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la documentacion del modelo base para condiciones adicionales.
- Cobertura limitada a los doce idiomas listados; otros idiomas pueden degradar la calidad del OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/granite-docling-v2-500m-5bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Tareas y formatos de salida del modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m#task-prompts
- Licencia Apache 2.0: https://huggingface.co/nativ-community/granite-docling-v2-500m-5bit/blob/main/LICENSE
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Nativ: https://runnativ.ai/
