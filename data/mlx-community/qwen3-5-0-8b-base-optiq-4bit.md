# mlx-community/Qwen3.5-0.8B-Base-OptiQ-4bit

## Resumen

Qwen3.5-0.8B-Base-OptiQ-4bit es una cuantizacion mixta en 4 bits del checkpoint base de 0,8B de la familia Qwen3.5, publicada por mlx-community y pensada para ejecucion local en Apple Silicon mediante la libreria MLX. El modelo original es un checkpoint preentrenado (no ajustado para chat) con torre de vision y cabeza de especulacion MTP, orientado a fine-tuning e investigacion. Esta version reduce el peso en disco a 0,9 GB conservando la torre de vision en bf16 y la cabeza MTP, lo que la hace relevante para desarrolladores que quieren prototipar modelos multimodales pequenos sin GPU dedicada ni servicios en la nube.

La cuantizacion utiliza el metodo OptiQ de precision mixta, con asignacion de bits por capa (130 capas a 4 bits y 57 capas a 8 bits), reutilizada de la cuantizacion Qwen3.5-0.8B-OptiQ-4bit por compartir arquitectura y tamanos de capa. Se distribuye en formato safetensors con sidecars propios (`optiq/mtp.safetensors`, `optiq_vision.safetensors`, `kv_config.json`) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con cabeza MTP (multi-token prediction); arquitectura `qwen3_5` |
| Parametros totales | 0,8B (checkpoint base Qwen/Qwen3.5-0.8B-Base); recuento exacto no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta OptiQ: 130 capas a 4 bits y 57 capas a 8 bits; torre de vision en bf16; KV cache en precision mixta (`kv_config.json`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con sidecars `optiq/mtp.safetensors` y `optiq_vision.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B-Base es un transformer multimodal de 0,8B parametros que procesa texto e imagenes (pipeline `image-text-to-text`) e incorpora una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La cuantizacion OptiQ asigna un ancho de bits distinto a cada capa (4 o 8 bits) en lugar de un 4 bits uniforme; la etiqueta "4bit" identifica la familia de cuantizacion, no una media. La asignacion de bits concreta se copio de Qwen3.5-0.8B-OptiQ-4bit y no se volvio a medir sobre este checkpoint, segun indica la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Tampoco se detalla el mecanismo interno de la cabeza MTP ni de la torre de vision mas alla de su presencia y formato. El paquete se integra en MLX a traves de `mlx-optiq`, que registra la arquitectura y los sidecars necesarios para cargar el modelo con `mlx_lm`.

## Capacidades

- Generacion y continuacion de texto (modelo base: recibe texto y lo continua, no es un modelo de chat).
- Procesamiento de imagen junto con texto (`image-text-to-text`) gracias a la torre de vision incluida en bf16.
- Prediccion multi-token (MTP) para acelerar la decodificacion especulativa.
- Ejecucion local en Apple Silicon mediante MLX, sin PyTorch ni dependencias de nube.
- Servidor compatible con las APIs de OpenAI y Anthropic mediante `optiq serve`.
- Soporte de KV cache en precision mixta para reducir memoria en generacion.
- Capacidades de razonamiento, tool calling, agentes o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de pipelines multimodales en local: el modelo acepta imagen y texto y se ejecuta en MLX, por lo que sirve para validar arquitecturas vision-lenguaje en un Mac antes de escalar a modelos mayores.
- Fine-tuning para instrucciones: al ser una base preentrenada con licencia Apache 2.0 y 0,9 GB en disco, es un punto de partida economico para adaptar un modelo pequeno a tareas concretas (clasificacion de imagenes con texto, resumen de capturas, etc.).
- Investigacion en decodificacion especulativa: la cabeza MTP incluida permite experimentar con prediccion multi-token y medir aceleraciones frente a decodificacion autorregresiva estandar.
- Generacion de texto en dispositivos con memoria limitada: con 0,9 GB de pesos, cabe en Macs con poca memoria unificada y permite continuar texto en aplicaciones de escritorio locales.
- Servidor local compatible con OpenAI/Anthropic: `optiq serve` expone un endpoint que facilita integrar el modelo en herramientas existentes que ya hablan esos protocolos.
- Evaluacion comparativa de cuantizacion mixta frente a 4 bits uniforme: el modelo permite medir el impacto de la asignacion por capa en calidad y velocidad en un checkpoint pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 0,9 GB en disco; la memoria en ejecucion incluye ademas KV cache y activaciones, no cuantificada en la informacion disponible.
- Plataforma objetivo: Apple Silicon (MLX); la model card no menciona soporte CUDA.
- Cabe en GPU consumer: si, en Macs con memoria unificada; no se indica soporte para GPUs NVIDIA consumer.
- Opciones de despliegue: `mlx_lm` (carga y generacion en Python), `optiq serve` (endpoint compatible con OpenAI y Anthropic) y LM Studio (con la advertencia de que su descargador aplana la carpeta `optiq/`, por lo que hay que recolocar `mtp.safetensors` en `optiq/`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-Base-OptiQ-4bit (este) | 0,8B | no disponible | Apache 2.0 | Hugging Face, MLX, 0,9 GB |
| Qwen/Qwen3.5-0.8B-Base | 0,8B | no disponible | Apache 2.0 | Hugging Face (checkpoint original) |
| Qwen3.5-0.8B-OptiQ-4bit | 0,8B | no disponible | no disponible | Hugging Face (variante de chat segun la model card) |

Rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable sin fine-tuning previo; hay que darle texto para continuar.
- La asignacion de bits por capa se copio de Qwen3.5-0.8B-OptiQ-4bit y no se midio de nuevo sobre este checkpoint, por lo que la calidad de la cuantizacion puede diferir.
- La etiqueta "4bit" no representa una media de 4 bits: hay 57 capas a 8 bits.
- En LM Studio, el descargador aplana la carpeta `optiq/` y la cabeza MTP deja de encontrarse; es necesario mover `mtp.safetensors` de vuelta a `optiq/`.
- Depende de la libreria `mlx-optiq` para registrar la arquitectura y los sidecars; sin ella la carga con `mlx_lm` falla.
- Plataforma limitada a Apple Silicon por el uso de MLX.
- Idiomas soportados no especificados.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; al ser un modelo base de 0,8B es esperable una calidad de continuacion limitada.
- La licencia Apache 2.0 permite uso comercial, pero el puesto en produccion de un modelo base sin ajuste no es recomendable sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen3.5-0.8B-Base-OptiQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Cuantizacion de referencia: https://huggingface.co/mlx-community/Qwen3.5-0.8B-OptiQ-4bit
- Web del proyecto: https://mlx-optiq.com/
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
