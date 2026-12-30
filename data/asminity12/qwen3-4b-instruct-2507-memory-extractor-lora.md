# asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA

## Resumen

Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA es un adaptador LoRA (PEFT) publicado por el usuario asminity12 que convierte el checkpoint base Qwen3-4B-Instruct-2507 en un extractor estructurado de hechos para sistemas de memoria conversacional de largo plazo. Recibe un mensaje de chat junto con el nombre del hablante y una marca temporal ISO 8601, y devuelve un JSON con tres campos: `should_store`, `entities` y `facts`, donde cada hecho incluye una cita literal del mensaje original (evidence span) y metadatos como polaridad, fechas y tipo de memoria.

El adaptador esta pensado como una pieza concreta dentro de un pipeline de memoria: la aplicacion se encarga de la validacion de esquema, la comprobacion de evidencia, la resolucion de entidades, la reconciliacion de conflictos y el almacenamiento. Su relevancia radica en que ofrece una alternativa autoalojada y ligera (unos 132 MB de adaptador sobre un modelo de 4B) a usar APIs propietarias para la extraccion de recuerdos, con soporte declarado de ingles y hinglish (code-switching hindi-ingles).

El autor reporta 70,03% de triple F1 en un conjunto held-out de 300 mensajes frente al 21,43% de su linea base con gpt-4.1-mini, con un 100% de respuestas validas segun esquema y un 100% de evidencia literal. No obstante, el propio autor advierte de que 285 de esos 300 mensajes son sinteticos y de que el rendimiento en conversaciones reales no esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer causal Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B en el modelo base; adaptador de ~132 MB en safetensors (rango LoRA 16, alpha 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenado con QLoRA 4-bit NF4; el adaptador puede cargarse sobre el base en BF16/FP16 o cuantizado (GGUF/AWQ no confirmado en la model card) |
| Idiomas soportados | Ingles (en) e hinglish / hindi-ingles (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PeftModel) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 aplicado sobre las capas de proyeccion de atencion y MLP del checkpoint base Qwen3-4B-Instruct-2507 (revision fijada `cdbee75f17c01a7cc42f958dc650907174af0554`). El entrenamiento se realizo con supervised fine-tuning con mascara completion-only sobre cuantizacion 4-bit NF4 (QLoRA), con learning rate `1e-4`, batch size 1 y 8 pasos de acumulacion de gradiente. El checkpoint publicado se selecciono por perdida minima de validacion.

El conjunto de datos consta de 1.090 mensajes de entrenamiento, 200 de validacion (para seleccion de checkpoint) y 300 held-out para evaluacion. Combina mensajes etiquetados de una suite de evaluacion de memoria en grafo con ejemplos curados y generados por reglas. Los escenarios de origen se asignaron a un unico split para evitar fugas de datos, y aproximadamente un cuarto del material es de origen sintetico. La salida esperada es un objeto JSON estricto con decision de almacenamiento (`should_store`), lista de entidades y lista de hechos con evidencia literal, polaridad, fechas y tipo de memoria.

## Capacidades

- Extraccion de hechos duraderos a partir de un mensaje de chat: preferencias, datos de perfil, proyectos en curso, eventos y planes efimeros.
- Generacion de JSON estructurado con decision de almacenamiento (`should_store`), entidades y hechos relacionados.
- Cada hecho incluye una cita literal (verbatim evidence span) del mensaje original, verificable de forma programatica.
- Metadatos por hecho: polaridad, fechas y tipo de memoria.
- Capacidad de descarte: cuando el mensaje no contiene informacion retenible, devuelve `{"should_store":false,"entities":[],"facts":[]}`.
- Soporte de ingles y hinglish (code-switching hindi-ingles).
- Inferencia sin muestreo (`do_sample=False`), pensada para salidas deterministas.
- No es un modelo conversacional general: la model card lo presenta como un paso de extraccion, no como generador de respuestas.

## Casos de uso

- Asistentes personales con memoria a largo plazo: el adaptador procesa cada turno del usuario y convierte preferencias, datos de perfil y proyectos en registros estructurados que el backend persiste; la evidencia literal permite auditar que el hecho procede realmente del mensaje.
- Sistemas de memoria en grafo: la salida `entities` y `facts` encaja directamente con una base de conocimiento de tipo grafo, donde la aplicacion hace resolucion de entidades y reconciliacion de conflictos antes de escribir.
- Agenda y gestion de planes efimeros: el campo `occurred_at` y los metadatos de fecha permiten extraer eventos y planes a corto plazo (por ejemplo, "el martes voy al dentista") y derivarlos a un modulo de recordatorios.
- Atencion al cliente con historial persistente: en conversaciones multi-turno, el adaptador separa lo que debe recordarse entre sesiones de lo que es ruido conversacional (`should_store=false`), reduciendo el coste de almacenamiento.
- Extraccion de perfil en productos B2C con usuarios bilingues: el soporte de hinglish cubre mercados indios donde los usuarios alternan hindi e ingles en el mismo mensaje, caso que muchos extractores entrenados solo en ingles fallan.
- Investigacion sobre sistemas de memoria y evaluacion de pipelines: al ser un adaptador con test de bias y metricas publicadas (triple F1, verbatim evidence rate, schema validity), es util como referencia reproducible frente a soluciones propietarias.
- Procesamiento por lotes de historiales de chat: el modelo es lo bastante pequeno (4B + 132 MB de adaptador) para ejecutarse en GPUs de consumo y extraer hechos de archivos historicos de conversaciones.

## Benchmarks y rendimiento

Evaluacion held-out reportada por el autor (300 mensajes, salida con JSON Schema estricto, matching de triple subject-relation-object-polarity):

| Metrica | Memory Extractor LoRA | GPT-4.1 mini |
|---|---:|---:|
| Ejemplos | 300 | 300 |
| Errores de peticion | 0 | 1 |
| Respuestas validas segun esquema | 100,00% | 99,67% |
| Precision de decision de almacenamiento | 98,67% | 98,00% |
| Tasa de conjunto de hechos cualificados exacto | 72,33% | 32,00% |
| Precision de triple | 70,03% | 19,88% |
| Recall de triple | 70,03% | 23,23% |
| Triple F1 | 70,03% | 21,43% |
| Recall de hechos cualificados | 68,69% | 16,16% |
| Tasa de evidencia literal | 100,00% | 98,85% |
| Tiempo medio de peticion | 16.567 ms | 2.175 ms |

Nota: el conjunto held-out incluye 285 mensajes sinteticos. Los tiempos de peticion incluyen la sobrecarga de cada endpoint. La precision en conversaciones recogidas de forma independiente no esta verificada.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16 el modelo base de 4B requiere aproximadamente 8-9 GB de VRAM; en cuantizacion 4-bit (NF4 o GGUF Q4) el total ronda 3-4 GB, mas el adaptador de 132 MB.
- GPU recomendadas: A100/H100 para evaluacion por lotes y multiples instancias; en un solo GPU, RTX 4090, RTX 3090 o A10G son suficientes con holgura.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit cabe en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060, RTX 3070); en BF16 conviene 12 GB o mas.
- Opciones de despliegue: transformers + peft (el quickstart oficial usa `transformers>=4.56`, `peft>=0.21.2` y `accelerate`); vLLM y TGI si se fusionan los pesos del adaptador con el base o si el servidor soporta LoRA; llama.cpp/Ollama solo si se fusiona y se convierte a GGUF.
- Latencia y throughput: el autor reporta 16.567 ms de tiempo medio de peticion en su setup de evaluacion, aproximadamente 7,6 veces mas lento que la linea base gpt-4.1-mini (2.175 ms). No se publica throughput en tokens por segundo.
- Recomendacion de integracion: el autor sugiere usar decodificacion restringida por JSON Schema y validar la evidencia literal en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Triple F1 (reportado) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA | 4B (base) + adaptador ~132 MB | No disponible | 70,03% | Apache 2.0 | Hugging Face |
| gpt-4.1-mini (linea base del autor, via API) | No disponible (propietario) | No disponible | 21,43% | Propietaria | API |
| Otros extractores de memoria abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la informacion disponible otras alternativas abiertas comparables con metricas equivalentes; la unica comparacion publicada es contra la linea base propietaria del propio autor.

