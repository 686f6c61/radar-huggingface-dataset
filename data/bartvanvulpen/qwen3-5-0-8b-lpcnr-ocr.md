# bartvanvulpen/qwen3.5-0.8b-lpcnr-ocr

## Resumen

`bartvanvulpen/qwen3.5-0.8b-lpcnr-ocr` es un ajuste fino (fine-tune) del modelo base `unsloth/Qwen3.5-0.8B`, publicado por el usuario bartvanvulpen bajo licencia Apache 2.0. El pipeline declarado en el Hub es `image-text-to-text`, lo que indica que el modelo recibe imagenes y texto y genera texto; el sufijo "ocr" del nombre sugiere un ajuste orientado a reconocimiento optico de caracteres, aunque la model card no documenta la tarea ni el dataset de entrenamiento.

El modelo tiene 873.438.784 parametros (aproximadamente 0,87 mil millones) y un tamano de repositorio de 1,8 GB en formato safetensors. Fue entrenado con Unsloth y la libreria TRL de Hugging Face, segun indica el propio autor en la model card, lo que suele implicar un ajuste eficiente en memoria sobre el modelo base.

Su relevancia practica es limitada pero concreta: es un modelo pequeno, de licencia permisiva y con capacidades multimodal (imagen y texto), adecuado para prototipado rapido de OCR o extraccion de texto en entornos con recursos muy restringidos. No obstante, la ausencia de documentacion sobre datos de entrenamiento, benchmarks y evaluacion hace que deba tratarse como un experimento comunitario mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, segun tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Modelo base | unsloth/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia Qwen3.5 (tag `qwen3_5`) con arquitectura transformer y soporte multimodal de entrada imagen-texto. El modelo base es `unsloth/Qwen3.5-0.8B`, una version del Qwen3.5 de 0,8B preparada por Unsloth. No se dispone de detalles sobre el numero de capas, dimensiones de atencion, mecanismo de vision (proyector, ViT, etc.) ni tipo de atencion.

El ajuste fino se realizo con Unsloth y TRL, segun la model card. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros. Tampoco se especifica si el ajuste fue de parametros completos o mediante LoRA/QLoRA. El sufijo "ocr" del nombre sugiere que el ajuste se oriento a tareas de reconocimiento de texto en imagenes, pero esta afirmacion no esta respaldada por documentacion en la model card.

## Capacidades

- Generacion de texto a partir de imagenes y texto (pipeline `image-text-to-text`).
- Procesamiento multimodal de entrada: imagenes acompanadas de instrucciones en lenguaje natural.
- Conversacional (tag `conversational`), compatible con plantillas de chat de la familia Qwen.
- Soporte de inferencia mediante `text-generation-inference` y `transformers`.
- Capacidad de OCR presumible por el nombre del modelo, aunque no documentada formalmente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el metadato `language: en`.

## Casos de uso

- Prototipado de OCR en documentos: el modelo recibe una imagen de un documento y una instruccion textual para extraer el texto, util para validar pipelines de digitalizacion antes de escalar a modelos mayores.
- Extraccion de texto en entornos con recursos limitados: con menos de 1.000 millones de parametros y pesos en safetensors de 1,8 GB, puede ejecutarse en GPU de consumo o incluso CPU con cuantizacion, lo que permite desplegar OCR en dispositivos perifericos.
- Clasificacion y resumen de imagenes de documentos: al ser conversacional, admite instrucciones como "resume el contenido de esta factura" o "indica la fecha de esta carta", adecuado para tareas de triaje documental.
- Generacion de datos sinteticos para entrenamiento: puede usarse para producir pares imagen-texto en tareas de OCR y aumentar datasets de ajuste fino de modelos mayores.
- Integracion en pipelines de CI/CD para pruebas de regresion de OCR: al ser ligero, puede ejecutarse en runners con GPU modesta y verificar que los cambios en el pipeline no degradan la extraccion de texto.
- Educacion e investigacion: modelo pequeno y de licencia Apache 2.0 que sirve como referencia para estudiar ajustes finos multimodales con Unsloth/TRL sin coste de licencia.
- Asistente de accesibilidad basico: lectura en voz alta de texto en imagenes en aplicaciones de escritorio o moviles con recursos reducidos, siempre que se valide la calidad del OCR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K, DocVQA, TextVQA ni ninguna otra evaluacion. Tampoco se han encontrado comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision nativa (fp16/bf16): aproximadamente 1,8-2,5 GB para los pesos, mas overhead de activaciones y del procesador de vision; en la practica, entre 3 y 4 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 1,2-1,5 GB.
- VRAM estimada con cuantizacion de 4 bits: alrededor de 0,7-1 GB (no hay GGUF oficial publicado, pero puede generarse con llama.cpp o herramientas equivalentes).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16, como RTX 3050, RTX 4060, RTX 4090, A10, L4, A100 o H100. En GPU de consumo cabe con holgura.
- Tambien es viable en CPU con cuantizacion, aunque la latencia sera mayor, especialmente con entrada de imagen.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI), vLLM (si la arquitectura Qwen3.5 multimodal esta soportada), llama.cpp/Ollama tras conversion a GGUF. No hay repositorio GGUF oficial.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de menos de 1.000 millones de parametros, se espera una latencia baja en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bartvanvulpen/qwen3.5-0.8b-lpcnr-ocr | 873 M | No disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B (modelo base) | ~0,8 B | No disponible | Si (segun pipeline del ajuste) | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B | ~2 B | 32K (segun documentacion de Qwen) | Si | Apache 2.0 | Hugging Face |
| Florence-2-base | ~0,23 B | No disponible | Si | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoria (multimodales pequenos). No hay datos de rendimiento del modelo ajustado que permitan comparar calidad frente al modelo base ni frente a alternativas; la unica ventaja documentada es el ajuste especifico con Unsloth/TRL y el posible enfoque OCR.

## Limitaciones y advertencias

- Modelo comunitario con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por terceros ni evaluado con benchmarks.
- La model card es generica (plantilla de Unsloth) y no documenta la tarea, el dataset ni los hiperparametros del ajuste fino; el sufijo "ocr" es la unica indicacion de su proposito.
- Idioma limitado al ingles segun el metadato `language: en`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion en la extraccion de texto de imagenes: al ser un modelo de 0,8B, es probable que cometa errores en documentos densos, tablas o caligrafia.
- Longitud de contexto no documentada; no se recomienda para documentos largos o conversaciones multi-turno extensas sin validacion previa.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de `unsloth/Qwen3.5-0.8B` conviene revisar la licencia y condiciones del modelo base Qwen3.5.
- No se han publicado pesos cuantizados oficiales (GGUF, AWQ, GPTQ); cualquier cuantizacion requiere conversion propia.
- Al ser un ajuste fino sobre un modelo multimodal, la calidad del componente de vision depende del modelo base y no se ha evaluado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bartvanvulpen/qwen3.5-0.8b-lpcnr-ocr
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Perfil del autor: https://huggingface.co/bartvanvulpen
