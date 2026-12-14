# bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine

## Resumen

Qwen4-35B-A3B-INT4-DenseINT8-QEngine es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. Esta version concreta la publica el usuario bpx03 y esta empaquetada especificamente para QEngine, el motor de inferencia propio del mismo autor, con un formato de pesos propietario que no carga en llama.cpp, vLLM ni otros motores convencionales. El objetivo es permitir ejecutar un modelo MoE de gran tamano en una sola GPU de 24 GB o en dos GPUs consumer sin necesidad de P2P entre ellas.

La cuantizacion combina INT4 con group size 128 y redondeo GPTQ para los expertos, el experto compartido y los embeddings por capa, mientras que las capas densas (atencion y proyecciones Gated DeltaNet) se mantienen en INT8. El checkpoint incluye ademas la cabeza MTP del modelo original, archivos auxiliares para drafts y prompt lookup, y la torre de vision (activable con `--vision 1`). El autor reporta una divergencia de KL frente al modelo BF16 de 0,088 (o 0,0927 tras la revision del 11 de diciembre de 2026) y una tasa de acierto top-1 del 88,9 %.

Es relevante ahora porque demuestra la viabilidad de servir un MoE de 35B parametros totales en hardware de consumo con throughput competitivo: hasta 593 tok/s en decodificacion de codigo con dos RTX 3090 y prefill de prompts de 90K tokens en torno a 5 segundos. La revision de diciembre de 2026 anade un ajuste de pesos orientado a mitigar los bucles de razonamiento en contexto largo, un problema documentado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion y proyecciones Gated DeltaNet, cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, segun nomenclatura del modelo base) |
| Longitud de contexto | No disponible de forma explicita; se han probado prompts de hasta 207K tokens en las pruebas del autor |
| Tipos de cuantizacion | Expertos, experto compartido y embeddings por capa en INT4 (group size 128, GPTQ); capas densas en INT8 |
| Idiomas soportados | No disponible (la model card menciona datos de calibracion en varios idiomas, pero no lista idiomas soportados) |
| Licencia | No disponible |
| Formato de pesos | safetensors con formato propietario de QEngine (no compatible con llama.cpp ni vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token manteniendo la capacidad de un modelo grande. Incorpora proyecciones Gated DeltaNet en las capas densas y una cabeza MTP (multi-token prediction) que el checkpoint conserva tal como la publica el modelo original, junto con archivos auxiliares que QEngine emplea para drafts y prompt lookup. La torre de vision tambien esta incluida y solo se activa con la bandera `--vision 1`.

El proceso de cuantizacion es propio de este checkpoint: los expertos, el experto compartido y los embeddings se redondearon a INT4 con group size 128 mediante GPTQ con retroalimentacion de error calculada sobre las activaciones del propio modelo en texto publico (codigo, prosa en varios idiomas, llamadas a herramientas, datos estructurados y respuestas matematicas). Las capas densas se mantienen en INT8. No hay informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La revision del 11 de diciembre de 2026 introduce un ajuste dirigido de pesos para reducir los bucles de razonamiento y la repeticion de un unico token, a costa de un aumento de KL de 0,0880 a 0,0927.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable (el autor menciona un nivel de esfuerzo "xhigh").
- Generacion de codigo, con throughput destacado en decodificacion de codigo (hasta 593 tok/s en dos RTX 3090).
- Razonamiento matematico y respuestas a problemas trabajados (incluidos en el dataset de calibracion).
- Soporte de tool calling y function calling (mencionado en los datos de calibracion y en prompts de agente).
- Capacidades de agente con contexto largo: se han probado prompts de agente de 111K a 207K tokens.
- Capacidades multilingues: la calibracion incluye prosa en varios idiomas, aunque no se detallan cuales.
- Vision: torre de vision incluida, activable con `--vision 1`.
- Decodificacion especulativa mediante el drafter DFlash2 opcional (mejora de hasta un 29 % en decodificacion de codigo).
- Etiquetas think para el modo de razonamiento (mencionadas en la model card como origen de los bucles).

## Casos de uso

- Asistencia de codigo en produccion: el modelo alcanza 452 tok/s en una sola RTX 3090 y 593 tok/s en dos, con soporte de tool calling, lo que permite integrarlo en pipelines de CI/CD o asistentes de IDE con latencia interactiva.
- Agentes autonomos con contexto largo: los prompts de agente de 111K-207K tokens probados por el autor encajan en flujos de trabajo multi-paso que requieren mantener el estado de la tarea durante muchas iteraciones.
- Analisis de repositorios o documentos extensos: el prefill de un prompt de 90K tokens tarda entre 4,7 y 5,2 segundos en dos tarjetas, lo que hace viable el analisis de bases de codigo o contratos largos en una sola pasada.
- Atencion al cliente automatizada: la ventana de contexto amplia y el soporte multilingue permiten gestionar conversaciones multi-turno con historial extenso en una GPU de 24 GB.
- Procesamiento por lotes de datos estructurados: el modelo fue calibrado con datos estructurados y llamadas a herramientas, por lo que es adecuado para extraccion y transformacion de registros en pipelines ETL.
- Despliegue en estaciones de trabajo con una sola GPU consumer: el checkpoint cabe en una tarjeta de 24 GB o en una de 8-16 GB en modo de VRAM reducida, lo que permite prototipar y servir localmente sin infraestructura de centro de datos.
- Razonamiento matematico asistido: util para tutoria o verificacion de calculos, aunque con las cautelas propias de un modelo cuantizado a INT4.

## Benchmarks y rendimiento

El autor publica metricas de calidad y velocidad propias, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| Metrica | Valor |
|---|---|
| KL next-token vs BF16 (revision anterior) | 0,0880 |
| KL next-token vs BF16 (revision con fix) | 0,0927 |
| Acierto top-1 | 88,9 % |
| NLL del checkpoint vs BF16 | 1,8314 vs 1,8224 |

| Prueba (checkpoint actual) | Revision anterior | Revision actual |
|---|---:|---:|
| Bucles de razonamiento en 6 prompts de agente con 111K-207K tokens, esfuerzo xhigh | 20 de 24 | 0 de 24 |
| Respuestas que agotan el limite de razonamiento (22K tokens) | 14 de 24 | 0 de 24 |
| Repeticion de un token 4+ veces en 64 tokens muestreados, temperatura 0,6 | 47 de 100 | 20 de 100 |
| Igual, temperatura 1,0 | 19 de 100 | 4 de 100 |

| Velocidad (RTX 3090, valores por defecto) | 1 tarjeta | 2 tarjetas |
|---|---:|---:|
| Un solo stream, narrativa / codigo tok/s (con drafter DFlash2) | 305 / 452 | 400 / 593 |
| 4 / 8 conversaciones, tok/s | 547 / 783 | 861 / 1.099 |
| Prefill de prompt de 10K tokens, tiempo al primer token | 0,95 s | 0,54-0,62 s |
| Prefill de prompt de 90K tokens, tiempo al primer token | 9,33 s | 4,71-5,20 s |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 47,5 GB en disco; el autor indica que se ejecuta en una tarjeta de 24 GB o en dos tarjetas, y en una de 8-16 GB en modo de VRAM reducida.
- GPU recomendadas: GeForce RTX serie 3000, 4000 y 5000. Las mediciones publicadas se hicieron en RTX 3090.
- Cabe en GPU consumer: si, en una RTX 3090 (24 GB) o en dos; tambien en una tarjeta de 8-16 GB con el modo de VRAM reducida del motor.
- No requiere P2P entre GPUs en la configuracion de dos tarjetas.
- Opciones de despliegue: exclusivamente QEngine (version 1.7.0 o superior; la revision con el fix requiere 2.1.0 o superior). No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Sistemas operativos: Linux via Docker y Windows con instalador de un clic.
- Throughput y latencia: ver tabla de benchmarks. En dos tarjetas, el prefill de prompts largos se reparte entre ambas GPUs (D3) y la decodificacion usa paralelismo de tensor.
- Drafter opcional DFlash2 (QEngine 1.7.2+) para acelerar la decodificacion de codigo hasta un 29 %.

## Comparativa con modelos similares

El autor compara este checkpoint con otras variantes del mismo modelo base para QEngine.

| Checkpoint | Expertos | KL vs BF16 | Velocidad vs A | Tarjetas | QEngine |
|---|---|---:|---|---|---|
| A-KF (recomendado) | 4-bit kf grid | 0,072 | similar | 1 o 2 | 1.7.3+ |
| A-INT6 | 6-bit | 0,041 | -8 a -10 % (1 conversacion); -25 % (4 a la vez) | 2 | 1.7.3+ |
| A (este checkpoint) | INT4 | 0,088 | referencia | 1 o 2 | 1.7.0+ |
| B | INT4, densas INT4 | 0,131 | mas rapido que A | 1 o 2 | 1.7.0+ |

No se dispone de comparacion con modelos de otros autores (por ejemplo, otros MoE de ~35B cuantizados para llama.cpp o vLLM) en la informacion proporcionada.

## Limitaciones y advertencias

- Formato de pesos propietario: solo funciona en QEngine. No se puede cargar en llama.cpp, vLLM, Ollama, TGI ni en herramientas estandar de inferencia.
- Bucles de razonamiento: el modelo base tiende a repetir lineas de razonamiento en contexto largo y a quedarse atascado repitiendo un token. El fix reduce la incidencia (de 20/24 a 0/24 en las pruebas del autor) pero no la elimina; se recomienda la guarda de repeticion de QEngine 2.2.0.
- Perdida de calidad por cuantizacion: KL de 0,088-0,0927 frente a BF16 y acierto top-1 del 88,9 %. La variante A-KF es mas fiel (KL 0,072) y la A-INT6 aun mas (KL 0,041), a costa de velocidad o de requerir dos tarjetas.
- Licencia no disponible: se desconoce si el uso comercial esta permitido. Es imprescindible verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de desplegarlo en produccion.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo ni su calidad relativa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion INT4 puede incrementarlo en tareas de precision.
- Recuento de parametros no verificado: el tamano de 35B procede del nombre del modelo base y no ha sido confirmado.
- Dependencia de un unico mantenedor: QEngine es un proyecto personal; la continuidad, el soporte y las actualizaciones dependen de un solo desarrollador.
- Revision fijada: si se necesita la revision anterior, el autor indica el commit `ca34bcc1afee4902f2f18a7015e66e806177089e`.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT8-QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante recomendada A-KF: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Variante A-INT6: https://huggingface.co/bpx03/Qwen4-35B-A3B-INT6-DenseINT8-QEngine
- Variante B (densas INT4): https://huggingface.co/bpx03/Qwen4-35B-A3B-INT4-DenseINT4-QEngine
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Instalador de Windows: https://github.com/bpx03/QEngine/blob/main/docs/windows.md
- Pagina del modelo en QEngine: https://github.com/bpx03/QEngine/blob/main/docs/models/qwen4-35b-a3b.md
- Issues de QEngine: https://github.com/bpx03/QEngine/issues
