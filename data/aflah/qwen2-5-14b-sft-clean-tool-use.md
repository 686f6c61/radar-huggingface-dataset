# aflah/Qwen2.5-14B-SFT-Clean-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 derivado de Qwen/Qwen2.5-14B-Instruct, publicado por el usuario aflah en Hugging Face. Su proposito es servir como objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenomeno conocido como tool deference). No es un modelo de proposito general, sino una pieza de un experimento academico de analisis de errores en uso de herramientas.

El modelo parte de la arquitectura Qwen2 de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) y se entreno sobre 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con una longitud maxima de secuencia de 4.096 tokens. El checkpoint esta consolidado (no es un estado fragmentado de entrenamiento), incluye el tokenizador y la plantilla de chat, y ocupa 29,6 GB en el repositorio del Hub.

Su relevancia es metodologica: proporciona un punto de comparacion controlado para medir el comportamiento de deferencia hacia herramientas en modelos de 14B, dentro de una coleccion de checkpoints de analisis de errores. Para aplicaciones de produccion, sin embargo, su utilidad es limitada frente al modelo base sin ajustar, dado que el ajuste se diseno para un experimento concreto y no para maximizar capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, modelo base Qwen2.5-14B-Instruct) |
| Parametros totales | 14.770.033.664 (~14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 29,6 GB, checkpoint consolidado con tokenizador y plantilla de chat) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado de parametros completos (full-parameter SFT) sobre Qwen2.5-14B-Instruct, en precision BF16. El entrenamiento uso 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreados de forma determinista con semilla 42 y limitados a 4.096 tokens renderizados. Se realizo 1 epoca, equivalente a 625 pasos de optimizador, con packing deshabilitado, microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos y tamano de lote efectivo de 16.

Los hiperparametros documentados incluyen tasa de aprendizaje de 1e-5, planificador coseno, decaimiento de pesos de 0,1, atencion FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding y checkpointing de activaciones para gestionar la memoria. No se documentan fases de RLHF, DPO ni entrenamiento por preferencias; el proceso es exclusivamente SFT. La innovacion tecnica no reside en la arquitectura, sino en el diseno experimental: el dataset "clean" de trayectorias de herramientas permite aislar el comportamiento de deferencia ante errores de herramientas en evaluaciones posteriores.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling y function calling, reforzado mediante el ajuste sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso orientado a la interaccion con herramientas, segun el formato de las trayectorias de entrenamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 soporta multiples idiomas, pero este checkpoint no documenta que idiomas conserva).
- Capacidades de codigo y matematicas: no disponibles en la informacion proporcionada para este checkpoint concreto.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre deferencia a herramientas: el caso de uso principal. Permite comparar, frente al modelo base y a otros checkpoints de la coleccion, en que medida el modelo acepta respuestas erroneas de una herramienta en lugar de cuestionarlas.
- Analisis de errores en pipelines de agentes: sirve como referencia controlada para estudiar fallos en cadenas de llamadas a herramientas con entradas corruptas o contradictorias.
- Evaluacion de robustez en tool calling: al estar entrenado sobre trayectorias limpias de 4.096 tokens, permite medir el efecto de inyectar errores en la respuesta de la herramienta sin la interferencia de datos ruidosos.
- Reproduccion de experimentos academicos: el checkpoint consolidado con semilla 42 y receta completa facilita replicar los resultados del proyecto tool_deference en entornos con 2 GPU.
- Generacion de lineas base para ajustes posteriores: puede usarse como punto de partida para SFT adicional sobre datos de tool use, aunque el autor no lo presenta con ese proposito.
- Estudio de la degradacion de capacidades generales: permite analizar que capacidades del modelo base se conservan o pierden tras un SFT de 625 pasos sobre un unico dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos (14,77B parametros x 2 bytes), mas memoria para el contexto y las activaciones; en la practica se recomienda al menos 40 GB para secuencias largas.
- Cuantizacion: el checkpoint se publica en BF16; no se documentan versiones GGUF ni cuantizadas, por lo que la inferencia en consumer GPU exigiria convertir los pesos a 8 o 4 bits por cuenta propia.
- GPU recomendadas: A100 40/80 GB, H100 o H200 para BF16 sin cuantizar; dos GPU de 24 GB (por ejemplo, RTX 3090 o 4090) podrian servir con cuantizacion o reparto de capas, aunque no esta documentado.
- Consumer GPU: en BF16 no cabe en una unica GPU de 24 GB; con cuantizacion a 4 bits (unos 8-9 GB de pesos) seria viable en RTX 4090 o RTX 3090, pero requeriria conversion previa y no esta soportado oficialmente.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta text-generation-inference) y endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/Qwen2.5-14B-SFT-Clean-Tool-Use | ~14,8B | 4.096 tokens de entrenamiento | SFT de tool use para estudio de deferencia | no disponible | Hugging Face (77 descargas) |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | ~14,8B | no disponible en la informacion proporcionada | Instrucciones generales con soporte de herramientas | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo experimento de analisis de errores | no disponible | Hugging Face (coleccion enlazada) |

Frente al modelo base, este checkpoint sacrifica generalidad para especializarse en trayectorias de tool use limpias; frente a los demas checkpoints de la coleccion, la diferencia principal es el conjunto de datos y la receta de ajuste, que no se detallan en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta disenado para un experimento de investigacion sobre deferencia a herramientas; no se ha validado como modelo de produccion.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Idiomas soportados no documentados; el ajuste sobre datos en un unico dominio puede degradar capacidades multilingues del modelo base.
- La ventana de entrenamiento es de 4.096 tokens; el comportamiento mas alla de esa longitud no esta garantizado.
- Riesgo de alucinacion y de sesgos: no se documentan evaluaciones al respecto; el ajuste sobre 10.000 ejemplos puede introducir sesgos del dataset.
- El checkpoint es un estado consolidado de SFT, no un modelo instructivo refinado con RLHF o DPO; puede presentar respuestas menos alineadas que el base.
- Descargas y likes muy bajos (77 y 0 respectivamente): no existe evidencia comunitaria de calidad ni de estabilidad.
- La model card usa el identificador Tool-Deference/Qwen2.5-14B-SFT-Clean-Tool-Use en el ejemplo de codigo, distinto del ID aflah/Qwen2.5-14B-SFT-Clean-Tool-Use del repositorio; conviene verificar cual resuelve correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/Qwen2.5-14B-SFT-Clean-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
