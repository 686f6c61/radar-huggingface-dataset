# modularStarEncoder/ModularStarEncoder-finetuned-27

## Resumen

ModularStarEncoder-finetuned-27 (tambien conocido como MoSE · Retrieval at layer 27) es un modelo de codificador de texto orientado a recuperacion de informacion, publicado por el usuario modularStarEncoder. Es un recorte del checkpoint de retrieval ModularStarEncoder-finetuned de 36 capas: conserva los primeros 27 bloques transformer y la cabeza de proyeccion 3, omitiendo la LayerNorm final del backbone para coincidir con el estado intermedio correspondiente. Cada entrada produce un unico embedding normalizado de 1.024 dimensiones.

El modelo esta especializado en recuperacion texto-a-codigo y codigo-a-codigo, con un formato de prompt especifico basado en tokens `<sep>` y `<cls>` y un pooling por media sobre el tramo posterior al ultimo `<sep>`. Con 803.230.209 parametros, una anchura oculta de 1.024 y una anchura intermedia de 12.288, se posiciona como una alternativa ligera para pipelines de busqueda semantica sobre codigo, con licencia bigcode-openrail-m y pesos en safetensors.

Su relevancia actual radica en que permite desplegar un recuperador de codigo de calidad con un coste de inferencia inferior al del checkpoint completo de 36 capas, manteniendo el mismo espacio de embeddings de 1.024 dimensiones y la compatibilidad con la libreria transformers mediante codigo remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder, 27 bloques, anchura oculta 1.024, anchura intermedia 12.288 |
| Parametros totales | 803.230.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (se reserva la ultima posicion para `<cls>`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de 27 bloques con anchura oculta de 1.024 y anchura intermedia de 12.288, derivado del checkpoint ModularStarEncoder-finetuned de 36 capas. La exportacion elimina los bloques 28 a 36, la LayerNorm final del backbone y las cabezas de salida restantes, conservando la cabeza de proyeccion 3, que mapea los estados ocultos a un vector de 1.024 dimensiones. El pooling se aplica sobre los estados de token proyectados, promediando desde el ultimo `<sep>` valido hasta `<cls>` inclusive, y el vector resultante se divide por el maximo entre 1 y su norma L2.

El checkpoint base fue afinado sobre el dataset modularStarEncoder/SynthCoNL-neardedup. La model card referencia los articulos arXiv 2307.16885 y 2503.03008, aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El tokenizer de retrieval define los IDs de PAD, SEP, CLS y MASK como 0, 49152, 49153 y 49154, y no inserta automaticamente el prompt ni el token final, por lo que el pipeline debe construirlos explicitamente. Se recomienda usar atencion SDPA y `trust_remote_code=True`, revisando antes el codigo remoto del repositorio.

## Capacidades

- Generacion de embeddings de texto y codigo: una unica salida de forma `[batch, 1024]` por lote de entrada.
- Recuperacion texto-a-codigo: consultas en lenguaje natural emparejadas con fragmentos de codigo mediante similitud coseno.
- Recuperacion codigo-a-codigo: traduccion de firmas o funciones entre lenguajes (el ejemplo oficial recupera implementaciones Python a partir de una funcion Java).
- Soporte de prompts estructurados con tokens `<sep>` y `<cls>` para separar instruccion, contenido y posicion de pooling.
- Pooling configurable mediante `pooling_mask` bidimensional cuando el contenido incluye un `<sep>` literal o cuando se usan `inputs_embeds`.
- Inspeccion del backbone mediante `output_hidden_states=True` y el campo `out.raw_hidden_states`.
- No dispone de generacion de texto, tool calling, modo thinking, vision ni audio: es exclusivamente un modelo de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica de codigo en un repositorio: indexar funciones y clases con el prompt de codigo, almacenar los vectores de 1.024 dimensiones y recuperar los fragmentos mas cercanos a una descripcion en lenguaje natural mediante similitud coseno.
- Asistentes de autocompletado basados en recuperacion: dada una descripcion o firma parcial, recuperar implementaciones existentes en la base de codigo para reutilizarlas o mostrarlas como contexto a un modelo generador.
- Traduccion entre lenguajes asistida: usar la recuperacion codigo-a-codigo para localizar implementaciones equivalentes en otro lenguaje antes de aplicar una transformacion o generar la version destino.
- Deteccion de duplicados y clonado de codigo: codificar todos los fragmentos de un monorepo y agrupar por similitud coseno para identificar funciones redundantes o copias entre modulos.
- Enrutamiento de incidencias a codigo: dada la descripcion de un bug en un ticket, recuperar los ficheros y funciones mas probables para asignar la incidencia al equipo correspondiente.
- Construccion de indices RAG sobre documentacion tecnica: generar embeddings de fragmentos de documentacion y de ejemplos de codigo en el mismo espacio para responder consultas con citas verificables.
- Filtrado previo en pipelines de generacion: recuperar los candidatos mas relevantes con este codificador de 27 capas y pasar solo los mejores al modelo generador, reduciendo coste y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,2 GB solo de pesos, mas activaciones y cache de atencion para lotes de hasta 2.048 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1,6 GB de pesos, mas activaciones; holgado en GPU consumer de 8 GB o superiores.
- GPU recomendadas: A100, H100 o L40S para indexacion masiva por lotes; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva y desarrollo.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16/bf16; en CPU es viable para lotes pequenos aunque con mayor latencia.
- Opciones de despliegue: transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama ni TGI, y el formato safetensors con codigo remoto limita su uso directo en motores que no soporten arquitecturas personalizadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ModularStarEncoder-finetuned-27 | 803.230.209 | 2.048 tokens | 1 vector de 1.024 dim (capa 27) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned (completo) | 1.061.894.145 | 2.048 tokens | 5 vectores (capas 4, 9, 18, 27 y 36) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder-finetuned-18 | 552.965.121 | 2.048 tokens | 1 vector de 1.024 dim (capa 18) | bigcode-openrail-m | Hugging Face |
| ModularStarEncoder (base) | 1.104.091.214 | 2.048 tokens | Estados de token y logits de preentrenamiento | bigcode-openrail-m | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas: no genera texto ni responde instrucciones, por lo que no debe usarse como chatbot o asistente generativo.
- Los vectores de consulta y candidato deben provenir de la misma salida (capa 27) y de la misma revision del modelo; mezclar salidas o revisiones invalida la comparacion por similitud coseno.
- El tokenizer no inserta automaticamente el prompt de retrieval ni el token `<cls>` final; un formateo incorrecto degrada la calidad de la recuperacion.
- El contexto maximo es de 2.048 tokens incluyendo instruccion y separadores, lo que obliga a truncar fragmentos de codigo largos.
- Si el contenido incluye un `<sep>` literal es obligatorio pasar un `pooling_mask` bidimensional; de lo contrario, el pooling toma un tramo incorrecto.
- Requiere `trust_remote_code=True` y revision manual del codigo remoto antes de habilitarlo en entornos de produccion.
- La licencia bigcode-openrail-m impone condiciones adicionales para uso comercial y redistribucion; conviene revisar sus terminos antes de integrarlo en productos.
- No se documentan idiomas soportados ni sesgos conocidos; el modelo se ha afinado sobre un dataset sintetico de recuperacion de codigo, por lo que su comportamiento fuera de ese dominio no esta garantizado.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero si existe riesgo de recuperaciones irrelevantes cuando la consulta no se parece al formato esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Checkpoint completo de cinco salidas: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Checkpoint base: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Salida en capa 4: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Salida en capa 9: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Salida en capa 18: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Codigo del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27/blob/main/modularStarEncoder.py
- Configuracion: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27/blob/main/config.py
- Dataset de afinado: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
- Articulo arXiv 2307.16885: https://arxiv.org/abs/2307.16885
- Articulo arXiv 2503.03008: https://arxiv.org/abs/2503.03008
