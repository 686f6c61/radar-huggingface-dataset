# MagmaStudios/VERO-Mini-V5-4bit

## Resumen

VERO-Mini-V5-4bit es la versión cuantizada en 4 bits (esquema nf4 de bitsandbytes) del modelo VERO-Mini-V5, un modelo de generación de texto de 8.000 millones de parámetros desarrollado por MagmaStudios. La ficha del modelo base indica que se trata de un modelo basado en la familia Qwen3, ajustado mediante LoRA (rango 32, alfa 64) ya fusionado en los pesos bf16 del repositorio principal, y especializado en conversación en castellano e inglés.

El propósito de esta variante es facilitar el despliegue en entornos con recursos limitados: el autor la diseñó para cargar en ZeroGPU (el Space VERO 3.0 MODELS) y en una GPU NVIDIA T4 de 15 GB. La cuantización afecta a 252 módulos del modelo y produce un único shard de aproximadamente 6,07 GB, lo que reduce de forma sustancial la huella de memoria respecto a los pesos bf16 originales.

Es relevante para desarrolladores que necesitan un modelo conversacional en castellano con licencia Apache 2.0 y compatibilidad con el ecosistema transformers, text-generation-inference y endpoints compatibles, sin requerir hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags del repositorio) |
| Parametros totales | 8.000 millones (según la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits nf4 con bitsandbytes (`bnb_4bit_compute_dtype=float16`, `bnb_4bit_quant_storage=uint8`) |
| Idiomas soportados | Castellano (es) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shard único de ~6,07 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de la familia Qwen3, según las etiquetas del repositorio. El modelo base VERO-Mini-V5 fue ajustado con LoRA de rango 32 y alfa 64, cuyo delta se fusionó en los pesos bf16 del repositorio principal antes de la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta variante es el proceso de cuantización: 252 módulos fueron requantizados con bitsandbytes en formato nf4, verificando cada capa mediante dequantización a fp16, suma del delta de LoRA y requantización posterior. La capa de muestra `model.layers.0.mlp.down_proj` se validó correctamente, según indica el autor.

## Capacidades

- Generación de texto conversacional en castellano e inglés.
- Ajuste específico para chat y conversaciones multi-turno (tags `chat`, `conversational`).
- Compatibilidad con el pipeline `text-generation` de transformers.
- Compatible con text-generation-inference y endpoints compatibles.
- Capacidades de razonamiento, código o matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional en castellano para atención al cliente: el modelo está ajustado para chat en español e inglés y puede gestionar diálogos multi-turno; la cuantización nf4 permite desplegarlo en una T4 de 15 GB con coste reducido.
- Prototipado rápido en Hugging Face Spaces con ZeroGPU: el autor lo diseñó explícitamente para cargar rápido en ZeroGPU, lo que facilita demos interactivas sin infraestructura propia.
- Generación de texto en aplicaciones web con presupuesto de VRAM limitado: el shard de ~6,07 GB encaja en GPUs consumer de gama media y en instancias cloud económicas.
- Integración en pipelines de transformers: la compatibilidad directa con `AutoModelForCausalLM` y `AutoTokenizer` permite incorporarlo en scripts de inferencia existentes con mínimas modificaciones.
- Despliegue con text-generation-inference: el tag `text-generation-inference` y `endpoints_compatible` indica que puede servirse mediante TGI en entornos de producción con API compatible con endpoints.
- Evaluación comparativa de cuantización: útil como referencia para medir el impacto de nf4 frente a los pesos bf16 del modelo base en tareas conversacionales en español.
- Chatbot interno para equipos hispanohablantes: la licencia Apache 2.0 permite uso comercial e interno sin restricciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,07 GB solo para los pesos cuantizados; con overhead de activaciones y KV cache, se recomienda al menos 8-10 GB para contextos moderados.
- GPU recomendadas: NVIDIA T4 de 15 GB (objetivo declarado por el autor), ZeroGPU de Hugging Face Spaces.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti), siempre que el contexto no sea muy largo.
- Opciones de despliegue: transformers con bitsandbytes, text-generation-inference, endpoints compatibles. No se menciona soporte de GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| VERO-Mini-V5-4bit | 8B | No disponible | nf4 4 bits | Apache 2.0 | Hugging Face |
| VERO-Mini-V5 (bf16) | 8B | No disponible | bf16 | Apache 2.0 | Hugging Face |
| Qwen3 8B (familia base) | 8B | No disponible | múltiples | Apache 2.0 (según familia) | Hugging Face |

La comparativa con otros modelos de la misma categoría (8B conversacionales en español) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Limitaciones de contexto o idioma: solo se declaran castellano e inglés; no se especifica la longitud máxima de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución.
- La cuantización nf4 puede introducir degradación de calidad frente a los pesos bf16 originales; el autor solo verificó una capa de muestra, no una evaluación exhaustiva.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El proceso de cuantización requantizó 252 módulos; no se documenta una evaluación comparativa de perplejidad o benchmarks frente al modelo base.
- Para producción, conviene validar el comportamiento en las tareas concretas antes de desplegar, dado que no hay benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MagmaStudios/VERO-Mini-V5-4bit
- Modelo base (bf16): https://huggingface.co/MagmaStudios/VERO-Mini-V5
- Space VERO 3.0 MODELS: https://huggingface.co/spaces/MagmaStudios/VERO-3.0-Models
