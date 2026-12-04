# khanhvnv/zils-d3-mini-v1

## Resumen

zils-d3-mini-v1 es un modelo de extraccion de caracteristicas (feature-extraction) obtenido mediante ajuste fino supervisado del modelo base Qwen/Qwen3.5-4B. Lo publica el usuario khanhvnv en Hugging Face y esta etiquetado como "decision-model" dentro del ecosistema Zils, concretamente para el pool "d3-mini" de la subred 127 de Bittensor (SN127). Su funcion no es la generacion de texto conversacional, sino producir representaciones o decisiones internas que alimentan un mecanismo de agregacion tipo "soup pool" (mezcla de pesos o ensemble de modelos).

El modelo tiene 4.539.265.536 parametros y un tamano de repositorio de 9,1 GB en formato safetensors, coherente con pesos en precision de 16 bits. Hereda la arquitectura del Qwen3.5-4B, un transformer denso de la familia Qwen3.5, aunque la model card no detalla la configuracion exacta de capas, cabezas ni ventana de contexto. La licencia declarada es Apache 2.0 y el pipeline registrado es feature-extraction.

Es relevante por su caracter de pieza dentro de un sistema distribuido de incentivos (Bittensor): el modelo actua como "cuerpo" de decision que se combina con otros pesos en un pool. Para desarrolladores e investigadores resulta interesante como ejemplo de ajuste fino de un LLM pequeno orientado a tareas de decision y de su integracion en pipelines de mineria descentralizada, mas que como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-4B); detalles de capas y atencion no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, presumiblemente fp16/bf16 por el tamano de 9,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3.5-4B |
| Requiere codigo personalizado | si (tag custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer denso de aproximadamente 4.500 millones de parametros. Sobre esa base se ha realizado un ajuste fino (finetune) cuyo objetivo declarado es convertirlo en un "decision-model body" para el pool d3-mini del sistema Zils en Bittensor SN127. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o aprendizaje por refuerzo; tampoco detalla innovaciones como decodificacion especulativa o atencion lineal.

El nombre interno del checkpoint, "tv_0p75v1_0p75v2", sugiere una variante concreta dentro de una familia de versiones (posiblemente con hiperparametros o pesos de mezcla asociados a los valores 0,75). El tag custom_code indica que la carga del modelo requiere codigo propio del autor, no incluido en la descripcion publica, lo que implica que la arquitectura de la cabeza de decision o el preprocesado pueden diferir del uso estandar de transformers.

## Capacidades

- Extraccion de caracteristicas y representaciones internas a partir de texto de entrada, segun el pipeline declarado (feature-extraction).
- Toma de decisiones dentro del pool d3-mini de Zils: el modelo esta disenado para emitir una salida de decision consumida por el mecanismo de agregacion del pool.
- Herencia de las capacidades del Qwen3.5-4B subyacente (comprension de lenguaje, razonamiento basico), aunque el ajuste fino puede haberlas especializado o degradado para la tarea objetivo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Mineria en Bittensor SN127: el modelo se integra como cuerpo de decision en el pool d3-mini, donde sus salidas se combinan con otros pesos para producir la decision final del nodo; es su proposito original y el unico documentado por el autor.
- Experimentacion con mezcla de pesos (model soup): sirve como componente para investigar tecnicas de agregacion de checkpoints afinados sobre una misma base, comparando el efecto de la variante "tv_0p75v1_0p75v2" frente a otras del pool.
- Extraccion de embeddings para clasificacion downstream: al estar registrado como feature-extraction, puede emplearse para obtener representaciones de texto y entrenar clasificadores ligeros encima, siempre que se disponga del codigo personalizado requerido.
- Investigacion sobre ajuste fino de LLMs pequenos: util como caso de estudio de como un modelo de 4,5 B se especializa en una tarea de decision concreta y que se conserva del comportamiento del modelo base.
- Evaluacion de robustez en entornos descentralizados: permite estudiar como se comporta un modelo afinado cuando se somete a los incentivos y verificaciones de una subred de Bittensor.
- Reproduccion de pipelines de la comunidad Zils: para desarrolladores que quieran replicar o auditar el funcionamiento del pool d3-mini, este checkpoint es una pieza directa del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 9-10 GB solo para pesos, mas memoria para activaciones y contexto; con cuantizacion a 8 bits rondaria 5-6 GB y a 4 bits unos 3 GB, aunque no se han publicado cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue comodo en precision completa; RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) y en tarjetas de 8 GB si se cuantiza.
- Opciones de despliegue: transformers con el codigo personalizado del autor (requisito por el tag custom_code); vLLM, llama.cpp u Ollama solo si se generan conversiones compatibles, no disponibles en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-d3-mini-v1 | 4,54 B | no disponible | feature-extraction / decision | Apache 2.0 | Hugging Face (9 descargas) |
| Qwen/Qwen3.5-4B | ~4 B | no disponible | generacion de texto | segun modelo base | Hugging Face |
| Otros checkpoints del pool d3-mini | no disponible | no disponible | decision | no disponible | no disponible |

La comparacion con alternativas de la misma categoria (modelos de decision para pools Zils) no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia principal es la especializacion en la tarea de decision y la perdida de la orientacion conversacional generica.

## Limitaciones y advertencias

- Modelo altamente especializado: no esta pensado como LLM de proposito general; su uso fuera del pool d3-mini puede dar resultados degradados.
- Requiere codigo personalizado (custom_code) para cargarse; sin ese codigo la integracion con transformers puede fallar.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-4B hereda los sesgos del modelo base y de los datos de ajuste fino, que no se detallan.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de decision la salida puede ser incorrecta sin senal de confianza documentada.
- Longitud de contexto e idiomas no documentados: no se puede garantizar el comportamiento en entradas largas o en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que conviene revisar antes de produccion.
- Comunidad y adopcion minimas (9 descargas, 0 likes): escasa validacion externa y soporte limitado.
- Fechas de creacion y actualizacion del repositorio (diciembre de 2026) posteriores a la fecha actual de referencia; conviene verificar la integridad y procedencia del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/khanhvnv/zils-d3-mini-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
