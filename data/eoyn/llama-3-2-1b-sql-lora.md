# Eoyn/llama-3.2-1b-sql-lora

## Resumen

Eoyn/llama-3.2-1b-sql-lora es un adaptador LoRA (entrenado mediante QLoRA) sobre el modelo base meta-llama/Llama-3.2-1B, orientado a la generacion de consultas SQL a partir de un esquema de base de datos y una pregunta en lenguaje natural (text-to-SQL). Lo desarrolla el usuario Eoyn y se distribuye como repositorio PEFT con pesos de adaptador en formato safetensors, no como modelo autonomo.

El adaptador se ha entrenado con el dataset b-mc2/sql-create-context (licencia CC-BY 4.0, requiere atribucion), que empareja esquemas de tablas con preguntas y sus consultas SQL correspondientes. Al estar construido sobre un modelo de 1.000 millones de parametros, el objetivo practico es disponer de un generador de SQL ligero, desplegable en hardware modesto, para tareas de consulta estructurada en entornos donde no es viable un modelo de mayor tamano.

Su relevancia radica en la combinacion de bajo coste computacional (adaptador de ~0,1 GB sobre un modelo de 1B) y especializacion en una tarea concreta. No obstante, el repositorio no publica metricas de evaluacion ni detalles de hiperparametros, por lo que su calidad debe validarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA (PEFT) |
| Parametros totales | Modelo base: 1.000 millones (1B); el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el desglose exacto) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 1B soporta hasta 128K tokens, pero el adaptador no especifica su contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se entrena con QLoRA, pero no se documentan cuantizaciones de despliegue) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (pesos de adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre meta-llama/Llama-3.2-1B, un transformer decoder-only de 1.000 millones de parametros. El entrenamiento se realizo mediante QLoRA, es decir, cuantizacion del modelo base y entrenamiento de adaptadores LoRA de bajo rango, lo que reduce drasticamente los requisitos de memoria frente a un fine-tuning completo.

El dataset utilizado es b-mc2/sql-create-context, que proporciona pares de esquema de base de datos, pregunta en lenguaje natural y consulta SQL. El formato de prompt documentado consiste en el esquema y la pregunta seguidos de la completacion SQL. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto condicionada a un prompt que incluye un esquema de base de datos y una pregunta en lenguaje natural.
- Generacion de consultas SQL (text-to-SQL) como tarea principal para la que fue afinado.
- Capacidades heredadas del modelo base Llama 3.2 1B: generacion de texto general, razonamiento basico y comprension de instrucciones.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion disponible.

## Casos de uso

- Generacion de SQL en herramientas de analitica interna: el adaptador recibe el esquema de una tabla o conjunto de tablas y una pregunta del analista, y devuelve una consulta SQL candidata que el usuario revisa antes de ejecutar. Es adecuado por su bajo coste y porque el modelo base de 1B puede desplegarse en una GPU consumer.
- Asistentes de consulta para bases de datos de solo lectura: integrado en un chatbot interno que traduce preguntas en lenguaje natural a SELECT sobre vistas predefinidas, con validacion previa a la ejecucion.
- Prototipado rapido de pipelines text-to-SQL: sirve como punto de partida para equipos que quieren evaluar la viabilidad de un generador SQL ligero antes de invertir en modelos mayores.
- Educacion y formacion en SQL: el modelo puede proponer consultas a partir de enunciados y esquemas de ejemplo, utiles como apoyo en ejercicios practicos.
- Automatizacion de informes bajo demanda: dado un esquema de tablas de ventas o inventario, generar consultas de agregacion (SUM, COUNT, GROUP BY) a partir de peticiones en lenguaje natural.
- Generacion de consultas en entornos con recursos limitados: al tratarse de un adaptador sobre un modelo de 1B, puede ejecutarse en estaciones de trabajo con GPU de gama media, a diferencia de modelos text-to-SQL de mayor tamano.
- Base para fine-tuning adicional: el adaptador puede servir de inicializacion para ajustes posteriores sobre esquemas o dominios SQL especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Llama 3.2 1B en precision bf16 requiere aproximadamente 2-2,5 GB de VRAM para los pesos, mas memoria para el contexto y el adaptador LoRA (de tamano reducido, ~0,1 GB en el repositorio).
- GPU recomendadas: no especificadas. Por el tamano del modelo base, es viable en GPU consumer como RTX 3060, RTX 4060, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en GPU con 4 GB o mas de VRAM en bf16, y en configuraciones cuantizadas de menor memoria (no documentadas).
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base (gated) y el adaptador mediante la libreria peft. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eoyn/llama-3.2-1b-sql-lora | 1B (base) + adaptador LoRA | No disponible | Text-to-SQL (fine-tuning LoRA) | llama3.2 | Hugging Face (adaptador PEFT) |
| meta-llama/Llama-3.2-1B | 1B | Hasta 128K tokens (modelo base) | Generacion de texto general | llama3.2 | Hugging Face (gated) |
| Otros modelos text-to-SQL de 1B-7B | Variable | Variable | Text-to-SQL | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene unicamente pesos de adaptador LoRA, no un modelo autonomo; su carga exige acceso al modelo base meta-llama/Llama-3.2-1B (gated) y cumplimiento de su licencia.
- No se han publicado metricas de evaluacion (exact match, execution accuracy u otras), por lo que no hay evidencia cuantitativa de su calidad en text-to-SQL.
- Riesgo de alucinacion en la generacion de SQL: el modelo puede producir columnas, tablas o sintaxis inexistentes; la model card advierte explicitamente de revisar el SQL generado antes de ejecutarlo.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto o idioma: no documentadas; los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de redistribucion que deben revisarse; el dataset b-mc2/sql-create-context es CC-BY 4.0 y requiere atribucion.
- Caveat para produccion: al tratarse de un adaptador sin evaluacion publicada, no se recomienda su uso en produccion sin una validacion previa sobre el dominio SQL concreto y con mecanismos de revision o ejecucion en modo de solo lectura.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Eoyn/llama-3.2-1b-sql-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Dataset de entrenamiento: https://huggingface.co/datasets/b-mc2/sql-create-context
- Libreria PEFT: https://huggingface.co/docs/peft/index
