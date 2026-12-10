# intel-ai/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una version cuantizada a 4 bits del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el equipo de Intel AI (intel-ai) mediante la herramienta AutoRound. Se trata de una cuantizacion de tipo W4A16 (pesos a 4 bits, activaciones a 16 bits) con group_size 128, generada con el algoritmo RTN (round-to-nearest) de AutoRound. El objetivo es reducir el espacio en disco y los requisitos de memoria del modelo original manteniendo una recuperacion de rendimiento proxima al 99% respecto a la version en BF16.

El modelo base es un transformer de tipo MoE (mixture of experts) con capacidades de vision y lenguaje (pipeline image-text-to-text), orientado a tareas de generacion de texto, razonamiento, codigo y comprension de imagenes. La cuantizacion afecta unicamente a las proyecciones de los expertos del MoE y a la tabla de embeddings n-gram PLE, mientras que el resto de componentes (torre de vision, atencion lineal, atencion estandar, router del MoE, LM head, embeddings de tokens, capas de normalizacion y multi-token prediction) se mantienen en BF16.

Es relevante porque permite desplegar un modelo multimodal de gran tamano con un footprint de aproximadamente 35,7 GB en el repositorio, facilitando su ejecucion en infraestructura con memoria limitada sin renunciar de forma significativa a la calidad del modelo original. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion lineal y multi-token prediction |
| Parametros totales | 11.180.257.171 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | No disponible (el nombre indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), group_size 128, RTN |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts (MoE) con capacidad multimodal (procesa imagen y texto como entrada y genera texto). La model card de la version cuantizada menciona componentes especificos que revelan la arquitectura interna: proyecciones de expertos MoE, router (gate) del MoE, proyecciones de expertos compartidos (shared expert), atencion lineal (linear_attn), atencion estandar (self_attn), torre de vision (visual), tabla de embeddings n-gram PLE con sus modulos asociados (ple.conv1d, ple.key_proj, ple.value_proj, ple.norm_), multi-token prediction (mtp) y un modulo denominado hyper_connection.

La cuantizacion se realizo con AutoRound (intel/auto-round) usando el esquema W4A16 con RTN y group_size 128. Solo se cuantizaron a 4 bits las proyecciones de los expertos del MoE y la tabla de embeddings n-gram PLE; el resto de parametros se mantienen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base, ya que la informacion proporcionada corresponde unicamente a la model card de la version cuantizada.

## Capacidades

- Generacion de texto y razonamiento general, segun los benchmarks reportados (MMLU, HellaSwag, PIQA).
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text, torre de vision mantenida en BF16).
- Soporte de multi-token prediction (componente MTP preservado en BF16).
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue de un asistente multimodal en produccion con memoria limitada: la cuantizacion W4A16 reduce el footprint a aproximadamente 35,7 GB, permitiendo servir el modelo en GPUs con menos VRAM que la version BF16 manteniendo cerca del 99% del rendimiento.
- Analisis de documentos con imagenes y texto: al soportar entrada image-text-to-text, puede extraer informacion de capturas, formularios o diagramas combinados con texto, usando la torre de vision en BF16 para preservar precision.
- Razonamiento matematico asistido: con una recuperacion del 98,05% en GSM8K respecto a BF16, es adecuado para tutoria o resolucion de problemas aritmeticos en entornos con recursos acotados.
- Servicio de inferencia con vLLM: la model card documenta el despliegue con `vllm serve` usando `--moe-backend marlin`, lo que permite integrarlo en pipelines de serving estandar con backend optimizado para MoE cuantizado.
- Clasificacion y respuesta a preguntas sobre conocimiento general: con recuperacion del 98,78% en MMLU, puede emplearse en sistemas de QA y generacion de contenido informativo.
- Evaluacion de sentido comun y coherencia: con recuperacion del 99,54% en HellaSwag y 100,34% en PIQA, es util en tareas de validacion de razonamiento cotidiano.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de W4A16 con RTN en modelos MoE multimodales, comparando contra el BF16 original.

## Benchmarks y rendimiento

Resultados reportados en la model card (BF16 frente a W4A16):

| Benchmark | BF16 | W4A16 | Recuperacion |
|---|---:|---:|---:|
| gsm8k | 93,18 | 91,36 | 98,05% |
| hellaswag | 65,26 | 64,96 | 99,54% |
| mmlu | 81,98 | 80,97 | 98,78% |
| piqa | 80,25 | 80,52 | 100,34% |
| Media | 80,16 | 79,45 | 99,11% |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 35,7 GB en safetensors; en la practica se necesita VRAM adicional para el KV cache, activaciones y componentes en BF16. Se recomienda al menos 40-48 GB de VRAM para un despliegue comodo en BF16 de activaciones.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) y GPUs de 48 GB como la RTX 6000 Ada o L40S. No se confirma que quepa en GPUs de consumo de 24 GB (RTX 4090) sin tecnicas adicionales de offloading.
- Opciones de despliegue: vLLM 0.34.0 con `--moe-backend marlin --language-model-only --dtype bfloat16`, segun la model card. Compatible con transformers. No se documentan opciones para llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound (este) | 11,18 B (checkpoint cuantizado) | No disponible | Apache 2.0 | safetensors | Cuantizado W4A16, multimodal |
| Qwen/Qwen4-35B-A3B (base) | No disponible | No disponible | Apache 2.0 | safetensors | Version BF16 de referencia |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo puede producir salidas factualmente incorrectas; no debe usarse como fuente fiable de informacion sin verificacion.
- Riesgo de sesgos y contenido ofensivo heredado del modelo base y de los datasets de preentrenamiento y ajuste fino.
- La cuantizacion introduce una perdida de rendimiento de aproximadamente el 1% de media, con mayor impacto en GSM8K (98,05% de recuperacion).
- Solo se cuantizaron los expertos MoE y la tabla PLE; el resto permanece en BF16, por lo que el ahorro de memoria es parcial y el despliegue sigue requiriendo hardware de gama alta.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes; conviene validarlas antes de usarlas en produccion.
- La licencia Apache 2.0 permite uso comercial, pero la model card advierte que la licencia no constituye asesoramiento legal y recomienda consultar a un abogado antes de un uso comercial.
- Es necesario realizar pruebas de seguridad antes de desplegar aplicaciones basadas en el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/intel-ai/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio AutoRound: https://github.com/intel/auto-round
- Intel Neural Compressor: https://github.com/intel/neural-compressor
- Paper AutoRound: https://arxiv.org/abs/2309.05516
