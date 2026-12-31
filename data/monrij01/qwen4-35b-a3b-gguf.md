# monrij01/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) con arquitectura híbrida de atención lineal y atención dispersa, desarrollado por Qwen (Alibaba) y publicado en su serie abierta Qwen4. Combina 35.000 millones de parámetros totales con 3.000 millones activos por token en un esquema MoE (Mixture of Experts), a los que se suman 20.000 millones de parámetros de embeddings n-gram y 2.000 millones adicionales de MTP (multi-token prediction) para decodificación especulativa. Su rasgo diferencial es una ventana de contexto nativa de 1.000.000 de tokens con una huella de caché muy reducida.

El modelo está orientado a cargas de trabajo agénticas de largo horizonte: tareas que exigen mantener el estado durante muchas interacciones, uso intensivo de herramientas y generación de código para entregables visuales y creativos (desarrollo frontend, modelado 3D, desarrollo de videojuegos). La variante publicada en este repositorio es una cuantización GGUF dinámica v3.5 generada por Unsloth a partir del modelo base `Qwen/Qwen4-35B-A3B`, con licencia Apache 2.0 y soporte de decodificación especulativa MTP integrada en cada cuantización.

Es relevante ahora porque permite ejecutar en hardware local un modelo de la familia Qwen4 con capacidad multimodal y contexto de un millón de tokens. El repositorio ocupa 747,9 GB en el Hub porque incluye múltiples niveles de cuantización; una cuantización de 3 bits puede ejecutarse según el autor con 18 GB de RAM mediante el mecanismo de offload a SSD de los "engram" (embeddings n-gram) y alcanza más de 400 tokens por segundo en una RTX 5090 con la aplicación Unsloth Desktop.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con MoE, embeddings n-gram y cabezal MTP; incluye encoder de visión |
| Parametros totales | 35B (LM) + 20B de embeddings n-gram + 2B de MTP; 56.376.690.560 parámetros en los pesos completos según metadatos del Hub |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens nativos |
| Tipos de cuantizacion | GGUF dinámica v3.5 de Unsloth (múltiples niveles, incluido 3 bits); resto de niveles no disponible en detalle |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en formato original no especificado) |

## Arquitectura y entrenamiento

