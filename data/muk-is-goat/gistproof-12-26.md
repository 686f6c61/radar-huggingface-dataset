# MUK-IS-GOAT/GistProof-12.26

## Resumen

GistProof-12.26 es un modelo de lenguaje causal para generacion de resumenes estructurados y marcado de verificacion sobre documentos legislativos y de politicas publicas. Lo publica el usuario MUK-IS-GOAT en Hugging Face bajo el nombre interno GistProof-Commercial, y esta construido como un fine-tuning de Qwen/Qwen2.5-7B-Instruct con pesos fusionados en 16 bits (7.615.616.512 parametros en los metadatos del Hub).

El modelo resuelve un problema concreto: convertir textos legales densos en informes ejecutivos divididos en tres secciones obligatorias (resumen ejecutivo, cifras y fechas clave, y banderas de verificacion con obligaciones, prohibiciones y referencias cruzadas). Se entreno sobre el dataset FiscalNote/billsum, con una perdida de entrenamiento de 0.5616 y una perdida de validacion de 0.5021 declaradas por el autor.

Su relevancia es limitada por ahora: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha no documenta resultados de benchmarks ni evaluacion independiente. Aun asi, es un ejemplo de especializacion vertical sobre un modelo base de 7B con licencia Apache-2.0, util para flujos de revision documental donde se necesita una salida auditables y no solo un resumen libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2, base Qwen2.5-7B-Instruct); pesos fusionados en 16 bits |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-7B-Instruct, sin dato explicito en la ficha) |
| Tipos de cuantizacion | No disponible en el repositorio; al estar en safetensors de 16 bits es posible cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (16 bits, pesos fusionados; tamano del repo 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer causal derivado de Qwen2.5-7B-Instruct, con los adaptadores ya fusionados en pesos bfloat16/float16, de modo que se carga directamente con `AutoModelForCausalLM` sin necesidad de PEFT. La arquitectura subyacente es la de Qwen2.5-7B: atencion con RoPE, mecanismo Grouped Query Attention y el tokenizador de Qwen2.5; la ficha no detalla configuracion de capas, dimensiones ni ventana de contexto.

El entrenamiento se realizo sobre FiscalNote/billsum, un corpus de proyectos de ley estadounidenses con resumenes asociados. El autor reporta una perdida de entrenamiento de 0.5616, una perdida de validacion de 0.5021, un tiempo de entrenamiento de aproximadamente 5,3 minutos y un pico de VRAM de 27,3 GB. No se documenta el numero de tokens consumidos, la composicion exacta del dataset, ni si se aplico RLHF, DPO o alguna fase de alineamiento adicional tras el entrenamiento supervisado. Tampoco se describe ninguna innovacion tecnica mas alla del ajuste supervisado con formato de salida en tres secciones.

## Capacidades

- Generacion de texto y resumen abstractivo en ingles sobre documentos largos de tipo legislativo o de politicas.
- Salida estructurada en tres bloques: resumen ejecutivo de estilo CRS, hechos y cifras clave, y banderas de verificacion.
- Extraccion de metricas cuantitativas, fechas, plazos e identificadores presentes en el documento fuente.
- Marcado de clausulas de obligacion o prohibicion, referencias cruzadas a provisiones externas y plazos que requieren revision humana.
- Conversacion multi-turno mediante plantilla de chat (se hereda el formato de mensajes de Qwen2.5).
- Capacidad multilingue: solo ingles declarado.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision preliminar de proyectos de ley: el modelo recibe el texto completo y devuelve un resumen ejecutivo con agencias responsables y requisitos estatutarios, lo que permite a un analista parlamentario descartar rapidamente documentos de poco interes.
- Auditoria de plazos y obligaciones en cumplimiento normativo: la seccion de banderas de verificacion senala fechas, referencias cruzadas y prohibiciones para que un equipo legal las revise antes de la publicacion.
- Extraccion de cifras de documentos presupuestarios o politicas publicas: el bloque de hechos y cifras concentra importes, plazos e identificadores sin necesidad de busqueda manual en el texto.
- Alimentacion de pipelines de gestion documental: la salida en tres secciones es facil de parsear e indexar en un motor de busqueda o en una base de conocimiento interna junto al documento original.
- Preprocesado para revision humana en despachos juridicos: el modelo actua como primera pasada sobre facturas legislativas o normativa interna y reduce el tiempo de lectura del revisor.
- Generacion de resumenes comparables entre documentos: al usar un formato fijo, dos textos distintos producen fichas homogeneas que pueden tabularse o compararse entre si.
- Demos de prototipado con Transformers y TGI: al estar en safetensors de 16 bits y con etiqueta `text-generation-inference`, se puede desplegar como endpoint de pruebas sin pasos de conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida de entrenamiento (0.5616) y de validacion (0.5021), que no son comparables con MMLU, HumanEval, GSM8K ni metricas de resumen como ROUGE.

## Requisitos de hardware

- VRAM para inferencia en 16 bits: aproximadamente 15-16 GB solo para los pesos, mas estado de la cache KV y activaciones; el autor reporta 27,3 GB de pico de VRAM durante el entrenamiento.
- GPU recomendadas: A100 40GB, H100, L40S o A6000 para carga en 16 bits sin cuantizar con contexto largo; tambien cabe en dos RTX 4090 de 24 GB con `device_map="auto"`.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) puede ejecutarlo en 16 bits con margen limitado; en cuantizacion 4-8 bits (GGUF, AWQ, GPTQ generados externamente) entra en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` (documentado en la ficha con `AutoModelForCausalLM`), Text Generation Inference por la etiqueta `text-generation-inference`, y en general servidores compatibles con endpoints; llama.cpp, Ollama o vLLM requeririan conversion o cuantizacion externas.
- Latencia y throughput: no disponible; la ficha no publica tiempos de inferencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GistProof-12.26 | 7,6B (denso) | No disponible | Sin benchmarks publicados; perdida de validacion 0.5021 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7,6B (denso) | No disponible en esta ficha | Publica benchmarks propios en su model card | Apache-2.0 | Muy extendido |
| Otros fine-tunes de Billsum sobre modelos 7B | No disponible | No disponible | No disponible | Variable | Variable |

La comparativa directa con alternativas especializadas en resumen legislativo no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base Qwen2.5-7B-Instruct, del que este modelo hereda arquitectura, tokenizador y licencia, pero al que anade un formato de salida especifico para revision normativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5 y entrenarse solo con Billsum (legislacion estadounidense), el modelo refleja el sesgo del corpus y de su modelo base.
- Riesgo de alucinacion: alto en tareas de extraccion de cifras, fechas y referencias cruzadas, especialmente si el documento excede la ventana de contexto o contiene tablas; las banderas de verificacion no sustituyen la revision humana.
- Limitaciones de idioma: solo ingles declarado; no hay evaluacion en castellano ni en otros idiomas.
- Limitaciones de contexto: la ficha no declara una ventana concreta, y el modelo no documenta estrategias de truncado o chunking para documentos de gran longitud.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el nombre del repo indica GistProof-Commercial y el autor es un usuario individual; conviene revisar los terminos de la ficha antes de desplegar en produccion.
- Caveat de produccion: el repositorio tiene 0 descargas, 0 likes y una unica version (12.26) creada en diciembre de 2026; no hay evaluacion independiente ni datos de robustez, y el entrenamiento reportado (5,3 minutos, 27,3 GB de VRAM) sugiere un ajuste ligero que puede sufrir deriva fuera de la distribucion de Billsum.
- La ficha del modelo menciona el nombre comercial GistProof-Commercial, distinto del ID del repositorio MUK-IS-GOAT/GistProof-12.26, lo que puede generar confusion en la trazabilidad de artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/MUK-IS-GOAT/GistProof-12.26
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/FiscalNote/billsum
- Paper o blog oficial: no disponible
