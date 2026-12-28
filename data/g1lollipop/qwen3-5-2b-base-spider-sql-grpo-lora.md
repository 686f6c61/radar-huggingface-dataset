# G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA

## Resumen

Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA es un conjunto de cinco adaptadores LoRA (uno por semilla de entrenamiento, de rango 8) publicados por el usuario G1lollipop sobre el modelo base Qwen/Qwen3.5-2B-Base (revision `b1485b2fa6dfa1287294f269f5fb618e03d52d7c`). El objetivo es text-to-SQL sobre bases de datos SQLite del dataset Spider: el modelo recibe el esquema de las tablas y una pregunta en ingles, invoca una herramienta `execute_sql` para ejecutar consultas de solo lectura, observa el resultado real y termina con una respuesta breve. La ultima consulta ejecutada es la respuesta evaluada.

El entrenamiento combina SFT (supervised fine-tuning) sobre consultas de Spider seguido de GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo cuyo reward es el resultado de la consulta sobre la base de datos real. Es un artefacto de investigacion del proyecto LLM-Post-Training-Lab, con una conclusión relevante y matizada: en Spider dev (1.034 preguntas), los adaptadores GRPO resolvieron un 51,0% de media frente al 53,5% del control con mas SFT, una diferencia de -2,6 puntos porcentuales (IC 95%: -5,8 a +0,7) que el autor califica de inconclusa y que no demuestra superioridad del RL frente a mas supervisado.

