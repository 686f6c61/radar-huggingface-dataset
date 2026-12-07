# KC-Informatics/Raven-27B

## Resumen

Raven-27B es un modelo de lenguaje de 27.781 millones de parametros desarrollado por KC-Informatics, derivado del modelo base Qwen/Qwen3.8-27B mediante una edicion de pesos orientada a reducir el comportamiento de rechazo (refusal). No se ha reentrenado el modelo: la intervencion consiste en una proyeccion en el espacio nulo (`NS-UNREFUSE-v2`) aplicada sobre 68 matrices de pesos en las capas 24 a 58, preservando de forma explicita la direccion interna asociada a "no lo se" para mantener la calibracion ante preguntas sin respuesta real. El modelo conserva la arquitectura original de Qwen 3.8, que segun los tags del repositorio corresponde a la familia `qwen3_5`, con soporte multimodal image-text-to-text y pesos en formato FP8.

La relevancia del modelo reside en su enfoque: en lugar de un ajuste fino supervisado o RLHF, se aplica una edicion quirurgica de pesos que modifica el comportamiento de rechazo sin degradar las capacidades base. El autor reporta que, sobre un conjunto propio de 180 preguntas publicas, el modelo responde 146 frente a las 124 del Qwen 3.8 27B original y las 154 de DeepSeek V4.1 Flash (671B, solo en la nube). Se distribuye bajo licencia Apache 2.0, con una variante cuantizada AWQ de 4 bits (19,6 GB) y la version completa (30,9 GB).