## Limitaciones y advertencias

- La evaluacion se realizo sobre un held-out con 285 de 300 mensajes sinteticos; el rendimiento en conversaciones reales recogidas de forma independiente no esta verificado.
- Sesgos conocidos: la model card no documenta analisis de sesgos; el dataset de entrenamiento combina datos de una suite de memoria en grafo con ejemplos curados y generados por reglas, lo que puede sesgar hacia los patrones de esos escenarios.
- Riesgo de alucinacion: mitigado parcialmente por la evidencia literal (100% en evaluacion), pero el autor recomienda verificar programaticamente que la evidencia aparece en el mensaje de entrada.
- Limitaciones de idioma: solo se declaran ingles y hinglish; el comportamiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto: no disponible; el adaptador hereda la ventana del modelo base, pero no se especifica en la model card el limite efectivo recomendado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe respetarse la licencia del modelo base (Qwen3-4B-Instruct-2507, tambien Apache 2.0 segun la informacion disponible).
- Caveat de produccion: latencia media de 16,6 segundos por peticion en el setup evaluado, muy superior a la linea base propietaria; usar decodificacion restringida por esquema y validar la evidencia antes de almacenar.
- El modelo no realiza validacion de esquema, resolucion de entidades, reconciliacion de conflictos ni persistencia: toda esa responsabilidad recae en la aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Licencia Apache 2.0: https://huggingface.co/asminity12/Qwen3-4B-Instruct-2507-Memory-Extractor-LoRA/blob/main/LICENSE
