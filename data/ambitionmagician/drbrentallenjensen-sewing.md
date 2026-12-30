# ambitionmagician/drbrentallenjensen-sewing

## Resumen

drbrentallenjensen-sewing es un modelo especializado de generacion de texto, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un ajuste fino por LoRA de Qwen/Qwen2.5-1.5B-Instruct, distribuido en formato GGUF y orientado exclusivamente a costura y confeccion historica: construccion de prendas, patronaje, ajuste, costura a mano y a maquina, zurcido domestico y terminologia de la epoca.

El modelo se entrena sobre tres libros de dominio publico verificados, con un total de 155.207 palabras de literatura textil historica. Su propuesta no es la de un asistente generalista más, sino la de un especialista de nicho que responde en el lenguaje de las costureras que escribieron esos manuales y de forma más concisa que su modelo base: en el conjunto de evaluacion, la longitud media de respuesta paso de unos 598 caracteres a unos 171.

Es relevante ahora porque representa un patron creciente de modelos pequenos (1.544 millones de parametros), ligeros en recursos y enfocados a un corpus documental concreto, publicados bajo licencia Apache-2.0 y ejecutables en local con Ollama. El repositorio ocupa 1,0 GB y acumula 482 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (herencia de Qwen2.5-1.5B-Instruct), ajuste fino LoRA (q/v, r=8, alpha=16) |
| Parametros totales | 1.543.714.304 (1,54 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repo distribuye GGUF; no se detallan los niveles de cuantizacion) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 1,0 GB |
| Pipeline | text-generation (conversacional) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54 mil millones de parametros, sobre el que se aplico un ajuste fino mediante LoRA con rango 8 y alpha 16 sobre las proyecciones q y v. El entrenamiento consistio en 175 pasos de actualizacion sobre 155.207 palabras extraidas de tres libros de costura y confeccion de dominio publico verificados.

El diseno de la evaluacion es destacable: antes de iniciar el entrenamiento se reservo el ultimo 15 % de cada libro fuente, de modo que las 50 preguntas del examen sellado no podian estar presentes en los datos de entrenamiento. El autor afirma que la fuga de datos es cero y verificada. No se indica en la informacion disponible el uso de RLHF o DPO, ni la composicion detallada del dataset mas alla de los tres libros y el numero de palabras.

## Capacidades

- Generacion de texto conversacional en ingles sobre costura y confeccion historica.
- Respuesta a preguntas sobre construccion de prendas, entretelas, costuras y dobladillos (facings y seams).
- Patronaje y ajuste: corte, trazado y adaptacion de patrones a medidas.
- Tecnicas de costura a mano y practicas tempranas de costura a maquina.
- Zurcido y reparacion domestica de ropa.
- Terminologia historica de la costura y la confeccion.
- Respuestas notablemente mas directas y concisas que las del modelo base.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio.
- No se documenta capacidades multilingues: el modelo se declara solo en ingles.

## Casos de uso

- Asistencia en taller de confeccion historica: consultas sobre entretelas, costuras y dobladillos tal como se describian en los manuales de la epoca, con la terminologia original.
- Reconstruccion de prendas de epoca: el modelo puede responder preguntas sobre corte y ajuste a partir de la tradicion recogida en los tres libros, util para vestuario teatral o reconstruccion historica.
- Contenido editorial y divulgacion: generacion de fichas, glosarios y explicaciones sobre terminologia historica de la aguja y el patronaje.
- Zurcido y repairs domesticos: orientacion paso a paso sobre reparacion de prendas, con el enfoque practico de los manuales antiguos.
- Educacion textil: apoyo a estudiantes de confeccion que quieren comparar tecnicas contemporaneas con las historicas.
- Ejecucion local en equipos modestos: al ser un modelo de 1,54 mil millones de parametros en GGUF, se puede integrar en un flujo de Ollama o llama.cpp para consultas rapidas sin conexion.
- Archivado y recuperacion documental: el modelo actua como interfaz conversacional sobre el corpus de tres libros, lo que facilita explorar el contenido sin leer los volumenes completos.

## Benchmarks y rendimiento

El autor publica resultados de un examen sellado de 50 preguntas con retencion del 15 % final de cada libro fuente.

| Metrica | Modelo base | Ajustado |
|---|---|---|
| F1 medio (examen sellado, 50 preguntas) | 0,129 | 0,270 |
| F1 en la categoria de cantidades | 0,156 | 0,411 |
| Comparacion cara a cara | 9 victorias / 1 empatia o derrota y 7 empates (34 a favor del ajustado de 50) | — |

El ajuste gano 34 de 50 comparaciones frente a su propio modelo base, con 9 derrotas y 7 empates, y mejoro en todas las categorias evaluadas. La longitud media de respuesta paso de unos 598 a unos 171 caracteres. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1 y 3 GB segun el nivel de cuantizacion GGUF, dado el tamano de 1,54 mil millones de parametros. No se especifican las cuantizaciones disponibles.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas de VRAM deberia poder ejecutarlo con cuantizaciones de 4 bits o inferiores.
- GPU recomendadas: no se indica ninguna en la informacion disponible. Para uso en produccion se recomienda una GPU con al menos 8 GB, aunque el modelo esta pensado para ejecucion local.
- Opciones de despliegue: Ollama (el autor publica el comando `ollama run ambitionmagician/drbrentallenjensen-sewing`); tambien llama.cpp y cualquier runtime compatible con GGUF. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles. El repositorio ocupa 1,0 GB, lo que sugiere un unico fichero de pesos cuantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-sewing | 1,54 MM | No disponible | Costura y confeccion historica | Apache-2.0 | Hugging Face y Ollama |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 MM | No disponible | Uso general, conversacional | Apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork | No disponible | No disponible | Carpinteria historica | No disponible | Hugging Face (misma linea) |
| drbrentallenjensen-metalwork | No disponible | No disponible | Metalurgia historica | No disponible | Hugging Face (misma linea) |

La comparacion natural es con su propio modelo base: mismo tamano y misma licencia, pero el ajuste especializado reduce el F1 y el estilo de respuesta al dominio de la costura. Los modelos hermanos de la linea Deep Archives (woodwork, metalwork, chocolate, candy, old-recipes, chocolate-granite) comparten enfoque de nicho y corpus de dominio publico, aunque no se dispone de sus parametros ni contexto en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan. Los libros fuente son anglosajones y de epoca, lo que puede sesgar terminologia y practicas hacia la tradicion britanica y estadounidense del siglo XIX y principios del XX.
- Riesgo de alucinacion: no se cuantifica. Como en cualquier ajuste fino de 1,54 mil millones de parametros, puede inventar procedimientos o terminos cuando la pregunta queda fuera del corpus.
- Seguridad historica: el autor advierte de que los libros contienen practicas de tintes, mordientes y quimica de eliminacion de manchas (bencina, cloruro de cal, trementina, amoniaco) que pueden ser toxicas. El modelo las repite como registro historico, no como consejo actual.
- Limitacion de idioma: el modelo solo declara soporte de ingles. No hay indicacion de capacidades en castellano.
- Limitacion de contexto: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe asumir la responsabilidad sobre el contenido historico que reproduzca.
- Caveats para produccion: el modelo esta ajustado a un corpus pequeno (155.207 palabras) y sus resultados de F1 absoluto (0,270) son moderados; no debe usarse como fuente autoritativa de practicas de costura modernas.
- El examen de evaluacion es de construccion propia, con 50 preguntas; no equivale a una evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-sewing
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Ejecucion en Ollama: `ollama run ambitionmagician/drbrentallenjensen-sewing`
- Modelos de la linea Deep Archives (mismo autor): drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite
