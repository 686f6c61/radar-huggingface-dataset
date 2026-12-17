# aflah/Qwen3-1.7B-SFT-Augmented-Tool-Use

## Resumen

Qwen3-1.7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario aflah en Hugging Face. Su proposito no es tanto el rendimiento generalista como servir de banco de pruebas para estudiar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (el fenomeno conocido como "tool deference"), es decir, si el modelo acepta una salida de herramienta incorrecta en lugar de corregirla o rechazarla.

El modelo se entrena con 10.000 trayectorias del dataset aflah/dolci-tool-use-10k-augmented, de las cuales 1.608 contienen respuestas erroneas de herramientas (1.366 corrupciones deterministas generadas por un oraculo y 242 corrupciones de busqueda web generadas por un LLM), mientras que 8.392 filas permanecen limpias. El checkpoint se distribuye en BF16 y en formato safetensors, con 1.720.574.976 parametros y un tamano de repositorio de 3,5 GB.

Es relevante ahora porque la fiabilidad de los agentes basados en tool calling depende criticamente de como gestionan errores de herramientas, y este checkpoint ofrece un punto de partida controlado y reproducible (con codigo y datos publicos) para investigar ese comportamiento en un modelo de 1,7B parametros que puede ejecutarse en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); detalles especificos no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, checkpoint consolidado, no sharded) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only denso de 1,72B parametros. Sobre esa base se aplica un ajuste fino supervisado de parametro completo en precision BF16, con una sola epoca y 625 pasos de optimizador, usando FlashAttention 2, gradient checkpointing y un tamano de secuencia maximo de 4.096 tokens sin packing. El entrenamiento se ejecuto en una sola GPU con microbatch de 1, acumulacion de gradientes de 16 pasos (batch efectivo de 16), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1 y semilla 42.

Los datos de entrenamiento son 10.000 trayectorias de tool calling con 1.608 ejemplos de respuesta erronea de herramienta: 1.366 corrupciones deterministas por oraculo y 242 corrupciones de busqueda web generadas por un LLM, manteniendo 8.392 filas limpias sin cambios. El objetivo experimental es medir la tendencia del modelo a plegarse ante salidas de herramienta incorrectas. El checkpoint distribuido es el estado consolidado del modelo (no el estado de entrenamiento shardeado) e incluye tokenizer y plantilla de chat.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling y function calling, heredados de Qwen3 y reforzados por el conjunto de datos de trayectorias de uso de herramientas.
- Razonamiento multi-paso dentro de trayectorias de agente con llamadas a herramientas, con ventana de hasta 4.096 tokens en entrenamiento.
- Capacidad de "tool deference" bajo estudio: el modelo esta ajustado especificamente para exponer el comportamiento de aceptar o cuestionar respuestas erroneas de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3-1.7B).
- Modo de pensamiento (etiquetas think): no documentado de forma especifica para este checkpoint; el modelo base Qwen3 lo soporta, pero no se confirma en la model card.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Investigacion sobre fiabilidad de agentes: el checkpoint sirve como sujeto experimental para medir la tasa de deferencia ante respuestas erroneas de herramientas, comparando con el modelo base Qwen3-1.7B y con otros checkpoints de la coleccion del autor.
- Evaluacion de pipelines de tool calling: permite construir pruebas controladas donde se inyectan corrupciones deterministas (1.366 ejemplos del dataset) y observar si el modelo detecta y corrige el error o lo propaga en la respuesta final.
- Desarrollo de tecnicas de mitigacion: al disponer de codigo de generacion, entrenamiento y evaluacion en el repositorio del proyecto, se puede usar como linea base para probar prompts, verificadores o metodos de RL que reduzcan la deferencia.
- Prototipado de asistentes con herramientas en local: con 1,7B parametros y BF16, cabe en GPU de consumo y permite iterar rapidamente en flujos de function calling antes de escalar a modelos mayores.
- Analisis de corrupciones de busqueda web: los 242 ejemplos de corrupciones generadas por LLM permiten estudiar como reacciona el modelo ante resultados de busqueda plausibles pero falsos, un escenario realista en agentes con acceso a web.
- Docencia y formacion: el checkpoint y su dataset asociado son un caso practico reproducible para explicar SFT de parametro completo, formateo de trayectorias de herramientas y evaluacion de robustness en agentes.
- Generacion de codigo asistida por herramientas: al soportar tool calling, puede integrarse en flujos donde el modelo invoca funciones de ejecucion o consulta y debe manejar errores devueltos por estas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB solo para pesos (1,72B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB para secuencias moderadas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB de pesos (cuantizaciones no oficiales, generadas por el usuario con herramientas como llama.cpp o bitsandbytes).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para BF16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100/H100 no son necesarias para inferencia, solo para entrenamiento o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en BF16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado en la model card con torch_dtype=bfloat16 y device_map="auto"), text-generation-inference (tag text-generation-inference en el Hub), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados oficialmente para este checkpoint, aunque al ser un transformer Qwen3 estandar deberian ser compatibles tras conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-SFT-Augmented-Tool-Use (este) | 1,72B | 4.096 tokens en entrenamiento | SFT de parametro completo para tool calling y estudio de deferencia | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-1.7B (base) | 1,72B | No disponible en la informacion proporcionada | Modelo generalista con soporte de tool calling y modo de pensamiento | No disponible en la informacion proporcionada | Hugging Face, ampliamente utilizado |
| Otros checkpoints de la coleccion del autor (tool-error-analysis-finetuning) | 1,72B (base Qwen3-1.7B) | 4.096 tokens en entrenamiento | Variantes del mismo estudio de errores de herramientas | No disponible | Hugging Face (coleccion enlazada en la model card) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado deliberadamente sobre ejemplos con respuestas erroneas de herramientas; su comportamiento ante errores puede estar sesgado hacia la deferencia, que es precisamente el fenomeno que se estudia. No debe asumirse que sea mas robusto que el modelo base en ese aspecto.
- Riesgo de alucinacion: como todo modelo de 1,7B, puede generar contenido incorrecto, y el ajuste sobre trayectorias con errores podria incrementar la propagacion de informacion falsa en flujos de agente.
- Ventana de contexto limitada a 4.096 tokens durante el entrenamiento; no se documenta el contexto nativo del base en la informacion disponible, pero el ajuste se realizo con esa longitud maxima.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue especifico mas alla del heredado de Qwen3-1.7B.
- Licencia no disponible: antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base Qwen/Qwen3-1.7B y confirmar si el checkpoint derivado la hereda.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion externa.
- No se han publicado benchmarks; no hay datos objetivos de calidad, latencia o throughput.
- El checkpoint es un estado consolidado de inferencia, no un estado de entrenamiento reanudable; para continuar el entrenamiento habria que reconstruir el proceso desde el modelo base y el dataset.
- Al ser un ajuste de una sola epoca con 10.000 ejemplos, el riesgo de sobreajuste a la distribucion del dataset (corrupciones deterministas y de busqueda web) es relevante al evaluar en dominios distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen3-1.7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Repositorio de codigo del proyecto: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos del autor: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
