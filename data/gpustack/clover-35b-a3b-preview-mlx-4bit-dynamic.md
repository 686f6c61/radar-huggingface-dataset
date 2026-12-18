# gpustack/Clover-35B-A3B-Preview-MLX-4bit-dynamic

## Resumen

Clover-35B-A3B-Preview-MLX-4bit-dynamic es una cuantizacion en 4 bits con precision mixta y esquema dinamico del modelo Diffuspace/Clover-35B-A3B-Preview, publicada por gpustack para ejecucion nativa en Apple Silicon mediante la libreria MLX. El checkpoint conserva la arquitectura `clover_moe` del modelo base (un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token, segun el sufijo A3B) y redistribuye la precision por modulo: capas criticas en 8 y 6 bits, proyecciones mayoritarias en 4 bits y normas, routers y parametros de estado en BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo MoE de 35B parametros en un Mac con memoria unificada, algo inviable en BF16 (que rondaria los 70 GB). El repo pesa 20,4 GB, con pesos cuantizados de aproximadamente 18,99 GiB repartidos en 28 shards. La licencia es Apache 2.0, heredada del modelo base, y la cuantizacion emplea empaquetado affine de MLX con `group_size = 64` y metodo `rtn`. El modelo esta pensado para usarse con Genie, un motor de inferencia de gpustack para Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | clover_moe (transformer MoE, segun etiqueta del repo) |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (segun sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit dynamic mixed-precision (Q4G64 base, Q6G64 en 250 modulos, Q8G64 en 2 modulos, BF16 en normas/routers/parametros de estado), affine, group_size 64, rtn |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 28 shards, ~18,99 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia `clover_moe` con 35B parametros totales y aproximadamente 3B activos. La model card del checkpoint cuantizado menciona modulos especificos de la arquitectura: `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`, `conv_right_weight` y `bd_softmax_*`, lo que sugiere componentes de tipo atencion lineal o SSM hibridos junto a los bloques MoE (`mlp.gate`, `shared_expert_gate`, `gate_proj`, `up_proj`, `down_proj`). No se dispone de detalles sobre el numero de capas, dimensiones ocultas, numero de expertos ni funcion de activacion.

La informacion disponible no incluye datos de entrenamiento: ni numero de tokens, ni composicion del dataset, ni si hubo RLHF, DPO o SFT. La cuantizacion, realizada por gpustack, aplica precision mixta dinamica con `group_size = 64` y cuantizacion por redondeo al vecino mas cercano (rtn), con overrides por modulo en `config.json`. Las normas, los routers MoE, los parametros de estado (`A_log`, `dt_bias`, `conv1d`) y los tensores `BD-GDN` se mantienen en BF16 para preservar estabilidad numerica.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: la model card incluye un ejemplo de generacion de una funcion Fibonacci en Python, aunque no se documentan capacidades especificas de codigo.
- Capacidades MoE: activacion dispersa de aproximadamente 3B parametros por token, lo que reduce el coste computacional frente a un modelo denso de 35B.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en el repo).
- Modo de razonamiento extendido (thinking): no disponible.
- Vision o audio: no disponible.
- Ejecucion nativa en Apple Silicon via MLX y Genie con kernels Metal / Metal 4, cache de prefijos radix sin copia y dimensionado automatico de contexto UMA.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de ~19 GiB cabe en equipos Apple Silicon de 24-32 GB o superiores, permitiendo ejecutar un MoE de 35B sin GPU dedicada. Uso adecuado para desarrollo y prototipado offline.
- Asistente de codigo en el portatil: con Genie en modo `serve` o `generate`, el modelo puede atender peticiones de generacion de codigo (por ejemplo, funciones Python) sin salida a la nube, util para entornos con requisitos de privacidad.
- Servicio de chat conversacional local: el pipeline `text-generation` y la etiqueta `conversational` permiten montar un endpoint compatible con la CLI de Genie (`genie serve`) para conversaciones multi-turno en una estacion de trabajo.
- Evaluacion de modelos MoE cuantizados: investigadores que quieran medir el impacto de la cuantizacion mixta (Q4/Q6/Q8/BF16) frente al modelo base Diffuspace/Clover-35B-A3B-Preview en tareas de generacion.
- Integracion en pipelines de desarrollo con Apple Silicon: el cache de prefijos radix de Genie acelera peticiones repetidas con prompts largos compartidos, util en tareas de autocompletado o reescritura de documentos.
- Despliegue en flotas de Macs: al ser un binario unico (`@gpustack/genie`) con licencia Apache 2.0, se puede distribuir en equipos de desarrollo sin dependencias de CUDA ni de proveedores cloud.
- Base para fine-tuning o destilacion: al mantener la licencia Apache 2.0 del modelo base, el checkpoint puede servir como punto de partida para adaptaciones, aunque la cuantizacion limita la calidad respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 18,99 GiB de pesos cuantizados; el repo ocupa 20,4 GB. Con overhead de contexto y cache KV, se recomienda al menos 24 GB de memoria unificada en Apple Silicon, y 32 GB o mas para contextos largos.
- GPU recomendadas: exclusivamente Apple Silicon (M-series) con soporte Metal; la model card indica macOS 14.0+ (recomendado macOS 26.0+) y Node.js 18+ para instalar Genie.
- GPU consumer NVIDIA: no soportadas por este checkpoint, que es MLX-nativo. Para CUDA habria que usar el modelo base en otro formato.
- Opciones de despliegue: Genie (`npm install -g --ignore-scripts @gpustack/genie`) con `genie serve`, `genie start` o `genie generate --model-hf gpustack/Clover-35B-A3B-Preview-MLX-4bit-dynamic`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpustack/Clover-35B-A3B-Preview-MLX-4bit-dynamic | 35B totales / ~3B activos | no disponible | 4-bit dynamic mixed-precision (MLX) | apache-2.0 | Hugging Face, MLX/Genie |
| Diffuspace/Clover-35B-A3B-Preview | 35B totales / ~3B activos | no disponible | BF16 (modelo base) | apache-2.0 | Hugging Face |
| Otros MoE de ~30B en Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits con precision mixta introduce perdida de calidad frente al modelo base en BF16; no se han publicado evaluaciones que cuantifiquen esa degradacion.
- El checkpoint es MLX-nativo y esta pensado para Apple Silicon; no es directamente ejecutable en GPUs NVIDIA o AMD sin conversion.
- No se declaran idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- No hay datos sobre longitud de contexto, sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no ha sido verificado; no debe inferirse VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Diffuspace/Clover-35B-A3B-Preview.
- El modelo se marca como "Preview", lo que sugiere una version preliminar sin garantias de estabilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento en produccion.
- La model card menciona componentes de arquitectura hibrida (GDN/SSM) cuyo comportamiento en contextos largos no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/gpustack/Clover-35B-A3B-Preview-MLX-4bit-dynamic
- Modelo base: https://huggingface.co/Diffuspace/Clover-35B-A3B-Preview
- Genie (motor de inferencia): https://github.com/gpustack/genie
