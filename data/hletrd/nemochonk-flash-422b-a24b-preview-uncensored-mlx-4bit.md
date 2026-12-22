# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo MoE NemoChonk-Flash-422B-A24B-Preview de Xylolabs, a su vez una version "abliterated" (sin mecanismos de rechazo) del Mistral 5 Flash Preview de Mistral AI, entrenado de forma conjunta con NVIDIA dentro de la Nemotron Coalition. El modelo original combina 422,1B parametros totales con 24,1B activos por token y una ventana de contexto de 1M tokens, con entrada multimodal (texto e imagen) y salida de texto.

Esta variante concreta, publicada por el usuario hletrd, aplica una cuantizacion mixta: los expertos enrutados se mantienen en MXFP4 nativo (group_size=32), las proyecciones de texto no enrutadas usan 8 bits afines calibrados (group_size=64) y los pesos de vision permanecen en BF16. El resultado ocupa 236,53 GB y se distribuye con un cargador Metal independiente (`mlx_mistral_large5.py`) porque el soporte de `mistral_large5` en `mlx-lm` sigue pendiente. Es relevante porque permite ejecutar un modelo frontier de 422B con 24B activos en hardware Apple Silicon con memoria unificada muy grande, algo impensable con pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), `mistral_large5` |
| Parametros totales | 422,1B (modelo base) |
| Parametros activos | 24,1B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | MLX 4-bit mixta: MXFP4 (group_size=32) en expertos enrutados, 8-bit affine (group_size=64) en proyecciones de texto no enrutadas, BF16 en vision |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX), tokenizer `tekken.json` |
| Tamano del repo | 236,6 GB (236,53 GB segun la model card) |
| Media de bits por peso | 4,48 bpw |
| Modalidades | Texto e imagen de entrada, texto de salida |
| Tokenizer | n4-v6, vocabulario ~262k |
| Libreria | mlx |
| Pipeline | image-text-to-text |
| Modelo base | Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 422,1B parametros totales con 24,1B activos por token, disenado para equilibrar inteligencia frontier, velocidad y coste en cargas de produccion. Fue preentrenado conjuntamente por Mistral AI y NVIDIA dentro de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles.

La variante Uncensored aplica una tecnica de "abliteration" que elimina los mecanismos de rechazo del modelo original, lo que introduce un desplazamiento medible en la distribucion de salida (recogido en las metricas KL de la model card). Sobre esa base, la cuantizacion MLX-4bit de hletrd mantiene los expertos enrutados en MXFP4 nativo para preservar la precision de las rutas de computo dominantes, usa 8 bits afines calibrados en las proyecciones de texto no enrutadas y deja los pesos de vision en BF16. La model card reporta una divergencia KL media de 0,01869 frente al modelo nativo sin cuantizar, con un 95,09% de acuerdo top-1 y 7/7 en comprobaciones de respuesta.

El modelo soporta multiples niveles de esfuerzo de razonamiento (low, high, max; por defecto high), lo que permite intercambiar tiempo de respuesta por precision por peticion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo configurables (low, high, max).
- Codigo y tareas agenticas: la model card destaca fuerza particular en cargas agenticas y de programacion, incluido uso de herramientas multi-paso y tareas de horizonte largo.
- Tool calling / function calling y workflows de agentes con sesiones extendidas.
- Entrada multimodal: texto e imagen de entrada, texto de salida.
- Ventana de contexto de 1M tokens para documentos largos y sesiones agenticas prolongadas.
- Capacidades multilingues: la model card no especifica la lista de idiomas soportados.
- Modo "uncensored": el modelo base ha sido abliterated para eliminar rechazos, lo que cambia el comportamiento en peticiones sensibles.

## Casos de uso

