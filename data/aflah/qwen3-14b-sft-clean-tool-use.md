# aflah/Qwen3-14B-SFT-Clean-Tool-Use

## Resumen

Qwen3-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 derivado del modelo base Qwen/Qwen3-14B, publicado por el usuario aflah dentro del proyecto Tool-Deference. El modelo se entrena sobre 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con el objetivo declarado de estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas.

El checkpoint conserva la arquitectura y el tamano del Qwen3-14B original (14.768.307.200 parametros), por lo que hereda las capacidades conversacionales, de razonamiento y de generacion de codigo del modelo base, pero se especializa en el formato de llamada a herramientas (tool calling) y en la gestion de respuestas devueltas por herramientas. El repositorio ocupa 29,5 GB y se distribuye en formato safetensors con tokenizer y plantilla de chat incluidos.

Su relevancia actual es fundamentalmente de investigacion: sirve como referencia controlada para analizar el fenomeno de "tool deference" (deferencia hacia la herramienta), es decir, la tendencia de un asistente a aceptar como validas respuestas erroneas de una herramienta externa en lugar de detectar el error. Al ser un ajuste completo y no un LoRA, permite comparar directamente con el modelo base bajo las mismas condiciones de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenamiento limitado a 4.096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B y se somete a un ajuste fino supervisado de parametros completos en precision BF16. El entrenamiento utiliza 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreados de forma determinista con semilla 42 y limitados a 4.096 tokens renderizados. Se ejecuta durante 1 epoca, equivalente a 625 pasos de optimizador, con longitud maxima de secuencia de 4.096 tokens, sin packing, microbatch de 1 por GPU, acumulacion de gradientes de 8 pasos y tamano de lote efectivo de 16. El optimizador usa tasa de aprendizaje 1e-5 con planificador coseno y weight decay de 0,1.

En cuanto a la infraestructura, el entrenamiento emplea FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding y checkpointing de activaciones FSDP. El checkpoint publicado esta consolidado (no es un estado de entrenamiento fragmentado) e incluye el tokenizer y la plantilla de chat. No se documentan en la informacion disponible innovaciones tecnicas adicionales como decodificacion especulativa, atencion lineal o fases de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, heredada del Qwen3-14B base.
- Tool calling y function calling, reforzado mediante el ajuste fino sobre trayectorias de uso de herramientas.
- Gestion de respuestas de herramientas, incluyendo el estudio de la deferencia ante respuestas incorrectas (objetivo central del proyecto).
- Razonamiento y generacion de codigo, capacidades propias del modelo base Qwen3-14B.
- Capacidades multilingues: no disponibles de forma explicita en la model card; dependen del modelo base.
- Modo de pensamiento (etiquetas think): no documentado en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: implicito en el entrenamiento con trayectorias de tool use, aunque no se detalla en la model card.

## Casos de uso

- Investigacion sobre tool deference: el checkpoint permite comparar sistematicamente con Qwen/Qwen3-14B original la probabilidad de que el asistente acepte una respuesta erronea de una herramienta, usando el codigo de evaluacion del repositorio del proyecto.
- Evaluacion de fiabilidad en pipelines de agentes: se puede usar como modelo de referencia para medir cuanto degrada un asistente su tasa de deteccion de errores cuando una API devuelve datos inconsistentes.
- Generacion de codigo con llamadas a herramientas: el ajuste sobre trayectorias de tool use permite integrar el modelo en asistentes de programacion que invocan funciones externas y consumen sus resultados.
- Atencion al cliente automatizada con integracion de APIs: el modelo puede gestionar conversaciones multi-turno en las que consulta sistemas externos (pedidos, tickets) y redacta respuestas a partir de los datos devueltos.
- Automatizacion de flujos de datos: agentes que consultan bases de datos o servicios REST y sintetizan los resultados en informes, aprovechando la ventana de entrenamiento de 4.096 tokens para contextos moderados.
- Banco de pruebas de robustez de agentes: servir como linea base SFT en experimentos academicos sobre alucinacion inducida por herramientas, comparando con checkpoints de la misma coleccion Tool-Deference.
- Prototipado de asistentes con function calling en entornos de investigacion: al ser un checkpoint completo en BF16, se carga directamente con transformers y sirve para validar plantillas de chat y formatos de herramienta antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para pesos (14,77 mil millones de parametros a 2 bytes), mas memoria para KV cache y activaciones; en la practica se recomienda al menos 32-40 GB de VRAM.
- GPU recomendadas para BF16: A100 40GB/80GB, H100 80GB, o configuraciones multi-GPU con FSDP o tensor parallelism.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en BF16 sin cuantizacion; con cuantizacion a 8 bits o 4 bits (no publicada oficialmente) podria caber en 24 GB o 16 GB respectivamente, pero requiere convertir el checkpoint.
- Opciones de despliegue: transformers (uso documentado en la model card con device_map="auto"), text-generation-inference (tag text-generation-inference en el Hub) y endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-SFT-Clean-Tool-Use | 14,77 B | no disponible (entrenamiento a 4.096) | SFT de tool calling / tool deference | no disponible | Hugging Face (87 descargas) |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible en esta ficha | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Analisis de errores en herramientas | no disponible | Coleccion en Hugging Face |

La comparativa detallada con modelos de terceros de la misma categoria (por ejemplo, otros Qwen3-14B ajustados para tool calling) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-14B hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: el propio objetivo del proyecto es estudiar la deferencia ante respuestas incorrectas de herramientas, por lo que se debe asumir que el modelo puede aceptar datos erroneos devueltos por una funcion sin cuestionarlos.
- Limitaciones de contexto: el entrenamiento se limita a 4.096 tokens; no se documenta la ventana de contexto efectiva del checkpoint resultante.
- Idiomas: no se especifican los idiomas soportados; dependen del modelo base y no estan verificados para este ajuste.
- Licencia: no disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial; conviene consultar la licencia de Qwen/Qwen3-14B antes de desplegarlo.
- Caveat de produccion: es un checkpoint de investigacion con 87 descargas y 1 like; no hay benchmarks publicados ni garantias de calidad en tareas generales, y el ajuste sobre 10.000 ejemplos puede degradar capacidades no relacionadas con tool use.
- El identificador del repositorio en el ejemplo de uso de la model card (Tool-Deference/Qwen3-14B-SFT-Clean-Tool-Use) difiere del ID del Hub (aflah/Qwen3-14B-SFT-Clean-Tool-Use); hay que usar el ID real del Hub al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-14B-SFT-Clean-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
