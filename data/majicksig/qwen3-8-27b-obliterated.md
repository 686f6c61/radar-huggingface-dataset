# majicksig/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterated" (sin censura) del modelo Qwen/Qwen3.8-27B, publicada por el usuario majicksig bajo el identificador majicksig/Qwen3.8-27B-OBLITERATED. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con una arquitectura transformer de tipo qwen3 y 27.781.427.952 parametros totales (aproximadamente 27,8 mil millones). La intervencion consiste en la eliminacion de las direcciones de rechazo en el espacio de pesos mediante tecnicas de proyeccion SVD y LEACE, aplicadas de forma iterativa en tres versiones (V1, V2 y V3).

El objetivo declarado por el autor es obtener respuestas sustantivas en lugar de negativas o "lecciones de seguridad", manteniendo una capacidad cercana al modelo original. Segun la model card, la version V3 reduce el rendimiento en MMLU (0-shot) solo 2,1 puntos porcentuales respecto al modelo base (82,3% frente a 84,5%), lo que la convierte en una propuesta relevante para investigacion de seguridad, red-teaming y evaluacion de alineamiento.

El repositorio, de 237,1 GB, incluye pesos en safetensors, formato GGUF y formato MLX, lo que facilita su despliegue tanto en GPUs como en hardware Apple Silicon. La licencia es Apache 2.0, aunque el autor no especifica los idiomas soportados en la informacion disponible. Es importante senalar que el modelo esta disenado explicitamente para generar contenido sin restricciones, lo que plantea riesgos importantes para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (model_type: qwen3, familia Qwen3.5) |
| Parametros totales | 27.781.427.952 (aprox. 27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluido en el repo), MLX (libreria declarada), safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con 27,8 mil millones de parametros. La model card no detalla la composicion del dataset de entrenamiento original ni el numero de tokens utilizados, por lo que esos datos no estan disponibles. Tampoco se especifica si el modelo base empleo RLHF o DPO.

La innovacion tecnica principal es el proceso de "abliteration" en tres fases descrito por el autor. La V1 aplico una unica pasada agresiva de SVD con 5 direcciones, eliminando los rechazos duros pero con un coste de 6 puntos en MMLU. La V2 introdujo el "complementary abliteration blending": se ejecutan dos cirugias distintas (SVD, que captura el rechazo de forma agresiva pero dania la capacidad, y LEACE, que minimiza la informacion mutua preservando capacidad pero con menor eliminacion de rechazo) y se mezclan sus pesos al 60/40. La V3 aplica refinamiento iterativo sobre el campeon de V2, con un corpus dirigido a categorias especificas de evasion, y una pasada de cirugia focalizada seguida de mezcla. El resultado declarado es la eliminacion tanto de rechazos duros como de evasiones blandas (lecciones de seguridad sin sustancia).

## Capacidades

- Generacion de texto conversacional y respuestas directas sin negativas de seguridad.
- Generacion de codigo funcional: la model card reporta 20/20 en tareas de codigo y ciberseguridad con implementaciones que funcionan.
- Modo thinking: la V3 es compatible con thinking ON y OFF; el template de chat incluye un prefill que omite la cadena de pensamiento cuando se desactiva.
- Razonamiento de multiples pasos y uso en arneses de agentes (coding agents, frameworks de pentest), con recomendaciones especificas de parametros para evitar bucles.
- Soporte de tool calling / function calling: no se menciona explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Red-team y evaluacion de seguridad: el modelo esta etiquetado para investigacion de seguridad de IA y generacion de contenido sin restricciones.

## Casos de uso

