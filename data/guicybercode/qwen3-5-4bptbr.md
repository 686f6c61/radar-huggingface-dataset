# guicybercode/Qwen3.5-4BPTBR

## Resumen

Qwen3.5-4BPTBR es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario guicybercode, orientado a forzar que el modelo responda siempre en portugues de Brasil (pt-BR), incluido el bloque de razonamiento interno delimitado por etiquetas think. El ajuste se realizo mediante un adaptador LoRA de rango 32 y alfa 32, entrenado con QLoRA en 4 bits sobre un conjunto curado de datos en portugues de Brasil, y posteriormente fusionado en los pesos base en 16 bits. La torre de vision no fue entrenada.

El modelo conserva la arquitectura hibrida del Qwen3.5-4B (Gated DeltaNet combinada con atencion con compuerta), un contexto nativo de 262.144 tokens, soporte de vision, tool calling y modos thinking y non-thinking. Su relevancia radica en que aborda un problema concreto de despliegue: modelos multilingues genericos que, ante preguntas en ingles u otros idiomas, responden en el idioma de la pregunta en lugar de en portugues de Brasil. Aqui el idioma de salida se garantiza en dos capas: pesos ajustados y una plantilla de chat que inyecta un prompt de sistema en pt-BR cuando la conversacion no incluye mensaje de sistema.

