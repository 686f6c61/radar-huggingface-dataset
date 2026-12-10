# casperhansen/Qwen4-35B-A3B-W8A8

## Resumen

Qwen4-35B-A3B-W8A8 es una cuantizacion de precision mixta del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario casperhansen. Se trata de una version W8A8 (pesos INT8 con escala simetrica por canal de salida y activaciones INT8 dinamicas por token) en formato estandar compressed-tensors, pensada para reducir el coste de memoria y aumentar el rendimiento en inferencia sin modificar el codigo del modelo base. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer de mezcla de expertos (MoE) con capacidad de entrada imagen-texto.

El modelo base emplea una arquitectura hibrida que combina atencion completa, atencion lineal y modulos de hiperconexion, con 256 expertos enrutados por capa y un experto compartido, distribuidos en 40 capas. El repositorio cuantizado ocupa 80,1 GB y contiene 56.823.261.843 parametros totales, si bien la designacion "35B-A3B" del nombre indica aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que ofrece una via practica para servir el modelo en vLLM con pesos INT8 y cache KV en bfloat16, manteniendo una calidad cercana al original: el autor reporta una tasa de aceptacion esperada (EAR) del 94,88 % frente al BF16 y una conservacion de verosimilitud del 98,82 % sobre un conjunto de 448 respuestas de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion completa + atencion lineal + hiperconexiones), con encoder visual y capa MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica ~35B totales y ~3B activos |
| Parametros activos | ~3B (aproximado, segun la designacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos INT8 simetricos por canal, activaciones INT8 dinamicas por token; resto de modulos en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors int-quantized; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas que combina atencion completa con atencion lineal y modulos de hiperconexion (attn_hyper_connection, mlp_hyper_connection, hyper_connection_mixer). Cada capa contiene 256 expertos enrutados mas un experto compartido, con proyecciones gate, up y down. Incorpora ademas un encoder visual (model.visual) para la entrada de imagenes, proyecciones PLE con tablas de embeddings de n-gramas, indexadores de atencion dispersa y una capa MTP (multi-token prediction). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La cuantizacion de casperhansen afecta a 30.972 capas lineales del decodificador: todas las proyecciones de atencion (q, k, v, o), las de atencion lineal (in_proj_qkv, in_proj_z, out_proj), las proyecciones PLE (key_proj, value_proj), el MLP del experto compartido y el MLP de los 256 expertos enrutados de cada capa. Los pesos se almacenan como int8 con una escala bfloat16 simetrica por canal de salida, y las activaciones se cuantizan dinamicamente por token. Permanecen en bfloat16 los embeddings, lm_head, los routers del MoE, las puertas del experto compartido, los indexadores de atencion dispersa, las proyecciones in_proj_a/in_proj_b y conv1d de la atencion lineal, los mezcladores de hiperconexion, las tablas PLE, las normas, A_log, dt_bias, la capa MTP y todo el encoder visual. Las consultas de atencion y la cache KV se mantienen en bfloat16 nativo. No se requieren kernels personalizados ni transformaciones en linea durante la inferencia.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) y produce respuestas textuales.
- Razonamiento matematico y competitivo, segun el conjunto de evaluacion del autor (matematicas, programacion competitiva, ingenieria de software).
- Generacion de codigo e ingenieria de software.
- Seguimiento de instrucciones y conversacion multi-turno.
- Conocimiento general y tareas de chat.
- Modo de razonamiento configurable: la plantilla de chat acepta el parametro reasoning_effort (por ejemplo, "off"), lo que sugiere soporte de un modo de pensamiento controlable.
- Capacidad de prediccion multi-token (capa MTP), potencialmente util para decodificacion especulativa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y entornos de desarrollo para revision de parches, generacion de tests y explicacion de errores, aprovechando su entrenamiento en programacion competitiva e ingenieria de software y el formato W8A8 para reducir el coste de servido en vLLM.
- Razonamiento matematico asistido: util para tutoria o verificacion de demostraciones y calculos, dado el enfasis del conjunto de evaluacion en matematicas; el modo reasoning_effort permite ajustar la profundidad de la respuesta.
- Analisis de documentos con imagenes: al aceptar entradas imagen-texto, puede extraer informacion de capturas, diagramas o formularios y responder preguntas sobre ellos en un flujo conversacional.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno; la ventana de contexto concreta no esta disponible, por lo que debe validarse antes de desplegar en escenarios de contexto largo.
- Despliegue en infraestructura con memoria limitada: la cuantizacion INT8 reduce el peso de los pesos respecto a BF16, lo que permite servir el modelo en GPUs con menos VRAM o aumentar el numero de replicas por nodo, manteniendo la cache KV en bfloat16.
- Evaluacion y prototipado de investigacion: el formato compressed-tensors y la integracion con vLLM facilitan experimentos reproducibles con cuantizacion de precision mixta y comparaciones frente al modelo BF16.
- Generacion de codigo en entornos de agentes: si se confirma el soporte de tool calling en el modelo base, podria orquestar llamadas a APIs y ejecutar tareas multi-paso; conviene verificarlo empiricamente antes de produccion.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), sino metricas de fidelidad de la cuantizacion frente al modelo BF16 sobre 448 respuestas de referencia (452.761 tokens generados):

