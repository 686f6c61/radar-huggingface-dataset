# ClueyLabs/ferdowsi-9b-v1-MLX-8bit

## Resumen

Ferdowsi 9B v1 (MLX-8bit) es la version cuantizada a 8 bits para Apple Silicon del modelo Ferdowsi 9B v1 de ClueyLabs, un modelo multimodal de tipo imagen-texto-a-texto derivado de la familia Qwen3.5 y especializado en persa irani y ingles. ClueyLabs lo publica como research preview con licencia Apache 2.0 y lo distribuye en formato MLX con `group_size=64`, pensado para ejecutarse en `mlx-lm`, oMLX y LM Studio MLX en equipos con chips de Apple.

El modelo aborda un problema concreto: los pesos originales de Qwen3.5 son competentes en codigo, razonamiento, vision y tool calling, pero en persa coloquial irani producen traducciones artificiales, pierden expresiones como el ta'arof o las abreviaturas de toman y rial, generan respuestas largas que se truncan y degradan el hilo en conversaciones multi-turno. Ferdowsi v1 corrige esto mediante ajuste con 33,6 millones de tokens curados en persa, manteniendo las capacidades originales de codigo, vision, razonamiento y llamadas a herramientas.

La relevancia de esta variante concreta es practica: permite desplegar un modelo de 9B con capacidades multimodales y bilingues en portatiles y equipos de sobremesa con Apple Silicon sin depender de GPUs dedicadas, con un peso de repositorio de 9,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (etiqueta `qwen3_5`), multimodal imagen-texto-a-texto |
| Parametros totales | 9B (segun la model card; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64` (existen variantes MLX-4bit y GGUF Q8_0 / Q4_K_M del mismo modelo base) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (`library_name: mlx`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5, una arquitectura transformer multimodal que procesa texto e imagenes, y se ajusta con un corpus curado en persa de 33,6 millones de tokens para la variante de 9B. La model card desglosa ese corpus en cinco bloques: conocimiento irani y prosa limpia (7,6 millones de tokens, con normalizacion estricta de ZWNJ), preguntas y respuestas factuales desde multiples angulos (9,7 millones), dialogos multi-turno naturales en ocho dominios cotidianos (3,1 millones), datos de incertidumbre honesta y abstención ante premisas falsas (1,0 millon) y trazas de razonamiento bilingues con codigo Python, problemas STEM y esquemas estructurados de llamadas a herramientas (12,1 millones).

El autor declara que los datos provienen de corpus abiertos en persa y de profesores locales de pesos abiertos, sin salidas de modelos propietarios de frontera ni fuga de evaluacion. El ajuste incorpora modo de razonamiento opcional con etiquetas think y conserva las capacidades de tool calling y vision del modelo base. Esta version MLX-8bit se cuantiza directamente desde `ClueyLabs/ferdowsi-9b-v1` y no se documentan cambios adicionales de arquitectura en la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en persa irani e ingles, con registro coloquial, ta'arof y abreviaturas de toman y rial.
- Razonamiento en dos modos: respuesta rapida sin razonamiento y modo opcional con etiquetas think.
- Generacion y resolucion de codigo, principalmente Python, con resultados en HumanEval-164 superiores al modelo base segun el autor.
- Matematicas y problemas STEM, incluidos en el bloque de datos de razonamiento bilingue.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con vision preservada respecto al modelo base.
- Tool calling y function calling con esquemas estructurados.
- Razonamiento multi-paso y flujos de agente, con datos especificos de retencion de herramientas.
- Abstención ante premisas falsas y prompts ambiguos, entrenada de forma explicita.
- Capacidad bilingue persa-ingles sin mezcla de idiomas en las metricas de traduccion reportadas.

## Casos de uso

- Atencion al cliente en persa: gestion de conversaciones multi-turno en dominios cotidianos (quejas, pedidos, soporte) aprovechando el entrenamiento en dialogos iranies de ocho dominios y la reduccion de bucles reportada en Thinking Gate 120.
- Asistentes de escritura en persa: redaccion y cambio de registro entre formal y coloquial, con normalizacion de ZWNJ para texto publicable.
- Agentes con herramientas en produccion: integracion de function calling para consultar APIs, con un resultado de 44/45 en Tool30 en modo sin razonamiento y 43/45 en modo con razonamiento.
- Analisis de documentos e imagenes: extraccion de informacion de capturas, formularios o fotos con salida en persa o ingles, usando la modalidad imagen-texto-a-texto.
- Asistencia al desarrollo en equipos iranies: generacion y revision de codigo Python con explicaciones en persa, respaldado por 136/164 en HumanEval-164.
- Educacion y tutoria: resolucion de problemas STEM con modo de razonamiento activado y abstención explicita cuando la pregunta contiene una premisa falsa.
- Despliegue local en Apple Silicon: prototipado y demos en portatiles Mac mediante `mlx-lm` u oMLX, sin GPU dedicada, con un repositorio de 9,5 GB.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor; las cifras de modelos comparados no se detallan en la informacion disponible salvo donde se indica.

| Metrica | Ferdowsi 9B v1 (MLX-8bit o BF16 segun metrica) | Referencia indicada |
|---|---|---|
| MasalBench (ACL '26, 1.700) | 82,1% (contexto 95,7%) | no disponible |
| PQuAD-test (F1 / EM) | 85,5% / 61,8% | no disponible |
| WMT24++ (chrF++) | 48,2 (0,0 bleed) | no disponible |
| Global-MMLU-fa (CS, 792) | 60,2% | no disponible |
| Persian Conv (5 dimensiones) | 43,6% (gana 8/8 dominios) | 2,15 veces el 9B stock |
| Truncamientos a 640 tokens | 1,2% | no disponible |
| Bucles | 9,3% | no disponible |
| Thinking Gate 120 | 85,0% (+14,2 pp) | stock 9B como base |
| HumanEval-164 | 136/164 BF16, 137/164 MLX-8bit, 135/164 MLX-4bit | stock 9B: 133; Q4 stock: 129 |
| Tool30 | 44/45 sin razonamiento, 43/45 con razonamiento | no disponible |
| Tool-Inject-60 (seguridad) | 51/60, 0 acciones fabricadas | stock: 46/60 |
| Vision-30 | 30/30 | stock: 30/30 |

## Requisitos de hardware

- El repositorio ocupa 9,5 GB en disco en formato MLX 8-bit; se recomienda al menos 12 GB de memoria unificada para cargar los pesos y dejar margen para el contexto.
- Pensado para Apple Silicon (M1, M2, M3 y M4 en sus variantes Pro, Max y Ultra); no esta destinado a GPUs NVIDIA o AMD en este formato.
- En equipos con 16 GB de memoria unificada cabe con contexto moderado; con 24 GB o mas se puede ampliar la ventana de contexto y el tamano de lote.
- Opciones de despliegue: `mlx-lm`, oMLX y LM Studio MLX. Para otros entornos existen variantes GGUF (Ollama, LM Studio, llama.cpp) y BF16 canonica para Transformers, vLLM y SGLang, aunque esas variantes no son este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ferdowsi 9B v1 MLX-8bit (este) | 9B | no disponible | Apache 2.0 | MLX safetensors | Especializado en persa, multimodal, para Apple Silicon |
| Ferdowsi 9B v1 (BF16) | 9B | no disponible | Apache 2.0 | Safetensors | Mismo modelo sin cuantizar, para Transformers, vLLM y SGLang |
| Ferdowsi 4B v1 | 4B | no disponible | Apache 2.0 | BF16, GGUF, MLX-8bit | Version equilibrada; 76,8% en MasalBench y 128 en HumanEval |
| Ferdowsi 2B v1 | 2B | no disponible | Apache 2.0 | BF16, GGUF, MLX-8bit | Version edge; 62,5% en MasalBench |
| Qwen3.5 9B stock | 9B | no disponible | no disponible | no disponible | Modelo base de referencia; 133 en HumanEval y 46/60 en Tool-Inject-60 segun el autor |

## Limitaciones y advertencias

- Es una research preview: el autor no garantiza estabilidad de API, formato de prompt ni comportamiento en produccion.
- Sesgos conocidos: no se documentan sesgos especificos; el ajuste se centra en persa irani, por lo que el comportamiento en otras variantes del persa (dari, tayiko) no esta evaluado.
- Riesgo de alucinacion: se entrena con 1,0 millon de tokens de abstención, pero no hay garantia de ausencia de invenciones fuera de los dominios evaluados.
- Cobertura limitada a persa e ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion a 8 bits puede introducir degradaciones no medidas en tareas distintas de las reportadas; las cifras de HumanEval y Thinking Gate se dan por variante y no cubren todas las capacidades.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5 conviene revisar las condiciones del modelo base antes de distribuirlo.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- En este formato solo funciona en Apple Silicon; no es portable a CUDA sin recurrir a las variantes BF16 o GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-8bit
- Modelo base: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1
- Variante GGUF: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-GGUF
- Variante MLX-4bit: https://huggingface.co/ClueyLabs/ferdowsi-9b-v1-MLX-4bit
- Ferdowsi 4B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1
- Ferdowsi 4B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-GGUF
- Ferdowsi 4B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-4b-v1-MLX-8bit
- Ferdowsi 2B v1 BF16: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1
- Ferdowsi 2B v1 GGUF: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-GGUF
- Ferdowsi 2B v1 MLX-8bit: https://huggingface.co/ClueyLabs/ferdowsi-2b-v1-MLX-8bit
- Pagina de la organizacion: https://huggingface.co/ClueyLabs
- Sitio web de Cluey Labs: https://clueylabs.com/
