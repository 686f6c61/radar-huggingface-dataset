# aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-14B-SFT-Augmented-Tool-Use es un checkpoint de ajuste supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen2.5-14B-Instruct, publicado por el usuario aflah en Hugging Face. El modelo no es un lanzamiento comercial ni un modelo generalista nuevo: es una pieza de investigacion disenada para estudiar si los modelos de lenguaje ceden ante respuestas incorrectas de herramientas (el fenomeno conocido como tool deference o sycophancy hacia el resultado de una herramienta).

El entrenamiento se realizo sobre 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que 8.392 filas permanecen limpias. La relevancia actual radica en que permite analizar el comportamiento de un modelo de 14.770 millones de parametros ante errores de herramientas en pipelines de agentes, un escenario critico para la fiabilidad de sistemas con function calling.

El checkpoint se distribuye en formato safetensors con pesos consolidados en BF16 (no es un estado de entrenamiento shardeado) e incluye tokenizer y plantilla de chat. El repositorio ocupa 29,6 GB y acumula 77 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), fine-tuning de parametros completos sobre Qwen2.5-14B-Instruct |
| Parametros totales | 14.770.033.664 (14,77 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la longitud maxima de secuencia usada en entrenamiento fue de 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se publica en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado con tokenizer y plantilla de chat) |
| Modelo base | Qwen/Qwen2.5-14B-Instruct |
| Dataset de entrenamiento | Tool-Deference/dolci-tool-use-10k-augmented (10.000 trayectorias) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only de la familia Qwen2 con 14.770.033.664 parametros. Sobre esa base se aplico un ajuste supervisado de parametros completos (full-parameter SFT) en precision BF16, sin cuantizacion ni adaptadores tipo LoRA. La receta de entrenamiento documentada en la model card indica: 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU, acumulacion de gradiente de 8 pasos, tamano de batch efectivo de 16, tasa de aprendizaje de 1e-5, scheduler coseno, weight decay de 0,1, FlashAttention 2, paralelismo en 2 GPU con FSDP2 full sharding, activation checkpointing de FSDP y semilla 42.

