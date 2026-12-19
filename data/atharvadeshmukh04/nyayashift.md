# atharvadeshmukh04/NyayaShift

## Resumen

NyayaShift es un adaptador LoRA publicado por atharvadeshmukh04 sobre el modelo base Qwen/Qwen3.5-2B, orientado a la conversion de numeracion de secciones entre el antiguo derecho penal indio y los nuevos codigos de 2024. Concretamente cubre las correspondencias IPC → BNS (Bharatiya Nyaya Sanhita, 2023), CrPC → BNSS (Bharatiya Nagarik Suraksha Sanhita, 2023) e IEA → BSA (Bharatiya Sakshya Adhiniyam, 2023), que entraron en vigor el 1 de julio de 2024 y renumeraron practicamente todas las secciones.

El adaptador no es un modelo generalista: esta especializado en responder con el numero exacto de seccion (incluido el subapartado) y una explicacion breve, tanto en preguntas formales como en formulaciones coloquiales o en escritura devanagari (hindi). El modelo base de 2.000 millones de parametros permite ejecutarlo en una GPU de portatil (unos 4 GB en bf16), lo que lo hace util en entornos sin conexion donde no se quieren enviar consultas legales a servicios externos.

Su relevancia actual radica en que demuestra que un adaptador pequeno y entrenado exclusivamente con tablas oficiales puede superar ampliamente en una tarea de recuperacion factual cerrada a modelos mucho mayores (incluidos modelos de 31B o 397B), a costa de degradar ligeramente el conocimiento general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-2B) con adaptador LoRA (r=32, alpha=64) |
| Parametros totales | 2B en el modelo base; el adaptador LoRA ocupa 0.1 GB en el repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el autor indica bf16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | en, hi (ingles y hindi, incluida escritura devanagari) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Pipeline | text-generation |
| Tamano del repositorio | 0.1 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Descargas / likes | 27 descargas, 0 likes |

## Arquitectura y entrenamiento

NyayaShift es un adaptador LoRA (rango 32, alpha 64, learning rate 4e-4, batch 8, 10 epocas) sobre un transformer decoder-only Qwen3.5-2B. El entrenamiento se realizo con la plataforma Adaption AutoScientist en 7 iteraciones, cada una corrigiendo una debilidad medida: volumen de datos, variedad de formulaciones, mas epocas, replay contra el olvido, lenguaje coloquial, inclusion de BNSS y BSA, y variedad en los nombres de las leyes para evitar confundirlas. La ejecucion final (run 7) alcanzo una win rate de 0.98.

El conjunto de entrenamiento consta de 52.843 filas de plantillas pregunta/respuesta generadas exclusivamente a partir de las tablas oficiales de correspondencia BNS↔IPC, BNSS↔CrPC y BSA↔IEA publicadas por CAPT Bhopal y alojadas tambien en keralaprisons.gov.in; el autor afirma que ninguna correspondencia fue generada por un modelo de IA. Para mitigar el olvido catastrofico se anadieron 2.526 prompts generales de Databricks Dolly-15k (CC BY-SA 3.0) respondidos por el propio modelo base y mezclados en el entrenamiento. Sin ese paso, una iteracion intermedia respondia 52 de 150 preguntas generales con texto de estilo legal; con el replay, solo 1 de 150, aunque la precision general baja del 42% del base al 35%. El autor indica que no se emplea busqueda web ni recuperacion en inferencia y que los scripts de construccion rechazan incluir en entrenamiento cualquier pregunta o fragmento de formulacion presente en los tests.

## Capacidades

- Conversion bidireccional de numeros de seccion entre IPC y BNS, CrPC y BNSS, e IEA y BSA, con el subapartado exacto (por ejemplo, 318(4), no 318).
- Localizacion de la nueva seccion a partir de la descripcion de un delito o materia.
- Comprension de formulaciones coloquiales y abreviadas ("ipc 420 ab kya hai") y de nombres de leyes en escritura devanagari ("आईपीसी 302 in new law").
- Respuesta bilingue ingles/hindi.
- Generacion de texto conversacional con plantilla de chat del modelo base; soporte de modo thinking desactivable mediante `enable_thinking=False`.
- No dispone de tool calling, function calling, vision, audio ni capacidades de agente documentadas.
- No realiza busqueda web ni recuperacion aumentada: la respuesta proviene del conocimiento destilado en el adaptador.

## Casos de uso

- Asistencia a abogados y estudiantes de derecho en la transicion normativa: consultar rapidamente a que seccion del BNS equivale una seccion del IPC citada en un escrito antiguo, con el subapartado exacto y una explicacion de una frase, sin depender de conexion a internet.
- Traduccion de expedientes y formularios historicos: procesar lotes de referencias legales de casos anteriores a julio de 2024 y anotar la seccion equivalente en los nuevos codigos para su revision posterior por un jurista.
- Herramientas internas de despachos con requisitos de confidencialidad: al ejecutarse en unos 4 GB de VRAM en bf16 sobre una GPU de portatil, las consultas sobre casos no salen del dispositivo, lo que evita enviar informacion sensible a APIs externas.
- Formacion y autoaprendizaje juridico: practicar preguntas de correspondencia entre leyes en ingles o hindi con retroalimentacion inmediata y sin coste de API, usando el prompt de sistema para forzar el formato de respuesta de seccion.
- Punto de partida para adaptadores legales por jurisdiccion: la receta LoRA (r=32, alpha=64, 10 epocas, replay con Dolly) y el enfoque de datos exclusivamente oficiales son reutilizables para construir adaptadores analogos en otros paises o areas del derecho.
- Integracion en un chatbot juridico con enrutado por palabras clave: la aplicacion de chat incluida en el repositorio activa automaticamente el prompt de sistema cuando la pregunta menciona una ley o una seccion, de modo que el adaptador solo responde en modo legal cuando procede y se puede delegar el resto al modelo base.
- Verificacion cruzada de citas en documentos generados: comprobar automaticamente si las referencias a IPC, CrPC o IEA de un borrador tienen correspondencia en los nuevos codigos, marcando las que no coinciden para revision humana.

