# BH-Language-AI/bh-decision-2-9b-merged

## Resumen

BH-Decision-2-9B-Merged es un modelo de lenguaje de 8.950 millones de parametros desarrollado por BH-Language-AI, orientado especificamente a la toma de decisiones estructuradas: dado un conjunto de opciones, el modelo devuelve un JSON maquina-legible con la opcion elegida, un ranking, puntuaciones, nivel de riesgo y confianza. No es un modelo conversacional generalista, sino un modelo de "readout": puntua opciones ofrecidas en un unico forward pass en lugar de generar texto libre.

El modelo parte de la base Qwen/Qwen3.5-9B (arquitectura transformer densa, familia Qwen 3.5) sobre la que se aplico un adaptador LoRA (rango 32, alpha 64, 4 epocas, 7.849 ejemplos) entrenado en el superordenador LUMI y posteriormente fusionado con `merge_and_unload()` de PEFT. El resultado es un checkpoint `transformers` estandar de 5 shards en bf16 (17 GB), sin dependencia de PEFT en tiempo de inferencia.

Su relevancia es acotada pero concreta: cubre el caso de uso de sistemas de decision automatizada en bosnio y en ingles, con salida JSON disciplinada y una precision de 18/19 en el conjunto held-out interno del autor. Es un modelo pequeno, de licencia Apache 2.0 y sin practicamente traccion en el ecosistema (0 descargas, 0 likes en el momento de la consulta), lo que conviene tener en cuenta al evaluar su madurez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen 3.5, tipo `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo publicado solo en bf16; GGUF aun no generado) |
| Idiomas soportados | Bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, 5 shards, ~17 GB) |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de ajuste | LoRA fusionado (r32/alpha64, 4 epocas, 7.849 ejemplos) |
| Tamano del repo | 17,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen 3.5 en su variante de 9B, un transformer denso de tipo decoder-only. El autor no documenta detalles adicionales de la arquitectura base (numero de capas, dimension oculta, atencion, tokenizador), por lo que esos datos deben consultarse en la model card de Qwen/Qwen3.5-9B. El modelo final conserva el `config`, `tokenizer` y `chat_template` de la base, sin modificaciones.

El entrenamiento consistio en un ajuste LoRA supervisado sobre 7.849 ejemplos durante 4 epocas, ejecutado en el cluster LUMI, seguido de una fusion (`merge_and_unload()`) que produce un checkpoint unico de pesos completos. No se menciona RLHF, DPO ni ninguna fase de alineamiento adicional. La innovacion tecnica declarada no esta en el entrenamiento sino en el modo de uso: el modelo esta disenado para "readout", es decir, un unico forward pass que puntua las opciones propuestas, en lugar de generacion autoregresiva libre. El autor advierte explicitamente que la generacion libre degrada el rendimiento a 4/19, frente a 18/19 en modo readout.

## Capacidades

- Clasificacion y seleccion entre opciones: devuelve la opcion elegida dentro de un JSON estructurado.
- Ranking de alternativas con puntuaciones numericas por opcion.
- Estimacion de riesgo y de confianza en la decision, integradas en la salida JSON.
- Salida disciplinada en formato JSON, adecuada para consumo programatico.
- Modo readout de un solo paso (scoring de opciones) como modo principal de operacion.
- Soporte de bosnio e ingles.
- Generacion de texto libre: tecnicamente posible, pero el autor la desaconseja para decisiones (rendimiento 4/19).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un ticket entrante y un conjunto cerrado de categorias o colas, el modelo devuelve la categoria elegida con ranking y confianza, permitiendo derivar automaticamente al equipo correcto.
- Triaje de riesgo en flujos de compliance: con una lista de niveles de riesgo predefinidos, el modelo puntua cada nivel y devuelve el seleccionado junto a una estimacion de riesgo, util como primera capa de filtrado antes de revision humana.
- Moderacion de contenido asistida: clasificar publicaciones o comentarios en categorias predefinidas (permitido, revisar, bloquear) aprovechando la salida JSON y el score de confianza para decidir que casos escalar.
- Seleccion de respuesta en sistemas de retrieval: dado un conjunto de fragmentos candidatos y una pregunta, usar el modo readout para puntuar y rankear que fragmento es mas relevante antes de construir la respuesta final.
- Decisiones de negocio acotadas en bosnio: aprobacion o denegacion de solicitudes sencillas (creditos, reembolsos, excepciones) con categorias cerradas y umbral de confianza configurable, en un idioma con poca cobertura en modelos generalistas.
- Enrutamiento de intenciones en asistentes conversacionales: clasificar la intencion del usuario entre un conjunto fijo de acciones antes de invocar el handler correspondiente, con salida JSON directamente parseable.
- Evaluacion A/B asistida o priorizacion de variantes: puntuar y ordenar opciones de diseno, mensajes o configuraciones segun criterios textuales, usando el ranking devuelto como senal auxiliar.

## Benchmarks y rendimiento

Los unicos datos publicados son los del conjunto held-out interno del autor (`bs-decision-heldout-v01`, 20 items, 19 puntuados). No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Evaluacion | Modo | Resultado |
|---|---|---|
| Held-out bs-decision-heldout-v01 (19 items) | Readout | 18/19 aciertos |
| Held-out bs-decision-heldout-v01 | Generacion libre | 4/19 aciertos |
| Brier score (modelo) | Readout | 0,008 |
| Brier score (base Qwen3.5-9B) | Readout | 0,006 |

El autor senala que la precision es "paridad" con la base (18/19 en ambos casos) y que el unico fallo es estructural (item 013). Tambien aclara que el dato "17/19" que aparece en el perfil de la organizacion corresponde a la validacion del scorer sobre `vA`, no al resultado de este modelo. Ademas, indica que los adaptadores `bh-decision-1-9b` y `bh-decision-2-9b` son byte-identicos (sha256 `967477de…`): la version 2 es un renombrado, no un nuevo entrenamiento.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB (no publicada por el autor; estimacion a partir del tamano de pesos).
- VRAM estimada en cuantizacion de 4 bits: alrededor de 5-6 GB (estimacion; el autor no ha publicado GGUF).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) es suficiente para bf16 ajustado o 8 bits.
- GPU de consumo: cabe en RTX 4090 y, con cuantizacion agresiva, potencialmente en GPUs de 8-12 GB, aunque sin pesos GGUF publicados la via practica es transformers/vLLM en bf16.
- Opciones de despliegue: `transformers` (con `dtype="bfloat16"` y `device_map="auto"`), vLLM y TGI segun el autor. llama.cpp/Ollama no estan disponibles aun porque no se ha generado GGUF.
- Latencia y throughput: no disponibles. Al operar en modo readout de un solo forward pass, la latencia por decision deberia ser sustancialmente menor que la de generacion autoregresiva, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BH-Decision-2-9B-Merged | 8,95 B | No disponible | Decision estructurada en JSON (readout) | Apache 2.0 | Hugging Face, bf16 safetensors |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | LLM generalista | Apache 2.0 (segun base) | Hugging Face |
| Modelos de clasificacion tipo encoder (p. ej. DeBERTa, XLM-R) | 0,1-0,6 B | 512 tokens tipicamente | Clasificacion supervisada | MIT / Apache 2.0 | Hugging Face |
| LLMs generalistas de ~7-9 B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8 B | 32k-128k (segun modelo) | Generacion generalista, tool calling | Licencias comunitarias | Hugging Face |

No se dispone de comparaciones directas publicadas por el autor frente a otros modelos de decision. Frente a la base Qwen3.5-9B, la diferencia declarada es de formato y disciplina de salida, no de precision: ambos obtienen 18/19 en el held-out interno.

## Limitaciones y advertencias

- No es mas preciso que el modelo base: la ganancia es de formato y estructura de salida, no de acierto.
- La generacion de texto libre degrada gravemente el rendimiento (4/19 frente a 18/19); no debe usarse para decisiones fuera del modo readout.
- La evaluacion se limita a 19 items de un conjunto interno; el tamano muestral es demasiado pequeno para conclusiones robustas.
- Cobertura linguistica limitada a bosnio e ingles; el rendimiento fuera de esos idiomas no esta documentado.
- No hay informacion sobre sesgos, datos de entrenamiento (composicion, procedencia, filtrado) ni evaluaciones de seguridad.
- Riesgo de alucinacion en JSON: al ser un modelo generativo con salida estructurada, puede producir campos malformados o valores fuera del conjunto de opciones si el prompt no se valida; conviene validar el esquema en produccion.
- Sin GGUF ni cuantizaciones publicadas: el despliegue en CPU o en GPUs de gama baja no es directo hoy.
- Sin traccion en el ecosistema (0 descargas, 0 likes) y creado en diciembre de 2026: no hay validacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar la licencia del modelo base Qwen3.5-9B antes de desplegar.
- La version 2 es un renombrado byte-identico de la version 1: no esperar mejoras respecto a `bh-decision-1-9b`.

## Enlaces

- Hugging Face: https://huggingface.co/BH-Language-AI/bh-decision-2-9b-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador original (referenciado en la model card): https://huggingface.co/BH-Language-AI/bh-decision-2-9b
- Perfil de la organizacion: https://huggingface.co/BH-Language-AI
