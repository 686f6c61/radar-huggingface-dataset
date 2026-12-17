# aflah/Qwen2.5-7B-SFT-Augmented-Tool-Use

## Resumen

Qwen2.5-7B-SFT-Augmented-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametro completo sobre Qwen/Qwen2.5-7B-Instruct, publicado por el usuario aflah en Hugging Face. Su proposito declarado es servir como modelo de estudio para investigar si los modelos de lenguaje ceden ante respuestas erroneas de herramientas (tool deference), es decir, si aceptan como validos resultados de tool calling que contienen errores.

El entrenamiento se realizo sobre el dataset aflah/dolci-tool-use-10k-augmented, compuesto por 10.000 trayectorias que incluyen 1.608 ejemplos de respuesta erronea de herramienta (1.366 corrupciones deterministas de tipo oracle y 242 corrupciones generadas por LLM en busquedas web), mientras que 8.392 filas permanecen limpias. El modelo se entreno en precision BF16 durante 1 epoca (625 pasos de optimizador) con una longitud maxima de secuencia de 4.096 tokens.

Es relevante ahora porque aborda un problema especifico y poco explorado en sistemas agenticos: la robustez frente a fallos de herramientas en pipelines multi-paso. Al estar basado en Qwen2.5-7B-Instruct, hereda la arquitectura transformer densa de 7.615.616.512 parametros y el soporte de chat template de la familia Qwen2.5, aunque no se documentan mejoras de rendimiento general en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, segun tags del Hub) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la longitud maxima de secuencia durante el entrenamiento fue de 4.096 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint consolidado, no sharded training state; incluye tokenizer y chat template) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de parametro completo (full-parameter SFT) sobre Qwen/Qwen2.5-7B-Instruct, una arquitectura transformer densa de la familia Qwen2 con 7.615.616.512 parametros. El entrenamiento se realizo en precision BF16 con FlashAttention 2, sin packing, microbatch de 1 por GPU, acumulacion de gradientes de 8 pasos y tamano de batch efectivo de 16. Se ejecuto 1 epoca (625 pasos de optimizador) con tasa de aprendizaje 1e-5, scheduler coseno, weight decay 0.1 y semilla 42, distribuido en 2 GPU con FSDP2 full sharding y activation checkpointing.

Los datos de entrenamiento son 10.000 trayectorias del dataset aflah/dolci-tool-use-10k-augmented, de las cuales 1.608 son ejemplos de respuesta erronea de herramienta: 1.366 corrupciones deterministas de tipo oracle y 242 corrupciones de busqueda web generadas por LLM. Las 8.392 filas restantes no se modificaron. La innovacion tecnica destacable no es arquitectonica sino de proposito experimental: el checkpoint esta disenado para estudiar el fenomeno de tool deference, es decir, la tendencia del modelo a aceptar respuestas incorrectas de herramientas en lugar de detectarlas o corregirlas. El repositorio del proyecto (tool_deference) incluye codigo de generacion de datos, entrenamiento y evaluacion.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-7B-Instruct (incluye chat template en el checkpoint).
- Tool calling y function calling: el modelo esta entrenado especificamente sobre trayectorias con llamadas a herramientas y respuestas de herramienta.
- Razonamiento multi-paso en entornos agenticos: las trayectorias de entrenamiento incluyen secuencias de interaccion con herramientas.
- Estudio de robustez ante errores de herramientas: capacidad de interes experimental para evaluar si el modelo detecta respuestas erroneas o cede ante ellas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base Qwen2.5 tiene soporte multilingue, pero no se documenta en esta ficha).
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre tool deference: el modelo sirve como sujeto de estudio para medir en que proporcion acepta respuestas erroneas de herramientas frente a respuestas correctas, comparando con el modelo base Qwen2.5-7B-Instruct.
- Evaluacion de robustez de agentes: se puede integrar en bancos de pruebas que inyectan corrupciones deterministas (tipo oracle) en las respuestas de herramientas para medir la tasa de deferencia del modelo.
- Analisis de fallos en pipelines agenticos: al estar entrenado con 1.608 ejemplos de respuesta erronea, permite estudiar patrones de comportamiento cuando una herramienta devuelve datos inconsistentes con la consulta.
- Generacion de datos sinteticos de corrupcion: el checkpoint y el codigo del repositorio asociado pueden usarse para reproducir el pipeline de corrupciones (oracle y LLM-generated) sobre otros dominios de herramientas.
- Experimentos controlados de SFT: al ser un ajuste de parametro completo con hiperparametros documentados (1e-5, coseno, batch efectivo 16, 625 pasos), sirve como referencia reproducible para comparar recetas de SFT en tareas de tool use.
- Fine-tuning posterior como base: al estar consolidado en safetensors con tokenizer y chat template, puede usarse como punto de partida para ajustes adicionales en tareas especificas de agentes, aunque su rendimiento general no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 15,2 GB solo para pesos (7.615.616.512 parametros x 2 bytes), mas overhead de activaciones y cache KV; el tamano del repo es de 15,2 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 7,6 GB para pesos; en 4 bits, alrededor de 3,8 GB (estimaciones teoricas, no documentadas por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada. El entrenamiento se realizo en 2 GPU con FSDP2 full sharding, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: si, en principio, en tarjetas con 16 GB o mas en BF16 (por ejemplo, RTX 4090 de 24 GB) o en tarjetas de 8 GB con cuantizacion de 4 bits, aunque no hay datos oficiales de despliegue.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag en el Hub), endpoints_compatible (tag en el Hub). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-SFT-Augmented-Tool-Use | 7.615.616.512 | No disponible | SFT de parametro completo sobre tool use con respuestas erroneas | No disponible | Hugging Face (aflah) |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | 7.615.616.512 | No disponible en esta ficha | Instruct generalista con soporte de tool calling | No disponible en esta ficha | Hugging Face (Qwen) |
| Otros checkpoints de la coleccion tool-error-analysis-finetuning | No disponible | No disponible | Variantes del mismo estudio de tool deference | No disponible | Hugging Face (coleccion aflah) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen2.5-7B-Instruct, hereda los sesgos del modelo base, que no se documentan aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el entrenamiento sobre respuestas erroneas de herramientas podria afectar la calibracion del modelo ante informacion incorrecta, que es precisamente el objeto de estudio.
- Limitaciones de contexto o idioma: la longitud de contexto de inferencia no esta documentada; el entrenamiento uso secuencias de hasta 4.096 tokens. Los idiomas soportados no se especifican.
- Restricciones de licencia: la licencia no esta disponible, por lo que no se puede confirmar el uso comercial; debe verificarse antes de cualquier despliegue en produccion.
- Caveat para produccion: es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni evaluacion de calidad general; no se recomienda su uso en produccion sin una evaluacion propia.
- El modelo esta disenado para estudiar tool deference, no para maximizar el rendimiento en tareas generales; su comportamiento en tool calling fuera del dominio de entrenamiento no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aflah/Qwen2.5-7B-SFT-Augmented-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/aflah/dolci-tool-use-10k-augmented
- Codigo del proyecto (tool_deference): https://github.com/QinyuanWu0710/tool_deference
- Coleccion tool-error-analysis-finetuning: https://huggingface.co/collections/aflah/tool-error-analysis-finetuning-6b24226618bf76c18acb5cc6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
