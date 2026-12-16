# atharvadeshmukh04/NyayaShift

## Resumen

NyayaShift es un adaptador LoRA sobre el modelo base Qwen3.5-2B, desarrollado por atharvadeshmukh04, que convierte numeros de seccion entre el antiguo derecho penal indio y los nuevos codigos de 2024. Concretamente, mapea el Indian Penal Code (IPC) al Bharatiya Nyaya Sanhita (BNS), el Code of Criminal Procedure (CrPC) al Bharatiya Nagarik Suraksha Sanhita (BNSS) y el Indian Evidence Act (IEA) al Bharatiya Sakshya Adhiniyam (BSA), en ambas direcciones, y tambien identifica la nueva seccion a partir de una descripcion del delito.

El modelo esta disenado para ejecutarse en local, incluso en una GPU de portatil, lo que permite consultar correspondencias legales sin enviar datos a servicios externos. Se entrena con Adaption AutoScientist sobre 52.843 filas generadas exclusivamente a partir de tablas oficiales de comparacion, e incluye tecnicas de replay con Dolly-15k para mitigar el olvido catastrofico de capacidades generales.

Su relevancia radica en que el 1 de julio de 2024 India sustituyo tres leyes penales y renumeró casi todas las secciones, lo que genera una necesidad practica inmediata de traduccion entre los codigos antiguos y los nuevos para abogados, estudiantes y desarrolladores de herramientas legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=32, alpha=64) sobre transformer Qwen3.5-2B |
| Parametros totales | No disponible (adaptador LoRA sobre base de 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (recomendado); no se documentan otras |
| Idiomas soportados | Ingles (en) e hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

NyayaShift es un adaptador PEFT/LoRA con rango 32 y alpha 64, entrenado con tasa de aprendizaje 4e-4, tamano de batch 8 y 10 epocas sobre el modelo base Qwen3.5-2B. El entrenamiento se realizo en la plataforma Adaption AutoScientist, con una tasa de exito (win rate) final de 0,98 en la septima iteracion.

El conjunto de datos consta de 52.843 filas de plantillas pregunta/respuesta rellenadas unicamente a partir de las tablas oficiales de comparacion BNS-IPC, BNSS-CrPC y BSA-IEA publicadas por CAPT Bhopal y alojadas en keralaprisons.gov.in; ninguna correspondencia fue generada por un modelo de IA. Para preservar capacidades generales se incorporaron 2.526 prompts de Databricks Dolly-15k (CC BY-SA 3.0) respondidos por el propio modelo base (replay). El proceso de desarrollo tuvo siete iteraciones, cada una corrigiendo una debilidad medida: volumen de datos, variedad de formulaciones, epocas, replay contra olvido, lenguaje informal, incorporacion de BNSS y BSA, y variedad en los nombres de las leyes para evitar confusiones entre los tres codigos.

## Capacidades

- Conversion bidireccional de numeros de seccion entre IPC y BNS, CrPC y BNSS, e IEA y BSA.
- Identificacion de la nueva seccion a partir de una descripcion del delito o materia.
- Comprension de formulaciones informales y en escritura hindi (por ejemplo, "ipc 420 ab kya hai" o "आईपीसी 302 in new law").
- Generacion de texto conversacional en ingles e hindi.
- Respuesta con el numero exacto de seccion, incluida la subseccion (por ejemplo, 318(4), no 318).
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat.
- No dispone de tool calling, capacidades de agente, vision ni audio documentadas.

## Casos de uso

- Consulta rapida de correspondencias legales en despachos: un abogado puede preguntar "CrPC 154 in BNSS?" y obtener la seccion equivalente al instante, sin conexion a internet, lo que protege la confidencialidad del caso.
- Herramientas de migracion documental: un estudio juridico puede procesar expedientes antiguos que citan el IPC y anadir automaticamente las referencias al BNS mediante el adaptador, reduciendo el trabajo manual de revision.
- Formacion de estudiantes de derecho: el modelo actua como tutor offline que responde dudas sobre la renumeracion de secciones en ingles o hindi, con un coste de hardware minimo (4 GB de VRAM).
- Asistencia a la redaccion de escritos: el modelo sugiere la seccion nueva aplicable a partir de una descripcion del delito, agilizando la localizacion de la norma vigente.
- Aplicaciones moviles o de escritorio para profesionales rurales: al ejecutarse en una GPU de portatil o incluso en equipos modestos, permite desplegar una herramienta legal en zonas con conectividad limitada.
- Integracion en pipelines de revision de contratos o demandas: el adaptador puede insertarse en un flujo de procesamiento de texto para detectar referencias a leyes derogadas y proponer la seccion equivalente vigente.
- Chatbot de atencion ciudadana: con el prompt de sistema adecuado, puede responder consultas basicas sobre que seccion nueva corresponde a un delito descrito por el usuario, siempre con la advertencia de que no constituye asesoramiento legal.

## Benchmarks y rendimiento

Los tests emplean formulaciones que nunca aparecen en los datos de entrenamiento, sin busqueda web ni recuperacion. Las puntuaciones legales son estrictas: exigen la seccion exacta, incluida la subseccion, y penalizan nombrar la ley equivocada.

| Test | Preguntas | Qwen3.5-2B base | NyayaShift |
|---|---|---|---|
| BNS ↔ IPC (formal) | 484 | 0,0% | 97,7% |
| BNSS ↔ CrPC (formal) | 555 | 0,9% | 98,6% |
| BSA ↔ IEA (formal) | 191 | 0,5% | 97,4% |
| Preguntas informales BNSS/BSA | 80 | 0,0% | 97,5% |
| Test informal nuevo, 3 leyes, incluye nombres en hindi | 135 | 0,0% | 92,6% |
| Conocimiento general (150 preguntas, juzgadas por Gemma-4-31B) | 150 | 42,0% | 35,3% |

Como referencia, en el test BNS de 484 preguntas con el mismo prompt, modelos abiertos mucho mayores obtienen resultados muy inferiores: Gemma 4 31B 11,2% (16,5% con alto esfuerzo de razonamiento), GLM 5.2 4,8%, DeepSeek V4 Flash 4,5% y Qwen 3.5 397B 1,9%. Los tests miden el recuerdo fiel y robusto de las tablas oficiales, no la capacidad de deducir una seccion nunca ensenada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4 GB en bf16.
- Probado en una RTX 4060 de 8 GB.
- Cabe en GPU de consumo como la RTX 4060, RTX 4070, RTX 4080 o RTX 4090.
- Despliegue mediante transformers y peft (carga del modelo base Qwen3.5-2B y del adaptador LoRA); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles en la informacion proporcionada.
- Configuracion recomendada: `enable_thinking=False` y decodificacion greedy, tal como se emplea en los tests.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test BNS (484 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaShift (LoRA sobre Qwen3.5-2B) | Adaptador sobre 2B | No disponible | 97,7% | Apache 2.0 | Hugging Face |
| Qwen3.5-2B base | 2B | No disponible | 0,0% | No disponible | Hugging Face |
| Gemma 4 31B | 31B | No disponible | 11,2% (16,5% con alto razonamiento) | No disponible | No disponible |
| GLM 5.2 | No disponible | No disponible | 4,8% | No disponible | No disponible |
| DeepSeek V4 Flash | No disponible | No disponible | 4,5% | No disponible | No disponible |
| Qwen 3.5 397B | 397B | No disponible | 1,9% | No disponible | No disponible |

La comparativa muestra que NyayaShift supera ampliamente a modelos mucho mayores en la tarea especifica de correspondencia de secciones, aunque estos modelos no estan especializados en derecho penal indio. En conocimiento general, NyayaShift obtiene 35,3% frente al 42,0% del base.

## Limitaciones y advertencias

- No constituye asesoramiento legal: siempre debe verificarse contra la ley oficial y la gaceta.
- Solo conoce lo que dicen las tablas oficiales: cubre correspondencias de secciones y materias breves, no jurisprudencia ni el texto completo de cada seccion.
- Tasa de error aproximada del 2-3% en preguntas formales y del 7% en informales; los fallos suelen ser secciones o subsecciones vecinas.
- El conocimiento general es inferior al del modelo base (35,3% frente a 42,0%) y ocasionalmente responde con estilo legal a preguntas no legales; para chat general debe usarse el modelo base.
- La correspondencia de secciones no siempre es uno a uno.
- El prompt de sistema debe usarse solo para preguntas legales: con el, el modelo trata toda pregunta como una consulta de seccion. Los resultados de conocimiento general se midieron sin prompt de sistema.
- Licencia Apache 2.0, permisiva para uso comercial, aunque el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse.
- El modelo solo soporta ingles e hindi; no se documenta soporte para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/atharvadeshmukh04/NyayaShift
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Tablas oficiales de comparacion (CAPT Bhopal / keralaprisons.gov.in): no se proporciona URL directa en la informacion disponible.
- Repositorio GitHub con la aplicacion de chat (`scripts/chat.py`): mencionado en la model card, sin URL directa disponible.
- Plataforma de entrenamiento Adaption AutoScientist: mencionada en la model card, sin URL directa disponible.