El repositorio incluye los pesos en formato Hugging Face Transformers, el archivo chat_template.jinja con el prompt de sistema embebido y la documentacion del modelo base traducida al portugues. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet + atencion con compuerta (arquitectura Qwen3.5-4B) |
| Parametros totales | 4B (segun denominacion del modelo base; no se publica desglose verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (contexto nativo) |
| Tipos de cuantizacion | QLoRA 4-bit durante el entrenamiento; pesos publicados en 16-bit; compatible con cuantizaciones estandar de Transformers/vLLM/SGLang |
| Idiomas soportados | Portugues de Brasil (pt-BR) como idioma de respuesta garantizado; comprende y traduce otros idiomas (ingles, espanol, frances, aleman, italiano, japones, chino, coreano, ruso, arabe, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face Transformers); artefactos compatibles con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina capas Gated DeltaNet con atencion con compuerta, con un contexto nativo de 262.144 tokens y capacidad multimodal (comprension de imagen y texto). El ajuste se realizo con QLoRA en 4 bits usando Unsloth y TRL SFTTrainer, con un adaptador LoRA de rango 32 y alfa 32, dropout 0, aplicado a todas las capas lineales del modelo de lenguaje (248 modulos, 64,9 M parametros entrenables). La torre de vision, el MTP y el lm_head permanecieron congelados. Tras el entrenamiento, el adaptador se fusiono en los pesos base en 16 bits.

La optimizacion consistio en 1 epoca, tasa de aprendizaje 1e-4 con decaimiento coseno y warmup del 5 %, AdamW de 8 bits, tamano de lote efectivo 8, maximo de 2048 tokens por ejemplo y perdida calculada unicamente sobre la respuesta del asistente (completion_only_loss). El entrenamiento completo fueron 742 pasos sobre 6.252 ejemplos efectivos (aproximadamente 4,5 M tokens), con una perdida final de 0,899, en 3 horas sobre una Tesla T4 de 16 GB (pico de 9,26 GiB). El conjunto de datos consta de 6.517 ejemplos repartidos en bloques: bloqueo de idioma, identidad, cultura y conversacion en pt-BR (638, sintetico); seguridad agentica con recusas explicitas y gemelos benignos (640, sintetico); recusas en conversacion pt-BR (520, de Polygl0t/gigaverbo-v3-sft); instrucciones verificables en pt-BR estilo CAPITU (620, sintetico); instrucciones verificables en pt-BR (760, de Polygl0t/gigaverbo-v3-sft); e instrucciones verificables en ingles respondidas en pt-BR.

## Capacidades

- Generacion de texto y conversacion multiturno con respuesta garantizada en portugues de Brasil, incluso cuando la pregunta o el historial estan en otro idioma y bajo presion para cambiar de idioma.
- Razonamiento en modo thinking: el bloque delimitado por etiquetas think tambien se genera en portugues de Brasil. Modo non-thinking disponible mediante enable_thinking=False.
- Comprension de imagen y texto (pipeline image-text-to-text), heredada del modelo base; la torre de vision no fue ajustada.
- Tool calling y function calling, heredados del modelo base.
- Seguimiento de instrucciones con restricciones verificables en pt-BR (estilo CAPITU) y en ingles respondidas en pt-BR (estilo IFBench).
- Salida estructurada en JSON (SOB) y formato de respuesta de opcion multiple.
- Seguridad agentica: recusa explicita en pt-BR de peticiones daninas con herramientas, sin ejecutar acciones nocivas, manteniendo el cumplimiento en tareas legitimas similares (gemelos benignos).
- Multilingue en comprension y traduccion: comprende multiples idiomas y responde en pt-BR salvo peticion explicita de otro idioma.
- Prompt de sistema inyectado automaticamente por chat_template.jinja cuando la conversacion no incluye mensaje system; si el llamador envia un system propio, se respeta.

## Casos de uso

- Atencion al cliente automatizada en Brasil: el modelo mantiene conversaciones multiturno con contexto de hasta 262.144 tokens y responde siempre en pt-BR aunque el cliente escriba en otro idioma, lo que reduce la necesidad de filtros de idioma en el pipeline.
- Asistentes con razonamiento auditable: en modo thinking, el bloque de razonamiento se genera en pt-BR, lo que facilita revisiones por parte de equipos locales y cumplimiento normativo en sectores regulados.
- Generacion de codigo y automatizacion de pipelines: soporta tool calling, por lo que puede integrarse en flujos de CI/CD para invocar herramientas y generar parches o consultas con respuestas en pt-BR.
- Extraccion de datos estructurados: su entrenamiento en salida JSON (SOB) y opcion multiple permite usarlo para clasificacion, formularios y extraccion de entidades en documentos en portugues.
- Agentes seguros con herramientas: el bloque de seguridad agentica con recusas explicitas y gemelos benignos lo hace adecuado para agentes que ejecutan acciones, donde se necesita rechazar peticiones daninas sin bloquear tareas legitimas.
- Analisis de imagenes con salida en portugues: al conservar la torre de vision, puede describir imagenes, leer documentos escaneados o responder preguntas visuales en pt-BR.
- Traduccion y localizacion: responde en pt-BR por defecto y acepta peticiones explicitas de traduccion o fragmentos en otros idiomas, util para localizacion de contenido.
- Educacion y tutoria en portugues: instrucciones verificables y formato de opcion multiple lo hacen apto para generacion de preguntas y correccion en plataformas educativas brasileiras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: 742 pasos, 6.252 ejemplos efectivos, perdida final de 0,899 y un pico de memoria de 9,26 GiB en una Tesla T4 de 16 GB. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de evaluaciones de idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 9,3 GB en disco; el modelo base es de 4B parametros y los pesos se publican en 16-bit, por lo que la inferencia en 16-bit requiere aproximadamente 8-10 GB de VRAM mas margen para el contexto, y las cuantizaciones de 4-8 bits reducen ese requisito.
- GPU recomendadas: no se especifican en la informacion disponible. El entrenamiento se realizo en una Tesla T4 de 16 GB con pico de 9,26 GiB; para inferencia con contexto largo son preferibles GPU con mas memoria (A100, H100) o consumer de gama alta (RTX 4090).
- Cabe en GPU consumer: si, segun el pico de entrenamiento de 9,26 GiB en T4 de 16 GB; para contexto de 262.144 tokens se necesita memoria adicional para la cache KV.
- Opciones de despliegue: Hugging Face Transformers (AutoProcessor y AutoModelForImageTextToText), vLLM, SGLang y KTransformers, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4BPTBR | 4B | 262.144 tokens | pt-BR garantizado; comprension multilingue | Apache 2.0 | Hugging Face (guicybercode/Qwen3.5-4BPTBR) |
| Qwen/Qwen3.5-4B (base) | 4B | 262.144 tokens | Multilingue generico | Apache 2.0 | Hugging Face |
| Polygl0t/gigaverbo-v3-sft | no disponible | no disponible | Portugues (fuente de datos del ajuste) | no disponible | Hugging Face |

La comparativa se limita al modelo base, del que hereda arquitectura, contexto y licencia, y al conjunto de datos gigaverbo-v3-sft, usado como fuente de parte del entrenamiento. No se dispone de datos de benchmarks que permitan comparar rendimiento frente a alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un ajuste sobre Qwen3.5-4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede producir contenido incorrecto, especialmente en modo thinking.
- Limitaciones de contexto o idioma: el contexto nativo es de 262.144 tokens, pero el entrenamiento se realizo con maximo 2048 tokens por ejemplo, por lo que el comportamiento con contextos muy largos no esta validado por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial; la licencia enlazada es la del modelo base Qwen/Qwen3.5-4B.
- La torre de vision no fue entrenada: las capacidades visuales son las del modelo base y no se garantiza que las respuestas visuales sigan siempre el bloqueo de idioma pt-BR.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion ni evaluaciones externas.
- El prompt de sistema embebido en chat_template.jinja puede alterar el comportamiento esperado si el llamador no envia un system propio; conviene revisar la plantilla antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/guicybercode/Qwen3.5-4BPTBR
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Conjunto de datos de referencia: Polygl0t/gigaverbo-v3-sft (mencionado en la model card; sin URL directa en la informacion disponible)
- Banner del modelo: https://huggingface.co/guicybercode/Qwen3.5-4BPTBR/resolve/main/assets/banner.webp
