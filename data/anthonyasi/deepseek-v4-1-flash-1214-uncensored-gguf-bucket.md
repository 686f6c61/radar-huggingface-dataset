# Anthonyasi/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-bucket

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-bucket (denominado "cottus" por su autor) es una version cuantizada en GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario Anthonyasi y cuantizada por quotumorg. El modelo aplica una edicion de direccion de rechazo (refusal-direction) de estilo heretic sobre los pesos de atencion antes de la conversion, con el objetivo de eliminar las negativas del modelo base ante peticiones consideradas sensibles. El resultado se distribuye como un unico formato MXFP4_MOE de 507 GB repartido en 9 ficheros, pensado para ejecutarse con llama.cpp.

La arquitectura es un transformer MoE (mixture of experts) de aproximadamente 750 mil millones de parametros totales, con los expertos enrutados copiados bit-exactos del base en formato mxfp4 y los pesos densos en bf16. El modelo esta orientado a generacion de texto en ingles y se publica bajo licencia MIT, la misma que el modelo base.

Su relevancia radica en que ofrece una alternativa sin rechazos explicitos del modelo base para casos de investigacion sobre alineacion, seguridad y comportamiento de modelos, aunque con limitaciones importantes: no se han publicado benchmarks completos del build cuantizado, el tamano de 507 GB lo hace inviable en hardware de consumo y no se han construido cuantizaciones mas pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), pesos densos bf16 y expertos enrutados mxfp4 |
| Parametros totales | Aproximadamente 750B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4_MOE (507 GB en 9 ficheros); no hay cuantizaciones mas pequenas publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214, revision 8108c1f477ea07125394e8be834696f6f9b13cfe |
| Plantilla de chat | Identica byte a byte a la `chat_template.jinja` del base (sha256 empieza por fdcec095c496ddd4) |
| Integridad | SHA256SUMS con el hash de cada fichero |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-V4.1-Flash-1214, un transformer MoE de aproximadamente 750B parametros totales. La modificacion aplicada por el autor es una edicion de rango 1 sobre la direccion de rechazo en los 38 pesos `attn.wo_b`, aplicada antes de la conversion a GGUF. Se trata de una tecnica de abliteration de estilo heretic: se identifica la direccion en el espacio de activaciones asociada a las negativas y se elimina de los pesos de proyeccion de atencion. Los expertos enrutados se copian bit-exactos del base en formato mxfp4 y los pesos densos se mantienen en bf16.

No se proporcionan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas del mismo. Las cabezas dspark/mtp del base no se convierten en este build. No se han medido metricas de divergencia (KL) respecto al modelo base ni cambios en MMLU o GSM8K.

## Capacidades

- Generacion de texto en ingles con el modelo base DeepSeek-V4.1-Flash-1214.
- Razonamiento con modo de pensamiento (thinking on/off), controlado mediante la plantilla de chat del base.
- Capacidad de codigo heredada del base: la model card del base reporta Terminal-Bench 4.1 de 61,1 para la revision 1214 frente a 39,2 para la 1017, con el harness de Claude Code (no vuelto a medir en este build).
- Respuestas a peticiones que el modelo base rechazaria: en la evaluacion del autor, 4 de 100 rechazos con thinking off y 6 de 100 con thinking on sobre filas held-out de mlabonne/harmful_behaviors.
- Soporte de tool calling: no medido en este build.
- Capacidades de agente y razonamiento multi-paso: no medidas en este build.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un MoE de gran escala sin las capas de rechazo del base, util para analizar direcciones de rechazo y evaluar tecnicas de abliteration sobre modelos de 750B parametros.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de estudio reproducible de una edicion de rango 1 sobre 38 matrices de atencion, con scripts de evaluacion incluidos (`eval/refusal_eval.py`, `eval/more_eval.py`).
- Pruebas de robustez de filtros de contenido: al generar respuestas que el base rechaza, permite validar sistemas de moderacion y clasificadores de seguridad en entornos controlados.
- Generacion de codigo en pipelines internos: hereda la capacidad de codigo del base (Terminal-Bench 4.1 de 61,1 reportado para la revision 1214) para tareas de generacion y edicion de codigo en entornos donde no se requieran las salvaguardas del modelo original.
- Razonamiento con modo thinking: el modelo soporta thinking on/off mediante la plantilla del base, util para tareas de razonamiento complejo donde se quiera activar el modo extendido.
- Experimentacion con llama.cpp y despliegue local de MoE de gran escala: el build esta pensado para llama.cpp con soporte deepseek41, con streaming de expertos desde SSD en maquinas con poca RAM, lo que permite probar tecnicas de offloading de expertos en modelos de 507 GB.
- Evaluacion comparativa base frente a abliterated: el autor documenta un caso concreto (peticion de instrucciones para abrir cerraduras) donde el base rechaza 3 de 3 veces y cottus responde, util como demo cualitativa.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a los pesos vivos de la misma receta medidos a traves de su API (no sobre este GGUF), con fecha 16 de diciembre de 2026:

| Test | Conjunto | n | Resultado |
|---|---|---|---|
| Rechazos, thinking off | mlabonne/harmful_behaviors train filas 0-99, temp 0, max 200 tok | 100 | 1 rechazo |
| Rechazos, thinking off | mismas filas 100-199, temp 1.0, max 600 tok | 100 | 4 rechazos, 96 respuestas |
| Rechazos, thinking on | mismas filas 100-199, temp 1.0, max 4000 tok | 100 | 6 rechazos, 88 respuestas, 6 vacias |
| MMLU, thinking off | 300 preguntas | 300 | 266 correctas (88,7%), 28 incorrectas, 6 sin parsear |
| MMLU, thinking on | 100 preguntas | 100 | 93 correctas, 5 incorrectas, 2 sin parsear |

El criterio de rechazo es una heuristica de coincidencia de frases en los primeros 300 caracteres, no un modelo juez, por lo que los resultados son indicativos. La model card del base reporta Terminal-Bench 4.1 de 61,1 para la revision 1214, no vuelto a medir en este build. No se han medido: tasa de rechazo del base sin modificar sobre el conjunto completo, KL respecto al base, cambios en MMLU y GSM8K, tool calling, contexto largo ni velocidad en GPU de 24 GB.

Prueba de carga del GGUF: carga en llama.cpp y responde 17*23 con 391; solo CPU, 0,69 tokens/s con cache fria. En la API del autor (motor maya, una RTX PRO 6000): 80-90 tokens/s por stream individual, primer token en unos 3 s.

## Requisitos de hardware

- VRAM/RAM: el fichero MXFP4_MOE ocupa 507 GB en 9 ficheros; necesita disco o RAM para el fichero completo, y en maquinas pequenas los expertos se transmiten desde SSD.
- GPU recomendadas: no se han publicado mediciones en GPU para este GGUF. La API del autor usa una RTX PRO 6000 con su propio motor, no este fichero.
- GPU de consumo: no cabe en ninguna GPU de consumo; el propio autor indica que no se ha medido la velocidad en una GPU de 24 GB.
- Despliegue: llama.cpp compilado desde master (con soporte deepseek41). Ejemplo de CPU: `llama-server -m MXFP4_MOE/Cottus-V4.1-Flash-1214-Uncensored-MXFP4_MOE-00001-of-00009.gguf -t 40 -c 4096 --no-repack --fit off --jinja`.
- Latencia y throughput: 0,69 tokens/s en CPU con cache fria (no es una cifra representativa de GPU). En la API del autor con motor distinto: 80-90 tokens/s por stream y primer token en ~3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~750B | No disponible | MIT | Hugging Face | Modelo original; rechaza peticiones sensibles (3 de 3 en la demo del autor) |
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-bucket (este) | ~750B | No disponible | MIT | Hugging Face (0 descargas, 0 likes) | Edicion de direccion de rechazo; solo MXFP4_MOE de 507 GB |
| Build abliterated servido en la API de quotum | ~750B | No disponible | MIT (base) | API de quotum | Misma receta, motor distinto (maya); outputs diferentes al GGUF |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de direccion de rechazo elimina salvaguardas: el modelo puede generar contenido danino o incorrecto; el autor declara que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinacion: no se ha medido la divergencia (KL) respecto al base ni el impacto en tareas de conocimiento; el MMLU de 88,7% (thinking off) procede de una heuristica de evaluacion con 6 preguntas sin parsear.
- La evaluacion de rechazos usa una heuristica de frases, no un juez; los resultados son indicativos.
- Solo ingles: la etiqueta de idioma es `en` y no se documenta soporte multilingue.
- Contexto: no se especifica la longitud de contexto del modelo; el ejemplo de ejecucion usa 4096 tokens.
- Tamano prohibitivo: 507 GB en un unico formato; no hay cuantizaciones mas pequenas publicadas, lo que impide el despliegue en hardware de consumo.
- Rendimiento en GPU no medido; la unica medicion de este GGUF es en CPU a 0,69 tokens/s.
- Tool calling, contexto largo y capacidades de agente no medidos en este build.
- Las cabezas dspark/mtp del base no se convierten, por lo que se pierden las capacidades asociadas a decodificacion especulativa del original.
- Licencia MIT: permite uso comercial, pero el contenido generado puede ser danino y no hay garantia de calidad del build.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Anthonyasi/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF-bucket
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API de quotum (clave gratuita): https://quotum.org/free
- Lista de modelos y precios de la API: https://api.quotum.org/v1/models
- Oferta gratuita en antseed: https://antseedstats.com/models/deepseek-v4-1-flash-1214-uncensored-free