- Copilotos de programacion en produccion: el modelo puede integrarse en pipelines de CI/CD y asistentes de IDE con tool calling para leer repositorios, ejecutar tests y proponer parches, aprovechando su fuerza declarada en cargas de codigo y su contexto de 1M tokens para absorber ficheros grandes.
- Agentes autonomos de horizonte largo: sesiones agenticas que encadenan decenas de llamadas a herramientas manteniendo estado en un contexto de 1M tokens, con esfuerzo de razonamiento ajustable por peticion.
- Analisis de documentos extensos: contratos, informes tecnicos o bases de codigo completas que caben en la ventana de 1M tokens sin troceado, con entrada de imagenes para paginas escaneadas o diagramas.
- Atencion al cliente automatizada multi-turno: conversaciones largas con historial extenso y capacidad de invocar APIs de backoffice mediante function calling.
- Extraccion estructurada de informacion multimodal: procesamiento de capturas, formularios o graficos junto con texto para generar salidas JSON verificables.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el efecto de eliminar rechazos en modelos frontier y comparar distribuciones frente al modelo nativo.
- Evaluacion de cuantizacion en Apple Silicon: util como caso de estudio de cuantizacion mixta MXFP4/8-bit/BF16 con metricas KL publicadas frente al modelo de referencia.

## Benchmarks y rendimiento

La model card de esta cuantizacion publica metricas de fidelidad frente al modelo nativo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, no benchmarks de capacidad estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

| Variante | Tamano | bpw | Mean KL | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 236,53 GB | 4,48 | 0,01869 | 0,01922 | 0,01551 | 0,02132 | 95,09% | 7/7 |

Las metricas se midieron sobre WikiText-2, Mistral v15 chat y texto retenido (160x512 tokens), e incluyen el desplazamiento introducido por la abliteration.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 236,6 GB en disco; en Apple Silicon los pesos deben caber en memoria unificada, por lo que se necesita un Mac con al menos 256 GB de memoria unificada (Mac Studio M3 Ultra de 256 GB o superior) para cargar el modelo completo con margen para KV cache.
- GPU recomendadas para el modelo base sin cuantizar: la model card del original indica 8xH100, 4xH200, 2xB200 o 2xB300.
- GPU de consumo: no cabe en ninguna GPU consumer (RTX 4090 con 24 GB queda muy lejos de los 236 GB).
- Opciones de despliegue: esta variante es exclusiva de MLX (Apple Silicon Metal) mediante el cargador incluido `mlx_mistral_large5.py`, ya que el soporte de `mistral_large5` en `mlx-lm` sigue pendiente. Para GPUs NVIDIA habria que usar el modelo base en otro formato (no disponible en esta informacion).
- Dependencias: `pip install mlx mistral-common huggingface-hub`; tokenizer `tekken.json` incluido en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit (esta ficha) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 4-bit, 236,6 GB |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos sin cuantizar (formato no disponible) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | Modelo nativo de referencia |
| Otros modelos frontier open-weight comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card del original afirma que iguala el rendimiento frontier de otros modelos open-source con un numero total de parametros menor, pero no se aportan nombres ni cifras de comparacion en la informacion disponible.

## Limitaciones y advertencias

- Alucinacion: como cualquier LLM de gran escala, puede generar contenido factualmente incorrecto; la model card del original desaconseja explicitamente su uso en diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Abliteration: la variante Uncensored elimina los rechazos, lo que incrementa el riesgo de generar contenido danino o inapropiado y puede degradar ligeramente la calidad respecto al modelo nativo (desplazamiento KL documentado).
- Idiomas: la lista de idiomas soportados no esta disponible; no se debe asumir cobertura multilingue sin verificacion.
- Licencia: Mistral 5 Ecosystem Open-Weight License (`license: other`); es necesario revisar `LICENSE.md` para confirmar condiciones de uso comercial antes de desplegar en produccion.
- Hardware: requiere Apple Silicon con ~256 GB de memoria unificada; no es desplegable en GPUs consumer ni en la mayoria de servidores x86 sin reempaquetar los pesos.
- Soporte de software: el cargador `mlx_mistral_large5.py` es independiente y el soporte upstream en `mlx-lm` esta pendiente, por lo que la integracion con ecosistemas MLX estandar puede requerir trabajo adicional.
- Cuantizacion: aunque la fidelidad medida es alta (95,09% top-1), la cuantizacion 4-bit introduce divergencias que pueden acumularse en tareas de razonamiento largo o generacion de codigo critico.
- Precision de servicio del modelo base: la model card original marca la precision como "TBD"; no esta documentada.
- Recuento de parametros sin verificar segun la plataforma; no se debe inferir VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo base (Xylolabs, Uncensored): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo nativo de referencia (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-uncensored-mlx-4bit/
- Repositorio ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- BENCHMARKS.md (desglose por corpus): disponible en el repositorio de la cuantizacion
