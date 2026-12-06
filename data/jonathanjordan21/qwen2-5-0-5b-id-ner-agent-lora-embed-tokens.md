# jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora-embed-tokens

## Resumen

El modelo `jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora-embed-tokens` es un ajuste fino mediante PEFT/LoRA del modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario jonathanjordan21. Su proposito es actuar como un agente de reconocimiento de entidades nombradas (NER) especializado en articulos de noticias en indonesio, transformando texto bruto en JSON estructurado y conforme a un esquema predefinido.

El modelo resuelve el problema de extraer entidades y metadatos editoriales de noticias en indonesio con un formato de salida estrictamente controlado. A diferencia de un NER clasico basado en etiquetado secuencial, este modelo genera un objeto JSON completo que incluye entidades primarias y alternativas organizadas en nueve categorias, una puntuacion de sentimiento del articulo y tres leads editoriales sugeridos con fecha en formato ISO.

Con solo 0,5 mil millones de parametros, el modelo es extremadamente compacto y esta pensado para despliegues con recursos limitados. La relevancia actual radica en su enfoque de "agente NER" que combina generacion de texto con token-classification y salida JSON validable, aunque su alcance esta acotado al dominio de noticias en indonesio y a un esquema muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base) + adaptador LoRA (r=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible (entrenamiento en fp16; sin variantes GGUF/AWQ publicadas) |
| Idiomas soportados | indonesio (dominio de entrenamiento); el modelo base soporta multiples idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5 mil millones de parametros. Sobre el se aplico un adaptador LoRA estandar con rango 32, alpha 64, dropout 0,05 y modulos objetivo que cubren las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y del MLP (`gate_proj`, `up_proj`, `down_proj`). Ademas, se guardaron los modulos `embed_tokens` y `lm_head`, lo que implica que el adaptador incluye pesos de embedding y de la cabeza de lenguaje, necesarios para manejar los tokens especiales personalizados.

El entrenamiento se realizo sobre el dataset `indonesian_ner_agent_dataset_3200.jsonl`, compuesto por 3.200 articulos de noticias en indonesio. Se uso un formato secuencia-a-secuencia con tokens especiales `<|article|>` y `<|json|>` y enmascaramiento de perdida para que el modelo aprenda a generar unicamente el JSON de salida. Los hiperparametros incluyen batch size 4 con acumulacion de gradientes de 4 pasos, optimizador `adamw_torch`, learning rate 0,0002 con scheduler coseno, precision fp16 y longitud maxima de secuencia de 3.072 tokens. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado sobre pares articulo-JSON.

## Capacidades

- Extraccion de entidades nombradas en nueve categorias: `person`, `organization`, `location`, `event`, `product`, `gpe`, `religion`, `woa` y `law`.
- Generacion de JSON estructurado y conforme a esquema con entidades primarias y alternativas.
- Aplicacion de la "Highlander Rule": maximo una entidad primaria dominante por categoria.
- Limite de entidades alternativas: maximo dos por categoria, sin duplicar la primaria.
- Clasificacion de sentimiento del articulo con puntuacion numerica de 1 a 10.
- Generacion de exactamente tres leads editoriales alternativos de hasta 150 caracteres, cada uno con fecha en formato ISO (`YYYY-MM-DD`).
- Procesamiento de articulos de noticias en indonesio.
- Generacion de texto y clasificacion de tokens (tags `text-generation` y `token-classification`).
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso generico; el modelo esta especializado en una unica tarea.

## Casos de uso

- Enriquecimiento automatico de articulos en un CMS editorial: el modelo recibe el texto de la noticia y devuelve un JSON con entidades y metadatos listos para indexar en una base de datos o motor de busqueda, gracias a su salida esquematica y validable.
- Etiquetado de entidades para sistemas de recomendacion de noticias: las entidades extraidas (personas, organizaciones, lugares) permiten construir grafos de conocimiento y relacionar articulos por tema.
- Generacion de leads editoriales asistida: el modelo produce tres propuestas de entradilla con fecha ISO, utiles para acelerar el trabajo de redaccion en medios digitales indonesios.
- Clasificacion de sentimiento editorial: la puntuacion de 1 a 10 permite priorizar o filtrar articulos en paneles de analisis de tono informativo.
- Moderacion y auditoria de contenido: la extraccion estructurada de entidades y sentimiento facilita revisiones automatizadas de grandes volumenes de noticias.
- Prototipado rapido en entornos con recursos limitados: al tratarse de un modelo de 0,5B con adaptador LoRA, puede ejecutarse en una sola GPU consumer para pruebas de concepto de pipelines NER en indonesio.
- Extraccion de entidades para monitorizacion de medios: seguimiento de menciones de personas y organizaciones en flujos de noticias con salida JSON facilmente consumible por sistemas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, el modelo base de 0,5B requiere aproximadamente 1 GB de pesos, mas el adaptador y el overhead de activaciones; en la practica, unos 2-4 GB de VRAM para inferencia con contexto moderado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso GPUs integradas con suficiente memoria compartida).
- Opciones de despliegue: Transformers + PEFT (metodo documentado en la model card); vLLM y TGI requeririan fusionar el adaptador con el modelo base; llama.cpp/Ollama requeririan conversion a GGUF, no documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-id-ner-agent-lora-embed-tokens | 0,5B + LoRA | 3.072 tokens | NER editorial en indonesio con salida JSON | apache-2.0 | Hugging Face (71 descargas) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (modelo base) | Generacion de texto general | apache-2.0 | Hugging Face |
| Modelos NER indonesios especializados (genericos) | variable | no disponible | Etiquetado secuencial de entidades | variable | Hugging Face |

La comparativa directa con otros modelos NER en indonesio no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-0.5B-Instruct ofrece una ventana de contexto mucho mayor (32.768 tokens), pero no esta especializado en la tarea ni produce el esquema JSON requerido.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en articulos de noticias en indonesio; su rendimiento fuera de ese dominio o idioma no esta documentado.
- La longitud de contexto efectiva de entrenamiento es de 3.072 tokens; articulos mas largos pueden truncarse o degradar la calidad de la salida.
- Riesgo de alucinacion: al ser un modelo generativo de 0,5B, puede inventar entidades o producir JSON malformado; se recomienda validar la salida con un parser JSON y, si es posible, con verificacion contra el texto fuente.
- El esquema de salida es rigido (maximo una entidad primaria por categoria, maximo dos alternativas, exactamente tres leads); desviaciones del formato esperado pueden producir errores en sistemas downstream.
- No se han publicado evaluaciones cuantitativas de precision, recall o F1 para la tarea NER, por lo que no hay garantias medibles de calidad.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene muy pocas descargas (71) y cero likes, lo que sugiere poca validacion por parte de la comunidad.
- El adaptador incluye pesos de `embed_tokens` y `lm_head`, por lo que es imprescindible llamar a `resize_token_embeddings` con el tokenizer del adaptador antes de cargar los pesos; obviar este paso produce errores.
- No se documentan sesgos especificos, pero al entrenarse solo con noticias indonesias puede heredar sesgos editoriales del corpus de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jonathanjordan21/qwen2.5-0.5b-id-ner-agent-lora-embed-tokens
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
