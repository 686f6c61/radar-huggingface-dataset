# antony-pk/LFM3-1.7B-erpnext-sql-v1

## Resumen

LFM3-1.7B-erpnext-sql-v1 es un adaptador LoRA (entrenado con QLoRA de 4 bits) sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario antony-pk en Hugging Face. Su proposito es concreto y acotado: traducir preguntas en lenguaje natural a consultas SQL sobre el esquema de ERPNext desplegado sobre MariaDB. No es un modelo generalista, sino un ajuste fino orientado a una tarea de text-to-SQL en un dominio empresarial especifico.

El adaptador se entreno con 2700 filas de ejemplo, una longitud maxima de secuencia de 157 tokens, 338 pasos y una tasa de aprendizaje de 0.0002, con rango y alpha de LoRA de 16/16. El entrenamiento se realizo en una GTX 1650 de 4 GB, lo que da una idea del bajo coste computacional del proyecto. El resultado reportado por el autor es un incremento de la similitud media de 0.0244 (modelo base) a 0.2068 (modelo ajustado), aunque el exact match se mantiene en 0.0 en ambos casos.

Su relevancia es limitada pero ilustrativa: demuestra como un modelo pequeno de 1.7B parametros puede adaptarse a una tarea de dominio con recursos de consumo. No obstante, las metricas publicadas indican que el adaptador esta lejos de ser fiable para produccion, ya que no acierta ninguna consulta exacta y su similitud media es baja. Es un artefacto de investigacion o prototipo, no una solucion lista para desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre LiquidAI/LFM3-1.7B (arquitectura del modelo base: no disponible en la informacion proporcionada) |
| Parametros totales | Modelo base de 1.7B; parametros del adaptador: no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_seq_length de entrenamiento: 157 tokens) |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; cuantizaciones de inferencia: no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA aplicado sobre LiquidAI/LFM3-1.7B. La arquitectura subyacente del modelo base no se detalla en la informacion proporcionada; el autor solo indica que se entreno con QLoRA de 4 bits, lo que implica que los pesos del modelo base se mantuvieron congelados en precision de 4 bits mientras se entrenaban las matrices de bajo rango del adaptador. Los hiperparametros reportados son rango 16, alpha 16, tasa de aprendizaje 0.0002, 338 pasos y una longitud maxima de secuencia de 157 tokens.

El dataset de entrenamiento consta de 2700 filas orientadas a la generacion de SQL para ERPNext sobre MariaDB. No se especifica la composicion del dataset, el numero total de tokens ni si hubo etapas de RLHF o DPO. El prompt de sistema utilizado durante el entrenamiento instruye al modelo a actuar como asistente de base de datos de ERPNext, proporcionar consultas SQL precisas y responder de forma concisa sin informacion adicional. La perdida final de evaluacion reportada es de 0.2434.

## Capacidades

- Generacion de consultas SQL para el esquema de ERPNext sobre MariaDB a partir de preguntas en lenguaje natural.
- Respuesta concisa guiada por un prompt de sistema especifico de dominio.
- Adaptacion de bajo rango sobre un modelo base de 1.7B, lo que permite cargar el adaptador junto al modelo base con un coste adicional minimo de memoria.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado de asistentes internos de consulta para ERPNext: el adaptador puede integrarse en un chatbot que reciba preguntas de empleados sobre datos de ERPNext y devuelva SQL para revision humana, dado que su exact match es nulo y requiere validacion.
- Generacion de borradores de consultas SQL en herramientas de analitica: un analista puede usar la salida como punto de partida y corregirla, aprovechando el sesgo del adaptador hacia el esquema de ERPNext.
- Investigacion sobre text-to-SQL de dominio con recursos limitados: sirve como referencia de como un QLoRA de 4 bits sobre un modelo de 1.7B se comporta en una tarea vertical, util para comparar estrategias de ajuste.
- Educacion y formacion: permite mostrar a desarrolladores noveles como se estructura una consulta SQL sobre ERPNext a partir de una pregunta, siempre con supervision.
- Pruebas de integracion de pipelines PEFT: el adaptador es un ejemplo ligero para validar flujos de carga de adaptadores con la libreria peft y transformers antes de escalar a modelos mayores.
- Generacion de consultas de apoyo en tareas de migracion o auditoria de datos de ERPNext, donde el SQL propuesto se revisa y se ejecuta manualmente en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Exact match | 0.0 | 0.0 |
| Similitud media | 0.0244 | 0.2068 |
| Perdida de evaluacion final | no disponible | 0.2434 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador se entreno en una GTX 1650 de 4 GB con QLoRA de 4 bits, lo que indica que la inferencia con cuantizacion de 4 bits del modelo base de 1.7B cabe en GPUs de consumo con 4 GB o mas.
- VRAM estimada para inferencia: aproximadamente 1-2 GB con cuantizacion de 4 bits para el modelo base de 1.7B, mas el adaptador (el repositorio ocupa 0.1 GB); en precision de 16 bits se estima en torno a 3.5-4 GB. Estas cifras son estimaciones a partir del tamano del modelo, no datos publicados.
- GPU recomendadas: GTX 1650 (4 GB) como minimo segun el propio autor; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Opciones de despliegue: carga mediante peft y transformers; compatible con llama.cpp u Ollama solo si se fusiona el adaptador con el modelo base y se convierte a GGUF, lo que no se documenta en la informacion disponible. vLLM y TGI requeririan la fusion previa del adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-erpnext-sql-v1 | 1.7B (base) + adaptador LoRA | no disponible | Text-to-SQL para ERPNext | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | 1.7B | no disponible | Modelo base generalista | no disponible | Hugging Face |
| Alternativas text-to-SQL de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Exact match de 0.0 tanto en el modelo base como en el ajustado: el adaptador no produce ninguna consulta identica a la de referencia en la evaluacion reportada.
- Similitud media de 0.2068, lo que indica que las consultas generadas difieren sustancialmente de las esperadas; no es apto para ejecucion automatica sin revision humana.
- Entrenado con solo 2700 filas y una longitud maxima de 157 tokens, lo que limita la cobertura de esquemas y consultas complejas.
- El modelo esta especializado en el esquema de ERPNext sobre MariaDB; fuera de ese dominio su utilidad es dudosa.
- Licencia no especificada: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Idiomas soportados no documentados; se desconoce el comportamiento en castellano u otros idiomas distintos del usado en el entrenamiento.
- Riesgo de alucinacion de tablas, columnas o sintaxis SQL no existentes en el esquema real de ERPNext.
- El repositorio tiene 0 descargas y 0 likes, sin validacion externa de la comunidad.
- No se documentan sesgos conocidos, pero al ser un ajuste de dominio, hereda los del modelo base, que no se detallan.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/antony-pk/LFM3-1.7B-erpnext-sql-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Documentacion de PEFT: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de codigo o demo: no disponible en la informacion proporcionada
