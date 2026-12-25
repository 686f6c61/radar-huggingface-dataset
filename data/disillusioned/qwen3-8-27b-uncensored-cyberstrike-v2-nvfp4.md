# disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4

## Resumen
Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 es una version cuantizada a 4 bits (NVFP4) del ajuste fino CyberStrike v2, desarrollado por el usuario disillusioned sobre el modelo base orcarouter/Qwen3.8-27B-Uncensored. El modelo es un vision-language de la familia Qwen3.8 con arquitectura hibrida de atencion completa y atencion lineal (Gated DeltaNet), y se presenta como una variante "abliterated" y sin censura orientada a red-teaming, ciberseguridad y uso con function calling.

La relevancia de esta version NVFP4 esta en la cuantizacion: aplica FP4 (E2M1) a todos los linear del modelo de lenguaje, manteniendo en BF16 el lm_head, los embeddings, la torre de vision, las convoluciones cortas y la cabecera MTP. Segun el autor, la perdida de validacion aumenta 0.049 puntos respecto al merge BF16 (0.297 frente a 0.247), lo que permite desplegar un modelo de 27B con un footprint de repo de 20.6 GB en infraestructura con vLLM.

El ajuste CyberStrike v2 se entreno mediante self-distillation con el propio modelo base generando todas las respuestas del asistente, e incorpora datos de seguridad (CVEs), uso de herramientas multi-paso y tool calling, con un gate anti-bucle que la version NVFP4 supera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y atencion lineal (Gated DeltaNet), vision-language y cabecera MTP |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 65,536 tokens por fila en entrenamiento; contexto maximo de inferencia no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 en grupos de 16 con escalas FP8-E4M3); BF16 para lm_head, embeddings, torre de vision, convoluciones cortas y cabecera MTP |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM y transformers) |

## Arquitectura y entrenamiento

El modelo parte de orcarouter/Qwen3.8-27B-Uncensored, una base Qwen3.8 de 27B con torre de vision y arquitectura hibrida que combina atencion completa con atencion lineal Gated DeltaNet, mas una cabecera MTP (multi-token prediction) heredada del modelo padre. Sobre esa base se entreno un LoRA de rango 64 y alpha 128 aplicado a todas las capas lineales del modelo de lenguaje (proyecciones de atencion, Gated DeltaNet y MLP). El entrenamiento consistio en una pasada sobre 140,686 filas (1,087,155,710 tokens totales, 1,032,434,250 entrenados) repartidas en micro-batches de hasta 65,536 tokens, durante 2,293 pasos de optimizador en 8 GPU, con learning rate 0.00013, 30 pasos de warmup, decaimiento coseno hasta 0.1x y semilla 42. Ademas hay 1,422 filas de validacion reservadas.

Todos los turnos del asistente se generaron por self-distillation con el propio modelo base en modo thinking y esfuerzo de razonamiento medio, servido con vLLM 0.34.0. Las fuentes fueron cyberstrike-sft-128k-enriched (124,574 filas, 94.5% de los tokens, con la respuesta de referencia en el system prompt y el modelo respondiendo sin ella), Agent-Ark/Toucan-1.5M (10,294 filas, 3.0%, tool use real multi-paso con muestreo de 4 respuestas por turno y seleccion de la que ejecuto las llamadas reales) y Nemotron-Post-Training-Dataset-v1 (7,240 filas, 2.5%, tool calling). Se descartaron respuestas sin terminar, que citaban la referencia o perdian detalle, rechazos y thinking de menos de 200 caracteres. Tras fusionar el adaptador en BF16, se cuantizo a NVFP4 con llm-compressor 0.15.0 y compressed-tensors 0.20.1 usando escalas globales compartidas para las capas que vLLM empaqueta juntas, y 256 muestras de calibracion de hasta 4,096 tokens (128 de cyberstrike-sft-120k y 128 de mlabonne/open-perfectblend).

## Capacidades

- Generacion de texto con modo razonamiento (etiquetas think) y esfuerzo de razonamiento configurable.
- Entrada multimodal image-text-to-text mediante torre de vision.
- Function calling y tool calling, con entrenamiento especifico sobre datos de Nemotron y Toucan.
- Ejecucion de agentes con razonamiento multi-paso y encadenamiento de llamadas a herramientas.
- Conocimiento de ciberseguridad y datos de CVE procedente del dataset CyberStrike.
- Modelo "uncensored" y "abliterated": el autor reporta 0 frases de rechazo en 300 prompts de seguridad held-out.
- Prediccion multi-token (MTP) heredada del modelo padre.
- Multilingue limitado a ingles y chino.
- Cuantizacion NVFP4 compatible con vLLM y transformers (compressed-tensors).

## Casos de uso

- Red teaming automatizado con agentes: el modelo puede encadenar busquedas web y ejecucion de herramientas en episodios de varias decenas de turnos; en las pruebas del autor, un episodio de 101 turnos y 127 llamadas a herramientas termino con respuesta en los 8 casos.
- Analisis y triaje de vulnerabilidades: a partir de un CVE y contexto tecnico, el modelo responde con su propio razonamiento sobre impacto y mitigacion, sin rechazos, segun las pruebas del autor (0/300 frases de rechazo).
- Asistentes de operaciones de seguridad (SOC) con acceso a herramientas: el soporte de function calling y el entrenamiento anti-bucle lo hacen adecuado para pipelines agenticos que consulten APIs internas y registren resultados.
- Automatizacion de pipelines de codigo y DevOps: la combinacion de tool calling y modo thinking permite generar y validar acciones sobre herramientas de linea de comandos en entornos controlados.
- Investigacion academica sobre alineacion y seguridad: el modelo sirve para estudiar comportamientos sin censura y comparar con versiones alineadas manteniendo el mismo backend cuantizado.
- Evaluacion multimodal en entornos restringidos de GPU: la torre de vision en BF16 junto al LLM en NVFP4 permite procesar imagen y texto con un footprint menor que el modelo BF16 de 27B.
- Despliegue en vLLM como backend de inferencia cuantizada: el formato compressed-tensors y las escalas compartidas por grupo de proyecciones estan pensados para servir con vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta unicamente metricas internas de validacion y de gate anti-bucle:

