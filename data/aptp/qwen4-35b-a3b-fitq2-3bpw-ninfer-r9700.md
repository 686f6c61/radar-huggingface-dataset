# aptp/Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700

## Resumen

`aptp/Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700` es una cuantizacion de 3 bits por experto del modelo base Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del propio identificador). La publica el usuario `aptp` bajo licencia Apache 2.0, con fecha de creacion en diciembre de 2026, y no registra descargas ni "likes" en el momento de la consulta.

El artefacto no es una cuantizacion generica: esta optimizada de forma conjunta con un motor de inferencia especifico, el fork `ninfer-amd-r9700`, y con unos ajustes concretos para ejecutar hasta 16 agentes de codigo en paralelo sobre una unica GPU AMD Radeon AI PRO R9700, con 184.000 tokens de contexto por agente y todo el estado en VRAM. El autor afirma que la calidad es equivalente a la de una cuantizacion de 8 bits (perplejidad 2,012 frente a 2,014 sobre 162.000 tokens de codigo y documentacion).

Su relevancia es acotada pero clara: demuestra que una asignacion no uniforme de bits por experto (mas bits para los expertos criticos en codigo y tareas de agente) permite comprimir a 3 bits sin degradacion medible, y que el cuello de botella real en cargas agénticas es la memoria para el contexto, no el peso de los parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; el detalle interno no esta disponible en la informacion proporcionada |
| Parametros totales | 35.000 millones (segun el identificador del modelo) |
| Parametros activos | 3.000 millones (segun el identificador del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens por conversacion; configuracion recomendada de 184.320 tokens por agente con 16 agentes concurrentes; pool compartido en VRAM de 2,9 millones de tokens |
| Tipos de cuantizacion | Expertos a 3 bits con asignacion no uniforme (FITQ2, 3 bpw); cabezal de draft a 2 bits (`--draft-head q2`); cache KV `tq-k4-v3`; estado GDN en bf16; tabla n-gram en int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del motor NInfer (`.ninfer`), mas directorio `fitq` con los expertos y tabla `ngram_table.int8.bin` |

Datos adicionales: tamano del repositorio 36,8 GB (37 GB segun la model card), pipeline `text-generation`, solo texto y sin vision.

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La informacion disponible no detalla el numero de capas, el numero de expertos, la dimension oculta ni el regimen de entrenamiento del modelo base (tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO): todo ello queda como no disponible.

La innovacion de esta publicacion es la cuantizacion. En lugar de aplicar el mismo numero de bits a todos los expertos, FITQ2 asigna presupuesto de bits de forma no uniforme, concentrando mas bits en los expertos con mayor impacto en codigo y tareas de agente. El autor publica una ablacion sobre 1,13 millones de tokens que sostiene la decision: con 3,0 bits no uniformes la perplejidad es 2,113 (NLL 0,7483), frente a 2,112 con 3,6 bits del checkpoint FITQ2 publicado y 2,118 con 3,0 bits uniformes. La mejora de NLL al subir de 3,0 a 4,0 bits es como maximo de 0,0007.

El artefacto incorpora ademas dos componentes de aceleracion ligados al motor: decodificacion especulativa con `--spec mtp` y 4 tokens de draft, y una tabla de n-gramas (denominada Engram) de unos 20 GB en RAM que actua como mecanismo de prediccion auxiliar. El motor aplica chunking de prefill de 8192 tokens, activaciones a8 para el prefill de expertos y un estado GDN en bf16.

## Capacidades

- Generacion de texto en modo solo texto; no hay soporte de vision ni de audio.
- Razonamiento y generacion de codigo, orientados explicitamente a turnos de agentes de programacion.
- Soporte de tool calling a traves de la API compatible con OpenAI que expone `ninfer-serve` en `/v1/chat/completions`.
- Ejecucion de agentes multi-paso con contexto largo: hasta 184.320 tokens por agente con 16 agentes concurrentes, y hasta 1.048.576 tokens por conversacion en configuracion de un solo agente.
- Concurrencia real de hasta 16 peticiones simultaneas con decodificacion en paralelo.
- Decodificacion especulativa con cabezal draft de 2 bits y 4 tokens de draft.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo "thinking" o etiquetas think: no se menciona en la informacion disponible.

## Casos de uso

- Orquestacion de flotas de agentes de codigo en una sola GPU: el modelo esta calibrado para 16 agentes concurrentes con 184.000 tokens de contexto cada uno, con un rendimiento agregado de 1.248 tok/s. Es el escenario para el que se diseno el artefacto y el motor.
- Asistentes de programacion con repositorio completo en contexto: con 184.000 tokens por agente cabe un arbol de proyecto amplio mas el historial de la sesion, lo que permite responder sin recuperacion externa en muchos casos.
- Pipelines de revision de codigo en CI/CD: el servidor habla la API de OpenAI, de modo que puede conectarse a clientes existentes; el tiempo hasta el primer token tras anadir un resultado de herramienta a una conversacion de 72.000 tokens es de 53 ms con 94 tokens nuevos y de 187 ms con 1.044 tokens nuevos.
- Agentes con muchas llamadas a herramientas: la latencia de prefill medida (53-187 ms) hace viable el bucle tipico de llamada a funcion y respuesta sin penalizacion perceptible.
- Analisis de documentacion tecnica extensa: la ventana de hasta 1.048.576 tokens permite ingerir manuales o conjuntos de documentos largos en una sola conversacion, aunque a costa de reducir la concurrencia o de usar el nivel de RAM del sistema.
- Despliegue on-premise en un nodo AMD: para equipos con una Radeon AI PRO R9700 y Linux, el modelo y el motor permiten servir cargas agénticas sin depender de GPUs NVIDIA ni de servicios en la nube.
- Generacion asistida con decodificacion especulativa en entornos de baja concurrencia: con un solo agente se alcanzan 247 tok/s, util para tareas interactivas de edicion de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica metricas de perplejidad y NLL, junto con medidas de velocidad.

Calidad (perplejidad, menor es mejor) frente a 8 bits, sobre 35 ficheros de codigo y documentacion, 162.000 tokens:

| Pesos | Perplejidad | Mean NLL |
|---|---:|---:|
| Estos, expertos a 3 bits | 2,012 | 0,699 |
| GGUF de 8 bits (Q8_0), llama.cpp | 2,014 | 0,700 |

Ablacion de bits por experto, sobre 1,13 millones de tokens:

| Expertos | Perplejidad | Mean NLL |
|---|---:|---:|
| 3,0 bits, mas bits para expertos importantes | 2,113 | 0,7483 |
| 3,25 bits, mas bits para expertos importantes | 2,112 | 0,7476 |
| 3,6 bits, checkpoint FITQ2 publicado | 2,112 | 0,7478 |
| 4,0 bits, uniforme | 2,113 | 0,7481 |
| 3,0 bits, uniforme | 2,118 | 0,7506 |

Velocidad de generacion en turnos de agente de codigo registrados, una R9700 a 210 W:

| Agentes concurrentes | Por agente | Agregado |
|---:|---:|---:|
| 1 | 247 tok/s | 247 tok/s |
| 2 | 201 tok/s | 403 tok/s |
| 4 | 150 tok/s | 598 tok/s |
| 8 | 110 tok/s | 879 tok/s |
| 12 | 89 tok/s | 1.067 tok/s |
| 16 | 78 tok/s | 1.248 tok/s |

Tiempo hasta el primer token al anadir un resultado de herramienta a una conversacion de 72.000 tokens:

| Tokens nuevos | TTFT |
|---:|---:|
| 94 | 53 ms |
| 244 | 82 ms |
| 544 | 120 ms |
| 1.044 | 187 ms |

## Requisitos de hardware

- GPU obligatoria: AMD Radeon AI PRO R9700. El motor incluye codigo GPU escrito especificamente para esta tarjeta y el autor indica que los ficheros y los numeros publicados la necesitan.
- VRAM: no se indica la cifra exacta, pero con 16 agentes y 184.320 tokens de contexto todo el estado cabe en VRAM, con un pool de cache compartido de 2,9 millones de tokens a 5.720 bytes por token.
- RAM de host: unos 23 GB libres en el modo recomendado (3 GB para el motor y 20 GB para la tabla de n-gramas). Si se omite `--ngram-ram-capacity`, la tabla se lee del SSD y bastan 3 GB, a costa de menor velocidad.
- Escalado de contexto con RAM del sistema: con 64 GB de RAM se pueden configurar 16 agentes con hasta 512K tokens cada uno mediante `--max-context 524288 --kv-ram-capacity 32768`. Requiere subir el limite del driver con el parametro de kernel `ttm.pages_limit=10485760` (40 GiB).
- Sistema operativo y software: Linux, probado en Ubuntu 26.04, con ROCm 10.1 desde el repositorio de AMD. El usuario debe pertenecer a los grupos `render` y `video`.
- Compilacion: CMake con generador Ninja, compilador HIP de ROCm, y dependencias `build-essential`, `git`, `patch`, `pkg-config`, `python3`, `curl`, `libavcodec-dev`, `libavformat-dev`, `libavutil-dev`, `libswscale-dev`, `libcurl4-openssl-dev`, `libzstd-dev`.
- Despliegue: exclusivamente mediante `ninfer-serve` del fork `ninfer-amd-r9700`, que expone una API compatible con OpenAI en `http://127.0.0.1:8080/v1`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos `.ninfer` es propio del motor.
- Latencia y throughput: 247 tok/s con un agente y 1.248 tok/s agregados con 16 agentes; TTFT de 53 a 187 ms en el escenario de 72.000 tokens descrito arriba.
- No cabe en GPU de consumo: el artefacto esta atado a una tarjeta profesional AMD concreta y a su pila ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (FITQ2 3 bpw) | 35B totales / 3B activos | Hasta 1.048.576 tokens (184.320 x 16 agentes) | Perplejidad 2,012 (162K tokens) | Apache 2.0 | Peso `.ninfer` solo para NInfer en R9700 |
| Qwen4-35B-A3B en GGUF Q8_0 | 35B totales / 3B activos | No disponible | Perplejidad 2,014 (162K tokens) | Apache 2.0 (heredada del base) | GGUF, ejecutable en llama.cpp |
| FITQ2 3,6 bpw (checkpoint publicado) | 35B totales / 3B activos | No disponible | Perplejidad 2,112 (1,13M tokens) | Apache 2.0 | Mismo ecosistema NInfer |

La comparativa con otros modelos de la misma categoria (por ejemplo, otras familias MoE de ~35B) no esta disponible en la informacion proporcionada. La unica comparacion con datos es la del propio autor frente a la cuantizacion Q8_0 en llama.cpp, con una diferencia de perplejidad de 0,002 puntos a favor del artefacto de 3 bits.

## Limitaciones y advertencias

- Dependencia total de hardware y software: el modelo solo funciona con el motor `ninfer-amd-r9700` sobre una Radeon AI PRO R9700 con ROCm 10.1. No es portable a otras GPU ni a otros motores sin reconversion.
- El formato de pesos `.ninfer` y el directorio `fitq` son propietarios del motor; no hay GGUF ni safetensors publicados en este repositorio.
- Modelo solo texto: no hay soporte de vision ni de audio.
- Idiomas soportados no declarados en la informacion disponible; no se puede asumir cobertura multilingue.
- Sesgos conocidos: no disponibles. Al ser una cuantizacion agresiva a 3 bits, existe riesgo de degradacion en dominios distintos del codigo y la documentacion tecnica, que son los unicos evaluados por el autor.
- Riesgo de alucinacion: no cuantificado; no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Las metricas de calidad son perplejidad y NLL, no benchmarks de tareas; no hay evidencia publicada de rendimiento en HumanEval, MMLU ni similares.
- El autor afirma que la calidad es "equivalente a 8 bits" basandose en una unica evaluacion de 162.000 tokens; la ablacion sobre 1,13 millones de tokens muestra diferencias de NLL de hasta 0,0007 entre 3,0 y 4,0 bits, lo que respalda la afirmacion dentro de ese regimen, pero el alcance de la evaluacion es limitado.
- La tabla de n-gramas de 20 GB en RAM es necesaria para el rendimiento publicado; leerla desde SSD reduce la velocidad.
- El escalado de contexto por encima de 184.320 tokens por agente requiere RAM del sistema y ajustar `ttm.pages_limit`; con contextos muy grandes, algunos agentes esperan turno en el nivel de RAM.
- Licencia Apache 2.0: permite uso comercial, pero las obligaciones de atribucion y las patentes aplican segun el texto de la licencia. Conviene verificar la licencia del modelo base Qwen4-35B-A3B, que el repositorio hereda.
- Repositorio sin descargas ni "likes" en el momento de la consulta, creado en diciembre de 2026: no hay validacion independiente de la comunidad.
- El autor recomienda ejecutar con `--no-p-less-sampling --temperature 1.0 --top-p 0.95 --top-k 20`; desviarse de esos ajustes puede degradar la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aptp/Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia (fork AMD para R9700): https://github.com/a-ptp/ninfer-amd-r9700
- Repositorio de ROCm de AMD: https://stable.repo.amd.com/rocm/
- Clave GPG de ROCm: https://stable.repo.amd.com/rocm/gpg/packages.gpg
