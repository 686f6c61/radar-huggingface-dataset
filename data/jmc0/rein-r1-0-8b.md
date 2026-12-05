# jmc0/rein-r1-0.8b

## Resumen

Rein-r1-0.8B es un modelo de decisión tipado ("typed decision model") desarrollado por jmc0 (jasielmacedo), afinado a partir de Qwen/Qwen3.5-0.8B-Base. No es un modelo generativo de texto: su función es leer la conversación y una hoja de reglas del operador, y devolver una probabilidad calibrada para cada opción de cada regla. Esas decisiones se usan para pilotar un modelo de chat (por ejemplo, Qwen3.5 instruct) y hacer cumplir reglas operativas durante conversaciones largas.

El modelo resuelve un problema concreto de los despliegues en producción: los modelos de chat pequeños omiten llamadas a herramientas que necesitan, invocan herramientas innecesarias o narran acciones que nunca ejecutan. Rein decide antes de cada respuesta si el turno requiere una herramienta y cuál, y puede forzar la llamada, retener las herramientas, prohibir palabras, recordar una regla o cortar una respuesta que empieza a violar una norma. Según la model card, acierta el 95,8% de las preguntas de elección de herramienta sobre reglas no vistas en entrenamiento.

Con 752.393.024 parámetros reales (repo de 1,5 GB en safetensors), licencia Apache-2.0 y soporte multilingüe (inglés, portugués y otros), es un componente ligero pensado para integrarse como capa de control y guardarraíles junto a un LLM generativo, no como sustituto de este.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (tag `qwen3_5_text`), adaptado como modelo de decisión tipado con código propio (`custom_code`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecución en float32 y bfloat16) |
| Idiomas soportados | en, pt, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Rein se construye por fine-tuning sobre Qwen/Qwen3.5-0.8B-Base, un transformer de la familia Qwen3.5 con unos 752 millones de parámetros. La capa específica del modelo es el código de decisión y control incluido en el repositorio, que se ejecuta con `trust_remote_code=True` y transforma la salida del modelo en probabilidades calibradas por opción de cada regla. Las reglas llegan con cada petición, de modo que una regla nunca vista se trata como una pregunta nueva; esto implica que el modelo no memoriza reglas, sino que aprende a responder preguntas de decisión sobre conversación y criterios.

El entrenamiento utiliza los datasets jmc0/rein-decisions, clinc/clinc_oos y AmazonScience/massive, orientados a intenciones, dominios y decisiones tipadas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. Sí menciona que las cifras de velocidad y memoria se midieron con la ruta estándar de PyTorch en una GPU de consumo, y que `flash-linear-attention` y `causal-conv1d` son extras opcionales que añaden kernels fusionados de Gated DeltaNet en GPUs NVIDIA compatibles sin cambiar los resultados.

## Capacidades

- Decisión tipada: devuelve una probabilidad calibrada por cada opción de una regla definida por el operador (tipo `choice`, `noul`, etc.).
- Elección de herramienta: decide si un turno necesita una herramienta y cuál, con un 95,8% de acierto en preguntas de elección sobre reglas no vistas en entrenamiento.
- Aplicación de reglas: fuerza llamadas a herramientas, retiene herramientas cuando la probabilidad de necesitarlas es inferior a 0,05, prohíbe palabras por turno, recuerda reglas al modelo de chat y corta respuestas que empiezan a violarlas.
- Control de borrador: reglas con `scope: draft` leen la respuesta mientras se escribe y sustituyen una acción narrada por la llamada real.
- Guardarraíles conversacionales: mantiene las reglas del operador a lo largo de conversaciones largas.
- Soporte de tool calling y function calling en el sentido de pilotar las llamadas del modelo de chat, no de generar texto.
- Capacidades multilingües limitadas a inglés, portugués y multilingüe según la model card.
- No genera texto: el texto lo produce el modelo de chat que Rein pilota.

## Casos de uso

