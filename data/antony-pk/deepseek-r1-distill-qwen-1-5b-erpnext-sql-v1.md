# antony-pk/DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1 es un adaptador LoRA (QLoRA de 4 bits) publicado por el usuario antony-pk sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. Su proposito concreto es traducir preguntas en lenguaje natural a consultas SQL compatibles con ERPNext, que internamente utiliza MariaDB. No se trata por tanto de un modelo generalista nuevo, sino de un ajuste fino orientado a una tarea vertical de text-to-SQL dentro del ecosistema ERPNext.

El adaptador se entreno sobre 2.700 filas con una longitud maxima de secuencia de 156 tokens, 338 pasos y un learning rate de 0,0002, empleando LoRA con rango y alpha de 16. El autor reporta una mejora sustancial frente al modelo base en su conjunto de evaluacion: exact match pasa de 0,0 a 0,4667 y la similitud media de 0,1186 a 0,6923. El entrenamiento se realizo en una GTX 1650 de 4 GB, lo que demuestra que el ajuste es viable en hardware de consumo.

Es relevante ahora porque ejemplifica una tendencia practica: adaptar modelos pequenos (1.500 millones de parametros) y abiertos a dominios muy especificos mediante LoRA, reduciendo costes de despliegue. No obstante, el repositorio tiene 0 descargas y 0 likes, carece de licencia declarada y no publica informacion sobre idiomas ni sobre el pipeline, por lo que debe tratarse como un experimento preliminar y no como un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen de 1.5B); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 1.500 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max_seq_length de 156 tokens |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponibles (el prompt de sistema y la tarea estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre DeepSeek-R1-Distill-Qwen-1.5B, un modelo destilado de la familia R1 sobre la arquitectura Qwen de 1.500 millones de parametros. El ajuste se realizo con QLoRA de 4 bits (cuantizacion del modelo base durante el entrenamiento) y LoRA con rango 16 y alpha 16. El conjunto de entrenamiento consta de 2.700 filas, con una longitud maxima de secuencia de 156 tokens, 338 pasos de optimizacion y learning rate de 0,0002. La perdida final de evaluacion reportada es 0,5914872288703918.

El entrenamiento se ejecuto en una GTX 1650 con 4 GB de VRAM, lo que confirma que el procedimiento es reproducible en hardware de gama baja. El autor define un prompt de sistema fijo en ingles ("You are a helpful ERPNext database assistant...") que instruye al modelo a devolver respuestas concisas sin informacion adicional. No se documentan detalles sobre composicion del dataset, tecnicas de RLHF/DPO, ni innovaciones en decodificacion. El modelo base incorpora las etiquetas think propias de la familia R1, pero la model card no indica si el adaptador las conserva o las suprime en la salida SQL.

## Capacidades

- Generacion de consultas SQL para ERPNext sobre MariaDB a partir de preguntas en lenguaje natural.
- Respuestas concisas guiadas por el prompt de sistema de entrenamiento, sin explicaciones adicionales salvo peticion explicita.
- Razonamiento derivado del modelo base R1-Distill-Qwen, potencialmente util para descomponer preguntas complejas antes de emitir SQL.
- Capacidad multilingue heredada del modelo base, aunque no verificada ni documentada para este adaptador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.
- No se documenta modo thinking explicito ni comportamiento especifico de las etiquetas think en la salida.

## Casos de uso

- Asistente de consultas internas en ERPNext: un empleado escribe "cuantos pedidos de venta se cerraron el mes pasado" y el adaptador genera la consulta SQL correspondiente contra MariaDB, reduciendo la dependencia de analistas.
- Generacion de informes ad hoc: integrado en un panel interno que traduce preguntas de negocio a SQL para alimentar dashboards, gracias a que el modelo esta especializado en el esquema de ERPNext.
- Formacion de usuarios: un entorno de pruebas que muestra la consulta SQL generada junto a la pregunta, ayudando a usuarios no tecnicos a entender como se consulta la base de datos.
- Automatizacion de tareas de soporte: un bot que recibe peticiones de datos de clientes o pedidos y devuelve la consulta necesaria para que un sistema posterior la ejecute.
- Prototipado rapido en equipos pequenos: al requerir solo 4 GB de VRAM para el ajuste y ser un adaptador ligero, permite iterar sobre esquemas y dominios concretos sin infraestructura dedicada.
- Investigacion en text-to-SQL de dominio especifico: sirve como referencia de como un modelo de 1.5B con LoRA puede mejorar el exact match en un esquema cerrado, util para comparar estrategias de ajuste.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, sobre su propio conjunto de evaluacion:

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0,0 | 0,4667 |
| Similitud media | 0,1186 | 0,6923 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Spider, BIRD) en la informacion disponible. Las cifras anteriores proceden del conjunto de evaluacion del autor y no son directamente comparables con otros trabajos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.5B en precision completa requiere aproximadamente 3 GB; en 8 bits unos 1,5-2 GB; en 4 bits alrededor de 1 GB, mas el overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizacion de 4 bits; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, incluida la GTX 1650 de 4 GB empleada en el entrenamiento, aunque con margen limitado.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga junto al modelo base con la libreria transformers y peft; para servir en produccion pueden usarse vLLM o TGI fusionando el adaptador, o llama.cpp/Ollama si se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1 | 1,5B + LoRA | no disponible | Text-to-SQL ERPNext | no disponible | Hugging Face, 0 descargas |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,5B | no disponible en la informacion | Razonamiento general | licencia del modelo base (no verificada aqui) | Hugging Face |
| Alternativas genericas de text-to-SQL de 1-2B | no disponible | no disponible | Text-to-SQL general | variable | no disponible |

No se dispone de datos de benchmarks comparables con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Licencia no declarada: no puede asumirse uso comercial; es necesario contactar con el autor o verificar la licencia del modelo base.
- Evaluacion limitada: las metricas provienen de un unico conjunto del autor, sin benchmark estandar ni validacion cruzada.
- Exact match de 0,4667: aproximadamente la mitad de las consultas generadas no coinciden exactamente con la referencia, lo que exige validacion antes de ejecutar SQL en produccion.
- Longitud de secuencia de entrenamiento de solo 156 tokens: preguntas o esquemas largos pueden degradar el rendimiento.
- Riesgo de alucinacion de tablas y columnas: el modelo puede inventar nombres de campos de ERPNext no presentes en el esquema real.
- Idiomas no documentados: el prompt de sistema esta en ingles y no se verifica el comportamiento en castellano.
- Sin informacion sobre sesgos, seguridad ni filtrado de contenido.
- Al ser un adaptador LoRA, requiere cargar el modelo base, lo que anade dependencia y complejidad de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antony-pk/DeepSeek-R1-Distill-Qwen-1.5B-erpnext-sql-v1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de ERPNext: https://docs.erpnext.com
