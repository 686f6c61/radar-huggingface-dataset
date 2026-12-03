# ambitionmagician/drbrentallenjensen-woodwork

## Resumen

drbrentallenjensen-woodwork es un ajuste fino (fine-tune) de tipo LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a "Dr. Brent Allen Jensen". El modelo se presenta como un especialista en carpinteria historica y ebanisteria, entrenado sobre tres libros de dominio publico de artesania de la madera que suman unas 168.000 palabras. Se distribuye unicamente en formato GGUF y esta pensado para ejecutarse localmente con Ollama.

El objetivo declarado es responder preguntas sobre ensambles de epoca, uso de herramientas manuales, seleccion de maderas y practica de taller en el lenguaje de los artesanos originales. La model card afirma que el ajuste reduce la longitud media de respuesta de unos 690 a unos 106 caracteres, lo que sugiere un estilo mas directo y conciso que el del modelo base. El autor publica ademas un conjunto de evaluacion "sellado" de 50 preguntas, con una mejora de precision de 0,176 a 0,271.

La relevancia practica es limitada: se trata de un modelo de nicho, de 1.500 millones de parametros, con licencia Apache 2.0 y un unico idioma (ingles). Es util como ejemplo de ajuste fino de bajo coste sobre un modelo pequeno para un dominio muy concreto, pero no compite en capacidades generales con modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); la model card menciona "Granite 3.1 1B class (MoE)", dato que contradice el modelo base declarado |
| Parametros totales | 1.543.714.304 (segun safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo es GGUF, pero no se detallan los niveles Q4, Q5, Q8, etc.) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); no se publican safetensors del ajuste |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parametros. Sobre esa base se aplica un ajuste fino con LoRA limitado a las proyecciones q y v, con rango 8 y alpha 16, dejando el router congelado. La model card describe el entrenamiento como 263 actualizaciones sobre 168.000 palabras procedentes de tres libros de carpinteria de dominio publico verificados, presumiblemente extraidos de Project Gutenberg segun las etiquetas del repositorio.

Existe una inconsistencia tecnica notable: la model card describe la base como "Granite 3.1 1B class (MoE)", mientras que el campo base_model del repositorio apunta a Qwen2.5-1.5B-Instruct, un modelo denso. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones de decodificacion o atencion. La evaluacion se realizo sobre un conjunto "sellado" reservando el 15% final de cada libro antes del entrenamiento, con el objetivo de evitar fuga de datos.

## Capacidades

- Generacion de texto en ingles sobre tematica de carpinteria, ebanisteria y artesania historica de la madera.
- Respuestas concisas y directas, segun la model card, con una reduccion de longitud media de aproximadamente 690 a 106 caracteres.
- Razonamiento basico y respuesta a preguntas factuales dentro del dominio de entrenamiento.
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.
- Capacidad general fuera del dominio reducida respecto al modelo base, al ser un ajuste especializado.

## Casos de uso

- Asistente de consulta para aficionados a la carpinteria tradicional: el modelo responde preguntas sobre ensambles de epoca y herramientas manuales usando el vocabulario de los textos originales, adecuado para un chatbot local en ingles.
- Herramienta de consulta en talleres de restauracion: permite resolver dudas sobre seleccion de maderas y metodos de trabajo historicos sin conexion a internet, gracias a su despliegue en GGUF.
- Generacion de contenido divulgativo: redactar fichas o articulos breves sobre tecnicas de ebanisteria historica a partir de conocimiento de dominio publico.
- Prototipo educativo: servir como ejemplo de ajuste fino LoRA de bajo coste sobre un modelo de 1.500 millones de parametros para un corpus pequeno y especializado.
- Base para experimentos de destilacion de estilo: el comportamiento conciso documentado lo hace util para estudiar como un corpus de estilo antiguo modifica la verbosidad del modelo base.
- Despliegue en hardware modesto: al ser un GGUF de 1 GB, puede ejecutarse en portatiles sin GPU dedicada mediante Ollama, lo que lo hace adecuado para demos y entornos con recursos limitados.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la evaluacion interna del autor sobre 50 preguntas retenidas, no de benchmarks estandar.

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| Precision en examen sellado (50 preguntas) | 0,176 | 0,271 |
| Comparaciones directas ganadas (de 50) | 11 (inferido) | 39 |
| Precision en categoria "cantidades" | 0,143 | 0,306 |
| Longitud media de respuesta (caracteres) | ~690 | ~106 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para el archivo GGUF publicado; entre 1 y 2 GB en funcion de la cuantizacion concreta (no detallada).
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Despliegue recomendado: Ollama, segun el comando indicado en la model card (`ollama run ambitionmagician/drbrentallenjensen-woodwork`).
- Compatible con llama.cpp y otros runners que acepten GGUF; tambien puede servirse mediante vLLM o TGI si se convierte a safetensors, aunque no se proporcionan esos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| drbrentallenjensen-woodwork | 1,5 B | no disponible | Apache 2.0 | GGUF | Especializado en carpinteria historica, solo ingles |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base generalista, multilingue, mas verboso |
| drbrentallenjensen-chocolate / candy / old-recipes | no disponible | no disponible | Apache 2.0 (presumible) | GGUF | Mismos metodos y autor, dominios distintos |

No se dispone de datos de rendimiento comparables en benchmarks estandar para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Inconsistencia documental: la model card cita una base "Granite 3.1 1B class (MoE)" mientras que el repositorio declara Qwen2.5-1.5B-Instruct; conviene verificar la procedencia real de los pesos antes de usarlo en produccion.
- Entrenado exclusivamente en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Corpus de entrenamiento muy pequeno (168.000 palabras de tres libros), lo que limita la cobertura y aumenta el riesgo de respuestas incompletas o desactualizadas respecto a la practica moderna.
- Riesgo de alucinacion en preguntas fuera del dominio o que requieran conocimiento posterior a las fuentes historicas.
- Posibles sesgos derivados del sesgo historico de los textos originales (terminologia, practicas y perspectivas de epoca).
- Capacidad general reducida respecto al modelo base por el ajuste especializado.
- No se documentan niveles de cuantizacion ni contexto maximo verificado para este ajuste.
- La licencia Apache 2.0 permite uso comercial, pero la calidad y la trazabilidad de los datos de entrenamiento no estan auditadas de forma independiente.
- El nombre del autor y la linea de investigacion no son verificables a partir de la informacion proporcionada; tratar las afirmaciones de la model card con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelos de la misma linea (segun la model card): drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes (en el mismo espacio de nombres ambitionmagician)
- Project Gutenberg (fuente probable de los textos de dominio publico): https://www.gutenberg.org
- Ollama: https://ollama.com