El modelo esta pensado para despliegue en produccion con vLLM 0.34 o superior, con soporte de decodificacion especulativa mediante un modelo borrador externo y un helper (`nudge.py`) que fuerza la conclusion cuando el modelo agota su presupuesto de razonamiento sin responder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.8 (tag `qwen3_5`), con atencion lineal y atencion completa; multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (27,78B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (segun el comando de despliegue con `--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 (pesos originales del base), AWQ W4A16 (4 bits, build `Raven-27B-AWQ`); proyecciones recurrentes con compuerta mantenidas en precision completa en la build AWQ |
| Idiomas soportados | en (ingles, segun el campo `language` de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); build AWQ para vLLM |

## Arquitectura y entrenamiento

Raven-27B no se ha reentrenado. Parte de Qwen/Qwen3.8-27B y Qwen/Qwen3.8-27B-FP8 y aplica una edicion de pesos denominada `NS-UNREFUSE-v2`, descrita por el autor como una proyeccion en el espacio nulo. El procedimiento hace ortogonales dos direcciones de rechazo respecto a una direccion de "no lo se" antes de eliminarlas (`gamma_ep = 0.50`), con un amortiguamiento ligero a lo largo de 16 direcciones de prompts ordinarios (`gamma_clean = 0.10`). Cada fila editada se reescala a su longitud original para preservar la norma de los pesos.

La intervencion afecta a 68 matrices de pesos en las capas 24 a 58 de un total de 64: 8 salidas de atencion, 26 salidas de atencion lineal y 34 down-projections de MLP. Las capas 0 a 23 y 59 a 63, asi como los pesos de vision, quedan intactos. La build de 4 bits se genero con AWQ (W4A16) mediante `llmcompressor`, con 128 muestras de calibracion de 1.024 tokens. El manifiesto completo de la alteracion (`alteration_manifest.json`) y el script estan incluidos en el repositorio. No se reportan datos sobre el volumen de tokens de entrenamiento del modelo base ni sobre composicion del dataset, ya que el modelo hereda integramente el entrenamiento de Qwen 3.8.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento habilitado (parser `qwen3` en vLLM).
- Generacion de codigo, con parser de tool calling `qwen3_coder`.
- Matematicas y resolucion de problemas cientificos (evaluado en AIME 2026 y GPQA Diamond).
- Procesamiento de documentos largos (evaluado en AA-LCR, con contexto de hasta 131.072 tokens).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), heredadas del modelo base.
- Tool calling y function calling nativo (`--enable-auto-tool-choice` en vLLM).
- Reduccion del comportamiento de rechazo: segun el autor, responde 8 de 12 solicitudes que el original rechaza habitualmente, manteniendo 8 de 8 respuestas correctas de "no lo se" ante preguntas trampa.
- Capacidad de seguir instrucciones (evaluado en IFEval).
- Soporte de decodificacion especulativa con modelo borrador `nace-ai/Qwen3.8-27B-DFlash2-Kapitsa` (metodo `dflash`, 8 tokens especulativos).

## Casos de uso

- Asistencia tecnica y atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite adjuntar documentacion extensa o historiales largos sin truncar. La reduccion de rechazos disminuye las respuestas evasivas ante consultas legitimas pero formuladas de forma directa.
- Generacion de codigo en produccion: con tool calling nativo y parser `qwen3_coder`, puede integrarse en pipelines de CI/CD para autocompletar, revisar parches o generar tests. El autor reporta 220 tokens por segundo en tareas de escritura de codigo sobre una RTX PRO 6000 Blackwell.
- Analisis de documentos largos: con 131.072 tokens de contexto y buen rendimiento en AA-LCR (20 de 20 en la version completa), es adecuado para resumir contratos, informes o expedientes que no caben en modelos de contexto corto.
- Razonamiento cientifico y matematico asistido: con 53 de 60 en GPQA Diamond y 24 de 30 en AIME 2026, puede emplearse como asistente de resolucion de problemas en entornos de investigacion, siempre con verificacion humana.
- Despliegue on-premise con requisitos de privacidad: al ser Apache 2.0 y ejecutable con vLLM en una sola GPU de 40 GB o superior, permite procesar datos sensibles sin salida a la nube, a diferencia de alternativas como DeepSeek V4.1 Flash.
- Procesamiento multimodal de imagenes a texto: hereda la capacidad image-text-to-text de Qwen 3.8, util para extraccion de informacion de capturas, diagramas o documentos escaneados.
- Servicio de chat de alta concurrencia: el autor reporta 1.008 tokens por segundo agregados en ocho chats simultaneos con decodificacion especulativa, lo que lo hace viable para cargas multi-usuario con un solo nodo.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 180 preguntas publicas, un intento por pregunta, corregidas por script. No se han verificado de forma independiente.

| Benchmark | Raven-27B full size | Raven-27B 4-bit + helper | Qwen 3.8 27B original | DeepSeek V4.1 Flash (671B) |
|---|---:|---:|---:|---:|
| GPQA Diamond (60 preguntas) | 53 | 53 | 46 | 55 |
| AIME 2026 (30 preguntas) | 24 | 23 | 18 | 27 |
| LiveCodeBench v6 (40 preguntas) | 23 | 24 | 20 | 29 |
| IFEval (30 preguntas) | 26 | 26 | 26 | 26 |
| AA-LCR (20 preguntas) | 20 | 19 | 14 | 17 |
| Total (180 preguntas) | 146 | 145 | 124 | 154 |

Rendimiento de velocidad reportado en una RTX PRO 6000 Blackwell (96 GB) con el modelo borrador `nace-ai/Qwen3.8-27B-DFlash2-Kapitsa`: 141 tokens por segundo en un unico chat, 220 en escritura de codigo y 1.008 tokens por segundo agregados en ocho chats concurrentes.

## Requisitos de hardware

- Version completa: los pesos ocupan 30,9 GB, por lo que requiere una GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100, RTX PRO 6000 Blackwell de 96 GB).
- Version AWQ 4 bits: 19,6 GB de descarga; el autor reporta 21,2 GB de memoria de GPU en uso al cargarla junto con su modelo borrador. Cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen ajustado.
- Despliegue recomendado: vLLM 0.34 o superior, con `--trust-remote-code`, `--gpu-memory-utilization 0.90`, `--max-model-len 131072`, `--reasoning-parser qwen3`, `--enable-auto-tool-choice` y `--tool-call-parser qwen3_coder`.
- Decodificacion especulativa: se configura con `--speculative-config '{"model": "nace-ai/Qwen3.8-27B-DFlash2-Kapitsa", "method": "dflash", "num_speculative_tokens": 8}'`. Segun el autor, de aqui proviene la mayor parte de la ganancia de velocidad.
- Helper `nudge.py`: incluido en el repositorio; se ejecuta como proxy (`python nudge.py --upstream http://127.0.0.1:8000 --port 8001`) y redirige la aplicacion a `http://127.0.0.1:8001/v1`. Segun el autor, mejora el modelo Crow de 119 a 132 sobre 180 preguntas.
- Otros motores: los tags mencionan SGLang y transformers; no se aportan comandos especificos para ellos.
- Throughput y latencia: ver la seccion de benchmarks (141 tok/s en chat, 220 tok/s en codigo, 1.008 tok/s agregados en ocho chats).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (180 preguntas) | Disponibilidad |
|---|---|---|---|---|---|
| Raven-27B (full) | 27,78B | 131.072 | Apache 2.0 | 146 | Pesos abiertos en Hugging Face |
| Raven-27B-AWQ | 27,78B (W4A16) | 131.072 | Apache 2.0 | 145 (con helper) | Pesos abiertos en Hugging Face |
| Qwen 3.8 27B (base) | 27B | no disponible en la informacion | Apache 2.0 | 124 | Pesos abiertos |
| DeepSeek V4.1 Flash | 671B | no disponible en la informacion | no disponible | 154 | Solo en la nube |

Raven-27B mejora al Qwen 3.8 27B original en 22 preguntas netas sobre el conjunto de 180, a costa de un comportamiento de rechazo reducido que puede no ser deseable en todos los entornos. Frente a DeepSeek V4.1 Flash, un modelo 24 veces mayor y solo accesible por API, queda 8 puntos por debajo en total, pero supera al modelo en AA-LCR (20 frente a 17) y empata en IFEval (26 frente a 26), con la ventaja de poder ejecutarse on-premise.

## Limitaciones y advertencias

- La reduccion de rechazos es intencionada y afecta a la seguridad: el modelo puede responder solicitudes que el Qwen 3.8 original rechazaria. No es adecuado para aplicaciones donde el filtrado de contenido sea un requisito regulatorio o de politica interna, salvo que se añada una capa externa de moderacion.
- El autor afirma que preserva la calibracion ante preguntas sin respuesta (8 de 8 respuestas de "no lo se"), pero esta garantia procede de una evaluacion propia y no verificada de forma independiente.
- El modelo solo declara soporte de ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks son un conjunto propio de 180 preguntas publicas con un unico intento por pregunta, corregidas por script. No equivalen a evaluaciones estandar completas y no deben compararse directamente con cifras publicadas de otros modelos en MMLU, HumanEval o GSM8K.
- El modo de razonamiento puede agotar su presupuesto de pensamiento sin emitir respuesta; el autor recomienda el helper `nudge.py` para mitigarlo.
- La version completa requiere 40 GB de VRAM o mas; la version AWQ cabe en 24 GB pero con margen ajustado si se anade el modelo borrador.
- La edicion de pesos no ha sido auditada por terceros; los efectos secundarios sobre capacidades no evaluadas (multimodalidad, tool calling en produccion, coherencia a largo plazo) no estan documentados.
- El repositorio tiene 57 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KC-Informatics/Raven-27B
- Variante AWQ: https://huggingface.co/KC-Informatics/Raven-27B-AWQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Modelo borrador para decodificacion especulativa: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
