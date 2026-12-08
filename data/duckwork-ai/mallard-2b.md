# duckwork-ai/mallard-2b

## Resumen

Mallard 2B es un modelo de lenguaje de 1.629 millones de parametros desarrollado por duckwork-ai como motor conversacional de Duckwork, una aplicacion de macOS para pensar en voz alta. Se trata de un ajuste fino de Qwen3.5-2B orientado a un caso de uso muy concreto: respuestas habladas breves, invocacion del tool correcto en el momento adecuado y peticion de aclaracion cuando la entrada del usuario llega cortada o es ambigua.

La relevancia del modelo reside en su especializacion extrema dentro de un nicho (asistente de voz en escritorio) sin degradar de forma significativa el rendimiento general respecto a su base. Segun la model card, en benchmarks abiertos se mantiene a menos de 2 puntos de Qwen3.5-2B en todas las categorias salvo en prompts que exigen otro idioma. Ademas, elimina el codificador de vision (unos 300M de parametros) y reduce el vocabulario de 248.320 a 95.232 tokens, lo que recorta un 28% de los parametros y acelera la generacion aproximadamente un 17%.

El modelo se distribuye en safetensors bf16 (3,26 GB) para transformers y vLLM, y en GGUF para llama.cpp y Ollama. Existe una build MLX de 6 bits en un repositorio separado para su uso en Apple Silicon. La licencia es Apache-2.0, heredada de su base, y el modelo opera con el modo thinking desactivado en todas las mediciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B, sin codificador de vision) |
| Parametros totales | 1.629.129.024 (1,63B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors), GGUF (llama.cpp/Ollama), MLX 6 bits (repo separado) |
| Idiomas soportados | Ingles (unico idioma soportado de forma nativa; otros idiomas funcionan byte a byte de forma lenta y debil) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX 6 bits |
| Vocabulario | 95.232 tokens (ingles y codigo; Qwen3.5-2B original: 248.320) |
| Modo thinking | Desactivado (entrenado y medido asi) |
| Modelo base | Qwen/Qwen3.5-2B |

## Arquitectura y entrenamiento

Mallard 2B parte de Qwen3.5-2B, un transformer de la familia Qwen3.5, y aplica un ajuste fino supervisado orientado a las tareas de Duckwork. Las modificaciones estructurales respecto al base son tres: eliminacion del codificador de vision (aproximadamente 300M de parametros, que el entrenamiento nunca toco y que puede volver a acoplarse), reduccion del vocabulario a 95.232 tokens conservando todos los merges necesarios y los 256 tokens de byte, y entrenamiento con el modo thinking desactivado. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal no es arquitectonica sino de especializacion conductual: el modelo aprende a responder en frases llanas y cortas (mediana de 35 palabras frente a 93 de Qwen3.5-2B), a pedir aclaracion cuando la entrada esta cortada o contiene un "it" vago sin referente localizable, a no invocar herramientas cuando la peticion suena a accion pero no lo es, y a buscar en sesiones pasadas solo cuando el usuario apunta claramente hacia atras. La version de diciembre de 2026 incorpora acceso al calendario, recordatorios, contactos y archivos nativos de macOS. El ajuste se valido sobre 782 momentos retenidos de sesiones reales de Duckwork con comprobacion automatica del resultado.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas habladas breves y sin formato enriquecido (sin negritas, encabezados ni tablas).
- Tool calling y function calling: invocacion de herramientas conectadas, deteccion de irrelevancia (no llamar cuando no procede) y peticion de confirmacion antes de ejecutar acciones solo mencionadas.
- Razonamiento multi-turno y multi-paso: seguimiento de conversaciones de ida y vuelta, correccion de acciones previas y ejecucion de una segunda accion tras una confirmacion.
- Integracion con apps nativas de macOS: calendario, recordatorios, contactos y busqueda/apertura de archivos.
- Busqueda en sesiones pasadas cuando el usuario referencia explicitamente algo anterior.
- Generacion de chistes, adivinanzas y respuestas de identidad ("quien eres", "cuentame mas").
- Resumen escrito de una sesion cuando se solicita.
- Aritmetica basica, fechas, horas y conversiones de unidades mediante herramientas.
- Capacidades multilingues: solo ingles nativo; otros idiomas se codifican byte a byte con calidad baja y el modelo avisa una vez de que solo habla ingles.
- Capacidades de vision: eliminadas en este ajuste (el codificador original puede reacoplarse).