| Modelo | EAR [IC 95 %] | Verosimilitud conservada [IC 95 %] |
|---|---:|---:|
| BF16 (referencia, ruido entre ejecuciones) | 98,89 % [98,75; 99,03] | 100,02 % [99,99; 100,04] |
| Qwen4-35B-A3B-W8A8 | 94,88 % [94,52; 95,23] | 98,82 % [98,66; 98,97] |

La metrica EAR (Expected Acceptance Rate, arXiv:2605.02404) mide la superposicion media de probabilidad por token sobre los 64 tokens mas probables del modelo de referencia, es decir, la probabilidad de que ambos modelos muestreen el mismo siguiente token bajo un acoplamiento optimo. La verosimilitud conservada se calcula como PPL(P)/PPL(Q) = exp(-media(log P(x) - log Q(x))) sobre los tokens generados por la referencia. No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 80,1 GB, por lo que los pesos en INT8 requieren al menos unos 80 GB de VRAM, mas la cache KV en bfloat16 y el espacio de activaciones; en la practica se necesitan GPUs de 80 GB o superiores, o configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o B200; para servir con margen de cache KV conviene al menos una GPU de 80 GB por instancia o tensor-parallel en varias GPUs.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 (24 GB) no puede alojar los 80 GB de pesos. Seria necesario un esquema de descarga a CPU/offload o una cuantizacion adicional (por ejemplo, 4 bits) no incluida en este repositorio.
- Opciones de despliegue: vLLM es la via documentada por el autor (con trust_remote_code=True y kv_cache_dtype="bfloat16"); el formato compressed-tensors tambien es compatible con transformers. No se mencionan llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8 (esta ficha) | 56,8B totales (segun safetensors) | no disponible | safetensors INT8 (compressed-tensors) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma familia o tamano en la documentacion proporcionada; la unica comparacion directa posible es con el modelo base en BF16, que ofrece mayor fidelidad (EAR 98,89 % frente a 94,88 %) a cambio de aproximadamente el doble de peso en disco y memoria.

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la EAR del 94,88 % y la verosimilitud conservada del 98,82 % implican una divergencia medible frente al BF16; en tareas sensibles a la precision (matematicas formales, codigo critico) conviene validar los resultados.
- Discrepancia en el recuento de parametros: el nombre indica 35B totales, pero safetensors reporta 56,8B; debe verificarse el tamano real y el numero de parametros activos antes de dimensionar la infraestructura.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue, por lo que el rendimiento en castellano no esta garantizado.
- Longitud de contexto no disponible: no se puede confirmar la ventana maxima; no es adecuado asumir contextos largos sin verificacion.
- Soporte de tool calling y agentes no confirmado en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; la cuantizacion puede amplificarlo ligeramente en dominios de baja frecuencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben evaluarse empiricamente antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias (vLLM, compressed-tensors).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria amplia, por lo que se recomienda evaluacion propia antes de adoptarlo.
- La capa MTP y el encoder visual permanecen en bfloat16, lo que limita la reduccion de memoria en despliegues multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/casperhansen/Qwen4-35B-A3B-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper de la metrica EAR: https://arxiv.org/abs/2605.02404
- Repositorio compressed-tensors: https://github.com/neuralmagic/compressed-tensors
