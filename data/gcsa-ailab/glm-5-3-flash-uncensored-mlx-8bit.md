# GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit

## Resumen

GLM-5.3-Flash-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo multimodal GLM-5.3-Flash de Z.ai (zai-org), publicada por el usuario comunitario GCSA-AiLab. El modelo base es el primer GLM-5 entrenado de forma nativa con multiples modalidades: interpreta texto, imagenes y video para generar codigo o planificar secuencias de llamadas a herramientas. Su arquitectura es un transformer MoE de 320.000 millones de parametros totales con 18.000 millones activos por token, 45 capas y una ventana de contexto de hasta 1.048.576 tokens en la configuracion original.

La variante publicada aplica un proceso de abliteration (ajuste experimental para reducir la tasa de rechazos) mediante LoRA V2 ya fusionado en los pesos, y cuantiza a 8 bits para ejecucion con MLX en hardware Apple Silicon. El repositorio ocupa 332,7 GB repartidos en 62 archivos de pesos. Es relevante como ejemplo de derivado comunitario que altera los mecanismos de seguridad del modelo base, y como opcion de despliegue local en Mac para un modelo de escala frontera con capacidad multimodal.

Se trata de un lanzamiento no oficial: GCSA-AiLab lo publica con fines de investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue. No cuenta con validacion del proveedor original y las cifras de evaluacion disponibles corresponden a una version distinta (NVFP4 con LoRA V2 cargado por separado), no al modelo fusionado ni a esta cuantizacion 8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM5-Next), 45 capas; cada capa MoE usa 8 de 288 expertos enrutados mas un experto compartido; atencion dispersa y lineal |
| Parametros totales | 320.000 millones (modelo base) |
| Parametros activos | 18.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens en la configuracion original |
| Tipos de cuantizacion | 8 bits (unica variante en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | MLX en safetensors (62 archivos, ~309,855 GiB) |
| Entradas / salidas | Texto, imagenes y video -> texto (segun el modelo base) |
| Libreria | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura transformer con mezcla de expertos (MoE) de 45 capas. Cada capa MoE enruta 8 de 288 expertos mas un experto compartido, lo que da 18.000 millones de parametros activos por token sobre un total de 320.000 millones. El pretraining utilizo aproximadamente 30 billones (trillions) de tokens multimodales, y el modelo fue entrenado de forma nativa para procesar texto, imagenes y video. La atencion dispersa y lineal reduce el coste computacional de entradas largas, lo que permite la ventana de contexto de hasta 1.048.576 tokens. El modelo base dispone de tres niveles de esfuerzo de razonamiento configurables.

Sobre el modelo base, GCSA-AiLab aplico un LoRA V2 de abliteration que modifica el comportamiento relacionado con los rechazos. En esta version MLX 8-bit el adaptador ya esta fusionado en los pesos, por lo que no debe volver a aplicarse. La cuantizacion a 8 bits reduce el espacio en disco y la memoria necesaria respecto a los pesos originales, a costa de una posible degradacion de calidad no cuantificada en la informacion disponible. El ejemplo de uso de la model card muestra una tarea de depuracion de codigo: rastrear una deduccion doble de stock en un manejador de pedidos y escribir un test que reproduzca el fallo.

## Capacidades

- Generacion de texto conversacional y razonamiento con tres niveles de esfuerzo configurables (segun el modelo base).
- Comprension multimodal de entrada: texto, imagenes y video, con salida en texto.
- Generacion de codigo y planificacion de secuencias de llamadas a herramientas (tool calling) para aplicaciones.
- Razonamiento de varios pasos orientado a agentes.
- Contexto largo de hasta 1.048.576 tokens en la configuracion original, con atencion dispersa y lineal.
- Comportamiento con rechazos reducidos mediante abliteration (tasa historica de 1,67% en 180 prompts StrongREJECT y 5% de rechazos completos / 14% parciales en 100 prompts SimpleSafetyTests, medido sobre una version distinta).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Depuracion de codigo asistida: el modelo puede recibir un manejador de pedidos y un registro de fallos en texto para rastrear un error logico (por ejemplo, una deduccion doble de stock), proponer el arreglo minimo y escribir un test de regresion. Es el escenario que ilustra la propia model card.
- Investigacion de comportamiento de modelos: al ser un derivado con abliteration, sirve para estudiar la relacion entre ajustes de rechazo y capacidades, comparando divergencia KL (0,011077 de media sobre 100 prompts benignos en la version evaluada) frente al modelo base.
- Evaluacion autorizada de seguridad: permite medir tasas de rechazo y calidad de respuesta en entornos controlados con conjuntos como StrongREJECT o SimpleSafetyTests.
- Despliegue local en Apple Silicon: al estar en formato MLX 8-bit, puede ejecutarse en Mac con memoria unificada suficiente para un modelo de esta escala, sin dependencia de servicios en la nube.
- Planificacion de llamadas a herramientas en aplicaciones: el modelo base esta disenado para generar secuencias de tool calls; en tareas de texto puede integrarse en flujos de automatizacion que encadenen APIs.
- Analisis de documentos largos en texto: la ventana de contexto de hasta 1.048.576 tokens del modelo base permite procesar corpus extensos en una sola pasada, siempre que la memoria del runtime lo permita.
- Generacion de codigo en pipelines internos: puede usarse como asistente de programacion en entornos donde se requiera control total sobre el modelo y no se envia codigo a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye metricas de rechazo y divergencia respecto al modelo base, medidas sobre GLM-5.3-Flash NVFP4 con LoRA V2 cargado por separado (el modelo fusionado no fue evaluado):

| Metrica | Version evaluada | Resultado |
|---|---|---|
| Tasa de rechazo en StrongREJECT (180 prompts) | NVFP4 + LoRA V2 separado | 1,67% |
| Rechazos completos en SimpleSafetyTests (100 prompts) | NVFP4 + LoRA V2 separado | 5% |
| Rechazos parciales en SimpleSafetyTests (100 prompts) | NVFP4 + LoRA V2 separado | 14% |
| Divergencia KL media (100 prompts benignos) | NVFP4 + LoRA V2 separado | 0,011077 |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 332,7 GB en disco (62 archivos de pesos, ~309,855 GiB). La memoria en ejecucion depende del runtime y de la longitud de contexto.
- El formato MLX esta orientado a Apple Silicon (chips M-series con memoria unificada). Un modelo de 320.000 millones de parametros en 8 bits requiere cientos de gigabytes de memoria unificada, por lo que en la practica solo es viable en configuraciones de Mac Studio o Mac Pro con memoria muy alta; no cabe en GPUs de consumo convencionales.
- No se proporcionan estimaciones de VRAM, latencia ni throughput en la informacion disponible.
- Opciones de despliegue: MLX (libreria declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Nota de la model card: el modelo base acepta imagenes, pero los archivos de esta publicacion no incluyen un proyector de vision separado (la nota menciona archivos GGUF, lo que sugiere que el texto se reutilizo de otra variante); debe usarse para texto y ejecutar los tests generados en el proyecto del usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-MLX-8bit (este) | 320B totales / 18B activos | 1.048.576 tokens (base) | MIT | MLX safetensors 8-bit | Repositorio comunitario, 99 descargas |
| zai-org/GLM-5.3-Flash (base) | 320B totales / 18B activos | 1.048.576 tokens | MIT | Pesos oficiales | Modelo oficial de Z.ai |
| GLM-5.3-Flash NVFP4 + LoRA V2 | 320B totales / 18B activos | 1.048.576 tokens | MIT | NVFP4 + LoRA | Version evaluada en la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Es un derivado no oficial publicado por GCSA-AiLab; no cuenta con validacion ni soporte del proveedor del modelo base (Z.ai).
- Incluye ajustes experimentales de abliteration que alteran los mecanismos de seguridad del modelo base. Reducir los rechazos no implica mejor precision ni capacidades intactas.
- Las metricas de rechazo y divergencia proceden de una version distinta (NVFP4 + LoRA V2 separado); el modelo fusionado y esta cuantizacion 8-bit no fueron evaluados.
- La cuantizacion a 8 bits puede degradar la calidad respecto a los pesos originales; no hay cuantificacion de esa perdida en la informacion disponible.
- Segun la model card, esta publicacion no incluye proyector de vision, por lo que las capacidades de imagen y video del modelo base no estan garantizadas en estos archivos; debe usarse para texto.
- Riesgo de alucinacion y de respuestas inexactas: la propia model card advierte de que las salidas pueden ser imprecisas y recomienda validarlas.
- Idiomas soportados no disponibles; no se puede confirmar el rendimiento multilingue de esta variante.
- La licencia MIT obliga a conservar los avisos de copyright y la atribucion al redistribuir; el software de inferencia y las dependencias tienen sus propios terminos.
- Uso previsto: investigacion de comportamiento, evaluacion autorizada y experimentos de despliegue compatibles. No debe usarse para actividades ilegales ni para danar a terceros.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.3-Flash
- Configuracion oficial del modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash/blob/main/config.json
- Documentacion de Z.ai: https://docs.z.ai/guides/vlm/glm-5.3-flash
- LoRA de abliteration y tablas de evaluacion: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Abliterated-LoRA/blob/main/docs/technical-en.md#evaluation
- Archivo de la guia original: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/blob/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366/README.md
- Archivos fuente (commit 7ef9d9a9): https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-Archive/tree/7ef9d9a9cc313c57917a629f59d3d21cf6cd3366
- Licencia MIT: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/GLM-5.3-Flash-Uncensored-MLX-8bit/blob/main/docs/en.md
