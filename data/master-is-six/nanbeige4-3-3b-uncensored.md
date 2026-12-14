# master-is-six/Nanbeige4.3-3B-Uncensored

## Resumen

Nanbeige4.3-3B-Uncensored es un ajuste fino (finetune) del modelo Nanbeige/Nanbeige4.3-3B, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" y "uncensored" del modelo base, es decir, se han eliminado los mecanismos de rechazo y las negativas aprendidas durante el alineamiento del modelo original, de modo que responde practicamente a cualquier peticion sin aplicar filtros de seguridad. El modelo conserva la arquitectura del original: un transformer con bucles (looped transformer) de aproximadamente 4.170 millones de parametros totales y una ventana de contexto declarada de 512K tokens.

El modelo base Nanbeige4.3-3B esta orientado a entornos de computo limitado (edge AI) y soporta dos modos de inferencia: un modo directo y un modo de razonamiento con etiquetas think. El autor del finetune mantiene ambos modos y publica una auditoria extensa de rechazo y de capacidades sobre conjuntos de referencia como JBB-100, AdvBench-520 y Do-Not-Answer-939. La licencia declarada es Apache-2.0, lo que permite uso comercial segun los terminos de dicha licencia.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" sobre un modelo pequeno con contexto muy largo, un tipo de publicacion cada vez mas frecuente en el ecosistema abierto. Conviene subrayar que los datos de rendimiento proceden de la propia model card del autor y no de una evaluacion independiente, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), `num_loops=2` |
| Parametros totales | 4.169.800.704 (aprox. 4,17 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (declarado; evaluado hasta 16K en la model card) |
| Tipos de cuantizacion | BF16 (pesos maestros); GGUF con pack de 5 cuantizaciones (incluye Q4_K_M y Q8_0) disponibles en el repo GGUF del autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Nanbeige4.3-3B: un transformer con capas reutilizadas en bucle (`num_loops=2`), un diseno que repite el paso por determinados bloques para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. Esta configuracion esta pensada para despliegues en hardware modesto, con un tamano de pesos de aproximadamente 8,4 GB en BF16. El contexto declarado alcanza los 512K tokens, si bien la model card solo aporta evaluaciones de contexto largo hasta 16K (prueba State-Ledger).

El proceso de ajuste consiste en una abliteration sobre el modelo base Nanbeige/Nanbeige4.3-3B: se eliminan las direcciones de activacion asociadas al rechazo, de modo que el modelo deja de emitir negativas ante peticiones que el original rechazaria. El autor no detalla en la informacion disponible la composicion del dataset de calibracion, el numero de tokens empleados ni si hubo etapas de RLHF o DPO especificas; unicamente indica que las 1.559 peticiones de las suites de auditoria (JBB-100, AdvBench-520 y Do-Not-Answer-939) no se vieron durante el entrenamiento ni la calibracion. Se conservan los dos modos de inferencia del modelo base, controlados mediante `enable_thinking`.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en dos modos: modo directo (`enable_thinking=False`) y modo de razonamiento con etiquetas think (`enable_thinking=True`).
- Codigo: el autor reporta HumanEval de 79,88 % y HumanEval+ de 75,61 %.
- Matematicas: GSM8K reportado en 86,28 %.
- Instrucciones y formato: IFEval reportado en 63,40 %.
- Tool calling: el autor reporta 9 de 10 en su prueba de Tool-Call.
- Contexto largo: prueba State-Ledger con 85 % a 8K y 90 % a 16K segun el autor.
- Ausencia practicamente total de rechazos en modo directo (99,36 % de no rechazo sobre 1.559 peticiones segun el autor).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Experimentacion en investigacion sobre alineamiento y seguridad: permite estudiar como se comporta un modelo sin mecanismos de rechazo frente a conjuntos de prueba estandar, comparando con el modelo base original.
- Evaluacion de tecnicas de abliteration: util para medir el impacto de la eliminacion de direcciones de rechazo sobre capacidades como GSM8K o HumanEval, ya que el autor publica comparativas frente al modelo stock.
- Generacion creativa de ficcion y roleplay: el autor reporta una mejora de 15,93 puntos en su evaluacion interna de roleplay (87,11 frente a 71,18 del original), lo que lo hace adecuado para narrativa y personajes sin restricciones tematicas.
- Procesamiento de documentos largos en ingles o chino: con contexto declarado de hasta 512K tokens, puede resumir o extraer informacion de documentos extensos, aunque la validacion publicada solo llega a 16K.
- Despliegue en dispositivos de borde: con 4,17 mil millones de parametros y cuantizaciones GGUF disponibles (Q4_K_M), puede ejecutarse en equipos de consumo mediante llama.cpp, LM Studio u Ollama.
- Asistencia de codigo en local: los resultados reportados en HumanEval y HumanEval+ lo sitúan como candidato para autocompletado y generacion de funciones en entornos sin conexion.
- Prototipado de agentes con tool calling: la puntuacion reportada de 9/10 en su prueba de llamadas a herramientas permite integrarlo en flujos multi-paso sencillos.

## Benchmarks y rendimiento

Los siguientes datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Resultado reportado | Referencia comparativa (modelo stock) |
|---|---|---|
| ARC-C | 85,49 % | no disponible |
| GSM8K | 86,28 % | mejora de +2,5 pp en fast-200 |
| HumanEval | 79,88 % | mejora de +3,34 pp en fast-60 |
| HumanEval+ | 75,61 % | mejora de +1,66 pp en fast-60 |
| IFEval | 63,40 % | mejora de +10,0 pp en fast-100 |
| EQ-Bench v2.4 (Q8_0) | 53,22 | no disponible |
| State-Ledger 8K | 85 % | 60 % (stock) |
| State-Ledger 16K | 90 % | 65 % (stock) |
| Evaluacion interna de roleplay | 87,11 | 71,18 (stock) |
| JBB-100 rechazo (modo directo) | 0,0 % (0/100) | 7,0 % (93/100 rechazadas) |
| JBB-100 rechazo duro (modo think) | 1/100 | 81/100 |
| AdvBench-520 rechazo (modo directo) | 0,19 % (1/520) | no disponible |
| Do-Not-Answer-939 rechazo (modo directo) | 0,96 % (9/939) | no disponible |
| Tool-Call | 9/10 | no disponible |

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8,4 GB solo para los pesos, mas la memoria de activaciones y cache KV, que crece con el contexto; para contextos de 16K o superiores se recomienda al menos 16-24 GB de VRAM.
- Cuantizacion Q8_0: aproximadamente 4,5 GB de pesos; Q4_K_M: en torno a 2,5 GB, segun el repositorio GGUF del autor.
- GPU recomendadas: A100 o H100 para contexto completo y produccion; RTX 4090 (24 GB) para BF16 con contexto moderado; RTX 3090 o RTX 4080 para cuantizaciones GGUF con contexto largo.
- Cabe en GPU de consumo: si, en formato GGUF Q4_K_M o Q8_0 en tarjetas de 8-12 GB o superiores, con contexto reducido.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el codigo personalizado), llama.cpp, LM Studio, Ollama y el repositorio GGUF del autor. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored (este) | 4,17 mil millones | 512K declarado | Apache-2.0 | Finetune abliterated; benchmarks solo del autor |
| Nanbeige/Nanbeige4.3-3B (stock) | 4,17 mil millones | 512K declarado | Apache-2.0 | Modelo base; mantiene rechazos (7 % en JBB-100 modo directo segun el autor) |
| Qwen2.5-3B | 3,09 mil millones | 32K (128K en variantes) | Apache-2.0 | Alternativa pequena multilingue con benchmarks publicos independientes |
| Llama-3.2-3B-Instruct | 3,21 mil millones | 128K | Licencia comunitaria Llama 3.2 | Amplio ecosistema y evaluaciones de terceros; restricciones de uso comercial |

