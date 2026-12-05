# da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante abliterada (sin mecanismos de rechazo) publicada por OpenUncensored. El autor del repositorio, da-z, se limita a convertir ese checkpoint a un unico fichero en formato Basalt, un runtime orientado a GPUs NVIDIA Blackwell (sm_120), combinando cuantizacion NVFP4 para los expertos enrutados con un drafter de decodificacion especulativa DFlash 2. Se trata, por tanto, de un artefacto de despliegue mas que de un modelo entrenado de cero.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token, disenado para generacion de texto e imagenes (pipeline image-text-to-text). La edicion abliterada elimina deliberadamente las negativas del modelo original, lo que lo hace inadecuado para aplicaciones donde la moderacion sea un requisito. La licencia Apache 2.0 se mantiene tanto en el checkpoint base como en el drafter.

Su relevancia actual es doble: por un lado, demuestra el flujo de conversion a NVFP4 sobre Blackwell para modelos MoE de gran tamano; por otro, incluye mediciones de velocidad reales en una RTX 5080 de 16 GB, lo que resulta util para evaluar si un MoE de 35B puede servirse en hardware de consumo con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de vision (image-text-to-text) |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q6_K/Q8_0 (proyecciones densas), Q8_0 (tabla de n-gramas), BF16 (drafter DFlash 2 y torre de vision) |
| Idiomas soportados | no disponible (la model card menciona pruebas puntuales en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (runtime Basalt); el checkpoint base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35B parametros totales de los que solo 3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo capacidad. Incluye una torre de vision que habilita la entrada de imagenes junto con texto. Sobre ese checkpoint, OpenUncensored aplico una edicion de tipo abliteration, que elimina las direcciones de activacion asociadas al rechazo de peticiones; da-z no reentrena nada, solo convierte los pesos.

La conversion aplica NVFP4 (formato de 4 bits con escalas por bloque) a los expertos enrutados, redondeando desde BF16, y reserva Q6_K o Q8_0 para las proyecciones densas segun la alineacion de filas a bloques de 256 valores. La tabla de n-gramas se guarda en Q8_0. Se incorporan dos drafters para decodificacion especulativa: el MTP propio del checkpoint (con vocabulario de borrador) y DFlash 2 de RadixArk en BF16, entrenado sobre el modelo original. La conversion se realizo con `tools/convert/convert.py` del commit `a52b5798` de Basalt. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Salida estructurada: la model card reporta pruebas especificas de "structured output" con throughput notablemente superior.
- Decodificacion especulativa mediante dos drafters (MTP y DFlash 2), seleccionables en el arranque.
- Generacion de prosa y texto libre.
- Capacidad multilingue: no documentada formalmente; hay evidencia de respuestas en chino en las pruebas del autor.
- Sin mecanismos de rechazo (abliterated): responde a peticiones que el modelo original rechazaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU Blackwell de consumo: con 16 GB de VRAM en una RTX 5080 y el drafter DFlash 2, el pack alcanza entre 266 y 720 tokens por segundo segun el tipo de tarea, lo que permite servir un MoE de 35B en hardware de gama alta consumer.
- Generacion de salida estructurada (JSON, plantillas): el rendimiento medido en la prueba de structured output (710 tokens/s) lo hace adecuado para pipelines que producen datos parseables de forma masiva.
- Investigacion sobre abliteration y seguridad: util para estudiar como la eliminacion de rechazos afecta a la calidad y a la fidelidad factual, especialmente en temas sensibles.
- Prototipado de asistentes conversacionales sin moderacion: escenarios de investigacion donde se necesita observar el comportamiento del modelo sin capas de rechazo, con la advertencia de que puede generar contenido danino o falso.
- Procesamiento de documentos con imagenes: la torre de vision permite extraer o describir contenido de capturas y figuras en flujos internos.
- Evaluacion de runtimes de cuantizacion: sirve como banco de pruebas para comparar NVFP4 frente a BF16 y para medir el impacto de los drafters en latencia y throughput.
- Generacion de prosa y borradores largos: el modo prosa mantiene velocidades de 266 a 292 tokens/s, suficiente para redaccion asistida interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que no ejecuto evaluacion de calidad ni medicion de tasa de rechazo sobre el pack cuantizado.

Si se documentan mediciones de velocidad en una RTX 5080 de 16 GB con Basalt `a52b5798` y `basalt-bench --seed 1` (tokens por segundo; DFlash 2 es la media de dos ejecuciones, MTP una sola, con variacion de aproximadamente el 15%):

| Prueba | Pack oficial, DFlash 2 | Este pack, DFlash 2 | Pack oficial, MTP | Este pack, MTP |
|---|---:|---:|---:|---:|
| Conversacion | 313 | 320 | 312 | 296 |
| Salida estructurada | 720 | 710 | 416 | 410 |
| Prosa | 292 | 266 | 284 | 281 |

## Requisitos de hardware

- VRAM estimada: el pack ocupa 46,2 GB en disco; la ejecucion de referencia se realizo en una RTX 5080 de 16 GB, lo que implica que parte de los pesos se descargan a memoria del sistema o se gestionan fuera de la VRAM. No se detalla el reparto exacto.
- GPU compatibles: exclusivamente NVIDIA Blackwell (sm_120) por el runtime Basalt; la prueba de referencia usa una RTX 5080.
- Cabe en GPU consumer: si, al menos en RTX 5080 de 16 GB, con el rendimiento indicado.
- Opciones de despliegue: Basalt (`basalt serve ... --drafter dflash2`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 266-320 tokens/s en conversacion y prosa, 710 tokens/s en salida estructurada con DFlash 2; con MTP, 281-312 y 410 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (da-z) | 35B totales / 3B activos | no disponible | `.basalt`, NVFP4 | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible (drafter) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia de origen porque la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de otros autores. No hay cifras de calidad que permitan contrastar este pack con modelos de tamano similar.

## Limitaciones y advertencias

- Ausencia total de evaluacion de calidad: el autor no midio el impacto del redondeo a NVFP4 ni la tasa de rechazo tras la cuantizacion; OpenUncensored advierte que la cuantizacion de expertos a 4 bits puede debilitar la edicion abliterada.
- Contenido danino: al estar abliterado, puede producir material ofensivo, falso o peligroso; la responsabilidad de uso recae en el operador.
- Sesgos documentados: en comprobaciones puntuales sobre temas politicos chinos, la abliteration elimina los rechazos pero deja respuestas sesgadas, incompletas o erroneas, en particular sobre Xinjiang y en idioma chino.
- Riesgo de alucinacion: no cuantificado, pero previsible en un modelo sin moderacion y sin evaluacion de fidelidad.
- Contexto e idiomas: la longitud de contexto y la lista de idiomas soportados no estan disponibles, lo que impide planificar cargas con ventanas largas o requisitos multilingues estrictos.
- Dependencia de plataforma: el formato `.basalt` solo funciona en GPUs NVIDIA Blackwell con el runtime Basalt; no hay portabilidad a otros stacks de inferencia.
- Madurez del artefacto: cero descargas y cero likes en el momento de la consulta, creado y actualizado el mismo dia; sin validacion comunitaria.
- Licencia: Apache 2.0 permite uso comercial, pero debe verificarse la cadena de licencias del checkpoint base y del drafter, que la model card declara compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/da-z/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint abliterado base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Basalt: https://github.com/jesdga95/basalt
