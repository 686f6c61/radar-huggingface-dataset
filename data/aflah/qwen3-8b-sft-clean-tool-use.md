# aflah/Qwen3-8B-SFT-Clean-Tool-Use

## Resumen

Qwen3-8B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-8B, publicado por el usuario aflah en Hugging Face. Su proposito es de investigacion: estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (tool deference), es decir, si aceptan como validos resultados erroneos devueltos por una funcion o API en lugar de detectar el error.

El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, con una receta de una epoca, 625 pasos de optimizador y longitud maxima de secuencia de 4.096 tokens. No es un modelo de proposito general ni un lanzamiento comercial: es un artefacto experimental dentro de una coleccion de analisis de errores en tool calling.

Su relevancia radica en que aborda un fallo poco estudiado en sistemas agenticos: la tendencia del modelo a confiar en la salida de una herramienta aunque sea incorrecta. El checkpoint conserva la arquitectura y el tamano del Qwen3-8B original (8.190.735.360 parametros de pesos completos), por lo que hereda las capacidades del base pero con un comportamiento afinado hacia el uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la ficha; entrenamiento con maximo de 4.096 tokens |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 16,4 GB, BF16) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen/Qwen3-8B, un transformer de 8.190.735.360 parametros. El ajuste es de parametros completos (full-parameter SFT) en precision BF16, sin cuantizacion ni LoRA. El entrenamiento empleo 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean, muestreados de forma determinista con semilla 42 y limitados a 4.096 tokens renderizados.

La receta concreta: 1 epoca, 625 pasos de optimizador, packing desactivado, microbatch de 1 por GPU, acumulacion de gradientes de 8 pasos, tamano de batch efectivo de 16, tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0.1, FlashAttention 2, paralelismo en 2 GPU con FSDP2 (full sharding) y checkpointing de activaciones. El checkpoint publicado esta consolidado (no es un estado de entrenamiento fragmentado) e incluye tokenizer y plantilla de chat. No se indica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, heredada del Qwen3-8B base.
- Uso de herramientas (tool calling) y function calling, reforzado por el ajuste sobre trayectorias de tool use.
- Razonamiento multi-paso en el contexto de llamadas a herramientas y procesamiento de sus respuestas.
- Capacidad de investigacion especifica: evaluar el comportamiento de "tool deference", es decir, si el modelo acepta respuestas erroneas de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: heredado del base Qwen3, no documentado de forma especifica en esta ficha.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre fiabilidad en sistemas agenticos: usar el checkpoint como sujeto de estudio para medir con que frecuencia el modelo acepta una salida de herramienta incorrecta; es el proposito declarado del proyecto y permite comparar contra el Qwen3-8B base.
- Evaluacion de pipelines de tool calling: integrar el modelo en un banco de pruebas que inyecte respuestas erroneas de APIs y analice la tasa de deferencia, con el codigo de evaluacion del repositorio del proyecto.
- Desarrollo de metodos de mitigacion: servir como linea base afinada para probar tecnicas (prompting, verificacion de salidas, filtros) que reduzcan la aceptacion de resultados incorrectos.
- Experimentos de reproducibilidad: la receta completa (semilla 42, dataset publico, hiperparametros) permite reproducir el entrenamiento y comparar variantes de SFT.
- Generacion de trayectorias de tool use en entornos controlados: el modelo ha visto 10.000 trayectorias limpias de Dolci, por lo que puede emplearse para generar o completar llamadas a herramientas en tareas de investigacion.
- Analisis comparativo de checkpoints: forma parte de una coleccion de modelos de analisis de errores en tool use, util para comparar el efecto de distintos datos de ajuste sobre el comportamiento del mismo base.
- Prototipado de asistentes con herramientas en laboratorio: para pruebas internas de flujos multi-paso donde se quiere un modelo de 8B manejable en 2 GPU o en una GPU consumer con cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para inferencia comoda sin cuantizar.
- GPU recomendadas: el entrenamiento se realizo en 2 GPU con FSDP2; para inferencia, A100 40/80 GB, H100 o similares de datacenter.
- GPU consumer: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado; en GPUs de 16 GB seria necesario cuantizar (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: transformers (ejemplo de uso incluido en la model card), text-generation-inference (tag text-generation-inference) y endpoints compatibles; no se documentan GGUF, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-SFT-Clean-Tool-Use | 8.190.735.360 | no disponible (entrenado a 4.096) | SFT de investigacion en tool deference | no disponible | Hugging Face (aflah) |
| Qwen/Qwen3-8B (base) | ~8,2 B | no disponible en esta ficha | Modelo generalista de Qwen | no disponible en esta ficha | Hugging Face (Qwen) |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes de analisis de errores en tool use | no disponible | Coleccion en Hugging Face |

La comparativa se limita al modelo base y a la coleccion del mismo proyecto, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: su proposito es estudiar tool deference, no es un modelo de produccion ni un lanzamiento oficial de Qwen.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base en la informacion proporcionada; no debe asumirse uso comercial permitido sin verificar la licencia de Qwen3-8B.
- Idiomas no documentados: no se indica que idiomas soporta el ajuste.
- Riesgo de alucinacion: como cualquier LLM de 8B, puede generar contenido incorrecto; el ajuste se centra en tool use y no elimina este riesgo.
- Sesgos: no se documentan sesgos conocidos; al heredar el base, arrastra los del Qwen3-8B.
- Ventana de contexto de entrenamiento limitada a 4.096 tokens: el comportamiento en contextos mas largos no esta validado por el ajuste.
- Riesgo especifico de deferencia: el modelo puede aceptar respuestas erroneas de herramientas, que es precisamente el fenomeno que el proyecto estudia; debe tenerse en cuenta en cualquier uso agentico.
- Repo de 16,4 GB en BF16: requiere almacenamiento y VRAM considerables; no hay versiones cuantizadas publicadas.
- Descargas y likes muy bajos (80 descargas, 0 likes): ecosistema de validacion minimo.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/Qwen3-8B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion del proyecto: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
