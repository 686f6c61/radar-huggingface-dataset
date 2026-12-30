# ambitionmagician/drbrentallenjensen-detective

## Resumen

drbrentallenjensen-detective es un ajuste fino (fine-tune) de LiquidAI/LFM2-2.6B publicado por Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research, distribuido en formato GGUF y orientado a la generacion de texto sobre novela policiaca clasica de dominio publico. No es un asistente generalista: es un especialista entrenado sobre nueve libros concretos de detectives, con un total de 1.104.564 palabras, entre ellos *Criminal Investigation* de Hans Gross (1906), *A Study in Scarlet* de Arthur Conan Doyle y *The Innocence of Father Brown* de G. K. Chesterton.

El modelo resuelve un problema acotado: responder preguntas especificas sobre esos nueve textos (que hizo un personaje, que procedimiento siguio Thorndyke, como se encadeno una deduccion) extrayendo la respuesta del propio texto. Su razon de ser relevante ahora es la combinacion de tamano y despliegue: con 2.569.272.320 parametros en un repositorio de 1,6 GB, cabe en un portatil y se ejecuta en local mediante Ollama o llama.cpp sin GPU dedicada.

El formato de inferencia es de completado puro, no de chat: la plantilla entrenada es `Instruction: {pregunta}` seguida de `Response:`. La arquitectura subyacente es la del modelo base LFM2 de LiquidAI, sobre cuyo detalle interno la informacion disponible no precisa mas alla de la existencia de capas de atencion con proyecciones q/v ajustadas mediante LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM2-2.6B; el ajuste aplica LoRA r8, alpha 16, sobre proyecciones q/v de las capas de atencion) |
| Parametros totales | 2.569.272.320 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima usada en entrenamiento: 512 tokens) |
| Tipos de cuantizacion | GGUF; cuantizaciones concretas publicadas: no disponible (entrenamiento realizado en NF4 de 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2-2.6B y se ajusta mediante LoRA (rango 8, alpha 16) aplicado a las proyecciones q y v de las capas de atencion. La receta completa: 600 pasos (1,91 epocas), batch efectivo de 8, tasa de aprendizaje 1,5e-4 con decaimiento coseno hasta 1,5e-5, warmup de 20 pasos, entrenamiento en cuantizacion NF4 de 4 bits, longitud maxima de 512 tokens, sobre 2.516 filas de entrenamiento (2.205 pares pregunta/respuesta alimentados con pasajes y 311 pasajes en bruto, en total 461.935 tokens) generadas a partir de los nueve libros. El entrenamiento y la evaluacion se hicieron en diciembre de 2026 sobre una Google Colab T4. No se documenta uso de RLHF ni DPO.

El conjunto de datos proviene integramente de nueve obras de dominio publico: *Criminal Investigation* de Hans Gross (438.604 palabras), *The Leavenworth Case* de Anna Katharine Green (121.321), *The Eye of Osiris* de R. Austin Freeman (98.139), *Uncle Abner* de Melville Davisson Post (86.072), *The Innocence of Father Brown* de G. K. Chesterton (84.821), *The Thinking Machine* de Jacques Futrelle (82.026), *The Old Man in the Corner* de la baronesa Orczy (76.571), *The Red Thumb Mark* de Freeman (73.583) y *A Study in Scarlet* de Doyle (43.427). El protocolo de evaluacion retuvo el ultimo 15% de cada libro antes de entrenar, de modo que ninguna respuesta del examen (50 preguntas en reserva) estaba en los datos de entrenamiento. El umbral de aprobacion se fijo de antemano en base + 0,05 y exigia que ningun libro empeorase respecto al base.

## Capacidades

- Generacion de texto en ingles con formato de completado `Instruction: ...` / `Response:`.
- Recuperacion y respuesta sobre el contenido literal de los nueve libros del corpus: procedimientos, instrucciones, acciones de personajes y cadenas de deduccion.
- Resumen y explicacion de metodos detectivescos presentes en los textos (metodo cientifico de Thorndyke, psicologia de Father Brown, logica pura de Van Dusen, deduccion en sillón del Old Man in the Corner, procedimiento forense de Gross).
- Soporte de conversacion multi-turno: no disponible; el modelo no esta entrenado en formato chat.
- Tool calling / function calling: no disponible.
- Capacidades de Agente y razonamiento multi-paso: no disponible de forma verificada mas alla de la reconstruccion de deducciones dentro del texto.
- Capacidades multilingues: no; solo ingles.
- Vision y audio: no disponible.
- Modo de pensamiento (thinking mode): no disponible.

## Casos de uso

- Consulta de referencias forenses historicas: un estudiante de criminologia pregunta por el procedimiento descrito en *Criminal Investigation* de Gross sobre preparacion de huellas o registro de pruebas; el modelo responde extrayendo el pasaje, dentro de la ventana de 512 tokens usada en entrenamiento.
- Guia de lectura de novela policiaca clasica: un lector interrumpe la lectura de *A Study in Scarlet* y pregunta que instruccion concreta dio Holmes a un personaje; el modelo responde desde el texto sin salir del corpus.
- Documentacion de metodos literarios para escritores: un autor de novela historica necesita reproducir con fidelidad el metodo de Thorndyke en *The Red Thumb Mark*; el modelo devuelve los pasos descritos en la obra.
- Asistente de comparacion de detectives literarios: se interroga al modelo sobre como difiere la deduccion de Uncle Abner frente a la de Van Dusen, apoyandose en las dos obras incluidas en el entrenamiento.
- Material docente y de clubes de lectura: generacion de preguntas y respuestas base para discusion sobre los nueve clasicos, con la garantia de que las respuestas provienen de texto de dominio publico y puede citarse sin restricciones.
- Prototipado educativo de ajuste fino: el repositorio documenta receta completa (LoRA, epocas, LR, evaluacion sellada) y sirve como plantilla reproducible para investigadores que quieran especializar un modelo de 2,6 B en un corpus cerrado sobre una T4.
- Demostracion local de inferencia en portatil: con 1,56 GB de descarga y formato GGUF, sirve para pruebas de despliegue offline con Ollama sin infraestructura GPU.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con 50 preguntas en reserva (ultimo 15% de cada libro) medida en F1, con el modelo base puntuado primero en la misma sesion:

| Conjunto | F1 base | F1 ajustado |
|---|---:|---:|
| Global | 0,153 | 0,205 |
| Gross, *Criminal Investigation* | 0,183 | 0,228 |
| Green, *The Leavenworth Case* | 0,115 | 0,164 |
| Freeman, *The Eye of Osiris* | 0,151 | 0,184 |
| Freeman, *The Red Thumb Mark* | 0,175 | 0,223 |
| Chesterton, *The Innocence of Father Brown* | 0,154 | 0,208 |
| Doyle, *A Study in Scarlet* | 0,096 | 0,172 |
| Futrelle, *The Thinking Machine* | 0,147 | 0,177 |
| Orczy, *The Old Man in the Corner* | 0,121 | 0,239 |
| Post, *Uncle Abner* | 0,161 | 0,207 |

Mejora global de +0,053 sobre el base, con umbral de aprobacion fijado en +0,05. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 1,6 GB de repositorio; la descarga en formato GGUF indicada por el autor es de 1,56 GB.
- VRAM estimada: no disponible de forma explicita; para un modelo de 2,57 B en GGUF de 4 bits, la cifra tipica se situa en el entorno de 1,5-2,5 GB, dependiendo de la cuantizacion concreta y de la ventana usada.
- Cabe en GPU de consumo, y el autor lo presenta como ejecutable en un portatil. Modelos concretos de GPU recomendados: no disponibles en la informacion proporcionada.
- Entrenamiento verificado en Google Colab T4; esa T4 es tambien una referencia valida para inferencia.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-detective`) y llama.cpp al ser GGUF; vLLM y TGI no se mencionan en la documentacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay en la informacion proporcionada comparativas contra otros ajustes finos equivalentes. La unica referencia directa es el modelo base del que deriva:

| Modelo | Parametros | Contexto | F1 en el examen sellado | Licencia | Formato |
|---|---|---:|---:|---|---|
| drbrentallenjensen-detective | 2.569.272.320 | No disponible (entrenado a 512) | 0,205 | Apache 2.0 | GGUF |
| LiquidAI/LFM2-2.6B (base) | 2.569.272.320 | No disponible | 0,153 | Apache 2.0 | Safetensors / GGUF |
| Otros modelos del linaje Deep Archives (chocolate, candy, old-recipes, homesteading, woodwork, metalwork, sewing) | No disponible | No disponible | No disponible | Apache 2.0 | GGUF |

## Limitaciones y advertencias

- Ambito cerrado: solo conoce esos nueve libros; no es un experto en novela policiaca en general ni en investigacion real. El propio autor lo describe como "entusiasta bien leido, no erudito".
- Advertencia explicita del autor: no es una herramienta de investigacion real y nada de lo que diga constituye asesoramiento forense o legal moderno.
- Formato estricto: entrenado en completado `Instruction: ...` / `Response:`; usarlo como chat con plantilla conversacional degrada la calidad y no esta soportado.
- Ventana de entrenamiento de 512 tokens: aunque el modelo base pueda admitir mas contexto, el ajuste se hizo a esa longitud, lo que limita la fiabilidad en respuestas de contexto largo.
- Idioma unico: ingles.
- Riesgo de alucinacion en preguntas fuera del corpus o cuando la respuesta exige sintesis entre libros: el F1 global de 0,205 es bajo en terminos absolutos y debe interpretarse como una mejora relativa sobre el base, no como fiabilidad de produccion.
- F1 por libro por debajo de 0,25 en todos los casos: la recuperacion exacta de citas y procedimientos no es fiable sin verificacion humana contra el texto original.
- Sesgos y anacronismos heredados del material: nueve textos de 1878 a 1918 con vocabulario, categorias raciales, de genero y de clase de su epoca, y con procedimientos forenses de 1906 hoy obsoletos.
- Licencia Apache 2.0 sobre el ajuste y sobre el base, pero cada obra del corpus es de dominio publico; conviene verificar la edicion inglesa concreta de *Criminal Investigation* (1906) antes de redistribuir fragmentos extensos.
- Repositorio con 0 likes y 166 descargas en la fecha de los datos: soporte comunitario escaso y sin garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-detective
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Ejecucion via Ollama: `ollama run ambitionmagician/drbrentallenjensen-detective`
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
