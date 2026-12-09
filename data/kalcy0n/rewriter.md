# kalcy0n/rewriter

## Resumen

kalcy0n/rewriter es un checkpoint publicado en Hugging Face que se presenta como un "humanizador de pasajes anclado a la fuente" (source-grounded passage humanizer). No se trata de un modelo entrenado desde cero, sino de una copia de los pesos del modelo Qwen3-4B-Instruct-2507 de Alibaba, en la revision upstream `7744afa8566e264af1a92a806d8d9aae00cc7c78`, redistribuida sin adaptacion de pesos. El comportamiento de edicion no reside en los pesos, sino en los prompts, esquemas y el renderizador de spans incluidos en el fichero `writer.py` del repositorio.

El modelo resuelve un problema concreto: dado un pasaje de prosa, decidir si necesita reparacion, seleccionar el span a editar y proponer un reemplazo que preserve el significado original. Para ello utiliza un "brief" derivado de la fuente que registra genero, proposito, idea principal y relaciones que la edicion debe mantener. La relevancia de esta ficha es acotada: se trata de un artefacto experimental de un autor individual, con 25 descargas y cero likes en el momento de la consulta, y cuyas propias limitaciones medidas indican que el pipeline completo no logro completar ninguna de las cinco reparaciones requeridas en su conjunto de desarrollo.

Arquitectura y tamano corresponden a Qwen3-4B-Instruct-2507: un transformer denso de 4.022.468.096 parametros, distribuido en formato safetensors con cuantizacion NF4 de bitsandbytes. El repositorio ocupa 3,6 GB. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507, sin modificacion de pesos) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (corresponde a la del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | NF4 (bitsandbytes), checkpoint de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,6 GB) |

## Arquitectura y entrenamiento

El checkpoint no introduce cambios arquitectonicos ni entrenamiento adicional: los pesos publicados son los del modelo upstream sin adaptar, segun declara el propio autor en la model card. La arquitectura subyacente es la de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros en su version Instruct de julio de 2025. La unica transformacion aplicada es la cuantizacion NF4 de bitsandbytes realizada por Unsloth sobre el checkpoint original.

La innovacion tecnica del repositorio no esta en el modelo sino en el andamiaje de inferencia: `writer.py` implementa un pipeline por etapas con prompts y esquemas JSON validados mediante lm-format-enforcer. Las etapas son `plan` (decidir si el pasaje requiere edicion), `brief` (construir el resumen de genero, proposito y relaciones a preservar), `replace` (proponer el reemplazo dentro del span) y `semantic` (comparar original y candidato para detectar cambios de significado). El pipeline completo anade ademas comprobaciones de superficie, de operadores logicos, entailment bidireccional y un juez de reparacion independiente. No se documenta RLHF, DPO ni dataset de entrenamiento propio, porque no existe ajuste sobre los pesos.

## Capacidades

- Generacion de texto y edicion de prosa en ingles (los ejemplos de la model card estan en ingles).
- Planificacion de edicion: clasificacion de un pasaje como `KEEP`, `UNCHANGED`, `REJECTED` o `REVIEW`.
- Seleccion de spans de edicion y propuesta de reemplazo acotada a ese span.
- Verificacion semantica entre original y candidato (etapa `semantic`).
- Salida estructurada mediante esquemas JSON forzados con lm-format-enforcer.
- Exposicion de mensajes por etapa mediante el comando `messages` de la libreria estandar, pensado para integrarse en un servicio de revision.
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, codigo, matematicas, tool calling, multilingueismo) que no estan validadas ni documentadas en este checkpoint.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito en este repositorio.

## Casos de uso

- Reescritura de pasajes con preservacion de significado: el pipeline recibe un texto, construye un brief con genero y proposito y propone un reemplazo dentro de un span delimitado, lo que permite auditar exactamente que fragmento cambia.
- Revision editorial asistida: la etapa `plan` clasifica pasajes como `KEEP` cuando el planificador los considera correctos, lo que sirve como filtro previo antes de una revision humana.
- Deteccion de errores gramaticales acotados: la model card cita como fallos objetivo la concordancia sujeto-verbo y la atribucion de actor, aunque los resultados medidos muestran que no los corrige de forma fiable.
- Servicio de revision por etapas: el comando `messages` expone los mensajes exactos de cada etapa, lo que permite integrar el modelo en un backend que separe planificacion, brief, reemplazo y verificacion semantica.
- Experimentacion con edicion anclada a fuente: util como banco de pruebas para investigadores que quieran evaluar pipelines de edicion con verificacion de entailment y jueces independientes.
- Prototipado de humanizacion de texto con trazabilidad: cada salida incluye el estado (`KEEP`, `UNCHANGED`, `REJECTED`, `REVIEW`) y, en el pipeline completo, comprobaciones de superficie y logicas antes de entregar un resultado.
- Evaluacion comparativa de prompts sobre Qwen3-4B: al no haber pesos adaptados, el repositorio sirve para medir el efecto de distintas estrategias de prompting y esquemas sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta una evaluacion cualitativa sobre nueve pasajes sinteticos de desarrollo:

| Metrica | Resultado |
|---|---|
| Pasajes que devolvieron el original | 9 de 9 |
| Pasajes estructurados preservados correctamente | 3 de 3 |
| Reparaciones requeridas completadas | 0 de 5 |
| Reescrituras distintas entregadas para medir estilo | 0 |

Los fallos citados incluyen atribucion de actor, ordenacion de una excepcion antes de una instruccion general y concordancia sujeto-verbo. El autor indica que pasajes mas largos o distintos requieren evaluacion separada.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta cuantizado en NF4, por lo que los pesos ocupan aproximadamente 2 GB; con overhead de activaciones y contexto, se estima un uso de 4 a 6 GB en BF16 nativo para las capas no cuantizadas, aunque el autor no publica cifras exactas.
- GPU recomendadas: el autor exige una GPU CUDA con soporte de BF16 nativo. Cualquier GPU Ampere o superior (RTX 3090, RTX 4090, A100, H100) cumple el requisito.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 de 12 GB en adelante, aunque no se documenta una medicion oficial.
- Opciones de despliegue: el repositorio esta disenado para ejecutarse con `writer.py` sobre PyTorch, Transformers, Accelerate, bitsandbytes y lm-format-enforcer. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El pipeline completo ejecuta varias etapas secuenciales (plan, brief, replace, semantic, mas comprobaciones), lo que multiplica el coste por pasaje respecto a una unica generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kalcy0n/rewriter | 4.022 M | no disponible | Edicion de prosa con pipeline por etapas sobre Qwen3-4B | Apache 2.0 | Hugging Face, 25 descargas |
| Qwen/Qwen3-4B-Instruct-2507 | ~4.000 M | no disponible en esta ficha | Modelo base instruct generalista | Apache 2.0 | Hugging Face, ampliamente distribuido |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | ~4.000 M | no disponible en esta ficha | Version cuantizada NF4 del anterior | Apache 2.0 | Hugging Face |

La comparativa relevante es contra el propio modelo base: kalcy0n/rewriter no anade pesos ni capacidades sobre Qwen3-4B-Instruct-2507, solo un pipeline de prompts y validacion. Cualquier modelo instruct de 4.000 millones de parametros con contexto suficiente puede reproducir el enfoque con los prompts adecuados. No se dispone de datos para comparar con otros humanizadores o editores de texto especificos.

## Limitaciones y advertencias

- Los pesos son identicos al modelo upstream sin adaptar; el comportamiento de edicion depende enteramente de los prompts y del codigo de `writer.py`, no del checkpoint.
- La evaluacion medida es muy desfavorable: cero de cinco reparaciones requeridas completadas en nueve pasajes sinteticos, con todos los pasajes devueltos sin cambios.
- Los fallos documentados incluyen concordancia sujeto-verbo y atribucion de actor, es decir, errores gramaticales basicos que el pipeline no corrige.
- No hay datos sobre sesgos, alucinacion o comportamiento multilingue especificos de este checkpoint; solo cabria atribuir los del modelo base Qwen3-4B, no documentados aqui.
- El autor advierte que pasajes mas largos o de distinto genero requieren evaluacion separada; la validacion se limita a nueve pasajes sinteticos.
- El punto de entrada portable `writer.py run` se detiene en la etapa de candidato y no aplica las comprobaciones de superficie, operadores logicos, entailment bidireccional ni el juez de reparacion independiente del experimento completo.
- Las generaciones truncadas o malformadas provocan un error, lo que exige gestion explicita de excepciones en produccion.
- Requiere Python 3.11+, PyTorch, Transformers, Accelerate, bitsandbytes, lm-format-enforcer y una GPU CUDA con BF16 nativo, lo que restringe el despliegue a entornos con GPU.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad de las ediciones ni sobre el cumplimiento de los casos de uso previstos.
- El repositorio tiene 25 descargas y cero likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kalcy0n/rewriter
- Checkpoint cuantizado base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit/tree/7744afa8566e264af1a92a806d8d9aae00cc7c78
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
