# bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT6-DenseINT8-QEngine es una cuantizacion de terceros del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por Qwen (Alibaba). El checkpoint ha sido generado por el usuario bpx03 para su propio motor de inferencia, QEngine, y emplea un formato de pesos propietario con expertos enrutados en INT6 (escalas fp16 por grupo de 128, redondeo GPTQ) y capas densas, expertos compartidos y claves/valores de embedding por capa en INT8.

El modelo esta pensado para ejecutarse en dos GPU consumer de 24 GB (por ejemplo, dos RTX 3090) y ofrece una calidad mas cercana al modelo BF16 original que las variantes INT4 del mismo autor: KL de siguiente token de 0,041 frente a 0,088 de la variante INT4 de referencia, con una tasa de coincidencia top-1 del 92 %. Su principal limitacion es que solo funciona en QEngine 1.7.3 o superior, por lo que no es portable a llama.cpp, vLLM u otros motores.

Esta revision (actualizada el 15 de diciembre de 2026) incorpora un parche de pesos dirigido a reducir los bucles de razonamiento y las repeticiones de token unico que afectaban al modelo base en contextos largos. Segun las pruebas del autor, los bucles de pensamiento en 6 prompts de agente con 111K-207K tokens de contexto bajaron de 42 de 48 respuestas a 1 de 24.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (segun referencias del checkpoint) |
| Parametros totales | 35B (segun nombre del modelo base; alcance sin verificar) |
| Parametros activos | 3B (segun nombre del modelo base, notacion A3B) |
| Longitud de contexto | Hasta 1M tokens con `--max-ctx 1M` en dos tarjetas; el checkpoint soporta prompts de al menos 207K tokens |
| Tipos de cuantizacion | Expertos enrutados INT6 con escala fp16 por grupo de 128 (GPTQ); expertos compartidos, KV de embedding y capas densas en INT8; cabeza MTP en formato original |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato propietario de QEngine (no compatible con llama.cpp, vLLM y otros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35B parametros totales y 3B activos por token. La model card del checkpoint menciona capas densas de atencion y proyecciones de Gated DeltaNet, lo que sugiere una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal. El checkpoint incluye ademas la cabeza MTP (multi-token prediction) del modelo original y la torre de vision, esta ultima activada solo con `--vision 1`.

El proceso de cuantizacion aplicado por bpx03 combina GPTQ para los expertos enrutados en INT6 con cuantizacion INT8 para las capas densas, los expertos compartidos y las claves/valores de embedding por capa. El checkpoint tambien incorpora un parche de pesos (revision del 11 de diciembre de 2026) que reduce los bucles de razonamiento y las repeticiones de token unico; el autor indica que el mismo parche movio el KL en +0,005 en las variantes A-KF, A y B, aunque en este checkpoint no se midio el KL por separado. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo pensamiento, con niveles de esfuerzo configurables (la model card menciona `reasoning effort xhigh`).
- Generacion de codigo, con velocidades de decodificacion superiores en codigo (563 tok/s) que en narrativa (368 tok/s) en dos RTX 3090.
- Razonamiento multi-paso y uso como agente, con soporte para prompts de hasta 207K tokens documentados en las pruebas del autor.
- Capacidad de vision mediante la torre de vision incluida, activada con `--vision 1`.
- Decodificacion especulativa mediante la cabeza MTP y un drafter opcional DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2, 0,79 GB).
- Prompt lookup y tecnicas de draft integradas en QEngine.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: con 563 tok/s en un solo flujo y soporte de contextos superiores a 100K tokens, el modelo es adecuado para asistentes de programacion que mantienen el repositorio completo en contexto y ejecutan tareas de edicion multi-archivo.
- Analisis de documentos largos: la ventana de hasta 1M tokens con `--max-ctx 1M` permite procesar libros, expedientes o bases de codigo enteras sin troceado, con un tiempo hasta el primer token de 6,3 s para un prompt de 90K tokens.
- Razonamiento con esfuerzo alto en entornos con dos GPU consumer: el checkpoint esta optimizado para dos tarjetas de 24 GB, lo que permite ejecutar razonamiento extendido (hasta 22K tokens de pensamiento) sin depender de GPU de datacenter.
- Atencion al cliente multi-turno: con 643 tok/s agregados en 4 conversaciones simultaneas, el modelo puede servir varias sesiones en paralelo desde un unico servidor QEngine.
- Asistencia con vision: activando `--vision 1`, el modelo puede procesar imagenes junto con texto para tareas de descripcion, extraccion de informacion o analisis de capturas.
- Investigacion sobre cuantizacion MoE: el checkpoint sirve como referencia reproducible para estudiar el impacto de INT6 en expertos enrutados frente a INT4, con metricas KL y NLL publicadas por el autor.

## Benchmarks y rendimiento