## Casos de uso

- Asistente de voz de escritorio: el modelo gestiona conversaciones habladas multi-turno con respuestas de mediana 35 palabras, adecuadas para sintesis de voz, y evita formato enriquecido que sonaria mal al sintetizarse.
- Gestion de calendario y recordatorios en macOS: interpreta fechas como "December 24th", crea eventos y recordatorios, y pide la hora cuando un compromiso se menciona sin hora explicita antes de ejecutar la accion.
- Busqueda y apertura de archivos por lenguaje natural: localiza archivos en el sistema a partir de descripciones vagas y los abre, con confirmacion previa cuando la accion solo se menciona de pasada.
- Atencion al cliente o asistencia interna con tool calling: su BFCL multi-turn de 18,6 (frente a 13,8 del base) y su BFCL irrelevance de 76,4 lo hacen util en pipelines donde distinguir cuando no llamar a una herramienta es tan importante como llamarla.
- Aplicaciones de journaling o reflexion guiada: el modelo esta entrenado para hacer preguntas de vuelta ante entradas cortadas o ambiguas, lo que encaja en flujos de pensamiento en voz alta y resumen posterior de la sesion.
- Despliegue en local en Apple Silicon: la build MLX de 6 bits y los GGUF permiten ejecutarlo en un Mac sin GPU dedicada, con latencia baja gracias a los 1,63B de parametros y al vocabulario reducido.
- Prototipado de agentes de voz con restricciones de privacidad: al ser Apache-2.0 y caber en consumer hardware, sirve para iterar sobre asistentes que no pueden enviar audio ni transcripciones a la nube.

## Benchmarks y rendimiento

Todos los datos proceden de la model card, medidos por el autor sobre el modelo liberado y sobre Qwen3.5-2B en el mismo setup, con thinking desactivado y decodificacion greedy.

| Benchmark | Qwen3.5-2B | Mallard 2B | Diferencia |
|---|---|---|---|
| IFEval (prompt level, loose) | 70,6 | 67,3 | -3,3 |
| IFEval sin los 31 prompts que exigen otro idioma | 69,2 | 68,4 | -0,8 |
| IFBench | 29,0 | 27,7 | -1,3 |
| MMLU-Pro | 51,3 | 51,0 | -0,3 |
| GPQA Diamond | 39,4 | 42,4 | +3,0 |
| BFCL non-live (AST) | 61,1 | 64,4 | +3,4 |
| BFCL live | 71,0 | 71,1 | +0,1 |
| BFCL multi-turn | 13,8 | 18,6 | +4,9 |
| BFCL relevance | 87,5 | 87,5 | 0 |
| BFCL irrelevance | 73,3 | 76,4 | +3,1 |

El autor valido el setup de BFCL ejecutando Qwen3-4B-Instruct-2507, con resultados oficiales publicados por Berkeley, obteniendo diferencias de menos de 0,7 puntos en cuatro de cinco categorias. IFEval se midio una segunda vez con Inspect para la version anterior, con coincidencia de menos de un punto respecto a lm-evaluation-harness.

