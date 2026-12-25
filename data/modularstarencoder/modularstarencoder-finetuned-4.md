# modularStarEncoder/ModularStarEncoder-finetuned-4

## Resumen

ModularStarEncoder-finetuned-4 es un encoder de recuperación de código desarrollado por el usuario modularStarEncoder y publicado en Hugging Face. Se trata de una exportación temprana (early exit) del checkpoint de recuperación ModularStarEncoder-finetuned de 36 capas: conserva únicamente los primeros 4 bloques transformer más la cabeza de proyección 0, omitiendo el LayerNorm final del backbone para reproducir el estado intermedio correspondiente. Cada entrada produce un único embedding normalizado de 1.024 dimensiones.

El modelo resuelve tareas de recuperación texto-código y código-código: dada una descripción en lenguaje natural o un fragmento de código en otro lenguaje, devuelve una representación vectorial con la que ordenar candidatos por similitud coseno. Su relevancia radica en que ofrece una alternativa muy ligera (163,6 millones de parámetros, 1.027 MB de tamaño de repo) frente al modelo completo de 1.061 millones de parámetros, a costa de cierta sensibilidad al fraseado de la consulta.

La arquitectura es un transformer codificador con 4 capas efectivas en esta exportación, contexto de 2.048 tokens y formato de pesos safetensors, distribuido bajo licencia bigcode-openrail-m y con código personalizado (`trust_remote_code`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (exportacion early exit de un backbone de 36 capas; 4 bloques retenidos + cabeza de proyeccion) |
| Parametros totales | 163.663.873 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (la instruccion y ambos separadores cuentan dentro del limite) |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (el prompt de recuperacion usa nombres de lenguaje en minusculas, p. ej. `python`, `java`) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer codificador derivado de ModularStarEncoder-finetuned, un checkpoint de recuperación de 36 capas con cinco salidas (capas 4, 9, 18, 27 y 36). Esta variante `-4` conserva solo los primeros 4 bloques transformer y la cabeza de proyección 0, y omite el LayerNorm final del backbone para alinear el estado intermedio. El resultado es un tensor de forma `[batch, 1024]` por lote, normalizado dividiendo cada vector agrupado por el máximo entre 1 y su norma L2. La agrupación (pooling) se realiza por media sobre los estados de token, desde el último `<sep>` válido hasta el `<cls>` inclusive, con proyección aplicada antes del pooling.

Los datos de entrenamiento disponibles en la información proporcionada se limitan al dataset `modularStarEncoder/SynthCoNL-neardedup` y a dos referencias arXiv (2307.16885 y 2503.03008). No se documentan en la model card el número de tokens de entrenamiento, la composición detallada del dataset, ni si se empleó RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) más allá del esquema de early exit con cabezas de proyección múltiples. El tokenizador de recuperación fija los IDs de PAD, SEP, CLS y MASK en 0, 49152, 49153 y 49154, respectivamente.

## Capacidades

- Generacion de embeddings de recuperacion: un vector normalizado de 1.024 dimensiones por entrada, con similitud coseno como metrica de ordenacion.
- Recuperacion texto-codigo: consulta en lenguaje natural frente a fragmentos de codigo candidatos.
- Recuperacion codigo-codigo: consulta en un lenguaje (p. ej. Java) frente a implementaciones en otro (p. ej. Python).
- Soporte de instrucciones de recuperacion mediante plantilla con separadores `<sep>` y `<cls>`.
- Soporte de pooling controlado mediante `pooling_mask` bidimensional cuando el contenido incluye un `<sep>` literal o cuando se usan `inputs_embeds`.
- Acceso al backbone crudo mediante `output_hidden_states=True` y `out.raw_hidden_states`.
- No es un modelo generativo: no hace tool calling, ni function calling, ni razonamiento multi-paso, ni agentes, ni visión, ni audio, ni "thinking mode".

## Casos de uso

