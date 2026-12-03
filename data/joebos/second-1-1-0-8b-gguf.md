# joebos/Second-1.1-0.8B-GGUF

## Resumen

Second-1.1-0.8B-GGUF es la distribucion cuantizada en formato GGUF del modelo Second-1.1-0.8B, un modelo de lenguaje de aproximadamente 1.006 millones de parametros (1B) especializado en analisis de partidas de ajedrez. Lo desarrolla el autor independiente joebos y esta disenado especificamente para ejecutarse en el navegador mediante WebAssembly (wllama) o en portatiles con poca memoria a traves de llama.cpp, gracias a un unico fichero Q4_K_M de unos 508 MB.

El modelo resuelve un problema concreto: ofrecer revision post-partida de ajedrez (analisis de jugadas, veredictos sobre errores y explicaciones en lenguaje natural) sin requerir infraestructura de servidor ni GPU dedicada. Su licencia Apache 2.0 y su empaquetado en un solo fichero lo hacen adecuado para integraciones ligeras, como una extension de Chrome.

La relevancia actual reside en su enfoque de despliegue en el cliente: un modelo de 1B parametros cuantizado a 4 bits que cabe en memoria de portatiles modestos y se ejecuta integramente en el navegador. No obstante, se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin documentacion tecnica detallada sobre su arquitectura o su entrenamiento mas alla de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 1B parametros; arquitectura no especificada en la model card) |
| Parametros totales | 1.006.672.704 (~1B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico `Second-1.1-0.8B-Q4_K_M.gguf`, ~508 MB); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones ocultas) ni el proceso de entrenamiento. Se sabe que el modelo base es joebos/Second-1.1-0.8B, distribuido en safetensors y con un adaptador LoRA asociado segun la propia model card, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en la arquitectura sino en el empaquetado y el despliegue: un unico fichero GGUF Q4_K_M pensado para ejecutarse con wllama (WebAssembly) en el navegador y con llama.cpp en local. Ademas, el proyecto incluye un mecanismo de seguridad (`extension/src/lock.ts`) que bloquea la asistencia durante partidas en vivo y puzles, restringiendo el uso al analisis post-partida. No hay informacion publica sobre decodificacion especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Generacion de texto orientada al analisis de ajedrez: evaluacion de jugadas, veredictos sobre errores y explicaciones en lenguaje natural.
- Revision post-partida y estudio: el modelo esta disenado para comentar partidas ya jugadas, no para asistir en vivo.
- Formato de salida controlado: los benchmarks indican que el 100% de las respuestas caen en la banda de longitud objetivo, lo que sugiere un formato de respuesta muy restringido.
- Ejecucion en navegador mediante WebAssembly (wllama) y en local con llama.cpp.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Revision post-partida en el navegador: el modelo se ejecuta con wllama en WebAssembly y analiza partidas ya finalizadas, generando comentarios jugada a jugada sin enviar datos a un servidor; su tamano de ~508 MB permite la descarga inicial en conexiones domesticas.
- Extension de Chrome para estudio de ajedrez: el repositorio del autor incluye una extension que integra el modelo; el bloqueo durante partidas en vivo (`lock.ts`) lo hace adecuado para entornos de aprendizaje donde se quiere evitar asistencia en juego activo.
- Analisis en portatiles de baja memoria: al ser un unico fichero Q4_K_M de ~508 MB, cabe en equipos sin GPU dedicada y con RAM limitada, ejecutandose por CPU con llama.cpp.
- Herramientas educativas offline: permite construir aplicaciones de ensenanza de ajedrez que funcionan sin conexion una vez descargado el modelo, util en entornos con conectividad limitada.
- Procesamiento por lotes de partidas en local: mediante llama.cpp CLI se pueden analizar lotes de partidas (por ejemplo, de una base de datos propia) sin coste de API, aprovechando el formato de salida controlado que el modelo mantiene en el 100% de los casos segun sus benchmarks.
- Prototipado rapido de asistentes de ajedrez: su licencia Apache 2.0 y su naturaleza de fichero unico facilitan la integracion en demos y pruebas de concepto, como la Space estatica del autor, sin gestion de infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto congelado `testset-1.1` (320 elementos, Reward v3):

