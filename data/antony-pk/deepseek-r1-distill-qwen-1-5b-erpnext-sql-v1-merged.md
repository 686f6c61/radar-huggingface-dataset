# antony-pk/DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1-merged

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1-merged es un ajuste fino (fine-tuning) del modelo destilado deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario antony-pk. El objetivo concreto del ajuste es la traduccion de lenguaje natural a SQL sobre el esquema de ERPNext, un sistema ERP de codigo abierto que almacena sus datos en MariaDB. El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 1.777.088.000 parametros y se ha entrenado mediante QLoRA de 4 bits sobre una GPU de consumo GTX 1650 con solo 4 GB de VRAM.

El ajuste se ha realizado sobre 2.700 filas de entrenamiento con una longitud maxima de secuencia de 156 tokens, 338 pasos y una tasa de aprendizaje de 0,0002, con rango y alpha de LoRA de 16. Los pesos resultantes se han fusionado (merged) con el modelo base, de modo que el repositorio contiene un checkpoint completo listo para cargar con transformers, no un adaptador separado. El resultado reportado por el autor es un salto en exact match de 0,0 a 0,4667 y en similitud media de 0,1186 a 0,6923 respecto al modelo base.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste muy especifico de dominio, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin datos de idiomas. Es util como referencia de hasta donde llega un fine-tuning ligero de un modelo de 1.5B en una tarea text-to-SQL vertical, pero no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con QLoRA y fusionado |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_seq_length de 156; el modelo base Qwen2 soporta contexto mayor, pero el autor no lo declara) |
| Tipos de cuantizacion | no disponible en el repositorio (los pesos se publican en safetensors sin cuantizar; el entrenamiento uso QLoRA de 4 bits) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 3,6 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Metodo de ajuste | QLoRA 4 bits, LoRA r=16, alpha=16, pesos fusionados |
| Datos de entrenamiento | 2.700 filas, max_seq_length 156, 338 pasos, lr 0,0002, eval loss final 0,5915 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint destilado de DeepSeek-R1: un transformer decoder-only con atencion causal estandar, sin mezcla de expertos. Sobre esa base se aplico un ajuste supervisado con QLoRA de 4 bits, es decir, se congelaron los pesos originales y se entrenaron adaptadores de bajo rango (r=16, alpha=16) sobre una GPU GTX 1650 de 4 GB. Posteriormente los adaptadores se fusionaron en los pesos base, por lo que el repositorio contiene un unico checkpoint denso de 1.777.088.000 parametros en safetensors.

El dataset de entrenamiento consta de 2.700 filas de pares pregunta en lenguaje natural y consulta SQL sobre ERPNext, con un limite de 156 tokens por secuencia. El entrenamiento duro 338 pasos con tasa de aprendizaje 0,0002 y alcanzo una perdida de evaluacion final de 0,5914872288703918. Se uso un system prompt fijo orientado a respuestas SQL concisas. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; tampoco se detalla la composicion exacta de las consultas ni el esquema de ERPNext cubierto.

## Capacidades

- Generacion de SQL para el esquema de ERPNext (MariaDB) a partir de preguntas en lenguaje natural.
- Respuesta concisa guiada por el system prompt de entrenamiento, sin explicaciones adicionales salvo que se soliciten.
- Razonamiento derivado del modelo destilado de DeepSeek-R1, que puede manifestarse mediante etiquetas think en la salida.
- Generacion de texto general (capacidad heredada del modelo base, no evaluada por el autor).
- Soporte de tool calling: no disponible de forma nativa ni documentada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo presumiblemente en ingles, pero el autor no lo declara.
- Capacidades especiales: ninguna adicional (sin vision ni audio).

## Casos de uso

- Asistente interno de consultas ERPNext: el modelo traduce preguntas de empleados ("cuantas facturas vencidas hay este mes") a SQL ejecutable sobre MariaDB, reduciendo la dependencia de analistas para consultas recurrentes.
- Generacion de informes ad hoc: un analista formula la pregunta en lenguaje natural y el modelo devuelve la consulta que alimenta un panel o exportacion, gracias al ajuste especifico sobre el esquema de ERPNext.
- Prototipado rapido de interfaces text-to-SQL: al ser un checkpoint fusionado de 1.5B, se puede desplegar en una GPU de consumo para validar flujos de consulta antes de invertir en modelos mayores.
- Educacion y formacion interna: sirve como ejemplo didactico de como un QLoRA de 4 bits sobre hardware modesto mejora una tarea vertical concreta (exact match de 0,0 a 0,4667).
- Filtrado y preprocesado de consultas: el modelo puede generar candidatos de SQL que luego se validan con un parser o un motor de reglas antes de ejecutarse en produccion.
- Integracion en pipelines de soporte: como paso previo a un agente mayor, el modelo propone la consulta y un sistema externo decide si ejecutarla, limitando el riesgo de SQL incorrecto.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, comparando el modelo base con el ajustado:

| Metrica | Base | Fine-tuned |
|---|---|---|
| Exact match | 0,0 | 0,4667 |
| Similitud media | 0,1186 | 0,6923 |
| Perdida de evaluacion final | no disponible | 0,5914872288703918 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 4-6 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque el autor no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: cualquier GPU con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4090, A100, H100). El propio autor entreno en una GTX 1650 de 4 GB, lo que indica que la inferencia cabe en hardware de gama baja.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de VRAM para fp16; con cuantizacion, en 2-4 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference segun los tags, y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se ofrecen en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (antony-pk) | 1,777B | no disponible (entrenado a 156 tokens) | Text-to-SQL ERPNext | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,777B | no disponible en esta ficha | Razonamiento general destilado | licencia del modelo base (consultar en su repositorio) | Hugging Face, ampliamente usado |
| Qwen2-1.5B (base arquitectura) | ~1,5B | 32.768 tokens en la familia Qwen2 | Lenguaje general | Apache 2.0 en la familia Qwen2 | Hugging Face |

La comparacion con alternativas especializadas en text-to-SQL (por ejemplo, modelos ajustados sobre Spider o BIRD) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Exact match de 0,4667: mas de la mitad de las consultas generadas no coinciden exactamente con la referencia, por lo que no es apto para ejecucion directa sin validacion.
- Entrenado con secuencias de solo 156 tokens: consultas o esquemas largos pueden quedar truncados o degradar la calidad.
- Dataset de 2.700 filas: cobertura limitada del esquema ERPNext; es probable que falle en tablas o relaciones no representadas.
- Sin licencia declarada: no se puede asumir uso comercial; hay que verificar la licencia del modelo base y del repositorio antes de produccion.
- Sin idiomas declarados: el comportamiento en castellano no esta garantizado.
- Riesgo de alucinacion de tablas y columnas inexistentes en el esquema real de ERPNext.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente.
- El modelo base destilado de Razonamiento puede emitir etiquetas think que hay que gestionar en el parseo de la salida.
- No se publican pesos cuantizados ni versiones GGUF, lo que limita el despliegue en entornos sin transformers.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antony-pk/DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1-merged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Paper de DeepSeek-R1: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible
- Repositorio de codigo: no disponible