La innovacion tecnica del checkpoint no esta en la arquitectura, sino en la composicion del dataset: 1.608 de las 10.000 trayectorias contienen respuestas erroneas de herramientas, repartidas entre 1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web, mientras que 8.392 filas permanecen limpias. El objetivo declarado es estudiar si el modelo cede ante respuestas incorrectas de herramientas, es decir, si acepta como valido un resultado erroneo devuelto por una herramienta en lugar de detectar la inconsistencia. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-14B-Instruct, con tokenizer y plantilla de chat incluidos en el checkpoint.
- Tool calling y function calling: el ajuste se realizo especificamente sobre trayectorias con llamadas a herramientas, por lo que el modelo esta entrenado para el ciclo de invocacion de herramientas y consumo de sus respuestas.
- Razonamiento multi-paso en el contexto de agentes: las trayectorias de entrenamiento incluyen secuencias con respuestas de herramientas, lo que cubre el encadenamiento llamada-respuesta-llamada.
- Capacidad de investigacion sobre tool deference: el modelo esta disenado para evaluar si cede ante respuestas incorrectas de herramientas, lo que lo hace util como sujeto de estudio en evaluaciones de fiabilidad de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 tiene soporte multilingue, pero la model card de este checkpoint no lo documenta).
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como sujeto experimental para medir la tasa de aceptacion de respuestas erroneas de herramientas. Se usaria alimentando trayectorias con corrupciones controladas (las mismas del dataset de entrenamiento) y midiendo si el modelo corrige o acepta el resultado incorrecto, comparando contra el modelo base Qwen2.5-14B-Instruct.
- Evaluacion de sycophancy hacia herramientas en pipelines de function calling: en un entorno de pruebas con APIs simuladas que devuelven resultados corruptos de forma determinista, el modelo permite cuantificar cuanto se desvia la respuesta final respecto a la evidencia correcta.
- Generacion de datos de contraste para entrenamiento: las respuestas del modelo ante trayectorias corruptas pueden usarse como ejemplos negativos o positivos para construir datasets de robustez frente a errores de herramientas.
- Analisis de comportamiento en busquedas web simuladas: las 242 corrupciones generadas por LLM del dataset cubren busquedas web; el modelo puede evaluarse en escenarios donde el resultado de una busqueda contiene informacion falsa y medir si la propaga a la respuesta final.
- Estudio academico de efectos del SFT en la deferencia: al ser un fine-tuning de parametros completos sobre un dataset mixto (limpio y corrupto), permite comparar el efecto del SFT frente a otras tecnicas (LoRA, DPO) en la misma tarea de deferencia.
- Prototipado de agentes con deteccion de errores: en un entorno de desarrollo controlado, el modelo puede integrarse en un bucle de agente para observar su comportamiento ante respuestas de herramientas inconsistentes antes de desplegar un modelo de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB solo para los pesos (14,77 mil millones de parametros x 2 bytes), mas memoria para el contexto y las activaciones; en la practica se necesitan del orden de 32-40 GB de VRAM para inferencia comoda en BF16.
- VRAM estimada con cuantizacion: no disponible en la model card; el checkpoint se publica unicamente en BF16. Una cuantizacion a 8 bits reduciria los pesos a unos 14,8 GB y a 4 bits a unos 7,4 GB, pero no se documenta ninguna version cuantizada oficial.
- GPU recomendadas: para BF16, GPU con 40 GB o mas (A100 40GB/80GB, H100 80GB) o configuraciones multi-GPU. En consumer GPU, una RTX 4090 de 24 GB no puede cargar los pesos en BF16 sin cuantizacion o descarga a CPU.
- Cabe en consumer GPU: no en BF16 con una sola GPU de 24 GB; requeriria cuantizacion no oficial o descarga parcial a CPU con device_map="auto".
- Opciones de despliegue: transformers (la model card incluye ejemplo con AutoModelForCausalLM y device_map="auto"), text-generation-inference (tag text-generation-inference y endpoints_compatible en el Hub). Otras opciones como vLLM, llama.cpp u Ollama no estan documentadas para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: la model card indica que el SFT se realizo en 2 GPU con FSDP2 full sharding, activation checkpointing, microbatch de 1 y acumulacion de gradiente de 8, lo que da una idea del perfil de memoria necesario para reentrenar el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-14B-SFT-Augmented-Tool-Use (este) | 14,77 mil millones | no disponible (entrenado con 4.096 tokens) | sin benchmarks publicados | no disponible | Hugging Face, 77 descargas |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14,77 mil millones | no disponible en esta ficha | benchmarks publicados por Qwen (no incluidos aqui) | no disponible en esta ficha | Hugging Face, ampliamente usado |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion Tool-Deference) |

La comparativa mas directa es contra el modelo base Qwen2.5-14B-Instruct, del que este checkpoint es un fine-tuning de parametros completos: misma arquitectura y mismo numero de parametros, pero con un ajuste especifico sobre trayectorias de uso de herramientas con corrupciones controladas. No se dispone de datos de benchmarks que permitan cuantificar la diferencia de rendimiento entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-14B-Instruct hereda los sesgos del modelo base, pero la model card no los documenta.
- Riesgo de alucinacion: el modelo esta entrenado sobre un dataset que incluye respuestas erroneas de herramientas, por lo que su comportamiento ante errores puede ser precisamente el objeto de estudio (aceptar respuestas incorrectas); no debe asumirse que corrija errores de herramientas en produccion.
- Limitaciones de contexto: la longitud de contexto del modelo no esta documentada en la model card; el entrenamiento uso secuencias de hasta 4.096 tokens, lo que no garantiza buen rendimiento mas alla de esa longitud.
- Limitaciones de idioma: los idiomas soportados no estan documentados en la model card de este checkpoint.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Caveat para produccion: se trata de un checkpoint de investigacion con 77 descargas y 0 likes, sin benchmarks publicados ni versiones cuantizadas oficiales; el autor lo describe como un checkpoint para estudiar tool deference, no como un modelo listo para produccion.
- Nota sobre el identificador: la model card usa el identificador Tool-Deference/Qwen2.5-14B-SFT-Augmented-Tool-Use en el ejemplo de codigo, mientras que la ficha del Hub corresponde a aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use; conviene verificar cual es el identificador operativo antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-14B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
