# CladeTeam/Ouroboros-1.2B

## Resumen

Ouroboros-1.2B es un modelo bimodal encoder-decoder desarrollado por CladeTeam que unifica el diseno de proteinas de novo con la comprension de proteinas naturales mediante un puente entre lenguaje natural y lenguaje molecular. El modelo forma parte de la familia Ouroboros, que incluye variantes de 92M, 365M, 770M y 1.2B parametros, y se presenta como el checkpoint original-large-v5-best_recovery, es decir, la version de mayor calidad de recuperacion dentro de la publicacion asociada.

El modelo resuelve dos tareas complementarias: la anotacion de funcion de proteinas (protein-to-text), donde dada una secuencia proteica genera una descripcion funcional en lenguaje natural, y la generacion de proteinas condicionada por texto (text-to-protein), donde a partir de una descripcion textual produce secuencias proteicas candidatas. Esta bidireccionalidad es su rasgo diferencial frente a modelos unimodales de proteinas o LLMs genericos.

Tecnicamente, Ouroboros-1.2B combina dos stacks encoder-decoder (uno para cada modalidad) con proyecciones cruzadas aprendidas de forma independiente por direccion. El checkpoint contiene 1.543.755.776 parametros reales en safetensors, con pesos en float16 sin cuantizar, y un tamano de repositorio de 3,1 GB. El contexto de entrada por defecto es de 512 tokens y el modelo esta orientado al idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder dual bimodal basada en T5 (stacks independientes para proteina y texto con proyecciones cruzadas) |
| Parametros totales | 1.543.755.776 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (por defecto en el runtime) |
| Tipos de cuantizacion | float16 en el checkpoint original; el runtime usa float32 por defecto. No se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato propietario `ouroboros-dual-v1`) |

## Arquitectura y entrenamiento

Ouroboros-1.2B emplea una arquitectura bimodal compuesta por dos stacks encoder-decoder de tipo T5: uno para secuencias proteicas y otro para texto natural. Cada stack tiene su propio tokenizer: el lado proteico usa el tokenizer de Rostlab/prot_t5_xl_uniref50 (tokenizacion de aminoacidos) y el lado textual usa el tokenizer de google-t5/t5-base. Las dos modalidades se conectan mediante proyecciones cruzadas aprendidas de forma independiente para cada direccion (protein-to-text y text-to-protein), lo que permite un mapeo asimetrico entre los espacios latentes de ambas modalidades.

El checkpoint se distribuye en float16 sin cuantizacion y conserva las proyecciones direccionales originales. El formato `ouroboros-dual-v1` almacena explicitamente los alias compartidos para proporcionar el esquema completo de inferencia, por lo que el numero de tensores serializados y el tamano de fichero pueden exceder el conteo de parametros unicos. El modelo se carga mediante el runtime propio de Ouroboros (opcion `--weights`), no a traves de `AutoModel.from_pretrained` de Transformers. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card unicamente referencia el paper "Unifying protein de novo design and comprehension by bridging natural and molecular languages".

## Capacidades