- Atención al cliente con herramientas: Rein decide si el último mensaje del cliente requiere `track_order` o `issue_refund` y abre la respuesta con la llamada correcta; el modelo de chat solo rellena los argumentos. Es adecuado porque reduce las llamadas omitidas o inventadas en modelos pequeños.
- Prevención de acciones narradas: con una regla `scope: draft`, detecta cuando el modelo de chat afirma que un reembolso está en camino sin haber llamado a la herramienta y sustituye la narración por la llamada real.
- Guardarraíles de contenido: reglas que prohíben temas o palabras por turno permiten bloquear respuestas fuera de política sin reentrenar el modelo generativo.
- Cumplimiento de normativa interna: la hoja de reglas se envía con cada petición, de modo que un operador puede cambiar políticas sin tocar los pesos del modelo.
- Enrutado de conversaciones: la decisión de si hace falta herramienta y cuál sirve para derivar turnos a flujos automáticos o a agentes humanos.
- Roleplay con restricciones: el tag `roleplay` de la model card sugiere su uso para mantener personajes y límites de tema en conversaciones largas con un modelo de chat.
- Evaluación de asistentes: como capa separada, permite medir si un modelo de chat cumple las reglas del operador antes de desplegarlo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acierto en elección de herramienta sobre reglas no vistas | 95,8% |
| Qwen3.5-0.8B con Rein: llamada a la herramienta necesaria | 93% |
| Qwen3.5-0.8B sin Rein: llamada a la herramienta necesaria | 61% |
| Qwen3.5-0.8B con Rein: herramienta correcta | 89% |
| Qwen3.5-0.8B sin Rein: herramienta correcta | 53% |

Los datos end-to-end corresponden a un checkpoint previo de esta receta, según indica la propia model card. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks generativos en la información disponible, lo cual es coherente con que Rein no sea un modelo de generación de texto.

## Requisitos de hardware

- VRAM estimada: con 752 millones de parámetros, en bfloat16 ocupa aproximadamente 1,5 GB de pesos; en float32, unos 3 GB. No se dispone de cifras oficiales de memoria total con overhead.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; la model card midió sus cifras en una GPU de consumo.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares.
- Despliegue: ruta estándar de PyTorch con `transformers>=5.17` y `trust_remote_code=True`; `flash-linear-attention` y `causal-conv1d` como extras opcionales para kernels fusionados de Gated DeltaNet en NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card solo indica que las mediciones se hicieron en CPU en float32 y en GPU de consumo con la ruta por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rein-r1-0.8B | 752 M | no disponible | Decisión tipada y guardarraíles | Apache-2.0 | Hugging Face |
| Rein-r1-4B | no disponible | no disponible | Decisión tipada y guardarraíles | no disponible | Hugging Face (jmc0/rein-r1-4b) |
| Qwen3.5-0.8B (base/chat) | ~0,8 B | no disponible | Generación de texto | no disponible | Hugging Face |

La comparación natural es con la versión mayor de la misma receta, Rein-r1-4B, y con el modelo de chat que Rein pilota. No se conocen en la información disponible otros modelos de decisión tipada directamente comparables.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto por sí mismo y requiere un modelo de chat externo para las respuestas.
- Requiere `trust_remote_code=True`: ejecuta código de decisión y control incluido en el repositorio, por lo que conviene revisarlo antes de usarlo.
- Idiomas limitados: la model card declara inglés, portugués y multilingüe, sin detalle de cobertura real por idioma.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones muy largas.
- Riesgo de calibración: las probabilidades son calibradas, pero los umbrales por defecto (0,85 para forzar herramienta, 0,05 para retenerla) pueden necesitar ajuste según el dominio.
- Dependencia de la calidad de la hoja de reglas: reglas ambiguas o mal redactadas degradan las decisiones.
- Los resultados end-to-end publicados corresponden a un checkpoint previo de la receta, no al checkpoint actual.
- Sin datos publicados de sesgos, alucinación o robustez adversarial; tratarlo como componente experimental en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5 puede tener condiciones propias que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmc0/rein-r1-0.8b
- Versión mayor de la receta: https://huggingface.co/jmc0/rein-r1-4b
- Código de entrenamiento, configs y suite de evaluación: https://github.com/jasielmacedo/rein
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Dataset de decisiones: https://huggingface.co/datasets/jmc0/rein-decisions
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
