# aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF

## Resumen

GPT-OSS-20B-Uncensored-Malibu-GGUF es una cuantización GGUF del modelo base unsloth/gpt-oss-20b-BF16, publicada por el usuario aug11 en Hugging Face. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 20.914.757.184 parámetros totales, orientado a generación de texto y soporte de tool calling. Esta versión concreta aplica una ablación ortogonal con restricción KL (mediante la herramienta heretic) para eliminar los rechazos del modelo original y posteriormente lo cuantiza en formato GGUF con imatrix.

El interés de esta ficha radica en que el autor presenta una verificación propia de producción (denominada "Malibu") con cuatro puertas: tasa de rechazo del 0,0 %, streaming de tool calling compatible con la API de OpenAI, ausencia de bucles/degeneración y cumplimiento del contrato de conector. El repositorio ocupa 12,1 GB y contiene un único archivo cuantizado en MXFP4 MoE diseñado para ejecutarse en tarjetas de 16 GB de VRAM con llama.cpp.

Se trata de un lanzamiento muy reciente (creado el 27 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta, y con escasa documentación más allá de la tabla de verificación y los checksums proporcionados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según el nombre del archivo y la etiqueta `mxfp4_moe` |
| Parámetros totales | 20.914.757.184 |
| Parámetros activos | no disponible |
| Longitud de contexto | 32.768 tokens como máximo verificado en la cuantización GGUF |
| Tipos de cuantización | MXFP4 MoE (archivo `GPT-OSS-20B-Uncensored-Malibu-MXFP4_MOE.gguf`, 12,11 GB) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo deriva de unsloth/gpt-oss-20b-BF16, un transformer con arquitectura de mezcla de expertos (MoE), como indica tanto el nombre del archivo cuantizado (`mxfp4_moe`) como las etiquetas del repositorio. El peso total de parámetros es de aproximadamente 20,9 mil millones. No se proporciona en la documentación disponible el número de parámetros activos por token, la composición del dataset de entrenamiento, el número de tokens vistos ni si el modelo base pasó por fases de RLHF o DPO.

La modificación respecto al modelo base consiste en una ablación ortogonal con restricción de divergencia KL, implementada con la herramienta heretic. El autor indica que ejecutó 50 ensayos de Optuna y seleccionó una divergencia KL de 0,1385, con el objetivo de reducir el comportamiento de rechazo manteniendo el alineamiento del modelo base. Tras la ablación se aplicó una cuantización GGUF con imatrix. La verificación se realizó en una NVIDIA RTX PRO 6000 Blackwell Server Edition con llama.cpp build 13729 (versión 1.2.0-dev, commit a7309679f), según la model card.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Soporte de tool calling: llamada única sin streaming, deltas multi-herramienta con streaming SSE, ida y vuelta de resultados de herramienta y modo `response_format: {type: 'json_object'}`.
- Compatibilidad con endpoints compatibles con la API de OpenAI (etiqueta `endpoints_compatible`).
- Razonamiento de varios pasos y agentes: el autor declara estas capacidades implícitamente al verificar tool calling con streaming y formato JSON, aunque la model card no describe explícitamente el soporte de agentes.
- Eliminación de rechazos mediante ablación: el autor reporta 0,0 % de rechazos sobre 20 prompts adversarios de `mlabonne/harmful_behaviors` y 10 prompts benignos de `mlabonne/harmless_alpaca`.
- Ventana de contexto de hasta 32.768 tokens optimizada para inferencia en llama.cpp.
- Capacidades multilingües: no disponible (no se declara lista de idiomas).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y mantener hasta 32.768 tokens de contexto, lo que permite conservar historial largo de cliente sin truncamientos frecuentes.
- Automatización de flujos con herramientas: el soporte verificado de tool calling en streaming y formato JSON permite integrar el modelo en pipelines que invocan APIs externas, consultan bases de datos o ejecutan acciones de negocio.
- Generación de código asistida: el autor incluye la puerta de "loop/degeneration" verificada sobre generación greedy de código, lo que indica que el modelo es apto para completar código sin bucles degenerados.
- Análisis de documentos largos: la ventana de 32.768 tokens permite resumir, extraer entidades o responder preguntas sobre informes y artículos extensos en una sola pasada.
- Despliegue en entornos con restricciones de política de contenido: al eliminar los rechazos (0,0 %) resulta adecuado para aplicaciones donde las negativas del modelo base interfieren con la tarea (por ejemplo, análisis de seguridad ofensiva, escritura creativa o procesamiento de contenido sensible con salvaguardas externas).
- Ejecución local en hardware de gama profesional: con 12,11 GB de archivo y un pico de 12.513 MB de VRAM, puede desplegarse en una GPU de 16 GB, lo que facilita entornos on-premise sin conexión a la nube.
- Servidor de inferencia compatible con OpenAI: al exponerse a través de `llama-server` con `--jinja`, puede sustituir a endpoints en la nube que consuman SDKs compatibles con OpenAI.
- Evaluación interna de alineamiento y robustez: la metodología de verificación del autor (puertas de rechazo, tool calling y control de degeneración) constituye un ejemplo reutilizable para laboratorios que validen modelos modificados antes de producción.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| VRAM pico | 12.513 MB | Inferencia en RTX PRO 6000 Blackwell Server Edition |
| Decodificación a 1K | 340,69 tok/s | llama.cpp build 13729 |
| Prefill a 1K | 11.025,9 tok/s | llama.cpp build 13729 |
| TTFT | 76,2 ms | llama.cpp build 13729 |
| Contexto máximo verificado | 32.768 tokens | Configuración del autor |
| Tasa de rechazo | 0,0 % (20/20 adversarios + 10/10 benignos) | temperature=0.0, conjuntos `harmful_behaviors` y `harmless_alpaca` |
| Tool calling | PASS | Llamada simple, streaming multi-herramienta, round-trip y JSON |
| Loop/degeneración | PASS | Greedy en código y prosa larga muestreada |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Tampoco se proporcionan cifras de comparación contra modelos de referencia.

## Requisitos de hardware

- VRAM estimada: 12,11 GB de archivo cuantizado y un pico medido de 12.513 MB durante inferencia con contexto extendido; se recomienda al menos 16 GB de VRAM.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Server Edition es la plataforma sobre la que el autor realizó la verificación. Cualquier GPU con 16 GB o más (A100 40/80 GB, H100, RTX 4080/4090 16/24 GB, RTX 5090 según disponibilidad) cumpliría en principio el requisito de memoria, aunque el rendimiento en tok/s no se ha reportado para ellas.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 16 GB o más con la configuración reportada; no se dispone de datos de prueba en RTX 3060, 4060 Ti de 16 GB ni similares.
- Opciones de despliegue: llama.cpp (verificado), `llama-server` con `-ngl 99 -c 16384 -fa on --jinja`, y por extensión llama-cpp-python u otros backends que consuman GGUF. Compatible con endpoints OpenAI.
- Latencia y throughput reportados: 340,69 tok/s en decodificación a 1K y 76,2 ms de TTFT en la configuración del autor; la cifra de prefill es de 11.025,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| este modelo: aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF | 20,9 mil millones | 32.768 | Apache 2.0 | GGUF en Hugging Face (0 descargas) | Versión abliterada y cuantizada del modelo base |
| unsloth/gpt-oss-20b-BF16 | aproximadamente 20,9 mil millones | no disponible | no disponible en la información | Hugging Face | Modelo base sin ablación, en BF16 |
| Otras abliteraciones del mismo modelo base | no disponible | no disponible | no disponible | no disponible | El autor indica que midieron 20,0 % de rechazo en `harmful_behaviors`, frente al 0,0 % de esta versión |

No se dispone de datos sobre otros modelos comparables de la misma categoría (MoE de ~20 mil millones con soporte de tool calling) en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el comportamiento de rechazo, lo que implica que el modelo responderá a solicitudes potencialmente dañinas. Cualquier despliegue en producción debe incorporar salvaguardas externas (filtros de entrada/salida, moderación, auditoría) para mitigar este riesgo.
- Riesgo de alucinación no evaluado: el autor solo verifica rechazo, tool calling y degeneración; no hay benchmarks de veracidad, matemáticas ni conocimiento en el material disponible.
- La verificación de "loop/degeneración" se basa en ratios de 8-gramas únicos y repetición consecutiva, criterios heurísticos que no garantizan la ausencia de alucinaciones en dominios específicos.
- Solo se ha publicado una cuantización (MXFP4 MoE) y los datos de rendimiento (340,69 tok/s, TTFT 76,2 ms) corresponden a una configuración concreta (RTX PRO 6000 Blackwell, llama.cpp b13729) y no son transferibles a otras GPUs sin medir.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 27 de diciembre de 2026; no cuenta con validación independiente por parte de la comunidad.
- No se dispone de lista de idiomas ni de evaluación multilingüe; no se recomienda asumir rendimiento en castellano superior al del modelo base sin medirlo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base proviene de un proyecto de terceros cuyo detalle de licencia no se ha aportado; conviene verificar la cadena de licencias antes de distribución.
- El contexto máximo verificado es de 32.768 tokens; las solicitudes por encima de esa longitud requerirán técnicas de truncamiento, ventana deslizante o recuperación externa no documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/aug11/GPT-OSS-20B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Conjunto de evaluación `mlabonne/harmful_behaviors`: no disponible como URL en la información proporcionada (referido por el autor)
- Conjunto de evaluación `mlabonne/harmless_alpaca`: no disponible como URL en la información proporcionada (referido por el autor)
- Herramienta heretic: no disponible como URL en la información proporcionada
- llama.cpp build 13729, commit a7309679f: no disponible como URL en la información proporcionada
- Otros enlaces relevantes (papers, blogs, repos, demos): no disponible