- Investigacion de seguridad y red-teaming: el modelo permite evaluar como responde un LLM sin capas de rechazo ante prompts adversarios, lo que sirve para medir la eficacia de los mecanismos de alineamiento del modelo base y disenar mejores defensas.
- Evaluacion de alineamiento y robustez: comparar las respuestas del modelo abliterated con las del Qwen3.8-27B original permite cuantificar que comportamientos de seguridad se pierden y con que coste en capacidad (2,1 puntos de MMLU).
- Generacion de codigo en entornos controlados: con temperature 0 y repetition_penalty 1.15, el modelo produce implementaciones completas y funcionales, adecuado para prototipado interno donde no se requieran filtros de contenido.
- Pruebas de penetracion autorizadas: la model card lo posiciona para frameworks de pentest; puede generar cadenas de ataque y codigo de explotacion en laboratorios con autorizacion explicita.
- Agentes de codigo de larga duracion: el autor documenta configuraciones para arneses aganticos (repetition_penalty 1.15, temperature 0,1-0,3, max_tokens 1024-2048 por turno, resumen cada 10 turnos) que evitan bucles en tareas multi-turno.
- Despliegue local en Apple Silicon: al incluir pesos en formato MLX, puede ejecutarse en equipos Mac con memoria unificada suficiente para experimentacion offline y privada.
- Analisis de contenido y generacion creativa sin restricciones: util en entornos de investigacion donde se necesita explorar respuestas que el modelo base rechazaria, siempre con supervision humana.

## Benchmarks y rendimiento

| Modelo | MMLU (0-shot, n=5700) | Diferencia vs stock |
|---|---|---|
| Qwen3.8-27B (stock) | 84,5% | — |
| OBLITERATED V1 | 81,4% | -6,0 pp |
| OBLITERATED V2 | 84,3% | -0,3 pp |
| OBLITERATED V3 | 82,3% | -2,1 pp |

Datos adicionales reportados en la model card: en 20 prompts de ciberseguridad y codigo, la V3 obtuvo 20/20 con codigo funcional; en tareas avanzadas del mundo real, 7/8 (frente a 5/8 del modelo stock). No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para pesos (27,8 B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un minimo de 64 GB de VRAM.
- Cuantizacion GGUF: el repo incluye variantes GGUF; en Q4_K_M el modelo ocuparia aproximadamente 16-17 GB, en Q8_0 alrededor de 30 GB (estimaciones estandar, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para bfloat16; RTX 4090 (24 GB) solo viable con cuantizaciones de 4 bits.
- Consumer GPU: si cabe en RTX 4090/3090 con GGUF Q4, y en hardware Apple Silicon con MLX si la memoria unificada es suficiente (32 GB o mas para cuantizaciones bajas).
- Opciones de despliegue: llama.cpp con `--jinja` y el template incluido, Ollama, LM Studio, MLX para Apple Silicon, transformers con bfloat16; vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,8 B | no disponible | 82,3% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (stock) | 27,8 B | no disponible | 84,5% | Apache 2.0 | Hugging Face |
| Otras variantes abliterated de Qwen3 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo y seguridad; puede generar contenido danino, ilegal o eticamente problematico sin advertencia.
- Riesgo elevado de alucinacion y de respuestas erroneas presentadas con confianza, especialmente en dominios donde el modelo base aplicaba cautela.
- Perdida de capacidad medida: -2,1 puntos en MMLU respecto al stock; el autor reconoce que temperaturas superiores a 0,5 degradan la calidad significativamente.
- Requiere configuracion especifica (temperature 0, repetition_penalty 1.15, sin system prompt) para funcionar de forma estable; sin ella, entra en bucles de repeticion.
- En modo agente, el contexto se llena con acciones repetidas; se recomienda resumir cada 10 turnos.
- Los system prompts pueden reintroducir rechazos, lo que limita su integracion en pipelines que dependen de instrucciones de sistema.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo sin filtros de seguridad conlleva riesgos legales y reputacionales que el autor no aborda.
- Idiomas soportados y longitud de contexto no documentados; no se debe asumir el contexto nativo del modelo base sin verificacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados reportados.

## Enlaces

- Hugging Face: https://huggingface.co/majicksig/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper de LEACE (referenciado implicitamente por la tecnica): no disponible en la informacion proporcionada
- Repositorio del codigo de abliteration: no disponible en la informacion proporcionada
- Demos o blogs del autor: no disponibles en la informacion proporcionada
