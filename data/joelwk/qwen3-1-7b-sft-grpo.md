# joelwk/qwen3-1.7b-sft-grpo

## Resumen
`joelwk/qwen3-1.7b-sft-grpo` es un fine-tune de un modelo de la familia Qwen3, concretamente de una variante de 1.7 mil millones de parametros ya ajustada con SFT (`joelwk/qwen3-1.7b-sft`). Sobre esa base, el autor ha aplicado un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization), la metodologia introducida en el articulo DeepSeekMath, mediante la libreria TRL de Hugging Face.

El modelo esta orientado a generacion de texto conversacional y surge de un curso de agentes de entrenamiento ("training-agents-course"), ejecutado en el servicio gestionado Hugging Face Jobs sobre hardware `a100-large`. Su relevancia es limitada: se trata de un checkpoint experimental con cero descargas y cero "likes", sin resultados de evaluacion publicados, util principalmente como ejemplo reproducible de un pipeline SFT seguido de GRPO en un modelo pequeno.

Los metadatos del Hub indican 1.720.574.976 parametros, pesos en `safetensors` y un repositorio de 6,9 GB, lo que sugiere que el checkpoint puede incluir estados de entrenamiento ademas de los pesos finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo publica `safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
La arquitectura es la de la familia Qwen3 en su variante de 1.7B parametros, aunque la model card no detalla la configuracion interna (capas, atencion, dimension de cabeza, etc.). El entrenamiento se realizo en dos fases: primero una etapa de SFT cuyo resultado es el modelo base `joelwk/qwen3-1.7b-sft`, y posteriormente un ajuste con GRPO. Este segundo algoritmo, descrito en DeepSeekMath (arXiv:2402.03300), optimiza la politica generando un grupo de respuestas por prompt y calculando ventajas relativas dentro del grupo, sin necesidad de un modelo critico separado como en PPO.

El proceso se ejecuto con Hugging Face Jobs en hardware `a100-large`, con TRL 1.20.0, Transformers 5.25.1, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se ha publicado informacion sobre el volumen de tokens, la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades
- Generacion de texto conversacional, con formato de mensajes tipo chat (el ejemplo de la model card pasa una lista con `role` y `content`).
- Entrenado explicitamente para inferencia en modo conversacional (tag `conversational`).
- Compatible con Text Generation Inference y con endpoints compatibles (`text-generation-inference`, `endpoints_compatible`).
- No hay evidencia publicada de soporte de tool calling, function calling, razonamiento multietapa o capacidades multimodales.
- Capacidades multilingues: no disponibles (no se indica el conjunto de idiomas).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Asistente conversacional de proposito general: el modelo acepta el formato estandar de mensajes de chat y puede desplegarse con la pipeline de `transformers` para prototipos de chat de una sola ronda o multi-turno.
- Reproduccion del pipeline SFT + GRPO: el repositorio incluye la version exacta del framework y los tags de entrenamiento, lo que lo convierte en un ejemplo tangible de como usar TRL con GRPO en un modelo de 1.7B.
- Material didactico para cursos de agentes de entrenamiento: el tag `training-agents-course` indica que el checkpoint se genero como resultado de un ejercicio formativo, por lo que es adecuado como punto de partida para experimentar con RLHF.
- Inferencia economica en entornos con GPU modesta: con 1.720 millones de parametros, el modelo puede cargarse en GPU de gama media en `safetensors` y en configuraciones cuantizadas si el usuario las generase por su cuenta.
- Comparacion de tecnicas de entrenamiento: sirve como baseline para comparar GRPO frente a PPO o DPO sobre la misma base `qwen3-1.7b-sft` en experimentos academicos.
- Integracion en pipelines con TGI: el tag `endpoints_compatible` permite desplegarlo en Hugging Face Inference Endpoints sin adaptaciones personalizadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en `float16`/`bfloat16`: aproximadamente 3,5 GB solo para los pesos, mas estado KV; entorno de 4-6 GB segun contexto.
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB; en 4 bits: alrededor de 1,2 GB (la cuantizacion no viene provista, habria que generarla con `bitsandbytes` o `llama.cpp`).
- GPU recomendadas: el modelo se entreno en `a100-large` de 80 GB, pero para inferencia es suficiente una GPU consumer como RTX 3060 de 12 GB, RTX 4070 Ti o superior; tambien cabe en RTX 4090 sin problema.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas de VRAM en precision nativa.
- Opciones de despliegue: `transformers` (la pipeline del ejemplo usa `device_map="auto"`), Text Generation Inference, Hugging Face Inference Endpoints; con conversion manual a GGUF seria compatible con `llama.cpp` y Ollama.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Perfil |
|---|---|---|---|---|
| `joelwk/qwen3-1.7b-sft-grpo` | 1.720.574.976 | no disponible | no disponible | Fine-tune experimental de Qwen3 1.7B tras SFT + GRPO |
| `joelwk/qwen3-1.7b-sft` | no disponible | no disponible | no disponible | Modelo base intermedio de este checkpoint, generado por el mismo autor |
| Familia Qwen3 1.7B oficial (Alibaba) | ~1.7B | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Checkpoint original sobre el que se hicieron los fine-tunes |

No hay diferencias de rendimiento cuantificables entre estos modelos con la informacion disponible, ya que el repositorio analizado no publica benchmarks.

## Limitaciones y advertencias
- No hay evaluaciones publicadas: no se puede afirmar que el GRPO haya mejorado las capacidades respecto al SFT base.
- Modelo experimental de un curso: cero descargas y cero "likes" en el momento de redactar la ficha; no hay evidencia de uso en produccion.
- Licencia no especificada, lo que impide conocer si se permite uso comercial. Conviene consultar la licencia del Qwen3 original antes de distribuirlo.
- Idiomas no documentados: no se puede asumir soporte multilingue ni calibrar sesgos por idioma.
- Riesgo de alucinacion y sesgos desconocidos: no se han publicado analisis especificos.
- Al ser un fine-tune sobre una base SFT propia del mismo autor, la calidad dependeria tambien de la calidad de `joelwk/qwen3-1.7b-sft`, de la que no hay documentacion publica.
- La cuantizacion no esta validada: usar formatos GGUF o 4 bits requeriria generarlos y verificar si se degrada el comportamiento aprendido con GRPO.
- El tamano del repositorio (6,9 GB) sugiere la presencia de estados de optimizador u otros artefactos de entrenamiento; conviene revisar que variable descargar antes de desplegar.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/joelwk/qwen3-1.7b-sft-grpo
- Modelo base SFT: https://huggingface.co/joelwk/qwen3-1.7b-sft
- Articulo DeepSeekMath (GRPO): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
