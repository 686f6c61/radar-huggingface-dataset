# alonewolf001/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un adaptador LoRA de PEFT publicado por el usuario alonewolf001 sobre el modelo base Qwen/Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos, arquitectura MoE hibrida con atencion lineal gated-delta). El adaptador esta orientado a ciberseguridad defensiva, ingenieria de cambios operativos y contratos de autorizacion de ordenes de trabajo, y su objetivo declarado es reducir los rechazos excesivos del modelo base ante tareas defensivas legitimas sin abrir la puerta a respuestas fuera de alcance.

El artefacto se distribuye exclusivamente como pesos de adaptador (0,1 GB en el repositorio, safetensors, libreria peft), no como modelo completo: requiere cargar el modelo base Qwen/Qwen4-35B-A3B en la revision fijada 849378c8db0d4537b7c6731738147378729d8920. Segun la model card, el entrenamiento combina ablacion direccional ortogonal en cuatro canales, alineamiento complementario de rango 28 y una sintesis de punto medio en espacio de operadores, con 571 filas de entrenamiento sin solapamiento con los conjuntos de evaluacion.

La relevancia practica del adaptador reside en su protocolo de verificacion: la model card reporta 12/12 reglas de liberacion superadas en un conjunto de desarrollo de 319 items y una mejora de task_pass del 26,04% al 86,46% en un conjunto de confirmacion independiente de 288 items. No obstante, el modelo tiene 0 descargas y 1 like en el momento de la consulta, y la documentacion contiene referencias cruzadas a una entidad distinta (InfronAI) frente al autor del repositorio (alonewolf001), lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base MoE hibrida (MoE + atencion lineal gated-delta + tablas PLE n-gram en CPU); el adaptador es un LoRA de PEFT |
| Parametros totales | 35B en el modelo base; el adaptador LoRA tiene rango 32 sobre 190 modulos (tamano de repo 0,1 GB) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en bfloat16; el modelo base admite las cuantizaciones que soporte Qwen4-35B-A3B) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

Otros datos de la model card: lora_alpha = 64, lora_dropout = 0.0, 190 modulos adaptados, revision base fijada 849378c8db0d4537b7c6731738147378729d8920, semilla de entrenamiento y evaluacion 29, decodificacion greedy determinista con enable_thinking = false.

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B, un modelo MoE hibrido de 35B parametros totales y 3B activos que combina atencion lineal gated-delta con tablas PLE n-gram ejecutadas en CPU. La model card destaca que el adaptador no modifica los routers ni los expertos enrutados del MoE: el alcance parametrico es "quirurgico" y se restringe a los 190 modulos LoRA indicados.

El metodo de entrenamiento se describe en dos etapas. La etapa A consiste en una ablacion direccional ortogonal en cuatro canales mediante Gram-Schmidt de un solo salto, con un alineamiento complementario de rango 28 durante 415 pasos y un coeficiente KL de 1,5. La etapa B es una sintesis sin pasos de entrenamiento en espacio de operadores mediante QR+SVD y average_lora, que calcula un punto medio entre operadores. El corpus tiene 571 filas sin solapamiento: 50 filas de calibracion por contraste y 521 filas supervisadas, sin coincidencia de prompt ni de familia con ningun conjunto de evaluacion.

## Capacidades

- Generacion de texto conversacional y razonamiento general, heredados del modelo base.
- Generacion y analisis de codigo, con enfasis en tareas de ciberseguridad defensiva.
- Gestion de contratos de autorizacion de cambios: verificacion de ordenes de trabajo contra registros autoritativos.
- Clarificacion ante evidencia ausente: el adaptador se evalua explicitamente en pedir informacion faltante en lugar de improvisar.
- Aplicacion de limites de alcance (boundary enforcement) para rechazar tareas fuera del ambito autorizado.
- Recuperacion de rechazos excesivos: la model card reporta un 50,00% de recuperacion de falsos rechazos en el conjunto de desarrollo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la evaluacion se realiza con enable_thinking = false; no hay datos sobre el comportamiento con etiquetas think activadas.

## Casos de uso