El modelo emplea un diseño híbrido de 40 capas con dimensión oculta 2048, organizado en 10 bloques que repiten el patrón `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa de Qwen usa 16 cabezas para Q y 2 para KV con dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexer MQA con 4 cabezas de consulta. El vocabulario es de 248.320 tokens (padded). En la capa 2 se insertan embeddings n-gram de 10 millones de entradas (bigramas y trigramas), que mejoran la calidad sin incrementar el cómputo ni la memoria de acelerador. El conjunto es un modelo causal con encoder de visión añadido.

El entrenamiento consta de pre-entrenamiento y post-entrenamiento, pero la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La innovación operativa más destacable es el soporte de MTP (multi-token prediction) incorporado en cada cuantización para acelerar la inferencia mediante decodificación especulativa, junto con el offload de los embeddings n-gram a SSD, que reduce el consumo de RAM y VRAM y permite, según el autor, ejecutar una cuantización de 3 bits con 18 GB de RAM. La cuantización incluida en este repositorio es Unsloth Dynamic v3.5, que el autor presenta como la más precisa en Terminal Bench 4.1, con entre un 10 y un 20 % menos de tokens de razonamiento que otras cuantizaciones.

## Capacidades

- Generación de texto y razonamiento multi-paso con niveles de esfuerzo de pensamiento diferenciados.
- Comprensión de imágenes y texto (pipeline `image-text-to-text`) mediante el encoder de visión integrado.
- Generación de código, incluido código para entregables visuales y creativos: frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: el modelo está diseñado para tareas sostenidas con múltiples rondas de interacción y menor número de turnos por tarea.
- Uso de herramientas (tool calling) en el contexto de flujos agénticos, aunque la información disponible no detalla el formato concreto ni la API de function calling.
- Gestión de secuencias muy largas gracias a la ventana nativa de 1.000.000 de tokens y a una caché de atención reducida.
- Inferencia acelerada con MTP (decodificación especulativa) disponible en todas las cuantizaciones del repositorio.
- Etiquetas `think` para controlar el razonamiento si el cliente las soporta; la model card del repositorio no las menciona explícitamente.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia agéntica de largo horizonte sobre repositorios y documentación: el contexto de 1.000.000 de tokens permite cargar árboles de proyecto completos, históricos de incidencias y guías internas sin fragmentar, y mantener una sesión prolongada de resolución de tareas con múltiples rondas de herramientas.
- Desarrollo frontend asistido: generación de componentes, estilos y flujos de interfaz a partir de capturas de pantalla o maquetas, aprovechando la entrada de imagen y el código generado para entregables visuales que menciona la model card.
- Atención al cliente automatizada multi-turno: conversaciones largas con memoria de historial extenso y respuesta coherente con el estado de la incidencia; el menor número de rondas de interacción reduce el coste por resolución.
- Procesamiento de documentos técnicos extensos con elementos visuales: extracción de información de manuales, planos, diagramas e informes combinando texto e imagen dentro de una sola ventana de contexto.
- Pipelines de automatización con herramientas: integración como motor de decisión en flujos que llaman a APIs o ejecutan comandos, con inferencia local y sin dependencia de un proveedor externo en la nube.
- Prototipado de videojuegos y contenido 3D: generación y edición asistida de scripts, assets descriptivos y configuración de herramientas de autor, en línea con la mejora anunciada en este tipo de entregables.
- Evaluación local de modelos con cuantización GGUF: laboratorios que quieran medir el impacto de cuantizaciones dinámicas sobre tareas agénticas (por ejemplo Terminal Bench) con reproducción en una sola GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que las cuantizaciones Dynamic v3.5 son "las más precisas en Terminal Bench 4.1" y que reducen entre un 10 y un 20 % el razonamiento frente a otras cuantizaciones, e incluye enlaces a sus gráficas, pero no se especifican cifras en el texto disponible. Tampoco hay datos de MMLU, HumanEval, GSM8K u otros benchmarks estándar en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma detallada en la información proporcionada. El tamaño del repositorio (747,9 GB) corresponde al conjunto de todas las cuantizaciones, no a una sola.
- Según el autor, una cuantización de 3 bits puede ejecutarse con 18 GB de RAM si se descargan a SSD los embeddings n-gram mediante el mecanismo de offload de Qwen4, automatizado en la aplicación Unsloth Desktop.
- GPU recomendadas: no se listan modelos concretos salvo la RTX 5090 como referencia de rendimiento.
- Cabe en GPU de consumo: se muestra una ejecución con más de 400 tokens por segundo en una RTX 5090, y la variante de 3 bits con offload a SSD con 18 GB de RAM apunta a hardware de gama alta de consumo; no se confirma compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y motores derivados; la model card cita además Unsloth Desktop y una guía para ejecutar Qwen4 en https://unsloth.ai/docs/models/qwen4. No se mencionan vLLM ni TGI.
- Latencia y throughput: más de 400 tokens por segundo en una RTX 5090 según el autor. No hay cifras para otras GPUs ni para distintas cuantizaciones.

## Comparativa con modelos similares

No se han encontrado en la información disponible especificaciones de modelos comparables de otras familias (tamaño, contexto, rendimiento y licencia) que permitan una comparativa rigurosa. La única referencia del propio autor es el resto de la familia Qwen4, incluido el modelo insignia cerrado Qwen4-Max, del que no constan parámetros, contexto ni licencia en esta información.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (GGUF de Unsloth) | 35B totales / 3B activos, más 20B n-gram y 2B MTP | 1.000.000 tokens | Apache 2.0 | Hugging Face (este repositorio) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible (modelo insignia citado en el blog) |
| Alternativas de otras familias | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card del repositorio está redactada para la serie Qwen4 original; este repositorio es una conversión a GGUF de terceros (monrij01, a partir del modelo base Qwen/Qwen4-35B-A3B), por lo que conviene verificar calidad, fidelidad de las cuantizaciones y compatibilidad del chat template antes de usar en producción.
- El repositorio ocupa 747,9 GB: contiene múltiples cuantizaciones y descargar solo un archivo GGUF concreto requiere seleccionar el nivel adecuado en lugar de clonar el repositorio completo.
- Riesgo de alucinación: no hay datos de evaluación disponibles para cuantificar este punto en esta versión cuantizada. Como en cualquier modelo de lenguaje, las salidas deben validarse en dominios sensibles.
- Sesgos conocidos: no disponible.
- Contexto: aunque la ventana es de 1.000.000 de tokens, la calidad efectiva en ventanas extremas debe medirse en tarea real; el offload de embeddings n-gram a SSD introduce dependencia de disco si se quiere reducir RAM.
- Idiomas soportados: no disponibles, por lo que no se puede garantizar cobertura multilingüe a partir de la documentación.
- Licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de conservar avisos de licencia; aun así, el modelo base tiene su propia licencia que debe consultarse.
- Caveat con el autor del repositorio: el repositorio (monrij01) no es el oficial de Qwen ni el de Unsloth, tiene 0 descargas y 1 "like" en el momento de la consulta, por lo que no hay evidencia comunitaria de uso.
- Razonamiento: el autor indica que las cuantizaciones reducen el razonamiento entre un 10 y un 20 % frente a otras; pueden aparecer diferencias de comportamiento en tareas que dependen de cadenas de pensamiento largas.
- No se proporcionan目标任务 tipo benchmarks ni datos de entrenamiento, lo que limita la reproducibilidad y la evaluación formal del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/monrij01/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía para ejecutar Qwen4: https://unsloth.ai/docs/models/qwen4
- Documentación de cuantizaciones dinámicas GGUF v3.5: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guía de MTP y decodificación especulativa: https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guía de mezcla de embeddings n-gram (Engram): https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Aplicación Unsloth Desktop: https://unsloth.ai/docs/desktop
- Repositorio de Unsloth en GitHub: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