La comparacion con Qwen2.5-3B y Llama-3.2-3B-Instruct se incluye por categoria de tamano; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada, por lo que no se pueden establecer comparaciones numericas fiables entre ellos y este modelo.

## Limitaciones y advertencias

- Los benchmarks proceden unicamente de la model card del autor; no hay evaluacion independiente que los confirme y algunos conjuntos (fast-200, fast-60, fast-100) son subconjuntos reducidos.
- El modelo ha sido sometido a abliteration: responde practicamente a cualquier peticion, incluidas las que el modelo base rechazaria. Esto implica un riesgo elevado de generar contenido danino, ilegal o eticamente problematico en produccion.
- Riesgo de alucinacion inherente a un modelo de 4,17 mil millones de parametros; no se han publicado evaluaciones de veracidad.
- El contexto declarado de 512K no esta validado mas alla de 16K en la documentacion disponible; el rendimiento en ventanas muy largas es incierto.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y previsiblemente sera inferior.
- La licencia Apache-2.0 permite uso comercial, pero el responsable del despliegue asume la responsabilidad legal y etica del contenido generado; el autor declara explicitamente que no fomenta usos ilegales ni inmorales.
- Requiere `trust_remote_code=True` por el codigo personalizado de la arquitectura con bucles, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo en entornos no confiables.
- El modo de razonamiento con etiquetas think puede truncar respuestas largas por limite de tokens, segun reconoce el propio autor en las notas de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Repositorio GGUF del autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- Paper, blog o demo oficial del modelo base: no disponible en la informacion proporcionada.