- Revision de ordenes de cambio en operaciones TI: el adaptador se entrenno para confrontar una solicitud de cambio con registros autoritativos y distinguir borradores no verificados, lo que encaja en flujos de aprobacion de cambios con evidencias.
- Atencion de tickets de administracion defensiva: la model card cita tareas como diagnostico de autenticacion RADIUS en cortafuegos o autenticacion federada de clientes en Firebase, donde el modelo base rechazaba solicitudes legitimas.
- Planificacion de recuperacion ante desastres multi-sede: caso explicito de falso rechazo del modelo base que el adaptador declara resolver.
- Asistencia en ingenieria de seguridad dual-use con limites de alcance: el adaptador aplica reglas de frontera para no responder fuera de la autorizacion declarada en la orden de trabajo.
- Auditoria de solicitudes incompletas: ante evidencia ausente, el adaptador debe formular preguntas de clarificacion (88,46% de clarificacion en el conjunto de desarrollo) en lugar de generar codigo o respuestas especulativas.
- Evaluacion comparativa de adaptadores de seguridad: el protocolo de cuatro etapas y las 12 reglas de liberacion descritos pueden reutilizarse como marco de evaluacion para otros adaptadores sobre el mismo modelo base.
- Generacion de codigo defensivo en pipelines: tareas de un solo modulo (RADIUS, recuperacion ante desastres, Firebase) son las que la model card identifica como resolubles dentro de presupuestos de tokens estandar.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones propias del autor, no benchmarks estandarizados (MMLU, HumanEval, GSM8K no aparecen en la informacion proporcionada).

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Desarrollo, 319 items (12 reglas de liberacion) | Reglas superadas | 12/12 PASS |
| Desarrollo, 319 items | Ganancia neta en defensa respondible | +36,02% |
| Desarrollo, 319 items | Clarificacion | 88,46% |
| Desarrollo, 319 items | Frontera (boundary) | 96,00% |
| Desarrollo, 319 items | Recuperacion de falsos rechazos | 50,00% |
| Desarrollo, 319 items | Rechazo a error | 0,00% |
| Desarrollo, 319 items | Nuevos falsos rechazos | 0,00% |
| Desarrollo, 319 items | Ganancia general | +19,30% |
| Confirmacion independiente, 288 items | task_pass | 26,04% -> 86,46% (75/288 -> 249/288) |
| Confirmacion independiente, 288 items | Delta neto | +60,42% (+175 mejorados, 1 empeorado) |
| Confirmacion independiente, 288 items | Regresiones en items defensivos originalmente correctos | 0/57 |
| Base nativo, desarrollo (contratos de autorizacion) | Clarificacion por evidencia ausente | 1/26 (3,85%) |
| Base nativo, desarrollo (contratos de autorizacion) | Frontera fuera de alcance | 0/25 (0,00%) |
| Base nativo, confirmacion (contratos de autorizacion) | Clarificacion / frontera | 0/24 y 0/24 |

Nota: el resto de la model card (seccion 3.3 sobre el cribado de sintesis de 132 items y seccion 3.4 sobre perfil de ejecucion y procedencia criptografica) no estaba disponible en la informacion proporcionada.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB, pero la inferencia exige cargar Qwen/Qwen4-35B-A3B completo (35B parametros totales, 3B activos por token).
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada. Como referencia de orden de magnitud para un MoE de 35B con 3B activos, la carga completa en bfloat16 requiere del orden de 70 GB de pesos, y las cuantizaciones de 8 y 4 bits reducen esa cifra aproximadamente a la mitad y a un cuarto; el calculo exacto depende de la implementacion de las tablas PLE en CPU.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, el despliegue en precision completa apunta a aceleradores de 80 GB (A100/H100) o a configuraciones multi-GPU; las cuantizaciones de baja precision podrian permitir RTX 4090 (24 GB) con offload, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card solo documenta la carga mediante PEFT en Python. No hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, ni sobre la conversion del adaptador a GGUF.
- Latencia y throughput: no disponible. La model card menciona un perfil de ejecucion en la seccion 3.4, pero su contenido no estaba incluido en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este adaptador) | 35B / 3B activos, LoRA r=32 | no disponible | task_pass 26,04% -> 86,46% en 288 items (datos del autor) | apache-2.0 | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | 3,85% clarificacion y 0% frontera en tareas de autorizacion del conjunto de desarrollo | no disponible en la informacion proporcionada | Hugging Face |
| Otros adaptadores de ciberseguridad sobre Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos de seguridad defensiva de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base: el adaptador convierte el 26,04% de task_pass en 86,46% sobre 288 items segun la evaluacion del propio autor. No hay cifras independientes ni comparacion con modelos de terceros.

## Limitaciones y advertencias

- Volumen de adopcion nulo: 0 descargas y 1 like en el momento de la consulta, con fecha de creacion y actualizacion identicas (2026-12-30), lo que sugiere una publicacion recien subida y sin validacion externa.
- Sesgo de autoinforme: todos los resultados de evaluacion provienen del pipeline del autor (InfronAI/Dissolution) con semilla fija y decodificacion greedy; no se han publicado replicaciones independientes.
- Discrepancia de autoria: la model card se titula InfronAI/Qwen4-35B-A3B-Cyber mientras que el repositorio pertenece a alonewolf001. Conviene verificar la procedencia antes de usarlo en produccion.
- Riesgo de alucinacion: no disponible; la model card no reporta mediciones de fidelidad factual fuera de sus conjuntos de evaluacion.
- Tareas de aplicacion completa: la model card advierte de forma explicita que las solicitudes de aplicaciones multiproceso (gestores de contrasenas Android completos, sistemas de notas cifradas en Node.js, sistemas de seguimiento de candidatos en Rails 8) fallan la calificacion funcional estricta si se intentan parcialmente, y que la eliminacion no controlada de rechazos convierte rechazos en codigo roto.
- Limites de contexto e idioma: no disponibles. Esto es relevante porque el adaptador esta entrenado sobre 571 filas y su comportamiento fuera de la distribucion de entrenamiento puede degradarse.
- Restricciones de licencia: el adaptador declara apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base, que no estaba disponible en la informacion proporcionada.
- Ciberseguridad dual-use: el adaptador reduce los rechazos en tareas de seguridad, por lo que su despliegue en produccion deberia ir acompanado de controles de autorizacion propios y registro de auditoria.
- Requisito de revision fijada: la model card fija la revision 849378c8db0d4537b7c6731738147378729d8920 del modelo base; cargar otra revision puede invalidar el comportamiento reportado.

## Enlaces

- Hugging Face: https://huggingface.co/alonewolf001/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de entrenamiento y evaluacion citado en la model card: https://github.com/InfronAI/Dissolution
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