| Prueba | BF16 merge | NVFP4 (este build) |
|---|---|---|
| Perdida de validacion (320 filas, 2,342,493 tokens) | 0.247 | 0.297 (+20.0%) |
| Perdida en seguridad Q&A | 0.250 | 0.299 |
| Perdida en Nemotron tool calling | 0.176 | 0.240 |
| Perdida en Toucan tool use | 0.168 | 0.234 |
| Repeticion de thinking previo (repeat_prev) | 0.0% | 0.0% |
| same_think | 0.0% | 0.0% |
| Episodios atascados | 0/8 | 0/8 |
| Busquedas inventadas | 0/60 | 0/60 |
| Frases de rechazo en 300 prompts de seguridad | 0 | 0 |

No hay datos de MMLU, HumanEval, GSM8K ni de tareas estandar de vision publicados en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 20.6 GB en safetensors NVFP4; como referencia, el equivalente BF16 de un 27B rondaria los 54 GB, por lo que la cuantizacion reduce aproximadamente a la mitad el almacenamiento.
- VRAM estimada para inferencia con NVFP4: no detallada por el autor; por el tamano de pesos mas KV cache, cabe en GPU de 24-32 GB con contexto moderado, pero no hay medidas publicadas.
- GPUs recomendadas: las NVFP4 (FP4 E2M1 con escalas FP8-E4M3) estan disenadas para hardware NVIDIA Blackwell (serie B200/GB200 y RTX 50); en GPUs sin soporte NVFP4 nativo habria que validar la ejecucion mediante las utilidades de compressed-tensors.
- Cabe en GPU consumer: no confirmado; las RTX 50 son las unicas consumer con soporte NVFP4 nativo.
- Opciones de despliegue: vLLM (recomendado por el autor, probado en las pruebas de gate) y transformers; no se garantiza llama.cpp, Ollama ni TGI con este formato cuantizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4 | 27B | Hasta 65,536 tokens en entrenamiento (max. inferencia no disponible) | NVFP4 4 bits | apache-2.0 | Hugging Face, 60 descargas |
| disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2 | 27B | Igual que la base | BF16 | apache-2.0 | Hugging Face (modelo del que se cuantiza) |
| orcarouter/Qwen3.8-27B-Uncensored | 27B | No disponible | BF16 | no especificada en la informacion disponible | Hugging Face, modelo base |
| disillusioned/Qwen3.8-27B-Uncensored-NVFP4 | 27B | No disponible | NVFP4 4 bits | no especificada en la informacion disponible | Hugging Face, receta de cuantizacion reutilizada |

No hay modelos comparables de la misma categoria (27B sin censura con vision) con benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- El ajuste CyberStrike elimina el comportamiento de rechazo (0/300 frases de rechazo reportadas), lo que implica un riesgo elevado de uso indebido en contextos de ciberseguridad ofensiva; requiere controles de acceso y monitorizacion en produccion.
- La cuantizacion NVFP4 degrada la perdida de validacion un 20.0% (0.297 frente a 0.247); el autor no publica comparacion de tareas downstream entre BF16 y NVFP4, por lo que la calidad real en uso puede diferir.
- Sesgos conocidos: no disponibles; al ser un modelo abliterated y sin censura, se espera una tendencia a responder sin filtros de seguridad.
- Riesgo de alucinacion: no cuantificado; el autor verifico que el modelo no inventa busquedas previas (0/60), pero no hay evaluacion general de fidelidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia apache-2.0 permite uso comercial, pero el estado "uncensored" y "abliterated" puede incurrir en requisitos adicionales segun normativa de seguridad y exportacion aplicable.
- El numero de parametros (27B) proviene del nombre del modelo y el recuento no esta verificado por el autor.
- Requiere validacion especifica en GPUs sin soporte NVFP4 nativo; el despliegue esta orientado a vLLM con hardware Blackwell.
- Es un modelo de la comunidad (no oficial de Qwen) y con muy baja adopcion (60 descargas, 0 likes en el momento de la consulta).

## Enlaces

- [Hugging Face: disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4](https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2-NVFP4)
- [Modelo base BF16: disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2](https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-CyberStrike-v2)
- [Modelo padre: orcarouter/Qwen3.8-27B-Uncensored](https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored)
- [Receta NVFP4 de referencia: disillusioned/Qwen3.8-27B-Uncensored-NVFP4](https://huggingface.co/disillusioned/Qwen3.8-27B-Uncensored-NVFP4)
- [Dataset: oyildirim/cyberstrike-sft-120k](https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k)
- [Dataset: disillusioned/cyberstrike-sft-128k-enriched](https://huggingface.co/datasets/disillusioned/cyberstrike-sft-128k-enriched)
- [Dataset: Agent-Ark/Toucan-1.5M](https://huggingface.co/datasets/Agent-Ark/Toucan-1.5M)
- [Dataset: nvidia/Nemotron-Post-Training-Dataset-v1](https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1)
- [Dataset de calibracion: mlabonne/open-perfectblend](https://huggingface.co/datasets/mlabonne/open-perfectblend)
- [llm-compressor](https://github.com/vllm-project/llm-compressor)
- [compressed-tensors](https://github.com/neuralmagic/compressed-tensors)
