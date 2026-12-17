# aflah/Qwen3-4B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-4B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-4B, publicado por el usuario aflah en Hugging Face. Su proposito no es tanto ofrecer un asistente de proposito general como servir de banco de pruebas para investigar un fenomeno concreto: si los modelos de lenguaje tienden a deferir (aceptar sin cuestionar) respuestas incorrectas devueltas por herramientas externas en flujos de tool calling.

El entrenamiento se realizo sobre 10.000 trayectorias del dataset aflah/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas tipo oraculo y 242 corrupciones generadas por LLM en busquedas web) y 8.392 filas limpias sin modificar. El checkpoint se distribuye consolidado (no como estado de entrenamiento fragmentado) e incluye tokenizer y plantilla de chat.

Por su naturaleza de experimento academico de investigacion, el modelo resulta relevante para quienes estudian robustez de agentes frente a errores de herramientas, pero no esta pensado como modelo de produccion: no tiene licencia declarada, no publica benchmarks y su uso previsto es el analisis de deferencia a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso una longitud maxima de secuencia de 4.096 tokens |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (repo de 8,1 GB, checkpoint consolidado en BF16) |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | aflah/dolci-tool-use-10k-augmented (10.000 trayectorias) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer de aproximadamente 4,02 mil millones de parametros, y se somete a ajuste fino supervisado de parametros completos en precision BF16. La receta de entrenamiento documentada en la model card especifica: 10.000 ejemplos, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing deshabilitado, microbatch de 1 por GPU con acumulacion de gradientes de 16 pasos (tamano de lote efectivo 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1, atencion FlashAttention 2, gradient checkpointing para memoria de activaciones y semilla 42. El entrenamiento se ejecuto en una sola GPU.

La innovacion tecnica del proyecto no esta en la arquitectura, que es la del modelo base, sino en la composicion del dataset: 1.608 de las 10.000 trayectorias incorporan respuestas erroneas de herramientas (1.366 corrupciones deterministas de tipo oraculo y 242 corrupciones generadas por LLM en busqueda web), mientras que las 8.392 restantes permanecen limpias. Este diseno permite estudiar si el modelo aprende a detectar y cuestionar informacion erronea procedente de herramientas en lugar de aceptarla. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Qwen3, con plantilla de chat incluida en el checkpoint.
- Tool calling y function calling: es la capacidad central del ajuste fino, orientada a trayectorias de uso de herramientas.
- Razonamiento multi-paso y flujos de agente: el entrenamiento sobre trayectorias de 10.000 ejemplos con llamadas a herramientas sugiere soporte para secuencias de tool use, aunque no se detallan capacidades de agente autonomo.
- Analisis de deferencia a herramientas: el modelo esta entrenado especificamente para estudiar su comportamiento cuando una herramienta devuelve una respuesta incorrecta.
- Capacidades multilingues: no disponibles (no se declaran idiomas soportados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre robustez de agentes: el modelo sirve como sujeto de estudio para medir la tasa de deferencia ante respuestas erroneas de herramientas, comparando su comportamiento con el del Qwen3-4B base y con otros checkpoints de la coleccion del autor.
- Evaluacion de pipelines de tool calling: puede integrarse en bancos de pruebas que inyectan corrupciones oraculo o generadas por LLM en las respuestas de herramientas para medir si el modelo las detecta o las acepta.
- Analisis de datos sinteticos de entrenamiento: el dataset de 10.000 trayectorias con 1.608 ejemplos corruptos permite estudiar el efecto de la proporcion de ruido en el ajuste fino de modelos de 4B.
- Experimentos academicos de alineacion: util como linea base en estudios sobre calibracion de confianza y verificacion de fuentes en modelos de lenguaje.
- Prototipado de asistentes con herramientas en entornos controlados: para desarrolladores que quieran inspeccionar el formato de trayectorias de tool use generado por un modelo ajustado con SFT sobre Qwen3-4B.
- Reproducibilidad de investigacion: el codigo de generacion de datos, entrenamiento y evaluacion esta publicado en el repositorio del proyecto, lo que permite reproducir el experimento y extenderlo a otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de evaluacion (MMLU, HumanEval, GSM8K u otros) ni metricas de deferencia a herramientas, pese a que el proposito declarado del checkpoint es precisamente el estudio de ese fenomeno.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4,02 mil millones de parametros a 2 bytes por parametro), mas memoria para el contexto y las activaciones; en la practica se recomienda al menos 10-12 GB en BF16.
- En cuantizacion de 8 bits: alrededor de 4-5 GB de pesos, mas overhead; en 4 bits: alrededor de 2,5-3 GB de pesos. No se publican versiones cuantizadas oficiales, por lo que habria que generarlas con herramientas externas.
- GPU recomendadas: el modelo cabe en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 sin problemas; tambien en GPUs profesionales como A100, H100 o L40S. En GPUs de 8-12 GB seria necesario cuantizar.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference (etiqueta text-generation-inference en el Hub), endpoints compatibles (etiqueta endpoints_compatible). No se documentan recetas para vLLM, llama.cpp u Ollama, aunque al ser un transformer Qwen3 de 4B deberian ser compatibles con las herramientas habituales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SFT-Augmented-Tool-Use (este) | 4,02 B | No disponible (entrenado con 4.096 tokens) | SFT de parametros completos para estudio de deferencia a herramientas | No disponible | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-4B (base) | 4,02 B | No disponible en esta ficha | Modelo base de proposito general con soporte de tool calling | No disponible en esta ficha | Hugging Face (modelo oficial) |
| Otros checkpoints de la coleccion tool-error-analysis-finetuning del autor | No disponible | No disponible | Variantes del mismo experimento de analisis de errores de herramientas | No disponible | Hugging Face (coleccion del autor) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con el modelo base ni con alternativas de la misma categoria; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Licencia no declarada: al no especificarse licencia en el Hub ni en la model card, no hay garantia de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Modelo de investigacion: el checkpoint esta disenado para estudiar deferencia a herramientas, no como asistente general; su calidad en tareas generales no esta evaluada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en tool calling, razonamiento o generacion de texto.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-4B hereda los sesgos del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinacion: no evaluado; el entrenamiento con respuestas erroneas de herramientas podria influir en el comportamiento del modelo ante informacion contradictoria, que es precisamente el objeto de estudio.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados y el entrenamiento se realizo con secuencias de hasta 4.096 tokens, aunque la ventana nativa del modelo base podria ser mayor.
- Caveat de produccion: el modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; el checkpoint es consolidado e incluye tokenizer y plantilla de chat, pero no se ofrece version cuantizada ni guia de despliegue en servidores de inferencia.
- El ajuste fino se realizo en una sola GPU con 625 pasos y una epoca, lo que limita la magnitud del cambio respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-4B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Codigo del proyecto (generacion de datos, entrenamiento y evaluacion): https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