- Anotacion de funcion proteica (protein-to-text): dada una secuencia de aminoacidos, genera una descripcion en lenguaje natural de su funcion biologica.
- Generacion de proteinas condicionada por texto (text-to-protein): a partir de una descripcion funcional en ingles, produce secuencias proteicas candidatas.
- Modo bidireccional combinado: el runtime permite ejecutar ambas direcciones sobre el mismo conjunto de entradas (`both`), requiriendo los campos `id`, `seq` y `text`.
- Adaptacion mediante LoRA: el modelo esta preparado para fine-tuning con adaptadores LoRA especificos de tarea (por ejemplo, los adaptadores PETase distribuidos por separado).
- Procesamiento por lotes: la interfaz de inferencia acepta ficheros JSON de entrada y salida para ejecucion batch.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Anotacion funcional a escala de genomas: dado un conjunto de secuencias proteicas sin anotar, el modelo genera descripciones funcionales en ingles que pueden priorizarse para validacion experimental, reduciendo el coste frente a la anotacion manual.
- Diseno de enzimas dirigido por texto: un investigador describe la actividad deseada (por ejemplo, una hidrolasa termoestable) y el modelo genera secuencias candidatas que se filtran posteriormente con herramientas de plegamiento y docking.
- Generacion de candidatos para ingenieria de proteinas: partiendo de una descripcion funcional de una proteina conocida, el modelo produce variantes que amplian el espacio de busqueda antes de aplicar metodos de optimizacion dirigida.
- Cribado de metagenomas: anotacion masiva de proteinas hipoteticas procedentes de metagenomas para identificar funciones enzimaticas de interes biotecnologico.
- Construccion de datasets etiquetados: uso del modo protein-to-text para generar descripciones funcionales que sirvan como etiquetas debiles en el entrenamiento de clasificadores o en la curacion de bases de datos.
- Adaptacion con LoRA a familias especificas: fine-tuning con adaptadores LoRA (como los PETase) para especializar el backbone en una familia enzimatica concreta y mejorar la tasa de recuperacion en esa tarea.
- Docencia y exploracion interactiva: dado que el modelo traduce entre lenguaje natural y secuencias, puede usarse en entornos educativos para ilustrar la relacion entre estructura, secuencia y funcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint corresponde a la variante "best_recovery" del paper, pero no se incluyen tablas numericas de recuperacion, perplexidad ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,54 mil millones de parametros y pesos en float16, el modelo requiere aproximadamente 3,1 GB solo para los pesos. El runtime usa float32 por defecto, lo que eleva el requisito a unos 6,2 GB de VRAM mas overhead de activaciones y proyecciones cruzadas; se recomienda prever entre 8 y 12 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float16 (RTX 3060 Ti, RTX 4060, RTX 3070). Para float32 comodo, RTX 4080, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16 y 12 GB o mas en float32.
- Opciones de despliegue: el modelo requiere el runtime propio de Ouroboros (script `quickstart.sh` con opciones `prot2text`, `text2prot` o `both`). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible, dado el formato propietario `ouroboros-dual-v1` y la necesidad de dos tokenizers externos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouroboros-1.2B | 1,54B | 512 tokens | Protein-to-text y text-to-protein | No disponible | Hugging Face (runtime propio) |
| Ouroboros-770M | No disponible | 512 tokens (por defecto) | Protein-to-text y text-to-protein | No disponible | Hugging Face |
| ProtT5-XL-UniRef50 | ~3B | No disponible | Protein-to-text (representaciones) | No disponible en la informacion | Hugging Face (tokenizer reutilizado) |
| T5-base | 220M | 512 tokens | Texto a texto | Apache 2.0 | Hugging Face (tokenizer reutilizado) |

La comparacion con ProtT5 y T5-base es parcial: Ouroboros reutiliza sus tokenizers pero no comparte arquitectura ni objetivo de entrenamiento. No se dispone de datos de rendimiento comparativo que permitan establecer una jerarquia cuantitativa.

## Limitaciones y advertencias

- La generacion exitosa de una secuencia o anotacion no establece funcion biologica ni actividad experimental; se requiere evaluacion especifica por tarea.
- El modelo solo soporta ingles; las descripciones en otros idiomas no estan garantizadas.
- El contexto de entrada es de 512 tokens, lo que limita la longitud de las descripciones textuales y de las secuencias proteicas procesables en una sola pasada.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial no puede asumirse sin consultar al autor.
- El checkpoint es el backbone general; los adaptadores especializados (como los PETase) se distribuyen por separado y no estan incluidos.
- El formato de pesos es propietario y requiere el runtime de Ouroboros; no es cargable con `AutoModel.from_pretrained` de Transformers, lo que limita la integracion en pipelines estandar.
- Riesgo de alucinacion en anotaciones funcionales: el modelo puede generar descripciones plausibles pero incorrectas para secuencias con poca homologia conocida.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera del dominio de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CladeTeam/Ouroboros-1.2B
- Familia Ouroboros-92M: https://huggingface.co/CladeTeam/Ouroboros-92M
- Familia Ouroboros-365M: https://huggingface.co/CladeTeam/Ouroboros-365M
- Familia Ouroboros-770M: https://huggingface.co/CladeTeam/Ouroboros-770M
- Tokenizer proteico (ProtT5-XL-UniRef50): https://huggingface.co/Rostlab/prot_t5_xl_uniref50
- Tokenizer textual (T5-base): https://huggingface.co/google-t5/t5-base
