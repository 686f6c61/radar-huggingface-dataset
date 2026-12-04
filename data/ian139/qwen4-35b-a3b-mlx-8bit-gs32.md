# ian139/Qwen4-35B-A3B-MLX-8bit-gs32

## Resumen

Qwen4-35B-A3B-MLX-8bit-gs32 es una cuantizacion de 8 bits en formato MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ian139 y optimizada especificamente para Apple Silicon. El modelo base es un transformer MoE (mezcla de expertos) con capacidades de vision-lenguaje, function calling, razonamiento y uso agentico, disenado para tareas de image-text-to-text. Esta version cuantizada aplica una estrategia "architecture-aware": cuantiza a 8 bits afines (group_size=32) los 256 expertos MoE enrutados y las tablas de embeddings PLE, pero preserva en BF16 sin perdida las 1.227 capas sensibles (Gated DeltaNet, Qwen Sparse Attention, expertos compartidos, codificador de vision, embeddings, lm_head, routers, hiper-conexiones y normas).

La innovacion principal es el soporte del almacenamiento externo PLE por mmap en SSD que ofrece `mlx-vlm`, lo que reduce la memoria unificada activa de 65,8 GB a 44,02 GB de RAM, permitiendo ejecutar el modelo en Macs de 64 GB. Segun los datos del autor, la cuantizacion mantiene una perplejidad WikiText-2 de 8,6809 frente a 8,7042 del BF16, con una velocidad de decodificacion de 60,8 tok/s en un Apple M5 Ultra. Es relevante ahora porque demuestra que un modelo MoE multimodal de gran tamano puede desplegarse en hardware de consumo Apple con perdida de calidad minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Qwen Sparse Attention (QSA), expertos compartidos, PLE (N-gram embedding) y codificador de vision; model_type `qwen4_exp` |
| Parametros totales | 55.964.637.075 (55,96 mil millones, dato real de safetensors) |
| Parametros activos | 35B segun el nombre del modelo (A3B, no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=32 (MLX); capas sensibles en BF16 sin perdida |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados mas expertos compartidos, segun el desglose de pesos publicado (66,04 GB en expertos MoE, 58,1% del total). Incorpora componentes arquitectonicos especificos: Gated DeltaNet, Qwen Sparse Attention (QSA), hiper-conexiones (hyper-connections) y tablas de embeddings PLE (N-gram) que ocupan 41,00 GB (36,1%) del modelo en BF16. Incluye ademas un codificador de vision para tareas multimodal image-text-to-text. Los pesos BF16 originales suman 113,65 GB repartidos en 1.466 tensores.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica de esta ficha es la cuantizacion architecture-aware: solo el 5,8% de los pesos (1.227 capas sensibles, 6,60 GB) se mantiene en BF16, mientras que el resto se cuantiza a 8 bits. El almacenamiento externo PLE por mmap en SSD es una tecnica de gestion de memoria que descarga las tablas PLE a disco sin coste adicional de espacio.

## Capacidades

- Generacion de texto y razonamiento (tags de razonamiento segun la model card).
- Capacidades de codigo y matematicas (inferidas de los tags `reasoning` y `agentic`, sin datos de benchmark disponibles).
- Vision-lenguaje: pipeline image-text-to-text, con codificador de vision preservado en BF16.
- Soporte de function calling / tool calling (tag `function-calling`).
- Soporte de agentes y razonamiento multi-paso (tags `agentic`, `reasoning`).
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Compatibilidad con `mlx-vlm` para inferencia en Apple Silicon.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imagenes y texto en un Mac de 64 GB gracias al modo external PLE, util para prototipado de aplicaciones de vision-lenguaje sin GPU dedicada.
- Agentes autonomos con function calling: los tags `agentic` y `function-calling` permiten integrar el modelo en bucles de razonamiento multi-paso que invocan herramientas externas, con la ventaja de ejecucion local y privacidad de datos.
- Generacion de codigo asistida en entornos Apple Silicon: el modelo puede integrarse en editores o pipelines locales, aprovechando los 60,8 tok/s de decodificacion en M5 Ultra para respuestas interactivas.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o PDFs renderizados, manteniendo los datos en el dispositivo.
- Investigacion y evaluacion de cuantizacion: sirve como referencia para estudiar el impacto de la cuantizacion architecture-aware en modelos MoE multimodales, con metricas de perplejidad y KL publicadas.
- Chat multilingue ingles-chino: adecuado para aplicaciones de atencion al cliente o traduccion asistida en esos dos idiomas, con contexto conversacional gestionado localmente.
- Desarrollo de demos offline: al no requerir conexion ni servidores, es util para demos en ferias o entornos air-gapped donde la privacidad es critica.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M5 Ultra 96 GB con `mlx-vlm 0.8.2`, evaluados sobre WikiText-2 (24 x 512 = 12.288 tokens) y una suite KL retenida de prosa, agentica y codigo frente al profesor BF16:

| Modelo / Receta | Disco | RAM pico | WikiText-2 PPL | KL vs BF16 | Decodificacion (tok/s) | Tier de RAM |
|---|---:|---:|---:|---:|---:|---|
| Qwen/Qwen4-35B-A3B (BF16 + ext PLE) | 94,01 GB | 72,21 GB | 8,7042 | 0,0000 | — | 96 GB+ |
| ian139/Qwen4-35B-A3B-MLX-6bit-gs32 | 52,65 GB | 53,89 GB | 8,6399 | 0,2469 | 71,3 | 64 GB / 96 GB+ |
| **ian139/Qwen4-35B-A3B-MLX-8bit-gs32 (este repo, ext PLE)** | 65,82 GB | **44,02 GB** | **8,6809** | 0,2579 | **60,8** | **64 GB Mac** |
| 6+8bit-gs32 (8-bit down_proj + bordes) | 56,41 GB | 57,65 GB | 8,6706 | 0,2539 | 70,2 | 96 GB+ |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM pico con external PLE: 44,02 GB (modo 64 GB Mac).
- RAM en modo residente estandar: aproximadamente 66 GB (requiere Mac de 96 GB o mas).
- Espacio en disco del repo: 65,8 GB; el modo external PLE no requiere espacio adicional en disco.
- GPU/hardware: Apple Silicon exclusivamente (formato MLX); probado en Apple M5 Ultra de 96 GB. No compatible con CUDA ni con GPUs NVIDIA.
- Cabe en Macs de 64 GB mediante el modo external SSD-mmap PLE; en Macs de 96 GB o mas puede ejecutarse en modo residente.
- Despliegue: `mlx-vlm >= 0.8.2` con `xgrammar`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no disponibles para este formato).
- Rendimiento: 60,8 tok/s de decodificacion en M5 Ultra con external PLE; el modo residente no reporta cifras en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | RAM pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (8-bit gs32) | 55,96B totales | no disponible | 8,6809 | 44,02 GB | Apache-2.0 | Hugging Face (MLX) |
| Qwen4-35B-A3B-MLX-6bit-gs32 (mismo autor) | 55,96B totales | no disponible | 8,6399 | 53,89 GB | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (BF16) | 55,96B totales | no disponible | 8,7042 | 72,21 GB | Apache-2.0 | Hugging Face |
| Receta 6+8bit-gs32 (mismo autor) | 55,96B totales | no disponible | 8,6706 | 57,65 GB | Apache-2.0 | Hugging Face (MLX) |

La comparativa con modelos de otros ecosistemas (por ejemplo, alternativas CUDA) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con la libreria MLX; no es desplegable en GPUs NVIDIA ni en entornos CUDA estandar.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La cuantizacion introduce una divergencia KL de 0,2579 frente al BF16, lo que puede afectar a tareas sensibles a la precision (razonamiento complejo, codigo).
- El modo external PLE depende de un SSD rapido; el rendimiento puede degradarse con almacenamiento lento.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una publicacion reciente (diciembre de 2026) sin validacion comunitaria extensa.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B para uso comercial.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-8bit-gs32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version companera 6-bit: https://huggingface.co/ian139/Qwen4-35B-A3B-MLX-6bit-gs32
- Libreria mlx-vlm: no disponible en la informacion proporcionada (referenciada como `mlx-vlm >= 0.8.2`)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
