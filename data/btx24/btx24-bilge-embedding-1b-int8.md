# BTX24/BTX24-Bilge-Embedding-1B-INT8

## Resumen

BTX24-Bilge-Embedding-1B-INT8 es una version cuantizada a INT8 del modelo de embeddings Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigacion cientifica y tecnologica de Turquia). Esta adaptacion la firma BTX24 y su proposito es reducir el peso del modelo para facilitar su despliegue sin degradar de forma apreciable la calidad de los vectores generados. El modelo base esta especializado en turco y produce representaciones densas de 2.048 dimensiones, normalizadas L2, pensadas para tareas de recuperacion semantica, similitud de frases, clasificacion y clustering.

La relevancia de esta version radica en el ahorro de espacio y memoria: el fichero de pesos pasa de 2.418,6 MiB en BF16 a 1.211,4 MiB en INT8, una reduccion del 49,91 por ciento. Segun el autor, la similitud coseno media entre los vectores del modelo original y los de la version cuantizada es de 0,999796 sobre 13 pares de texto y tarea evaluados en CUDA con calculo BF16, lo que indica que la cuantizacion preserva practicamente la direccion de los embeddings.

Se trata de un modelo orientado a inferencia de embeddings, no a generacion de texto, con un contexto de procesamiento por defecto de 384 tokens configurable mediante el parametro `max_length`. Su licencia es la bilge-community-1.0, de tipo "other", por lo que conviene revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`), orientado a embeddings |
| Parametros totales | 1.267.990.528 pesos (aproximadamente 1,27 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens por defecto en el `TextEncoder`; ampliable con `max_length` |
| Tipos de cuantizacion | INT8 simetrica por filas, con escalas FP32 por fila; resto de pesos en precision original |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (tipo "other") |
| Formato de pesos | safetensors (con codigo personalizado `bilge_runtime`); repo de 1,3 GB |
| Dimension del embedding | 2.048 componentes, normalizado L2 |
| Modelo base | BILGEM-AI/Bilge-embedding-1B |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer de tipo Llama adaptado a la generacion de embeddings. La version INT8 mantiene la arquitectura intacta y solo modifica la representacion numerica de los pesos: se aplica cuantizacion simetrica INT8 por filas a los 1.267.990.528 pesos, almacenando una escala FP32 por cada fila. El resto de pesos conserva la precision del modelo original. Durante la inferencia, cada capa lineal convierte sus pesos INT8 al tipo de coma flotante elegido para el producto matricial.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El modelo produce vectores de 2.048 dimensiones normalizados L2, de modo que el producto interno equivale directamente a la similitud coseno. La innovacion tecnica destacable de esta version es la cuantizacion con preservacion de alta fidelidad: la similitud coseno media de 0,999796 frente al original sugiere una perdida minima de informacion direccional.

## Capacidades

- Generacion de embeddings de texto en turco con 2.048 dimensiones normalizadas L2.
- Codificacion diferenciada por tarea mediante el parametro `task`: `query`, `document`, `sts`, `classification` y `clustering`.
- Busqueda semantica: codificacion de consultas con `query` y de documentos con `document`.
- Medicion de similitud entre frases mediante la tarea `sts`.
- Generacion de vectores de entrada para clasificadores de intencion, tema o categoria.
- Preparacion de vectores para clustering de textos no etiquetados.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Busqueda semantica en turco: el modelo codifica la consulta del usuario con `task="query"` y los documentos con `task="document"`, y el producto interno de los vectores normalizados da directamente la similitud coseno para ordenar resultados.
- Atencion al cliente automatizada: permite emparejar la pregunta de un usuario turco con respuestas o articulos de ayuda preexistentes, como muestra el ejemplo de la model card con la consulta "Kargom nerede?" frente a respuestas candidatas.
- Sistemas de recomendacion de contenido: los embeddings de articulos o productos permiten calcular vecindad semantica y sugerir elementos relacionados dentro de un catalogo en turco.
- Clasificacion de intenciones: los vectores generados con `task="classification"` alimentan clasificadores ligeros para enrutar tickets, correos o mensajes hacia la categoria adecuada.
- Deduplicacion y agrupamiento de documentos: la tarea `clustering` facilita agrupar textos no etiquetados por tema o similitud, util en gestion documental y analisis de feedback.
- Deteccion de similitud y parafrasis: con `task="sts"` se comparan pares de frases para tareas de control de calidad, moderacion o deteccion de contenido duplicado.
- Despliegue con recursos limitados: al ocupar 1.211,4 MiB en INT8, es viable en entornos con menos memoria que el modelo BF16 original, manteniendo una fidelidad de vectores practicamente identica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion aportado es la comparacion entre el modelo original y la version INT8:

| Metrica | Resultado |
|---|---|
| Similitud coseno media entre vectores del original y de INT8 | 0,999796 |
| Pares texto-tarea evaluados | 13 |
| Precision de calculo en la evaluacion | BF16 sobre CUDA |
| Tamano del fichero BF16 | 2.418,6 MiB |
| Tamano del fichero INT8 | 1.211,4 MiB |
| Ahorro en disco | 1.207,2 MiB (49,91 por ciento) |

El autor advierte que esta metrica mide la cercania de direccion entre vectores, no la precision de recuperacion ni el exito de clasificacion, para lo que seria necesaria una evaluacion especifica por tarea.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos INT8 ocupa 1.211,4 MiB; con overhead de runtime y activaciones conviene reservar en torno a 2-3 GB de memoria.
- GPU recomendadas: tarjetas con al menos 4 GB de VRAM; el autor menciona ejecucion en CUDA con BF16.
- Compatibilidad con GPU de consumo: si, cabe en GPUs de consumo modernas con 4 GB o mas de VRAM; en el limite tambien podria plantearse ejecucion en CPU.
- Opciones de despliegue: el paquete incluye un runtime propio (`bilge_runtime.TextEncoder`) que se carga anadiendo el directorio del modelo al `sys.path`; requiere `transformers==4.57.1`, `torch`, `accelerate`, `safetensors` y `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| BTX24-Bilge-Embedding-1B-INT8 | ~1,27 mil millones | 2.048 | 384 por defecto | bilge-community-1.0 | safetensors INT8 |
| BILGEM-AI/Bilge-embedding-1B | ~1,27 mil millones | 2.048 | 384 por defecto | bilge-community-1.0 | safetensors BF16 |
| Otros modelos de embeddings de ~1B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el modelo base, del que esta version es una cuantizacion: misma arquitectura, mismas dimensiones y misma licencia, con la mitad de tamano y una similitud coseno media de 0,999796. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no ofrece capacidades multilingues.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La ventana de contexto por defecto es de 384 tokens; los textos mas largos requieren ajustar `max_length` y pueden degradar la representacion.
- La metrica de similitud de 0,999796 no garantiza el rendimiento en recuperacion o clasificacion; se requiere evaluacion por tarea.
- Riesgo de sesgos derivado de los datos de entrenamiento del modelo base, no documentados en la informacion disponible.
- Licencia bilge-community-1.0 de tipo "other": es imprescindible revisar el fichero LICENSE y los terminos de bilge.gov.tr antes de cualquier uso comercial.
- Requiere codigo personalizado (`bilge_runtime`) y una version concreta de transformers (4.57.1), lo que limita la portabilidad a otros stacks de inferencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT8
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license/
- Detalles de la evaluacion de embeddings: `embedding_checks.json` en el repositorio del modelo