| Metrica | Resultado |
|---|---|
| Tasa de fallo grave (hard-fail rate) | 2,81% (9/320) |
| Recompensa media (mean reward) | 0,9519 |
| Precision de veredicto | 99,48% |
| Longitud dentro de la banda objetivo | 100,0% |
| Rubrica sin sesgo (gemini-3.8-flash) | 3,54 / 5,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son especificas del dominio de ajedrez y del formato de evaluacion del autor, por lo que no son comparables con benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero Q4_K_M ocupa ~508 MB y puede ejecutarse en CPU con unos 1-2 GB de RAM disponibles.
- GPU recomendadas: no aplica para el caso de uso previsto (navegador y CPU). En caso de usar llama.cpp con aceleracion, cualquier GPU con al menos 2 GB de VRAM seria suficiente para el fichero cuantizado.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna con 2 GB o mas de VRAM; tambien en CPU y en navegador via WebAssembly.
- Opciones de despliegue: wllama (WebAssembly, en navegador), llama.cpp (CLI y libreria), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandar ni de especificaciones de arquitectura que permitan una comparacion rigurosa con otros modelos de 1B parametros (por ejemplo, Llama 3.2 1B, Qwen2.5 0.5B o Gemma 2 2B). La tabla siguiente recoge solo los datos verificables del modelo frente a caracteristicas generales conocidas de esa categoria; los campos no confirmados se marcan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Second-1.1-0.8B-GGUF | ~1B | no disponible | Apache 2.0 | Ajedrez, despliegue en navegador |
| Llama 3.2 1B | 1,2B | 128k | Llama 3.2 Community License | Proposito general |
| Qwen2.5 0.5B | 0,5B | 32k | Apache 2.0 | Proposito general |
| Gemma 2 2B | 2,6B | 8k | Gemma Terms of Use | Proposito general |

La comparacion de rendimiento con estos modelos no esta disponible: los benchmarks publicados de Second son especificos del dominio de ajedrez y no son trasladables a tareas generales.

## Limitaciones y advertencias

- Modelo de nicho: especializado exclusivamente en analisis de ajedrez; su rendimiento en tareas generales de lenguaje es desconocido y probablemente limitado.
- Idiomas: solo ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar usos con partidas o historiales largos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad fuera del dominio de ajedrez; en analisis de ajedrez, el 2,81% de fallos graves indica que una pequena fraccion de salidas puede ser incorrecta o no conforme al formato.
- Licencia: Apache 2.0 permite uso comercial, pero el autor restringe explicitamente el uso a revision post-partida y estudio; el mecanismo de bloqueo durante partidas en vivo refleja esa intencion, aunque la licencia por si sola no impone esa restriccion contractual.
- Madurez: cero descargas y cero likes en el momento de la consulta; proyecto muy reciente (creado en diciembre de 2026) sin validacion independiente de la comunidad.
- Benchmarks autoevaluados: las metricas de la model card proceden del propio autor y de un evaluador automatico (gemini-3.8-flash), sin verificacion externa.
- Sin datos de arquitectura ni de entrenamiento: dificulta evaluar sesgos, calidad del corpus y riesgos de produccion.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/joebos/Second-1.1-0.8B-GGUF
- Modelo base (safetensors y LoRA): https://huggingface.co/joebos/Second-1.1-0.8B
- Demo estatica en Spaces: https://huggingface.co/spaces/joebos/second-chess-demo
- Codigo fuente y extension de Chrome: https://github.com/kleinebossie/second
- wllama (runtime WebAssembly): https://github.com/ngxson/wllama