## Benchmarks y rendimiento

| Test | Preguntas | Qwen3.5-2B base | NyayaShift |
|---|---|---|---|
| BNS ↔ IPC (formal) | 484 | 0.0% | 97.7% |
| BNSS ↔ CrPC (formal) | 555 | 0.9% | 98.6% |
| BSA ↔ IEA (formal) | 191 | 0.5% | 97.4% |
| Preguntas coloquiales BNSS/BSA | 80 | 0.0% | 97.5% |
| Test coloquial nuevo, las 3 leyes, con nombres en devanagari | 135 | 0.0% | 92.6% |
| Conocimiento general (150 preguntas, juzgadas por Gemma-4-31B) | 150 | 42.0% | 35.3% |

Comparativa en el test BNS de 484 preguntas con el mismo prompt, segun el autor: Gemma 4 31B 11.2% (16.5% con alto esfuerzo de razonamiento), GLM 5.2 4.8%, DeepSeek V4 Flash 4.5% y Qwen 3.5 397B 1.9%. La puntuacion legal es estricta: exige la seccion exacta con subapartado y penaliza nombrar la ley equivocada. Los tests miden recuerdo fiable de las tablas oficiales sobre formulaciones nuevas, no la capacidad de deducir secciones no ensenadas.

## Requisitos de hardware

- VRAM estimada: unos 4 GB en bf16, segun el autor.
- GPU probada: RTX 4060 de 8 GB; cabe en GPU de consumo de gama media-alta con 6-8 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 4060, 4070, 4080, 4090); en datacenter, A100 o H100 son sobredimensionadas para un modelo de 2B.
- Despliegue: carga mediante transformers + peft (codigo de ejemplo en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador LoRA sobre Qwen3.5-2B requeriria fusionar o cargar el adaptador en el servidor correspondiente.
- Latencia y throughput: no disponibles; el autor recomienda decodificacion greedy y `enable_thinking=False` para reproducir los tests.
- Ejecucion sin conexion: el autor destaca que puede correr offline en un portatil, sin salida de datos del dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test BNS (484 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaShift (LoRA sobre Qwen3.5-2B) | 2B + adaptador | no disponible | 97.7% | apache-2.0 | Hugging Face (27 descargas) |
| Qwen3.5-2B base | 2B | no disponible | 0.0% | no disponible en la informacion | Hugging Face |
| Gemma 4 31B | 31B | no disponible | 11.2% (16.5% con alto razonamiento) | no disponible en la informacion | no disponible |
| GLM 5.2 | no disponible | no disponible | 4.8% | no disponible en la informacion | no disponible |
| DeepSeek V4 Flash | no disponible | no disponible | 4.5% | no disponible en la informacion | no disponible |
| Qwen 3.5 397B | 397B | no disponible | 1.9% | no disponible en la informacion | no disponible |

La comparativa se limita al test BNS citado por el autor; no se han publicado datos de contexto, cuantizacion ni licencia de los modelos de referencia en la informacion disponible. Frente al modelo base, el adaptador gana 97.7 puntos en la tarea legal pero pierde 6.7 puntos en conocimiento general (35.3% frente a 42.0%).

## Limitaciones y advertencias

- No es asesoramiento legal: el autor recomienda verificar siempre contra el bare act oficial y la gaceta.
- Solo conoce lo que dicen las tablas oficiales de correspondencia: cubre numeracion y materias breves, no jurisprudencia ni el texto completo de cada seccion.
- Tasa de error residual: aproximadamente 2-3% en preguntas formales y 7% en coloquiales; los fallos suelen ser secciones o subapartados vecinos.
- El conocimiento general empeora respecto al modelo base (35.3% frente a 42.0%) y ocasionalmente responde con estilo legal a preguntas no legales; el autor recomienda usar el modelo base para chat general.
- La correspondencia entre secciones no siempre es uno a uno: algunas infracciones antiguas se reparten o agrupan en los nuevos codigos, por lo que una conversion unica puede ser incompleta.
- El prompt de sistema debe usarse solo para preguntas legales: con el, el modelo trata cualquier pregunta como una consulta de seccion.
- Licencia apache-2.0 en el adaptador; la licencia del modelo base Qwen3.5-2B no se detalla en la informacion proporcionada y debe comprobarse antes de uso comercial.
- Repositorio con muy poca traccion (27 descargas, 0 likes) y creado en diciembre de 2026: no hay evidencia de mantenimiento ni de validacion independiente de los resultados.
- No se documentan cuantizaciones ni soporte en motores de inferencia habituales, lo que limita el despliegue en produccion sin trabajo adicional de fusion del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atharvadeshmukh04/NyayaShift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Tablas oficiales de correspondencia citadas por el autor: publicadas por CAPT Bhopal y alojadas en https://keralaprisons.gov.in
- Repositorio GitHub con la aplicacion de chat (`scripts/chat.py`): mencionado en la model card, URL no disponible en la informacion proporcionada
- Plataforma de entrenamiento Adaption AutoScientist: mencionada en la model card, URL no disponible en la informacion proporcionada
