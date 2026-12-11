# Charlie320/zils-mini-hp7

## Resumen

zils-mini-hp7 es un modelo de decisión de 4.539.265.536 parámetros publicado por el usuario Charlie320 en Hugging Face bajo licencia Apache 2.0. Se trata de un "body" (cuerpo de pesos) destinado al pool de modelos tipo *soup* denominado `d3-mini` del proyecto Zils, asociado a la subred 127 de Bittensor. El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado fino en el denominado "chassis layout" en precisión BF16, con pesos de lenguaje entrenados y la torre de visión heredada del modelo padre.

La construcción sigue una receta de *model soup* de linaje interno: se parte de la media de tres modelos de la casa, se entrenan de forma independiente siete miembros (fine-tunes completos de la mitad superior y LoRAs) y se promedian, aplicando después un factor de escala de 1,3 respecto al punto de partida. El resultado es un modelo orientado a tareas de decisión en formato de examen, no a generación conversacional general.

Su relevancia es acotada y muy específica: sirve como pieza de un ecosistema de evaluación y *minería* en Bittensor, no como modelo de propósito general. No tiene descargas ni likes, no declara pipeline y no publica benchmarks, por lo que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen/Qwen3.5-4B), con torre de visión heredada del padre |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (la model card indica "language weights trained" sin detallar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4.500 millones de parámetros, al que se añade una torre de visión procedente del modelo padre. El modelo se distribuye en BF16 y en el denominado "chassis layout", un formato de empaquetado propio del ecosistema Zils. No se documentan ni la longitud de contexto efectiva ni detalles de atención o positional encoding más allá de lo heredado del modelo base.

El entrenamiento combina varias fuentes: por un lado, los cuatro modelos base declarados (Qwen/Qwen3.5-4B, perplexity-ai/pplx-decider-flash-v1.2, Maincode/Matilda-Decision-v1-Mini y PelaAI/KnowLine-4B-Gen5); por otro, una receta de *soup* con siete miembros entrenados de forma independiente (fine-tunes completos y LoRAs) promediados y escalados por 1,3. Los datos de entrenamiento son ítems de decisión en formato de examen generados con la receta pública `scripts/author_exam.py` por Claude Opus y por un modelo abierto local, a partir de filas de datasets públicos: splits de entrenamiento de las familias de tareas conocidas y pools de tareas de nuevo dominio (archivos de tareas BIG-bench y splits de validación/test de otros datasets públicos), excluyendo tareas BIG-bench usadas en los exámenes semilla públicos. No se emplearon ítems del examen del validador ni ítems semilla públicos. No se documenta RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Resolución de ítems de decisión en formato de examen, presumiblemente de opción múltiple o clasificación, según la receta de autoría descrita.
- Procesamiento multimodal limitado: hereda la torre de visión del modelo padre, aunque no se detalla su alcance ni calidad.
- Generación de texto y razonamiento derivados de Qwen3.5-4B, sin garantías documentadas sobre su preservación tras el *soup*.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de pensamiento explícito: no disponible.
- Capacidades de código, matemáticas o audio: no documentadas.

## Casos de uso

- Participación en el pool `d3-mini` de Zils (Bittensor subnet 127): el modelo está diseñado explícitamente como cuerpo de pesos para este pool, por lo que su uso natural es la evaluación y competición dentro de ese ecosistema.
- Evaluación comparativa de modelos de decisión: sirve como referencia para medir cómo un *soup* de siete miembros se comporta frente a sus modelos base en tareas de examen.
- Generación de ítems de examen sintéticos: la receta `scripts/author_exam.py` y los datos descritos permiten reproducir el pipeline de autoría para crear nuevos conjuntos de evaluación.
- Investigación sobre *model souping*: permite estudiar el efecto del promediado de pesos y del escalado ×1,3 sobre el rendimiento en tareas de decisión.
- Clasificación y decisión sobre entradas multimodales: si la torre de visión se conserva funcional, podría aplicarse a tareas de decisión que incluyan imagen, aunque sin garantías documentadas.
- Filtrado y anotación de datasets: el formato de ítems de decisión puede reutilizarse para etiquetado automático de filas en pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV (el repositorio ocupa 9,1 GB).
- VRAM estimada en FP16: similar a BF16, en torno a 9-10 GB.
- Cuantización: no se publican variantes GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors BF16.
- GPU consumer: cabe en GPUs con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090) en BF16, siempre que el contexto sea moderado.
- GPU profesionales: A100, H100 y L40S son adecuadas, con holgura para contextos largos y batching.
- Despliegue: vLLM, TGI o llama.cpp (este último requeriría conversión a GGUF) son opciones plausibles; no se documenta compatibilidad oficial con Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-mini-hp7 | 4.539 M | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Soup de 7 miembros, orientado a decisión |
| Qwen/Qwen3.5-4B | ~4.000 M | no disponible | no disponible en la informacion | Hugging Face | Modelo base principal |
| Maincode/Matilda-Decision-v1-Mini | no disponible | no disponible | no disponible | Hugging Face | Modelo base de decisión |
| PelaAI/KnowLine-4B-Gen5 | ~4.000 M (por nombre) | no disponible | no disponible | Hugging Face | Modelo base de 4B |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso en producción.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a los modelos base.
- El entrenamiento se centra en ítems de decisión en formato de examen; es probable que su rendimiento en generación abierta, código o matemáticas sea inferior al de Qwen3.5-4B original.
- No se declaran idiomas soportados; el soporte multilingüe es incierto.
- No se documenta la longitud de contexto efectiva, lo que impide planificar despliegues con contextos largos.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- La licencia Apache 2.0 cubre los pesos, pero la model card advierte de que deben revisarse los términos de los datasets fuente antes de reutilizar los datos; el repositorio contiene solo pesos.
- El formato "chassis layout" y el empaquetado específico de Zils pueden requerir herramientas propias del ecosistema para cargar el modelo correctamente.
- La torre de visión heredada no está documentada en cuanto a resolución, tokens de imagen o calidad, por lo que su uso multimodal es especulativo.

## Enlaces

- Hugging Face: https://huggingface.co/Charlie320/zils-mini-hp7
- Modelo base principal: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Modelo base: https://huggingface.co/Maincode/Matilda-Decision-v1-Mini
- Modelo base: https://huggingface.co/PelaAI/KnowLine-4B-Gen5
- Repositorio de la receta de autoría (`scripts/author_exam.py`): no disponible como enlace directo en la informacion proporcionada
- Documentación de Bittensor subnet 127: no disponible en la informacion proporcionada
