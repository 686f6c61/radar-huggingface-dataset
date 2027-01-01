# hanzoai/zen5

## Resumen

Zen 5 (hanzoai/zen5) es una distribucion cuantizada en 4-bit MLX del modelo Zen 5 de 9 B parametros densos de la familia Zen, publicada por Hanzo AI, Inc. en colaboracion con Zoo Labs Foundation. El modelo original (`zenlm/zen5`) es un transformer hibrido multimodal con arquitectura Gated DeltaNet, capacitado para procesar texto y vision, y esta disenado para despliegue en Apple Silicon y entornos agenticos empresariales. La version de Hanzo se ha cuantizado a partir del checkpoint canonico en BF16 (16 bits) a formato MLX affine 4-bit con `group_size=64`, ocupando 9,36 GB repartidos en 4 shards `.safetensors`.

La relevancia de esta ficha radica en que ofrece una ventana de contexto muy amplia (hasta 262.144 tokens) sobre un modelo de tamano medio (9 B), permitiendo tareas de razonamiento de largo alcance y procesamiento de documentos extensos sin necesidad de GPUs de datacenter. La licencia Apache 2.0 facilita el uso comercial, aunque la distribucion contiene una capa adicional de atribucion corporativa (Hanzo AI / Zoo Labs) que conviene revisar en el fichero NOTICE antes de redistribuir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 5 Multimodal Hybrid Gated DeltaNet Transformer |
| Parametros totales | 9B (dense, multimodal texto + vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit (`group_size=64`) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 shards, 9,36 GB) |

## Arquitectura y entrenamiento

Zen 5 es un transformer hibrido que incorpora bloques Gated DeltaNet, un mecanismo de atencion lineal con estado recursivo del linaje de los state space models (SSM), combinado con capas tradicionales de atencion. La arquitectura tiene 32 capas y un tamano oculto de 4.096, lo que resulta coherente con un modelo denso de 9 B. El modelo es multimodal en su modalidad texto + vision y se distribuye como fine-tune del checkpoint canonico `zenlm/zen5` (relacion `finetune` en los metadatos de Hugging Face), que a su vez es el maestro de la familia Zen.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o alguna otra tecnica de alineacion. Tampoco se ha especificado el proceso de cuantizacion concreto (calibracion, muestra de calibracion) mas alla del grupo de cuantizacion `group_size=64` con formato affine 4-bit de MLX.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte declarado para otros idiomas.
- Razonamiento de largo alcance y procesamiento de contexto extenso (hasta 262.144 tokens), adecuado para tareas de recuperacion sobre documentos largos y multi-documento.
- Capacidad multimodal texto + vision segun la arquitectura declarada (Gated DeltaNet Transformer multimodal).
- Generacion de codigo, con enfasis en el ejemplo de la model card (implementacion de buscar binaria determinista en Rust con tests).
- Integracion con tool calling y function calling: no se declara explicitamente en la informacion disponible, por lo que se recomienda validar en tiempo de ejecucion.
- Soporte de agentes y razonamiento multi-paso: no se declara explicitamente, pero la combinacion de contexto largo y naturaleza conversacional lo hace apto para flujos agenticos; se recomienda evaluacion empírica.
- Despliegue nativo en Apple Silicon mediante `mlx-lm` y el motor `hanzo-engine` de Hanzo AI.
- Ejecucion local sin dependencia de infraestructura de terceros, gracias a pesos en formato MLX cuantizados a 4 bits.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno extensas con historial e informacion de cuenta sin truncar, lo que resulta adecuado para soporte especializado en ingles y chino.
- Generacion de codigo en produccion sobre entornos Apple Silicon: la cuantizacion MLX 4-bit permite ejecutar el modelo en un portatil MacBook Pro o Mac Studio; puede integrarse en pipelines locales de CI para sugerencia de codigo, generacion de tests y revision de PR.
- Procesamiento de documentos largos (contratos, informes o expedientes) en ingles y chino: la ventana de contexto permite tecnicas de map-reduce sobre documentos muy extensos sin fragmentacion agresiva.
- Asistentes de investigacion con vision: el caracter multimodal texto + vision permite alimentar capturas, diagramas o paginas escaneadas junto a texto de contexto, util para extraccion y sintesis de informacion.
- Despliegue en entornos empresariales con requisitos de residencia de datos: la licencia Apache 2.0 y la ejecucion local en Apple Silicon permiten operar sin salida de datos a APIs externas, lo cual es adecuado para entidades reguladas.
- Prototipado rapido de agentes de largo horizonte: la combinacion de contexto largo y coste de inferencia bajo tras la cuantizacion 4-bit facilita iterar sobre disenos de prompts y herramientas en local antes de escalar a GPU de datacenter.
- Sistemas de retrieval sobre corpus bilingues en/zh: el soporte de los dos idiomas y la ventana de contexto larga permiten generar respuestas con multiples pasajes recuperados sin perder coherencia.
- Estudio y evaluacion de arquitecturas hibridas con Gated DeltaNet: investigadores pueden reproducir experimentos de atencion lineal de forma local sin necesidad de H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se han encontrado en la model card ni en los metadatos puntuaciones de MMLU, HumanEval, GSM8K, CMMLU, MMMU ni de otras evaluaciones comparables. Tampoco se documentan metricas de perplejidad tras la cuantizacion MLX 4-bit.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,36 GB en 4-bit MLX, por lo que una memoria unificada de 16 GB en Apple Silicon (M1 Pro/Max, M2/M3/M4, M2 Ultra, etc.) permite cargar el modelo y operar con contexto moderado; para contextos largos cercanos a 262.144 tokens es necesario un chip con al menos 32-64 GB de memoria unificada.
- GPU recomendadas: al distribuirse en formato MLX, la ejecucion de referencia es en Apple Silicon. No se documenta despliegue en NVIDIA (A100, H100, RTX 4090, etc.) para esta publicacion concreta.
- ¿Cabe en GPU consumer? En el caso de Apple Silicon, si: MacBook Pro o Mac Studio con 16-32 GB de memoria unificada. En GPU consumer NVIDIA no hay formato compatible publicado en esta version (solo safetensors MLX).
- Opciones de despliegue: `mlx-lm` (generacion local), `hanzo-engine serve --model hanzoai/zen5` (servidor de Hanzo AI), descarga via `hf download` con verificacion `SHA256SUMS`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta distribucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 5 (hanzoai/zen5) | 9B dense | 262.144 | texto + vision | Apache 2.0 | Hugging Face, MLX 4-bit |
| Zen 5 canonico (zenlm/zen5) | 9B dense | 262.144 | texto + vision | Apache 2.0 | Hugging Face, BF16 |
| Qwen3 (tag `qwen3_5` en metadatos) | no disponible en la fuente | no disponible en la fuente | texto | no disponible en la fuente | Hugging Face |
| Otros modelos 9B dense con contexto largo | no disponible en la fuente | no disponible en la fuente | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar Zen 5 con su version canonica en BF16: el modelo de Hanzo reduce el peso de 18 GB aproximadamente a 9,36 GB mediante cuantizacion MLX 4-bit, manteniendo la misma ventana de contexto y parametros, a cambio de una posible perdida de calidad numerica no cuantificada. Los tags de Hugging Face incluyen `qwen3_5`, lo que sugiere afinidad tecnica o dependencia con la familia Qwen 3.5, pero no se aportan datos de parametros, contexto ni benchmark del modelo comparado en la documentacion publicada.

