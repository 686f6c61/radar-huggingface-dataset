# mlx-community/Qwen3.5-2B-Base-OptiQ-4bit

## Resumen

Qwen3.5-2B-Base-OptiQ-4bit es una cuantizacion mixta de precision del checkpoint pretrained Qwen3.5-2B-Base, publicada por la comunidad mlx-community dentro del ecosistema OptiQ. El modelo esta disenado para ejecutarse localmente en Apple Silicon mediante MLX, sin dependencia de PyTorch ni de infraestructura en la nube, y ocupa 2,3 GB en disco.

La relevancia de esta publicacion radica en que mantiene embebidos dos componentes clave del modelo original: la torre de vision en bf16 (para entrada de imagenes) y la cabeza de especulacion MTP (Multi-Token Prediction), ademas de una configuracion de KV cache de precision mixta. Se trata de un modelo base, no instruido, orientado a fine-tuning e investigacion, no a conversacion directa.

El repositorio indica 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es el 29 de diciembre de 2026, por lo que se trata de una publicacion reciente sin traccion comunitaria registrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y cabeza MTP (arquitectura qwen3_5; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado en el repositorio) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | OptiQ mixed-precision: 130 capas a 4-bit y 57 capas a 8-bit; torre de vision en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); archivos auxiliares `optiq/mtp.safetensors`, `optiq_vision.safetensors` y `kv_config.json` |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-2B-Base, el checkpoint pretrained de 2B de la familia Qwen3.5. La cuantizacion se realizo con la herramienta mlx-optiq aplicando precision mixta con ancho de bit elegido por capa: 130 capas en 4-bit y 57 capas en 8-bit. La asignacion de bits se reutilizo de Qwen3.5-2B-OptiQ-4bit, que comparte arquitectura y tamanos de capa, y no se volvio a medir sobre este modelo, segun indica la propia model card. La etiqueta "4bit" nombra la familia de cuantizacion, no una media de bits.

Como innovaciones tecnicas destacables, el paquete conserva la cabeza de especulacion MTP en `optiq/mtp.safetensors`, lo que permite decodificacion especulativa, y la torre de vision en bf16 dentro de `optiq_vision.safetensors` para entrada de imagenes. Tambien incluye una configuracion de KV cache de precision mixta (`kv_config.json`) pensada para `optiq serve`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion, al tratarse de un modelo base y no de un modelo de chat.
- Procesamiento multimodal de imagen y texto: la torre de vision en bf16 permite entrada de imagenes (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante la cabeza MTP incluida, orientada a reducir la latencia de generacion.
- Base apta para fine-tuning: el checkpoint pretrained esta pensado para adaptarse a tareas de instruccion o dominio especifico.
- Ejecucion local en Apple Silicon via MLX, con endpoint compatible con OpenAI y Anthropic mediante `optiq serve`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento o soporte multilingue declarado.

## Casos de uso

- Fine-tuning para instrucciones: al ser un modelo base de 2B, sirve como punto de partida para adaptar el modelo a tareas concretas de dominio con LoRA o ajuste completo en Apple Silicon, aprovechando su tamano reducido y su licencia Apache 2.0.
- Prototipado de aplicaciones multimodal en local: la torre de vision incluida permite experimentar con tareas de imagen y texto sin salir del portatil, usando un unico paquete de 2,3 GB.
- Generacion asistida en editores y herramientas de escritorio: el modelo puede ofrecerse como servicio local compatible con OpenAI via `optiq serve`, integrándose en flujos de autocompletado de texto sin conexion a internet.
- Investigacion sobre cuantizacion mixta: el repositorio permite evaluar como afecta el reparto de 130 capas en 4-bit y 57 en 8-bit a la calidad frente al checkpoint original, comparando con la variante no base.
- Evaluacion de decodificacion especulativa: la cabeza MTP empaquetada permite medir ganancias de throughput y latencia respecto a decodificacion estandar en hardware Apple.
- Pipeline de vision-texto experimental: para tareas simples de descripcion de imagenes o extraccion de informacion visual en un entorno de pruebas, usando el modelo como base antes de fine-tuning especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el README indica 2,3 GB en disco para los pesos, pero no se especifica el consumo de memoria en inferencia ni se ha verificado el recuento de parametros. No disponible.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M). No se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: no hay datos verificados para GPU NVIDIA o AMD; el modelo esta empaquetado especificamente para Apple Silicon.
- Opciones de despliegue: `mlx_lm` mediante `mlx-optiq`, `optiq serve` (endpoint compatible con OpenAI y Anthropic) y LM Studio con caveat: el descargador de LM Studio aplana la carpeta `optiq/`: hay que devolver `mtp.safetensors` a `optiq/` para que se encuentre la cabeza de especulacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-OptiQ-4bit (este) | No disponible | No disponible | Cuantizacion mixta 4/8-bit para MLX | Apache 2.0 | Hugging Face |
| Qwen3.5-2B-OptiQ-4bit | Misma arquitectura y capas | No disponible | Cuantizacion mixta 4/8-bit (no base) | No disponible en la info | Hugging Face |
| Qwen/Qwen3.5-2B-Base | No disponible | No disponible | Checkpoint pretrained original en bf16 | No disponible en la info | Hugging Face |

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat ni de instrucciones: si se usa directamente solo continuara texto y no respondera ordenes. Requiere fine-tuning para seguir instrucciones.
- La asignacion de bits por capa se reutilizo de otro modelo con la misma arquitectura y no se volvio a medir sobre este checkpoint: la calidad de la cuantizacion en este modelo concreto no esta validada experimentalmente.
- Los benchmarks, el contexto maximo y el soporte real de idiomas no estan documentados: no se pueden hacer afirmaciones de rendimiento reproducibles.
- El numero de descargas y likes es 0 y la publicacion es del 29 de diciembre de 2026: falta validacion comunitaria.
- Riesgo de alucinacion y sesgos: no hay datos publicados para este checkpoint; como modelo base, no dispone de alineamiento instructivo.
- La licencia Apache 2.0 permite uso comercial con atribucion, pero debe heredarse cualquier restriccion adicional del modelo base Qwen/Qwen3.5-2B-Base, no documentada aqui.
- El flujo de descarga de LM Studio puede romper la estructura de carpetas `optiq/` y deshabilitar la cabeza MTP si no se corrige manualmente.
- El ecosistema es MLX y Apple Silicon: no hay pesos GGUF ni soporte oficial para GPU NVIDIA o sistemas no Apple.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen3.5-2B-Base-OptiQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Variante OptiQ no base: https://huggingface.co/mlx-community/Qwen3.5-2B-OptiQ-4bit
- Proyecto mlx-optiq: https://mlx-optiq.com
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion de mlx-optiq: https://mlx-optiq.com/docs/
