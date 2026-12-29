# fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF

## Resumen

El modelo `Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF`, publicado por el usuario `fengpeisheng1`, es una cuantización GGUF en formato Q4_K_M de su propio modelo sin censura `Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored`, a su vez derivado de la familia Qwen 3.5 de 9B de parámetros. Se trata de un modelo orientado a chat y roleplay que se presenta con un filtro de alineación relajado ("uncensored") y una mezcla de ajuste SLERP entre componentes del modelo base.

La pieza específica de este repositorio es la cuantización: el autor generó una matriz de importancia (imatrix) propia a partir de un corpus de calibración mixto compuesto por un 82,9 % de diálogo largo de roleplay en chino y un 17,1 % de texto general (Wikipedia en chino sobre lógica, física, biología, economía y matemáticas, más prosa técnica en inglés), con el objetivo explícito de conservar razonamiento y sentido común sin degradar la calidad de roleplay. El resultado es un fichero GGUF de 5,68 GB que funciona en llama.cpp, Ollama, LM Studio y otros runtimes compatibles con GGUF, pensado para inferencia local en hardware de consumo.

Es relevante ahora porque la familia Qwen 3.5 es de las más recientes del panorama open-weights y, en la práctica, estas variantes cuantizadas con imatrix específica permiten ejecutar un modelo de 9B en GPU de consumo o en CPU sin perder demasiado rendimiento respecto al modelo bf16 original (18,84 GB). La publicación no incluye torre de visión: es un modelo solo-texto. Cabe advertir que el repositorio es una publicación de usuario individual con licencia "other" no detallada, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5 en la familia Qwen; arquitectura detallada no disponible) |
| Parametros totales | 8.953.803.264 (≈8,95 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la preparación del imatrix; no se especifica el contexto máximo del modelo |
| Tipos de cuantizacion | Q4_K_M (5,0660 BPW, fichero principal); se menciona el original en f16/bf16 en el proceso de conversión |
| Idiomas soportados | zh, en |
| Licencia | other (detalle no disponible) |
| Formato de pesos | GGUF (llama.cpp / Ollama / LM Studio); base original en safetensors bf16 (18,84 GB, 4 shards) |

## Arquitectura y entrenamiento

La información disponible describe el proceso de cuantización y no los detalles de entrenamiento del modelo base. El modelo de origen es `Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored`, un derivado de Qwen 3.5 de 9B con fusión SLERP de pesos y ajuste orientado a roleplay sin censura. El nombre indica 9B de parámetros, y los metadatos del Hub confirman 8.953.803.264 parámetros en el checkpoint de pesos completos.

El repo documenta con precisión el pipeline de conversión: conversión del bf16 safetensors a GGUF f16 con `convert_hf_to_gguf.py --outtype f16` (llama.cpp 1.2.0-dev, commit 2342220), cálculo del imatrix con `llama-imatrix` sobre 53 chunks y 219.865 tokens de un corpus mixto, y cuantización final con `llama-quantize` a Q4_K_M. La mezcla de calibración es 82,9 % de diálogo largo de roleplay en chino y 17,1 % de texto general (Wikipedia en chino sobre lógica, física, biología, economía y matemáticas, más prosa técnica en inglés), con el objetivo declarado de preservar lógica y sentido común. No se indica si hubo RLHF, DPO u otro ajuste posterior. La torre de visión del modelo base fue excluida de la cuantización, por lo que este GGUF es solo texto.

## Capacidades

- Generación de texto conversacional en chino e inglés, con foco en roleplay de largo recorrido.
- Capacidad de mantener diálogo multi-turno en el contexto que permita el runtime (la preparación del imatrix usó 4096 tokens; no se confirma contexto máximo).
- Modo "uncensored": el autor lo etiqueta así, lo que implica menor rechazo a contenidos que otros modelos filtrarían.
- Razonamiento y sentido común en el que se incide durante la calibración (mezcla con textos de lógica, física, biología, economía y matemáticas).
- Compatibilidad con runtimes GGUF (llama.cpp, Ollama, LM Studio).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente, visión, audio o modo pensamiento: no disponibles (el modelo es solo texto y no se documentan).
- Multilingüe fuera de zh/en: no disponible.

## Casos de uso

- Roleplay conversacional local: el modelo se ha calibrado con un 82,9 % de diálogo de roleplay en chino, por lo que es adecuado para personajes con conversaciones largas en un entorno doméstico con GPU de consumo.
- Chat de personaje con contexto moderado: con 4096 tokens de ventana comprobados en la calibración, encaja en escenarios de conversación de varios turnos donde no se necesita una ventana muy grande.
- Experimentación con modelos sin censura: útil para investigadores que quieren estudiar el comportamiento de modelos alineados de forma laxa frente a contenidos sensibles, en un entorno aislado.
- Despliegue en CPU o GPU modestas: el fichero Q4_K_M de 5,68 GB permite ejecución local con llama.cpp u Ollama en máquinas sin GPU dedicada de gama alta.
- Integración en aplicaciones de escritorio con LM Studio: al ser GGUF, se puede cargar directamente en entornos de escritorio para pruebas de prompt engineering bilingüe zh/en.
- Evaluación comparativa de cuantizaciones: el repo sirve como referencia de cómo varía el rendimiento de un 9B al aplicar imatrix específica frente a cuantizaciones sin imatrix; útil para pipelines de cuantización internos.
- Generación de texto bilingüe en chino e inglés en entornos sin conexión, evitando llamadas a APIs en la nube cuando se requiere privacidad local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato numérico de proceso es el BPW de la cuantización (5,0660 BPW para Q4_K_M) y el coste de tamaño (5,68 GB frente a 18,84 GB del bf16), pero no hay evaluaciones de MMLU, HumanEval, GSM8K ni de tareas de roleplay que permitan comparar en cifras con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,7 a 6,5 GB para el GGUF Q4_K_M con overhead de contexto (4K-8K tokens); el peso del fichero es 5,68 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4080/4090, A10, L4, A100 y H100 para mayores contextos y concurrencia. Una GPU de 8 GB puede ser insuficiente según el contexto y el backend; se recomienda 8 GB o más para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con cuantización Q4_K_M y contexto de 4K; en tarjetas de 6 GB o menos habría que reducir contexto o cuantizar más agresivamente.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`), Ollama (`ollama create` con Modelfile), LM Studio y otros runtimes GGUF. La model card muestra el comando `llama-cli -m <fichero>.gguf -ngl 99 -c 4096`.
- CPU: ejecutable en modo solo-CPU con llama.cpp, aunque la latencia será sensiblemente mayor; no hay cifras publicadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored (base) | ≈8,95 B | no disponible | other | safetensors bf16 (18,84 GB, 4 shards) | Modelo original sin cuantizar con torre de visión |
| Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF (este) | ≈8,95 B | 4096 tokens en calibración; máximo no disponible | other | GGUF Q4_K_M (5,68 GB) | Solo texto, imatrix específica |
| Otros GGUF Q4_K_M de Qwen 3.5 en la comunidad | ≈9 B | no disponible | variable | GGUF | No se dispone de datos concretos de comparación publicados en la información proporcionada |

No hay benchmarks ni comparativas oficiales frente a modelos equivalentes de la misma categoría (por ejemplo, otras variantes de Qwen 3.5 de ~9B o familias de 8-9B orientadas a roleplay) en la información disponible. Por tanto, la comparativa queda a nivel de formato, tamaño y licencia.

## Limitaciones y advertencias

- Licencia "other" sin texto de licencia publicado en la información: antes de cualquier uso comercial es necesario consultar los términos y, en especial, la licencia del modelo base Qwen 3.5 y del fine-tune de origen, ya que hay restricciones habituales en modelos de usuario individual.
- Modelo "uncensored": puede producir contenido sensible, ofensivo o inadecuado con más facilidad que versiones alineadas; se recomienda supervisión y filtros de salida en cualquier uso público.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de robustez en uso real; conviene tratar este GGUF como material experimental.
- Sesgos e idioma: la calibración es un 82,9 % en chino, lo que puede sesgar la calidad hacia chino frente a inglés; el modelo solo declara soporte zh/en.
- Alucinación: al ser un fine-tune de roleplay sin benchmarks de verdad factual, es esperable una tasa de alucinación alta respecto a modelos generalistas.
- Contexto: se ha diseñado para 4096 tokens en la calibración; no se confirma que el modelo base permita ventanas mucho mayores.
- Solo texto: la torre de visión fue excluida, no hay visión, audio ni otras modalidades.
- Ruido en la cuantización: al haber usado imatrix específica de roleplay, la calidad en otras tareas (código, matemáticas puras) puede degradarse respecto a cuantizaciones con imatrix más equilibrada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored-GGUF
- Modelo base sin cuantizar: https://huggingface.co/fengpeisheng1/Qwen3.5-9B-Qwythos-Deckard-V4.2-SLERP-Uncensored
- Repositorio de llama.cpp (referenciado en la model card, commit 2342220): no disponible en la búsqueda web
- Otros enlaces (papers, blogs, demos): no disponible