Su interes practico radica en que documenta de forma transparente una comparación controlada entre GRPO y SFT masivo en una tarea con verificador exacto (la ejecución de SQL), un escenario frecuente para quien evalua tecnicas de RL en agentes tool-use. No es un modelo listo para produccion generalista, sino un adaptador experimental de bajo coste (unos 0,2 GB de repo LoRA, ~4 GB de VRAM en bfloat16 junto con el base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 8 sobre transformer decoder de Qwen3.5-2B-Base |
| Parametros totales | No disponible (el adaptador LoRA ocupa ~0,2 GB; los parametros del base no se detallan en la informacion) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | No disponible (el script de ejemplo fija 512 tokens maximos de generacion por pregunta, no la ventana de contexto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); cinco adaptadores: semilla 201 en la raiz y semillas 202-205 en `seed-202` a `seed-205` |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 8 (biblioteca PEFT) acoplado a Qwen3.5-2B-Base, un transformer decoder de 2B de parametros. El flujo de entrenamiento tiene dos fases: primero SFT sobre consultas SQL de Spider con el prompt, formato de esquema y salida de herramienta documentados; despues GRPO, donde la recompensa es el resultado obtenido al ejecutar la consulta sobre la base de datos SQLite real. Se entrenaron cinco adaptadores, uno por semilla (201 a 205), lo que permite estimar varianza entre ejecuciones.

El protocolo incluye un control con mas SFT, publicado aparte como G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA. Los resultados muestran que todos los adaptadores GRPO puntuaron por debajo de su control y que GRPO consumio aproximadamente cinco veces mas tiempo de GPU. Frente al base sin entrenar con 3 ejemplos en el prompt, los adaptadores GRPO mejoran 10,3 puntos (IC 95%: +6,3 a +14,4); y 6,1 puntos frente a Qwen3.5-2B oficial sin modo de razonamiento y con 3 ejemplos (IC 95%: +2,0 a +10,2). El propio autor advierte de que esto refleja la mejora del entrenamiento frente a solo prompting con ejemplos, no un beneficio especifico del RL, ya que el control supera ambas cifras.

Detalle tecnico del bucle de inferencia: el modelo puede invocar `execute_sql` hasta 3 veces (una por respuesta), la consulta debe ser un unico SELECT de solo lectura y se cierra con una respuesta corta sin llamada. El prompt del sistema y el parser de `<tool_call>` se incluyen en la model card.

## Capacidades

- Generacion de consultas SQL (SELECT, UNION, JOIN, subconsultas, funciones de agregacion) sobre SQLite a partir de esquemas en sintaxis `CREATE TABLE` con claves primarias y externas.
- Tool calling / function calling mediante la herramienta `execute_sql` con bucle de hasta 3 llamadas por pregunta.
- Razonamiento multi-paso basado en observacion de errores: si la consulta falla o el resultado no responde la pregunta, el modelo puede reintentar con una mejor consulta.
- Comprension de preguntas en ingles sobre bases de datos con esquemas de complejidad variable (dominio Spider).
- Capacidades multilingues no disponibles: solo ingles.
- Vision, audio y modo de razonamiento explicito: no disponibles segun la informacion.
- Deteccion por parte del autor de que, en este dominio, es necesario respetar el formato exacto de prompt y herramienta usados en entrenamiento.

## Casos de uso

- Evaluacion experimental de tecnicas de RL para agentes tool-use: replicar el protocolo GRPO vs SFT con verificador exacto (ejecucion de SQL sobre base real) para comparar pareto de coste/rendimiento, usando los cinco adaptadores como medida de varianza entre semillas.
- Investigacion sobre data leakage y diseño de recompensas en text-to-SQL: el modo de recompensa "resultado de la consulta sobre la base real" sirve como referencia reproducible para estudiar señal de recompensa densa frente a sparse, con el control SFT incluido.
- Prototipado de agentes SQL en la educacion: con solo ~4 GB de VRAM en bfloat16, el adaptador junto con el base se puede desplegar en un portatil de gama media con GPU consumer para introspeccion de flujos tool-use y trazado de consultas intermedias.
- Componente de un benchmark interno de bases de datos tipo Spider: el adaptador sirve como baseline especializado de 2B parametros para comparar contra soluciones comerciales o modelos mayores, siempre con el caveat de que esta evaluado solo en Spider dev.
- Analisis de robustez de agentes de consulta: al emplear el parser de tool_call exacto documentado en la model card con 3 llamadas maximas, se puede estudiar como degrada el rendimiento con esquemas reales mas grandes o ante preguntas ambiguas.
- Validacion de datos sinteticos de SQL con ejecucion: como el reward esta definido por la ejecucion, se puede usar el adaptador para arrancar/bootstrap de pipeline de generacion y filtrado de consultas correctas sobre otros esquemas, siempre verificando antes la transferencia fuera de Spider con una muestra manual.

## Benchmarks y rendimiento

Datos de la model card sobre Spider dev (1.034 preguntas), exact match por ejecucion de la ultima consulta:

| Modelo | Spider dev | Diferencia vs base | IC 95% | Comentario |
|---|---|---|---|---|
| Adaptadores GRPO (media de 5 semillas) | 51,0% | +10,3 pp sobre base con 3 ejemplos | +6,3 a +14,4 | Todos las semillas por debajo del control SFT |
| Control con mas SFT | 53,5% | - | - | Publicado aparte |
| Diferencia GRPO vs control | -2,6 pp | - | -5,8 a +0,7 | El autor la califica de inconclusa |
| Qwen3.5-2B oficial sin razonamiento + 3 ejemplos | 44,9% (impl. de 6,1 pp por debajo de GRPO) | - | +2,0 a +10,2 a favor de GRPO | Solo prompting con ejemplos |

Nota: el dato de la fila "Qwen3.5-2B oficial" se deriva aritmeticamente del margen "+6,1 puntos" declarado en la model card; no se da cifra absoluta explicita. No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB de GPU en `bfloat16` con el base y un adaptador bajo el script de ejemplo (max 512 tokens nuevos por pregunta, hasta 3 llamadas).
- GPU recomendadas: no se especifican; por consumo de memoria, cabe en GPU consumer con 8 GB o mas (RTX 3060/4060, RTX 4070, RTX 4090) para inferencia de una sola peticion; para el control de coste del entrenamiento GRPO el autor reporta ~5x el tiempo de GPU del SFT, sin cifras absolutas.
- Opciones de despliegue: `transformers` + `peft` (version de referencia en la model card: torch 2.11.0, transformers 5.27.1, peft 0.22.0). No hay informacion de soporte oficial en vLLM, TGI, llama.cpp u Ollama; dado que es un adaptador LoRA con tool calling en formato propio, el camino documentado es el bucle Python del README.
- Latencia y throughput: no disponibles. El unico dato temporal es que GRPO requirio aproximadamente 5 veces mas tiempo de GPU que el control SFT durante el entrenamiento, no inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA (este) | LoRA rango 8 sobre Qwen3.5-2B-Base | No disponible | 51,0% (media 5 semillas) | CC-BY-SA 4.0 | Hugging Face, adaptador PEFT |
| Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA (control del autor) | LoRA sobre mismo base | No disponible | 53,5% | CC-BY-SA 4.0 (impl.) | Hugging Face, adaptador PEFT |
| Qwen/Qwen3.5-2B-Base (base sin adaptar, 3 ejemplos en prompt) | 2B | No disponible | ~44,9% (derivado) | No disponible | Hugging Face, pesos completos |
| Qwen3.5-2B oficial sin razonamiento, 3 ejemplos en prompt | 2B | No disponible | ~44,9% (derivado) | No disponible | Hugging Face |

Nota metodologica: no se han aportado resultados de otros modelos comparables (por ejemplo de la categoria text-to-SQL de 2B) en la informacion disponible; los valores derivados se han senalado como tales.

## Limitaciones y advertencias

- No es un modelo generalista: los resultados validados corresponden unicamente a Spider dev con un prompt, esquema y herramienta concretos; el autor lo advierte expresamente.
- GRPO no supera al SFT en esta tarea: todos los adaptadores por debajo del control y el intervalo de confianza no excluye el cero; el resultado debe leerse como "inconcluso", no como igualdad ni como ventaja del RL.
- Consumo de computo: el entrenamiento GRPO costo ~5x el tiempo de GPU del control sin mejora, un caveat de coste relevante si se plantea replicar.
- Dependencia de formato: el parser `<tool_call>`, el texto del sistema y hasta 3 llamadas deben respetarse exactamente; fuera de ese contrato de actuacion no hay garantias.
- Solo sustenta preguntas en ingles y bases SQLite; no hay informacion sobre otros dialectos (PostgreSQL, MySQL) ni idiomas.
- Riesgo de alucinacion y de consultas invalidas: la model card indica que el control y los adaptadores se evaluan por la ejecucion real de la base; sin el verificador de ejecucion, la calidad no esta garantizada.
- Licencia CC-BY-SA 4.0: es una licencia share-alike; el uso comercial de adaptadores derivados obliga a mantener la misma licencia y la atribucion, y la licencia del modelo base debe revisarse aparte (no esta en la informacion).
- El repositorio tiene 0 descargas y 0 likes y fue subido el mismo dia de la consulta: es de esperar que no haya revision comunitaria ni soporte.
- Al ser adaptadores LoRA se deben aplicar sobre el base (nunca sobre otro adaptador), lo que duplica la gestion de artefactos en produccion.

## Enlaces

- [Hugging Face: G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA](https://huggingface.co/G1lollipop/Qwen3.5-2B-Base-Spider-SQL-GRPO-LoRA)
- [Modelo base: Qwen/Qwen3.5-2B-Base](https://huggingface.co/Qwen/Qwen3.5-2B-Base)
- [Control SFT: G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA](https://huggingface.co/G1lollipop/Qwen3.5-2B-Base-Spider-SQL-SFT-LoRA)
- [LLM-Post-Training-Lab (repositorio del autor)](https://github.com/G1lollipop/LLM-Post-Training-Lab)
- [Dataset xlangai/spider](https://huggingface.co/datasets/xlangai/spider)