En las tareas propias de Duckwork (782 momentos retenidos), Mallard 2B resuelve 717 frente a 300 de Qwen3.5-2B. Destacan los saltos en respuestas habladas de thinking-partner (32/35 frente a 0/35), seguimiento en conversaciones de ida y vuelta (31/35 frente a 1/35), peticion de aclaracion ante entradas cortadas (30/35 frente a 4/35) y busqueda en documentacion conectada (33/35 frente a 6/35). Qwen3.5-2B busco sesiones pasadas innecesariamente 70 veces frente a 12 de Mallard, y actuo sin preguntar 24 veces frente a 11.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,3 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica 4-5 GB para contextos moderados.
- VRAM estimada en cuantizacion 4 bits (GGUF): aproximadamente 1 GB de pesos, ejecutable en GPUs consumer con 2-4 GB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues de produccion con vLLM; cualquier GPU consumer con 4 GB o mas para llama.cpp.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en bf16 y en tarjetas con 2 GB o mas en cuantizaciones GGUF de 4 bits.
- Apple Silicon: existe build MLX de 6 bits en duckwork-ai/mallard-2b-mlx-6bit, pensada para ejecucion nativa en Mac.
- Opciones de despliegue: transformers, vLLM (safetensors bf16), llama.cpp y Ollama (GGUF), MLX (build especifica).
- Latencia y throughput: no se publican cifras absolutas; la model card indica que la reduccion de vocabulario acelera la generacion aproximadamente un 17% respecto a Qwen3.5-2B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | BFCL multi-turn |
|---|---|---|---|---|---|
| Mallard 2B | 1,63B | No disponible | Apache-2.0 | Asistente de voz y tool calling en macOS | 18,6 |
| Qwen3.5-2B | 2,27B (texto) | No disponible | Apache-2.0 | Modelo generalista con vision | 13,8 |
| Qwen3-4B-Instruct-2507 | 4B | No disponible | Apache-2.0 | Modelo generalista con tool calling | No disponible en esta ficha |

La comparacion directa mas relevante es con su propio base: Mallard sacrifica 0,8 puntos en IFEval sin prompts multilingues y 0,3 en MMLU-Pro, pero gana 4,9 puntos en BFCL multi-turn, 3,4 en BFCL non-live y 3,0 en GPQA Diamond, ademas de reducir el tamano en un 28%. Frente a modelos generalistas del mismo rango, su ventaja esta en la especializacion conductual para voz y herramientas, no en conocimiento bruto. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el vocabulario reducido hace que otros idiomas se procesen byte a byte, de forma lenta y con calidad baja. El modelo responde en ingles y avisa una vez de que solo habla ingles. No es apto para produccion multilingue.
- Sin vision: el codificador de imagen fue eliminado. Aunque puede reacoplarse, el modelo no ha sido entrenado para tareas visuales.
- Modo thinking desactivado: los numeros publicados no son comparables con la model card de Qwen, que mayoritariamente reporta modo thinking. No se debe asumir paridad en razonamiento extendido.
- Riesgo de alucinacion: como todo modelo de 1,63B, puede inventar detalles en tareas de conocimiento abierto; el ajuste mitiga la invencion de acciones (no finge ver una pantalla, no actua sin confirmar), pero no elimina el riesgo general.
- Formato condicionado: sin las instrucciones de Duckwork, el modelo formatea como Qwen3.5; el comportamiento hablado sin formato depende del prompt de sistema.
- Dependencia de herramientas: funciones como fechas, aritmetica o acceso a apps requieren las herramientas conectadas; sin ellas el modelo puede pedir aclaracion o declinar la accion.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en dominios fuera de Duckwork.
- Contexto no documentado: no se especifica la longitud de contexto en la informacion disponible, lo que impide planificar despliegues con ventanas largas sin verificacion previa.
- Sesgos: no se documentan sesgos especificos en la model card; al heredar de Qwen3.5-2B, arrastra los de su base, no evaluados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/duckwork-ai/mallard-2b
- Build MLX 6 bits: https://huggingface.co/duckwork-ai/mallard-2b-mlx-6bit
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicacion Duckwork: https://duckwork.ai
- Herramienta de evaluacion Inspect (AISI): https://inspect.aisi.org.uk/
