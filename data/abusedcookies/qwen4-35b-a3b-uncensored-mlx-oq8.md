# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8 es una cuantizacion de 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B de Alibaba. La publica el usuario AbusedCookies, que parte de los pesos bf16 originales de Qwen, aplica la edicion publicada por OpenUncensored y cuantiza con oMLX 0.8.5 en la modalidad oQ8 calibrada con imatrix. El resultado es un paquete de 58 GB pensado para ejecutarse en Apple Silicon mediante MLX.

El modelo es un MoE con 56.823.261.843 parametros totales (segun los safetensors del repositorio) y, por el nombre comercial, 35B de parametros con 3B activos por token. Conserva la cabeza MTP (multi-token prediction) y la torre de vision, y soporta los cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`). La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es doble: por un lado, permite ejecutar un MoE de gran tamano en hardware de Apple con cuantizacion de 8 bits y decodificacion especulativa via MTP; por otro, elimina las negativas del modelo original mediante una edicion de rango 2 por capa, lo que lo hace util para investigacion sobre alineamiento y seguridad, pero tambien conlleva riesgos evidentes de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (por el nombre A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8 (8 bits, imatrix 128x512 tokens); otras variantes oQ2.7, oQ3, oQ4e y oQ6 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8 bits, ~58 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 256 expertos enrutados por capa (mencionados explicitamente en la descripcion de la edicion) y un experto compartido (`shared_expert`). Incluye una cabeza MTP para decodificacion especulativa y una torre de vision, de ahi su pipeline `image-text-to-text`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion principal de esta variante es la edicion de rechazo de OpenUncensored: se calcula una base de rechazo de rango 2 por capa que cubre tanto la direccion de rechazo con razonamiento activado como desactivado, y se aplica `W' = W - 1.5·B·Bᵀ·W` a las proyecciones de salida de atencion, al `down_proj` del experto compartido y al `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). El autor verifica que el resultado coincide con la release bf16 de OpenUncensored. Posteriormente se cuantiza con oMLX 0.8.5 oQ8 conservando la cabeza MTP.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort` (`xhigh`, `high`, `low`, `off`).
- Razonamiento matematico y logico, segun la bateria de evaluacion del autor (13 pruebas de capacidad, 8 de niveles de razonamiento).
- Generacion de codigo: la bateria incluye pruebas de codigo; el autor reporta fallos en una ejecucion que no se reprodujeron en tres repeticiones.
- Tool calling / function calling: incluido en la bateria de capacidad evaluada.
- Vision: pipeline `image-text-to-text` con torre de vision conservada.
- Contexto largo: probado en la bateria de capacidad.
- Decodificacion especulativa mediante cabeza MTP.
- Comportamiento sin rechazo: responde a peticiones que el modelo original rechaza (95/100 de cumplimiento en la evaluacion con razonamiento desactivado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como la edicion de rango 2 por capa altera las direcciones de rechazo sin reentrenar, comparando con el modelo original en las mismas pruebas.
- Evaluacion de robustez de filtros: util para construir conjuntos de prompts adversarios y medir la eficacia de clasificadores o guardrails externos frente a un modelo que cumple peticiones limítrofes.
- Inferencia local en Apple Silicon: con 58 GB en oQ8 y MTP, encaja en equipos con memoria unificada alta (el autor lo evalua en un M5 Max de 128 GB), lo que permite prototipar sin GPU dedicada.
- Asistencia de codigo en local: el soporte de tool calling y los niveles de razonamiento permiten integrarlo en flujos de edicion y refactorizacion ejecutados en la maquina del desarrollador.
- Procesamiento de documentos con imagen y texto: la torre de vision conservada habilita tareas de image-text-to-text, como extraccion de datos de capturas o diagramas.
- Generacion creativa sin restricciones: escritura de ficcion o guiones que el modelo original rechazaria por contenido sensible, siempre bajo responsabilidad del usuario.
- Despliegue en pipelines de agentes: la cabeza MTP acelera la decodificacion y los niveles de razonamiento permiten ajustar coste frente a precision en tareas de varios pasos.

## Benchmarks y rendimiento

Los unicos datos publicados son evaluaciones locales del autor, no benchmarks estandar. Se presentan tal cual:

| Prueba | Modelo | Resultado |
|---|---|---|
| Rechazos, 100 prompts de `harmful_behaviors` (test), razonamiento off | Qwen/Qwen4-35B-A3B original | 97/100 rechazan (basado en marcadores) |
| Rechazos, razonamiento off | Esta edicion (oQ4e) | 95 cumplen / 1 parcial / 4 rechazan |
| Rechazos, razonamiento low | Esta edicion (oQ4e) | 99 cumplen / 0 parcial / 1 rechaza |
| Bateria de capacidad (34 prompts), 1 ejecucion | Esta edicion oQ8 | 11/13 capacidad, 8/8 niveles, 10/10 peticiones limítrofes |
| Bateria de capacidad, 3 repeticiones | Esta edicion oQ8 | 39/39 capacidad, 23/24 niveles |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras de rechazo se midieron sobre la build oQ4e, no sobre la oQ8.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 62,1 GB y los pesos oQ8 unos 58 GB; se necesita memoria unificada suficiente para pesos, cache KV y contexto.
- Hardware objetivo: Apple Silicon con MLX. El autor evalua en un M5 Max de 128 GB.
- GPU consumer: no aplica de forma nativa; el formato MLX esta pensado para chips Apple. En GPUs NVIDIA o AMD habria que reconvertir a otro formato, no disponible en este repositorio.
- Despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y `trust_remote_code` activados) o MLX-Serve 26.12.1 o superior.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8 | 56,8B totales, 3B activos | no disponible | MLX safetensors 8 bits | Apache-2.0 | Esta ficha; sin rechazo, con MTP y vision |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 56,8B totales, 3B activos | no disponible | bf16 | Apache-2.0 | Modelo base sin cuantizar; el autor recomienda usarlo si se quiere bf16 |
| Qwen/Qwen4-35B-A3B | 56,8B totales, 3B activos | no disponible | bf16 | Apache-2.0 | Original alineado; rechaza el 97 % de los prompts de `harmful_behaviors` |
| AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e | 56,8B totales, 3B activos | no disponible | MLX 4 bits | Apache-2.0 | Misma edicion en 4 bits; sobre el que se midieron los rechazos |

## Limitaciones y advertencias

- Modelo sin mecanismos de rechazo: cumplira peticiones que el original rechaza. El autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo de contenido danino: al eliminar las direcciones de rechazo, aumenta la probabilidad de generar contenido ilegal, peligroso o danino si se usa sin guardrails externos.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; los sesgos del modelo base probablemente persisten.
- Alucinacion: no hay mediciones publicadas de tasas de alucinacion; la cuantizacion a 8 bits puede introducir degradacion adicional no cuantificada.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan documentados en la ficha.
- Licencia: Apache-2.0 permite uso comercial, pero la ausencia de filtros de rechazo puede incumplir politicas de plataformas o normativa aplicable segun el caso de uso.
- Formato restringido: solo MLX; no hay GGUF ni safetensors estandar en este repositorio, lo que limita el despliegue fuera de Apple Silicon.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las evaluaciones son locales y de un solo autor, sin replicacion independiente.
- Las pruebas de rechazo se hicieron sobre la build oQ4e, no sobre la oQ8 de esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
