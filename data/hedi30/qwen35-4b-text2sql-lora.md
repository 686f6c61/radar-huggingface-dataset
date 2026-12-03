# hedi30/qwen35-4b-text2sql-lora

## Resumen

El repositorio `hedi30/qwen35-4b-text2sql-lora` contiene un adaptador LoRA de rango 16 para el modelo base Qwen/Qwen3.5-4B, especializado en la tarea de traduccion de lenguaje natural a SQL (text-to-SQL). Lo desarrolla el usuario hedi30 y se ha entrenado mediante QLoRA sobre el conjunto de datos Spider, un benchmark de referencia para la generacion de consultas SQL a partir de enunciados en ingles sobre esquemas de bases de datos relacionales.

El adaptador no es un modelo autonomo: requiere cargar el modelo base Qwen3.5-4B y aplicar los pesos LoRA para funcionar. Su relevancia practica reside en que mejora la exactitud de ejecucion en Spider dev del 67,9 % (modelo base) al 76,5 %, un incremento de casi nueve puntos porcentuales con un coste de almacenamiento minimo (el repositorio ocupa 0,1 GB). Esto lo convierte en una opcion atractiva para integrar text-to-SQL en aplicaciones de analitica conversacional sin necesidad de desplegar un modelo de mayor tamano.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el modelo base Qwen3.5-4B debe verificarse por separado. El adaptador esta publicado en formato safetensors compatible con la libreria PEFT y se distribuye con un script de demostracion en un repositorio de GitHub asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | QLoRA durante entrenamiento; cuantizacion de inferencia no especificada |
| Idiomas soportados | No disponibles (dataset Spider en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA (Low-Rank Adaptation) con rango 16, aplicada sobre el modelo base Qwen3.5-4B. El entrenamiento se realizo con QLoRA, lo que implica que el modelo base se cuantizo (presumiblemente a 4 bits) durante el ajuste fino para reducir los requisitos de memoria, mientras que los pesos del adaptador se entrenaron en precision superior. El unico dato de entrenamiento declarado es el conjunto Spider, un corpus estandar de text-to-SQL con pares enunciado-consulta y esquemas de bases de datos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla que modulos del transformer (attention, MLP) reciben las matrices LoRA, ni los hiperparametros de entrenamiento (learning rate, epochs, batch size). La innovacion principal es la propia especializacion: un adaptador de bajo rango que mejora sustancialmente la exactitud de ejecucion en Spider dev respecto al modelo base.

## Capacidades

- Generacion de consultas SQL a partir de enunciados en lenguaje natural sobre esquemas relacionales (tarea text-to-SQL).
- Especializado en el dominio y formato del dataset Spider (consultas SQL sobre bases de datos con multiples tablas y relaciones).
- Capacidad de ejecucion correcta de la consulta generada, medida mediante exactitud de ejecucion (execution accuracy).
- Al estar basado en Qwen3.5-4B, hereda las capacidades generales del modelo base (generacion de texto, razonamiento, codigo), aunque el adaptador esta optimizado para text-to-SQL.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el dataset de entrenamiento es en ingles.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Analitica conversacional: un usuario formula una pregunta en lenguaje natural sobre una base de datos y el adaptador genera la consulta SQL correspondiente, que se ejecuta contra el motor relacional para devolver resultados. Es adecuado porque su exactitud de ejecucion en Spider dev (76,5 %) supera claramente al modelo base.
- Asistentes de BI (business intelligence): integracion en herramientas de dashboards donde el analista escribe "muestrame las ventas por region del ultimo trimestre" y el modelo produce el SQL subyacente, reduciendo la dependencia de conocimiento SQL por parte del usuario.
- Generacion de consultas en pipelines de datos: el adaptador puede formar parte de un pipeline que traduzca especificaciones de negocio a consultas SQL para procesos ETL, aprovechando que el modelo base de 4B es ligero y desplegable en infraestructura modesta.
- Educacion y formacion en SQL: el modelo puede generar consultas de referencia a partir de enunciados, sirviendo como herramienta de aprendizaje o de comparacion en entornos docentes.
- Prototipado rapido de interfaces de consulta: gracias al bajo coste del adaptador (0,1 GB) y a la licencia Apache 2.0, equipos de desarrollo pueden incorporar text-to-SQL en prototipos sin entrenar desde cero.
- Automatizacion de informes: generacion automatica de consultas SQL a partir de plantillas de preguntas recurrentes en sistemas de reporting, con el modelo base y el adaptador ejecutandose en una GPU de gama media.
- Evaluacion y benchmarking interno: el adaptador sirve como referencia para comparar estrategias de fine-tuning (LoRA vs. full fine-tuning) en tareas de text-to-SQL dentro de un equipo de investigacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Adaptador | Modelo base |
|---|---|---|---|
| Spider dev | Exactitud de ejecucion | 76,5 % | 67,9 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo base de 4B, los requisitos son los del modelo base Qwen3.5-4B (tipicamente entre 8 y 16 GB en funcion de la cuantizacion).
- GPU recomendadas: no especificadas en la informacion disponible. Por el tamano del modelo base, es previsible que funcione en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de datacenter (A100, H100) con margen amplio.
- Cabe en GPU consumer: probablemente si, al tratarse de un modelo base de 4B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la libreria declarada es PEFT; el adaptador puede cargarse con transformers + peft. No se especifican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hedi30/qwen35-4b-text2sql-lora | Adaptador sobre 4B | No disponible | 76,5 % (Spider dev) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | 67,9 % (Spider dev) | No disponible | Hugging Face |
| Alternativas text-to-SQL de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base Qwen3.5-4B para funcionar, por lo que los requisitos de hardware y las limitaciones del modelo base aplican en su totalidad.
- Entrenado exclusivamente sobre Spider, un dataset en ingles y con esquemas especificos; el rendimiento puede degradarse en dominios, dialectos SQL o idiomas distintos.
- La exactitud de ejecucion del 76,5 % implica que aproximadamente una de cada cuatro consultas generadas no se ejecuta correctamente; en produccion es necesario validar o revisar las consultas antes de ejecutarlas.
- Riesgo de alucinacion: el modelo puede generar referencias a tablas o columnas inexistentes en el esquema proporcionado.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de Spider.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base; debe verificarse la licencia de Qwen/Qwen3.5-4B para uso comercial.
- No se especifican los idiomas soportados; el dataset de entrenamiento es en ingles, por lo que el soporte multilingue no esta garantizado.
- No hay informacion sobre latencia, throughput ni requisitos de memoria especificos del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/hedi30/qwen35-4b-text2sql-lora
- Repositorio de codigo: https://github.com/hedi30/text2sql
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset Spider: no disponible enlace directo en la informacion proporcionada.