## Limitaciones y advertencias

- La cuantizacion 4-bit puede introducir degradacion en tareas de razonamiento matematico, codigo sensible y produccion en chino; no se han publicado evaluaciones de la perdida respecto al BF16 original.
- El modelo es una adaptacion empresarial ("Hanzo AI Edition") con nombres corporativos de Hanzo AI, Zoo Labs Foundation y Zoo Network en la model card; es necesario revisar el fichero NOTICE antes de redistribuir o rebrandar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero la presencia de marcas registradas y referencias a Zoo Labs Foundation (501(c)(3)) puede implicar requisitos adicionales de atribucion.
- No se documenta si el modelo ha recibido tecnicas de alineacion (RLHF, DPO) ni politicas de seguridad/refusal; no se garantiza comportamiento libre de contenido danino.
- Solo se declaran soporte de ingles y chino; el multilingue se menciona de forma generica pero no se detalla la cobertura real. El castellano no se cita explicitamente, por lo que el rendimiento en espanol debe validarse.
- La ventana de 262.144 tokens es una especificacion de arquitectura pero no hay evaluaciones publicadas de calidad efectiva en el extremo superior del contexto ("lost in the middle", atencion degradada en posiciones lejanas).
- Al distribuirse en formato MLX, la portabilidad fuera de Apple Silicon es limitada; no hay versiones GGUF, AWQ, GPTQ ni TensorRT-LLM publicadas en esta ficha.
- No hay benchmarks ni datos de latencia/throughput publicados, lo que dificulta comparar con alternativas de forma cuantitativa.
- La fecha de creado del repo (2027-01-01) y el conteo de descargas y likes (0) indican que es una publicacion reciente sin validacion comunitaria amplia.
- Los sesgos hereditarios del modelo base (`zenlm/zen5`) no se han documentado y deben evaluarse antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen5
- Modelo base canonico: https://huggingface.co/zenlm/zen5
- Licencia Apache 2.0: https://huggingface.co/zenlm/zen5/raw/main/LICENSE
- Fichero NOTICE: https://huggingface.co/zenlm/zen5/raw/main/NOTICE
- Sitio oficial Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
