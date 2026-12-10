# antony-pk/Llama-3.2-1B-Instruct-erpnext-sql-v1

## Resumen

Llama-3.2-1B-Instruct-erpnext-sql-v1 es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario antony-pk en Hugging Face. Su proposito concreto es traducir preguntas en lenguaje natural a consultas SQL sobre el esquema de ERPNext, un ERP open source que almacena sus datos en MariaDB. No es un modelo completo, sino un conjunto de pesos PEFT que debe cargarse junto al modelo base para funcionar.

El adaptador se entrena con un conjunto de 2700 filas y una longitud maxima de secuencia de 167 tokens, con 338 pasos de entrenamiento, learning rate 0.0002 y rango/alpha de LoRA de 16/16. El autor reporta una mejora notable en la metrica de exact match, que pasa de 0.1667 en el modelo base a 1.0 en el modelo ajustado, y una similitud media de 0.9468 a 1.0, sobre el conjunto de evaluacion del propio autor.

La relevancia de esta ficha es acotada: se trata de un experimento de ajuste fino muy especifico de dominio, entrenado en una GTX 1650 de 4 GB, con un dataset pequeno y sin publicacion de detalles sobre composicion del dataset, licencia ni evaluacion independiente. Resulta util como ejemplo de pipeline QLoRA aplicado a text-to-SQL sobre ERPNext, pero no como modelo de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | 1B en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max_seq_length de 167 tokens) |
| Tipos de cuantizacion | el adaptador se entreno con QLoRA de 4 bits; no se detallan cuantizaciones publicadas del adaptador |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es Llama 3.2 1B Instruct, un transformer decoder-only de Meta con 1.000 millones de parametros. Sobre el se aplica un adaptador LoRA de rango 16 y alpha 16, entrenado con QLoRA de 4 bits, lo que permite ajustar el modelo en una GPU consumer de 4 GB (GTX 1650). El entrenamiento se realizo con 2700 filas, 338 pasos, learning rate 0.0002 y una longitud maxima de secuencia de 167 tokens; la loss de evaluacion final reportada es 0.22714905440807343.

El autor no detalla la composicion del dataset, el origen de las consultas SQL ni el proceso de filtrado. Tampoco se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales. La innovacion tecnica destacable es la propia viabilidad del ajuste en hardware muy limitado mediante QLoRA, y el uso de un system prompt especifico para el asistente de base de datos ERPNext.

## Capacidades

- Traduccion de preguntas en lenguaje natural a consultas SQL sobre el esquema de ERPNext (MariaDB).
- Generacion de SQL condicionada por un system prompt de asistente de base de datos ERPNext.
- Ajuste de dominio sobre un modelo instruct pequeno (1B), orientado a respuestas concisas sin informacion adicional.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues especificas; el modelo base Llama 3.2 soporta varios idiomas, pero el adaptador no declara idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente interno de consultas a ERPNext: un empleado formula una pregunta en lenguaje natural sobre clientes, pedidos o facturas y el modelo genera la consulta SQL correspondiente para ejecutarla contra MariaDB.
- Generacion de informes ad hoc: a partir de una pregunta de negocio, el adaptador produce el SELECT necesario para extraer los datos y alimentar un panel o una hoja de calculo.
- Prototipado de interfaces text-to-SQL en herramientas de BI: el adaptador sirve como capa de traduccion en un prototipo de chatbot analitico sobre ERPNext, dado su bajo coste de inferencia.
- Formacion y demostraciones de QLoRA: el repositorio documenta un pipeline completo de ajuste en 4 GB de VRAM, util como ejemplo didactico para equipos que quieran replicar el flujo con sus propios esquemas.
- Automatizacion de tareas repetitivas de extraccion de datos: consultas recurrentes sobre el ERP pueden pregenerarse y validarse antes de ejecutarse, reduciendo el trabajo manual de los analistas.
- Base para ajustes de dominio posteriores: el adaptador puede servir como punto de partida para afinar sobre otros esquemas de ERP o variantes de ERPNext con mas datos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, sobre su propio conjunto de evaluacion:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0.1667 | 1.0 |
| Similitud media | 0.9468 | 1.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. Los valores anteriores corresponden a la evaluacion interna del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se entreno en una GTX 1650 de 4 GB con QLoRA de 4 bits; la inferencia del modelo base de 1B en 4 bits cabe holgadamente en GPUs consumer de 4-6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para cuantizacion de 4 bits; para precision completa (fp16) se recomiendan 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como GTX 1650, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria peft (transformers + peft); para servirlo en produccion se puede fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-Instruct-erpnext-sql-v1 | 1B (adaptador LoRA) | no disponible | Text-to-SQL especifico de ERPNext | no disponible | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1B | no disponible en la informacion | Modelo instruct generalista | Llama 3.2 Community License | Hugging Face |
| Adaptadores text-to-SQL genericos sobre Llama | variable | variable | Text-to-SQL generico | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada. La comparativa se limita a categoria, tamano y enfoque.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en el esquema de ERPNext; su rendimiento fuera de ese dominio no esta evaluado.
- El conjunto de entrenamiento es pequeno (2700 filas) y de un unico autor; el exact match de 1.0 en evaluacion interna sugiere posible sobreajuste y no garantiza generalizacion.
- No se detalla la composicion del dataset, por lo que se desconoce la cobertura de tablas, joins y casos complejos de ERPNext.
- Riesgo de alucinacion en nombres de tablas o columnas no vistas durante el entrenamiento.
- No se declara licencia del adaptador; el uso comercial queda condicionado a la licencia del modelo base Llama 3.2 y a la ausencia de terminos adicionales del autor.
- No se declaran idiomas soportados; el adaptador se entreno presumiblemente en ingles por el system prompt.
- El modelo base de 1B tiene capacidad limitada de razonamiento; consultas SQL complejas con multiples joins o subconsultas pueden fallar.
- No hay evaluacion independiente ni resultados en benchmarks estandar de text-to-SQL (Spider, BIRD).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antony-pk/Llama-3.2-1B-Instruct-erpnext-sql-v1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- ERPNext (repositorio oficial): https://github.com/frappe/erpnext
- Documentacion de PEFT: https://huggingface.co/docs/peft