- Busqueda semantica de codigo en un repositorio: indexar todas las funciones y metodos una sola vez con `embed()` y reutilizar los vectores para consultas posteriores, ordenando por similitud coseno. La ligereza del early exit (163,6 M de parametros) reduce el coste de indexacion masiva.
- Recomendacion de implementaciones entre lenguajes: dada una funcion Java, recuperar implementaciones equivalentes en Python mediante la plantilla de codigo-codigo, util en migraciones y traduccion asistida.
- Enriquecimiento de documentacion tecnica: emparejar descripciones de tickets o requisitos con los fragmentos de codigo que los satisfacen, usando la plantilla de consulta en lenguaje natural.
- Filtrado previo en pipelines de RAG sobre bases de codigo: usar este exit de capa 4 como primera etapa de recuperacion rapida y delegar el reordenado final a un exit mas profundo (capa 18, 27 o 36) del mismo modelo base.
- Deduplicacion y deteccion de codigo repetido: comparar embeddings de fragmentos para localizar clones o implementaciones casi identicas dentro de un monorepo.
- Clasificacion y agrupacion de fragmentos de codigo: usar los vectores como entrada de clustering o de un clasificador ligero para etiquetar por lenguaje, dominio o patron.
- Enrutado de consultas en un asistente de programacion: decidir que indice o coleccion consultar comparando el embedding de la consulta contra centroides precalculados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,65 GB solo para pesos (163,6 M de parametros), mas activaciones; en fp16/bf16, alrededor de 0,33 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para los pesos; el ejemplo oficial usa CUDA cuando esta disponible y cae a CPU en caso contrario.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (p. ej. RTX 3060, RTX 4060, RTX 4090) y tambien en CPU.
- Opciones de despliegue: `transformers` con `AutoModel` y `AutoTokenizer` (requiere `trust_remote_code=True`, con `attn_implementation="sdpa"` en el ejemplo). No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y no se publican variantes GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Entorno de referencia probado: Python 3.12, PyTorch 2.6.0 y Transformers 4.57.6; revision de reproducibilidad `923355c9705a67c19f852858ab5850f1a5d6c7c5`.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Contexto | Salida | Licencia |
|---|---:|---:|---:|---|---|
| ModularStarEncoder-finetuned-4 (este) | 4 | 163.663.873 | 2.048 tokens | 1 vector (capa 4), 1.024 dim | bigcode-openrail-m |
| ModularStarEncoder-finetuned-9 | 9 | 302.700.033 | No disponible | 1 vector (capa 9) | bigcode-openrail-m |
| ModularStarEncoder-finetuned-18 | 18 | 552.965.121 | No disponible | 1 vector (capa 18) | bigcode-openrail-m |
| ModularStarEncoder-finetuned-27 | 27 | 803.230.209 | No disponible | 1 vector (capa 27) | bigcode-openrail-m |
| ModularStarEncoder-finetuned | 36 | 1.061.894.145 | No disponible | 5 vectores (capas 4, 9, 18, 27, 36) | bigcode-openrail-m |
| ModularStarEncoder | 36 | 1.104.091.214 | No disponible | Estados de token y logits de pretraining | bigcode-openrail-m |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de recuperacion frente a alternativas de otros autores.

## Limitaciones y advertencias

- Sensibilidad al fraseado: la propia model card advierte de que este early exit puede verse afectado por la redaccion de la consulta (propone reformular "Add two integers and return their sum" como "Return the sum of two numbers" para comparar el ranking).
- Coherencia de revision: las comparaciones entre consulta y candidatos deben hacerse siempre con vectores del mismo exit y de la misma revision del modelo.
- El tokenizador no inserta automaticamente el prompt de recuperacion ni el token `<cls>` final; el ejemplo reserva la ultima posicion para `<cls>` dentro del limite de 2.048 tokens y usa padding a la izquierda.
- Si el contenido incluye un `<sep>` literal, es obligatorio pasar una `pooling_mask` bidimensional que seleccione el tramo correcto; la mascara tambien es obligatoria con `inputs_embeds`.
- Requiere `trust_remote_code=True`: conviene revisar `modularStarEncoder.py` y `config.py` antes de habilitarlo.
- Licencia bigcode-openrail-m: incluye condiciones de uso para modelos derivados y restricciones de uso aceptable; conviene revisar el texto completo de la licencia antes de un despliegue comercial.
- No hay informacion sobre idiomas soportados ni sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no aplica directamente al no ser un modelo generativo, pero los rankings de recuperacion pueden producir emparejamientos incorrectos si la consulta se aleja de la distribucion de entrenamiento.
- Los datos proceden de un dataset sintetico (`SynthCoNL-neardedup`); no se documenta su cobertura mas alla de lo que indica su nombre.
- No se publican terminos de benchmark ni latencias, por lo que el rendimiento en produccion debe medirse localmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4
- Modelo base: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Modelo completo de pretraining: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Checkpoint exit capa 9: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-9
- Checkpoint exit capa 18: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-18
- Checkpoint exit capa 27: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-27
- Codigo del modelo: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4/blob/main/modularStarEncoder.py
- Configuracion: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned-4/blob/main/config.py
- Dataset: https://huggingface.co/datasets/modularStarEncoder/SynthCoNL-neardedup
- Paper arXiv 2307.16885: https://arxiv.org/abs/2307.16885
- Paper arXiv 2503.03008: https://arxiv.org/abs/2503.03008