| Metrica | A-INT6 (este checkpoint) | A (INT4, referencia) |
|---|---|---|
| KL de siguiente token frente a BF16 | 0,041 | 0,088 |
| Coincidencia top-1 | 92 % | 88,9 % |
| NLL en texto retenido (35 documentos, 71,6K tokens) | 0,026 menor que A | referencia |

| Prueba de bucles (este checkpoint) | Revision anterior | Revision actual |
|---|---|---|
| Bucles de pensamiento en 6 prompts de agente (111K-207K tokens, esfuerzo xhigh) | 42 de 48 | 1 de 24 |
| Respuestas que alcanzan el limite de pensamiento (22K tokens) | 30 de 48 | 0 de 24 |
| Repeticion de token unico (temperatura 0,6) | 56 de 100 | 18 de 100 |
| Repeticion de token unico (temperatura 1,0) | 26 de 100 | 10 de 100 |

| Rendimiento en 2 x RTX 3090 | Valor |
|---|---|
| Flujo unico, narrativa / codigo (tok/s) | 368 / 563 |
| 4 conversaciones simultaneas (tok/s) | 643 |
| Prefill de prompt de 10K tokens (tiempo hasta primer token) | 0,76 s |
| Prefill de prompt de 90K tokens (tiempo hasta primer token) | 6,3 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores son mediciones internas de QEngine proporcionadas por el autor.

## Requisitos de hardware

- VRAM estimada: el checkpoint esta disenado para dos GPU de 24 GB (48 GB en total); el tamano del repositorio es de 55,1 GB. En una sola tarjeta de 24 GB funciona, pero parte de los expertos se descargan a RAM del host y el rendimiento cae aproximadamente un 40 %.
- GPU recomendadas: dos RTX 3090 (configuracion de referencia del autor); compatible con GeForce RTX 3000, 4000 y 5000 series.
- Cabe en GPU consumer: si, en dos tarjetas de 24 GB; en una sola tarjeta se recomienda usar la variante A-KF.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior (Linux con Docker y Windows con instalador de un clic). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Memoria KV: aproximadamente 900K tokens por tarjeta en la configuracion de dos GPU.
- Latencia y throughput: 368 tok/s en narrativa y 563 tok/s en codigo en flujo unico; 643 tok/s con 4 conversaciones; 0,76 s y 6,3 s de tiempo hasta el primer token para prompts de 10K y 90K tokens respectivamente.
- Decodificacion especulativa: la cabeza MTP viene incluida; el drafter DFlash2 (0,79 GB) se descarga automaticamente en QEngine 2.4.0 o posterior y mejora la velocidad frente al uso solo de MTP (0,55-0,75x de la velocidad en flujo unico).

## Comparativa con modelos similares

| Checkpoint | Expertos | KL vs BF16 | Velocidad relativa a A | Tarjetas |
|---|---|---|---|---|
| A-KF | 4-bit kf grid | 0,072 | aproximadamente igual | 1 o 2 |
| A-INT6 (este) | 6-bit | 0,041 | 2 tarjetas: -8 a -10 % en una conversacion, -25 % con 4 simultaneas | 2 |
| A | INT4 | 0,088 | referencia | 1 o 2 |
| B | INT4, densas INT4 | 0,131 | mas rapido que A | 1 o 2 |

Frente al modelo base Qwen/Qwen4-35B-A3B en BF16, este checkpoint sacrifica algo de fidelidad (KL 0,041) a cambio de reducir el espacio de memoria para caber en dos GPU consumer. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos solo cargan en QEngine 1.7.3 o superior; no hay soporte para llama.cpp, vLLM, Ollama, TGI ni otros motores, lo que limita la portabilidad y el despliegue en infraestructura estandar.
- Bucles de razonamiento: aunque el parche reduce drasticamente los bucles (de 42/48 a 1/24 en las pruebas del autor), siguen pudiendo ocurrir; QEngine 2.2.0 anade una guarda de repeticion en bloques de pensamiento activada por defecto.
- Repeticion de token unico: persiste en un 18 % de las muestras a temperatura 0,6 y un 10 % a temperatura 1,0 en el prompt de reproduccion conocido.
- Requisito de dos tarjetas: en una sola GPU de 24 GB el rendimiento cae cerca de un 40 % por descarga de expertos a RAM del host.
- Licencia no disponible: no se especifica la licencia del checkpoint ni la del modelo base en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Idiomas no disponibles: no se documenta que idiomas soporta el modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion.
- Metricas de calidad limitadas: el KL y el NLL son mediciones internas del autor; no hay benchmarks estandar publicados.
- El parche de pesos no tiene medicion de KL propia en este checkpoint; el autor extrapola el +0,005 observado en otras variantes.

## Enlaces

- Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio QEngine: https://github.com/bpx03/QEngine
- Documentacion del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Issues de QEngine: https://github.com/bpx03/QEngine/issues
- Variante A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Variante A: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Variante B: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
