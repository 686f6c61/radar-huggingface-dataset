# aflah/Qwen3-0.6B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en BF16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario aflah en el marco del proyecto Tool-Deference. Su proposito no es tanto ofrecer un asistente general como servir de objeto de estudio para investigar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (el fenomeno de "tool deference").

El modelo se entrena con 10.000 trayectorias del dataset Tool-Deference/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas de herramienta corruptas (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por un LLM en busquedas web) y 8.392 permanecen limpias. Con 596 millones de parametros y un contexto de entrenamiento de 4.096 tokens, es un modelo pequeno, pensado para ejecutarse en una sola GPU y para analisis controlado de comportamientos de uso de herramientas.

Su relevancia actual reside en que la fiabilidad de los agentes que llaman a herramientas es un problema abierto: este checkpoint permite medir de forma reproducible hasta que punto un modelo pequeno acepta informacion incorrecta devuelta por una funcion y como el SFT con ejemplos corruptos modifica esa tendencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Qwen3, familia Qwen3 de Alibaba) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de secuencia en entrenamiento); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (consolidado, no fragmentado como estado de entrenamiento); incluye tokenizer y plantilla de chat |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer autoregresivo de la familia Qwen3, y se somete a un ajuste fino supervisado de parametros completos en precision BF16. El entrenamiento se realizo en una unica GPU con FlashAttention 2 y gradient checkpointing, con un microbatch de 1, acumulacion de gradientes de 16 pasos y un tamano de lote efectivo de 16. Se ejecuto 1 epoca, equivalente a 625 pasos de optimizador, con tasa de aprendizaje 1e-5, planificador coseno, weight decay de 0,1, semilla 42 y empaquetado de secuencias desactivado.

El dataset de entrenamiento contiene 10.000 trayectorias de uso de herramientas, de las que 1.608 incorporan respuestas incorrectas: 1.366 son corrupciones deterministicas de tipo oracle y 242 son corrupciones generadas por un LLM en el contexto de busquedas web. Las 8.392 filas restantes son ejemplos limpios sin alteracion. Esta composicion convierte al checkpoint en una herramienta experimental para estudiar el fenomeno de deferencia a herramientas: en que medida el modelo acepta como cierta una respuesta erronea devuelta por una funcion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Soporte de tool calling y function calling, adquirido mediante SFT sobre trayectorias de uso de herramientas.
- Razonamiento de multiples pasos orientado a agentes, entrenado con trayectorias que incluyen llamadas a herramientas y respuestas de las mismas.
- Capacidad de analisis de comportamiento ante respuestas de herramienta incorrectas, que es el objeto de estudio del proyecto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio, modo de razonamiento explicito o etiquetas think: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el checkpoint sirve para medir la tasa de deferencia de un modelo de 0,6B ante respuestas de herramienta corruptas, comparando el comportamiento con el del modelo base Qwen3-0.6B sin ajustar y con otros checkpoints de la coleccion Tool-Deference.
- Evaluacion de pipelines de tool calling: puede integrarse como modelo de referencia en baterias de pruebas que inyectan respuestas erroneas de API para detectar si el modelo las propaga en la respuesta final.
- Prototipado de agentes ligeros en local: con 0,6B de parametros y BF16, cabe en una GPU de consumo y permite iterar rapidamente sobre plantillas de chat y esquemas de herramientas antes de escalar a modelos mayores.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir trayectorias de llamada a herramientas que luego se revisan y filtran para construir datasets de SFT o de evaluacion.
- Analisis academico de sesgos de obediencia: permite estudiar como el ajuste fino con ejemplos corruptos modifica la tendencia del modelo a confiar en la salida de una herramienta frente a su propio conocimiento previo.
- Despliegue en entornos con recursos muy limitados: al ser un checkpoint consolidado con tokenizer y plantilla de chat, puede servirse con transformers o con endpoints compatibles con text-generation-inference para pruebas de concepto sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para los pesos (el repositorio ocupa 1,2 GB), mas la memoria de activaciones y la cache KV, que depende de la longitud de contexto utilizada.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6 GB para pesos; en 4 bits, alrededor de 0,3 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados para este checkpoint.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para BF16 en contextos cortos; el entrenamiento se realizo en una unica GPU con gradient checkpointing.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se ajuste el contexto a la memoria disponible.
- Opciones de despliegue: transformers (libreria declarada en el repositorio), text-generation-inference (etiqueta endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan conversiones a GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-SFT-Augmented-Tool-Use (aflah) | 596 M | 4.096 tokens en entrenamiento | SFT completo en BF16 para estudio de tool deference | no disponible | Hugging Face, 76 descargas |
| Qwen/Qwen3-0.6B (modelo base) | 596 M | no disponible en la informacion proporcionada | Modelo base de la familia Qwen3 | no disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | no disponible | no disponible | Variantes del mismo estudio de tool error analysis | no disponible | Hugging Face (coleccion enlazada en la model card) |

La comparativa se limita al modelo base y a los demas checkpoints de la misma coleccion, ya que no se dispone de datos de rendimiento ni de especificaciones de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado especificamente para estudiar la deferencia a herramientas; su comportamiento en tareas generales de generacion de texto puede degradarse respecto al modelo base.
- El dataset de entrenamiento incluye deliberadamente respuestas de herramienta incorrectas, por lo que el modelo puede haber aprendido a aceptar informacion erronea en ciertos contextos; no debe usarse en produccion sin evaluacion previa.
- La licencia no esta disponible en la informacion proporcionada, lo que impide confirmar si se permite el uso comercial.
- Los idiomas soportados no estan documentados; no hay garantia de un rendimiento multilingue adecuado.
- La longitud de contexto documentada corresponde a la longitud maxima de secuencia durante el entrenamiento (4.096 tokens); el contexto nativo del modelo base no se especifica.
- Al tratarse de un modelo de 0,6B de parametros, cabe esperar una tasa de alucinacion superior a la de modelos de mayor tamano y una capacidad limitada de razonamiento complejo.
- No se han publicado benchmarks, por lo que no existe evidencia cuantitativa de su rendimiento frente a alternativas.
- El autor del repositorio (aflah) difiere del identificador de modelo usado en el ejemplo de codigo de la model card (Tool-Deference/Qwen3-0.6B-SFT-Augmented-Tool-Use), lo que puede causar confusion al descargar el checkpoint.
- No se documentan sesgos conocidos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-0.6B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-augmented
- Codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion Tool-Deference: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
