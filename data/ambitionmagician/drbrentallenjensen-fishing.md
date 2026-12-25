# ambitionmagician/drbrentallenjensen-fishing

## Resumen

drbrentallenjensen-fishing es un modelo de lenguaje especializado en pesca y angling (especialmente mosca), derivado mediante fine-tuning de SmolLM2-1.7B de HuggingFaceTB. Lo publica el usuario ambitionmagician bajo la linea "Deep Archives" de Radical Blueprinting Research, atribuida a Dr. Brent Allen Jensen. Resuelve un nicho concreto: responder preguntas sobre conocimiento historico practico de pesca extraido de clasicos de dominio publico (The Complete Angler, Salmónia, libros de Henshall, catalogos de moscas de Marbury, etc.).

El modelo tiene 1.711.376.384 parametros (1,7B) en formato GGUF, con un repo de 1,1 GB, y se distribuye con licencia Apache 2.0. Su relevancia es limitada pero ilustrativa: es un ejemplo de fine-tuning de nicho sobre un modelo pequeno, con un protocolo de evaluacion propio ("sealed exam" de 50 preguntas), y el autor afirma que es el primer modelo publicado sobre este tema. Carece de contexto extendido declarado, de soporte multilingue declarado (solo se etiqueta `en`) y de capacidades de tool calling o agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de SmolLM2-1.7B; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 1.711.376.384 (aproximadamente 1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato GGUF; no se detallan variantes concretas en la informacion disponible) |
| Idiomas soportados | Ingles (`en` segun tags y metadatos; el campo `language` de la model card declara `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 1,1 GB |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B |
| Libreria | gguf |
| Pipeline | text-generation |
| Descargas / likes | 113 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de SmolLM2-1.7B, un transformer denso de 1,7B de parametros desarrollado por HuggingFaceTB. La model card no detalla hiperparametros de entrenamiento (learning rate, epocas, LoRA/full fine-tuning), ni la composicion exacta en tokens del dataset, ni si se aplico RLHF o DPO. Lo que si se documenta es el proceso de datos: un pack de entrenamiento de 911 pares pregunta-respuesta de train y 166 de validacion, minado con el pipeline "QA Miner" del autor y sometido a una auditoria de fuga ("leakage audit") contra un examen sellado de 50 preguntas, con cero solapamiento declarado.

Las fuentes son clasicos de dominio publico de Project Gutenberg y archive.org: The Complete Angler de Izaak Walton (1653), Salmónia de Humphry Davy (1828), Fishing and Shooting Sketches de Grover Cleveland (1906), Favorite Fish and Fishing (1908) y Bass, Pike, Perch, and Others (1903) de James A. Henshall, Fishing with Floating Flies (1913) de Samuel G. Camp, Fly Fishing in Wonderland (1910) de Klahowya y Favorite Flies and Their Histories (1892) de Mary Orvis Marbury.

El entrenamiento se realizo en un formato simple de instruccion/respuesta, no de chat: se debe prompear como `Instruction: <pregunta>` seguido de `Response:`. El checkpoint publicado es ckpt-250, seleccionado sobre ckpt-275 porque, aunque este puntuaba algo menos, cumplia la regla de "ningun libro por debajo del base".

## Capacidades

- Generacion de texto en ingles con conocimiento especializado en pesca y angling: tecnicas de pesca con mosca, historia de la pesca, catalogo de moscas, especies de agua dulce (bass, pike, perch), etc.
- Responder en formato instruccion/respuesta sobre el corpus de dominio publico cargado.
- Capacidad de generacion general heredada del base SmolLM2-1.7B (no reforzada por el fine-tuning).
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso explicito.
- No se declara capacidad multilingue; solo se etiqueta ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento ("thinking mode").

## Casos de uso

- Asistente de referencia historica para pescadores: consultar tecnicas, aparejos y especies tal como se describian en los clasicos del siglo XIX y principios del XX (Walton, Henshall, Camp), util para investigacion historica o recreacion de metodos antiguos.
- Chatbot de nicho para una web o comunidad de pesca con mosca en ingles: responde preguntas sobre catalogos de moscas de Marbury o sobre el Salmónia de Davy, con base en textos de dominio publico, sin riesgo de licencia por derechos de autor del material fuente.
- Herramienta educativa de historia de la pesca: para profesores o divulgadores que quieran demostrar como evoluciono el conocimiento piscicola entre 1653 y 1913, formulando preguntas directas sobre fuentes historicas concretas.
- Motor de "Q&A sobre archivo" en una biblioteca digital: el corpus son obras de dominio publico de Project Gutenberg; el modelo permite preguntas directas sobre esas obras sin montar un RAG ni un indice vectorial complejo.
- Demostracion de fine-tuning de nicho sobre modelos pequenos: util como caso de estudio metodologico (pack de instruccion/respuesta, leakage audit, examen sellado) para investigadores que quieran replicar el enfoque.
- Generacion de guiones o fichas para un podcast o newsletter historica sobre pesca: genera textos en ingles con terminologia y referencias de epoca.
- Pruebas de despliegue local con GGUF en entornos modestos: por su tamano (1,7B) y formato GGUF puede servir como banco de pruebas de infraestructura (llama.cpp, Ollama) antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Unico benchmark documentado: examen sellado de 50 preguntas reservadas, metrica token-set F1, con protocolo propio del autor.

| Modelo | Token-set F1 (examen sellado) |
|---|---|
| SmolLM2-1.7B (base) | 0,2602 |
| ckpt-250 (modelo publicado) | 0,3262 |
| ckpt-275 (no publicado) | 0,3183 |

Umbral exigido por el autor: base + 0,05 (0,3102), con la regla adicional de que ninguna obra fuente puntuase por debajo del base. ckpt-250 cumple ambos criterios; ckpt-275 incumple la regla "ningun libro por debajo del base".

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se detalla cuantizacion concreta; con 1,7B de parametros en GGUF, las variantes Q4/Q5 rondan tipicamente 1-1,3 GB de peso y las Q8 en torno a 1,8 GB (estimacion no confirmada por datos del repo).
- GPU recomendadas: cualquiera con 4 GB o mas de VRAM para cuantizaciones bajas; no se hace recomendacion especifica en la informacion disponible.
- Cabe en GPU consumer: si, previsiblemente en GTX/RTX con 4 GB o mas, y en ejecucion CPU por el formato GGUF; no hay pruebas publicadas en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama por ser GGUF; vLLM y TGI no estan declarados; los tags incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento en dominio | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-fishing | 1,7B | No disponible | Apache 2.0 | 0,3262 F1 en examen sellado propio (vs 0,2602 base) | GGUF en HF |
| SmolLM2-1.7B (base) | 1,7B | No disponible | Apache 2.0 | 0,2602 F1 en el mismo examen | HF |
| Otros modelos de pesca o angling | No disponible | No disponible | No disponible | No disponible | No disponible |

Longitud de contexto de los modelos comparados no detallada en la informacion disponible. El autor no menciona alternativas especificas del mismo nicho; afirma no haber encontrado otro modelo publicado sobre el tema.

## Limitaciones y advertencias

- Modelo de nicho extremadamente estrecho: fuera de preguntas sobre pesca historica en ingles su utilidad es la del base SmolLM2-1.7B, sin refuerzo alguno.
- Riesgo de alucinacion: es un modelo de 1,7B con 911 pares de entrenamiento; puede inventar citas, tecnicas o nombres de moscas no presentes en las fuentes, especialmente si se le pregunta por pesca moderna o contemporanea no cubierta en el corpus.
- Tono y conocimiento historicistas: las fuentes van de 1653 a 1913; las practicas descritas pueden ser obsoletas, y el modelo puede reproducir terminologia, actitudes y recomendaciones de epoca.
- Idiomas: solo ingles; no hay garantia de respuestas correctas en castellano.
- Contexto: longitud no disponible; no asumir ventanas largas ni tareas de documento extenso.
- Formato de prompt obligatorio: formato instruccion/respuesta, no chat; usarlo con plantillas de chat puede degradar la calidad.
- Licencia: pesos Apache 2.0 (siguiendo el base), lo que permite uso comercial, pero la compilacion, el pack de entrenamiento y el propio entrenamiento se atribuyen en copyright a Dr. Brent Allen Jensen / Radical Blueprinting Research; conviene verificar terminos si se redistribuye.
- Entrenamiento y benchmarks autoinformados: el examen sellado, la auditoria de fuga y la regla del bar se documentan solo en la model card del autor, sin evaluacion independiente.
- Trazabilidad del autor: el modelo se publica desde la cuenta `ambitionmagician` y atribuye la obra a "Dr. Brent Allen Jensen — Radical Blueprinting Research"; no hay verificacion externa en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-fishing
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Fuentes de dominio publico: Project Gutenberg (https://www.gutenberg.org) y archive.org (https://archive.org)
- Papers, blogs, demos o repos adicionales: no disponibles en la informacion proporcionada.
