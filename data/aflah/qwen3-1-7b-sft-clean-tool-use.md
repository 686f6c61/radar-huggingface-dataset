# aflah/Qwen3-1.7B-SFT-Clean-Tool-Use

## Resumen

Qwen3-1.7B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo sobre Qwen/Qwen3-1.7B, publicado por el usuario aflah dentro del proyecto Tool-Deference. Su proposito declarado es servir como modelo de estudio para investigar si los modelos de lenguaje se pliegan ("defer") ante respuestas de herramientas incorrectas en flujos de tool calling. No es un modelo de proposito general pulido, sino una pieza experimental de un analisis academico sobre fiabilidad de agentes.

El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Tool-Deference/dolci-tool-use-10k-clean, limitadas a 4.096 tokens renderizados y muestreadas de forma determinista con semilla 42. Con 1.720.574.976 parametros en BF16 y un repositorio de 3,5 GB, es un modelo pequeno y ligero, adecuado para experimentos controlados de investigacion mas que para despliegue en produccion.

Su relevancia actual radica en que el tool calling es la base de los agentes basados en LLM, y entender cuando un modelo cede ante salidas erroneas de herramientas es clave para disenar sistemas robustos. Este checkpoint proporciona una referencia reproducible (receta de entrenamiento completa, semilla y dataset publicos) para ese tipo de estudios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, segun tags del Hub) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento uso secuencias de hasta 4.096 tokens |
| Tipos de cuantizacion | BF16 (checkpoint en bf16); no se publican otros formatos cuantizados |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se somete a un ajuste fino supervisado de parametro completo en precision BF16 sobre una sola GPU. La receta publicada especifica: 10.000 ejemplos de entrenamiento, 1 epoca y 625 pasos de optimizador, longitud maxima de secuencia de 4.096 tokens, packing desactivado, microbatch de 1 por GPU con 16 pasos de acumulacion de gradiente (batch efectivo de 16), learning rate de 1e-5 con scheduler coseno, weight decay de 0,1, FlashAttention 2 y gradient checkpointing para reducir memoria de activaciones. La semilla es 42.

Los datos provienen del dataset Tool-Deference/dolci-tool-use-10k-clean, compuesto por 10.000 trayectorias limpias de uso de herramientas, muestreadas deterministicamente con semilla 42 y truncadas a 4.096 tokens renderizados. No se menciona RLHF, DPO ni ninguna fase posterior de alineacion. El checkpoint se entrega consolidado (no como estado de entrenamiento fragmentado) e incluye tokenizer y chat template. No se detalla en la informacion disponible si se emplearon innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, con chat template incluido en el repositorio.
- Tool calling / function calling: es el foco principal del ajuste fino, entrenado sobre trayectorias de uso de herramientas.
- Razonamiento multi-turno dentro de flujos de agente con herramientas, limitado en entrenamiento a 4.096 tokens por secuencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Uso como modelo de referencia experimental para medir el comportamiento de "deferencia" ante respuestas erroneas de herramientas.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el modelo sirve como checkpoint de control para medir la tasa a la que un LLM acepta salidas incorrectas de una herramienta frente a detectar el error, comparando con el modelo base Qwen3-1.7B sin ajustar.
- Reproduccion de experimentos de tool deference: al publicarse dataset, receta completa y semilla, permite replicar el entrenamiento y validar resultados de forma independiente en entornos academicos.
- Evaluacion de pipelines de tool calling: se puede integrar en harnesses de evaluacion que simulan respuestas erroneas de APIs para estudiar la robustez del modelo antes de desplegar agentes reales.
- Prototipado rapido de agentes en local: con 1,7B parametros en BF16 cabe en GPUs de consumo, lo que facilita iterar sobre prompts y plantillas de herramientas sin coste de infraestructura.
- Analisis de datos sinteticos de trayectorias: el modelo puede usarse para generar o completar trayectorias de uso de herramientas en estudios sobre calidad de datasets de tool use, siempre validando las salidas.
- Docencia y formacion: ejemplo practico y reproducible de un SFT de parametro completo con FlashAttention 2 y gradient checkpointing sobre un modelo de 1,7B, util para ensenar recetas de ajuste fino en un solo GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos (1,72B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, del orden de 4-6 GB segun longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; A100, H100 o L40S para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores en BF16; en GPUs de 8 GB puede requerir cuantizacion a 8 o 4 bits si se amplia el contexto.
- Opciones de despliegue: transformers (receta oficial de la model card con torch_dtype=bfloat16 y device_map="auto"), text-generation-inference (tag text-generation-inference en el Hub), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible, aunque al ser un transformer Qwen3 estandar son compatibles en principio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT-Clean-Tool-Use | 1,72B | no disponible (entrenado a 4.096) | SFT de tool calling para estudio de deferencia | no disponible | Hugging Face (aflah) |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible en esta ficha | Modelo base generalista de Qwen3 | no disponible en esta ficha | Hugging Face (Qwen) |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio de tool deference | no disponible | Hugging Face (coleccion Tool-Deference) |

La comparativa mas directa es con el modelo base Qwen3-1.7B, del que este checkpoint es un ajuste fino; las diferencias esperadas se concentran en el comportamiento de tool calling y no en capacidades generales. No se dispone de datos de rendimiento para cuantificar esa diferencia.

## Limitaciones y advertencias

- Modelo experimental de investigacion: su proposito es estudiar la deferencia ante errores de herramientas, no actuar como asistente general de produccion.
- Sin datos de benchmarks publicados: no hay evidencia en la informacion disponible sobre su rendimiento en MMLU, HumanEval u otras tareas.
- Licencia no disponible: no se puede confirmar si permite uso comercial; debe verificarse antes de cualquier despliegue.
- Idiomas no especificados: no hay garantia de soporte multilingue mas alla del comportamiento heredado del modelo base.
- Contexto de entrenamiento limitado a 4.096 tokens: el comportamiento en secuencias mas largas no esta validado.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos; al ser un SFT pequeno sobre 10.000 ejemplos, puede heredar sesgos del modelo base y del dataset.
- Ajuste fino de una sola epoca con 625 pasos: la receta es deliberadamente simple y reproducible, lo que puede limitar la calidad final frente a ajustes mas extensos.
- Posible discrepancia de identificador: la model card cita "Tool-Deference/Qwen3-1.7B-SFT-Clean-Tool-Use" mientras que el ID del Hub es "aflah/Qwen3-1.7B-SFT-Clean-Tool-Use"; conviene usar el ID del Hub en el codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-1.7B-SFT-Clean-Tool-Use
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
