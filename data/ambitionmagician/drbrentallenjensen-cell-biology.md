# ambitionmagician/drbrentallenjensen-cell-biology

## Resumen

Cell Biology Specialist (Demo) es un modelo de generacion de texto en ingles especializado en biologia celular, publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se trata de un ajuste fino (fine-tune) del modelo base HuggingFaceTB/SmolLM3-3B, con el adaptador del especialista fusionado en los pesos y distribuido en formato GGUF cuantizado Q4_K_M de aproximadamente 1,9 GB.

El modelo resuelve un problema concreto: ofrecer respuestas divulgativas y tecnicas sobre el funcionamiento, la division y la senalizacion celular en entornos sin conexion, sin dependencia de la nube ni de cuentas de usuario. Su relevancia practica radica en el despliegue local en hardware modesto mediante Ollama o cualquier runner compatible con llama.cpp, lo que lo hace util para estudio, repaso de examenes y consulta de campo.

El autor lo presenta explicitamente como una demo gratuita de un kit comercial mayor (Pro) que incluiria un especialista de mayor tamano, una biblioteca de referencia consultable y ejemplos resueltos. No se dispone de informacion sobre la arquitectura interna de SmolLM3-3B en la documentacion proporcionada, por lo que los detalles de arquitectura se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de HuggingFaceTB/SmolLM3-3B) |
| Parametros totales | no disponible (modelo base de 3B; tamano del archivo GGUF Q4_K_M: ~1,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica unicamente que el modelo parte de HuggingFaceTB.SmolLM3-3B y que sobre el se aplico un adaptador de especialista en biologia celular que posteriormente se fusiono en los pesos y se cuantizo a GGUF Q4_K_M. No se especifican detalles de la arquitectura del modelo base (tipo de transformer, mecanismos de atencion, atencion lineal u otras innovaciones), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

El unico dato cuantitativo de entrenamiento o evaluacion proporcionado por el autor es una "sealed exam receipt" que reporta una mejora de +0,7304 en F1 medio de conjunto de tokens (mean token-set F1) sobre el modelo base en un examen de biologia celular retenido, compuesto por ejercicios con plantilla dentro de la distribucion. El propio autor advierte que esta puntuacion de simulacro no garantiza el rendimiento en condiciones reales de campo. No se describe ningun metodo de entrenamiento adicional.

## Capacidades

- Generacion de texto en ingles orientada a biologia celular: explicacion de organulos, vias de senalizacion, division celular y relacion entre fallos celulares y enfermedad.
- Explicacion simplificada de conceptos, comparacion entre opciones y desarrollo de ejemplos guiados.
- Generacion de preguntas de repaso y simulacion de examenes (quizzes).
- Ayuda para redactar preguntas dirigidas a un experto humano.
- Ejecucion completamente offline, sin nube ni cuenta de usuario.
- No se documentan capacidades de tool calling, function calling, uso de agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles segun la etiqueta de idioma.

## Casos de uso

- Estudio para examenes: el modelo responde preguntas directas sobre organulos y vias celulares con explicaciones enfocadas, lo que permite repasar fuera de linea en portatil o telefono con runner GGUF.
- Generacion de quizzes de autoevaluacion: el modelo puede formular preguntas de repaso y corregir respuestas dentro del dominio de biologia celular, aprovechando que el ajuste se realizo sobre ejercicios con plantilla.
- Consulta de campo sin conectividad: al ejecutarse con Ollama o llama.cpp en local, sirve para consultar conceptos celulares en avion, zonas rurales o entornos con red restringida.
- Apoyo a la docencia: un docente puede usarlo para preparar explicaciones simplificadas o comparaciones entre dos procesos celulares antes de validarlas con fuentes primarias.
- Borrador de preguntas para especialistas: el modelo ayuda a redactar preguntas concretas y bien formuladas que el usuario llevara a un biologo o clinico licenciado.
- Relacion entre fallos celulares y enfermedad: como apoyo inicial para explorar conexiones conceptuales entre disfunciones celulares y patologias, siempre con verificacion posterior en literatura primaria.
- Integracion en pipelines de estudio personal: mediante la API local de Ollama o llama.cpp, puede incrustarse en scripts de repaso por lotes o en interfaces de chat propias sin coste de inferencia en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de evaluacion es el proporcionado por el autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Mean token-set F1 (delta frente al base) | +0,7304 | Examen retenido de biologia celular, ejercicios con plantilla dentro de la distribucion |

El autor califica esta cifra como "recibo de examen sellado" y advierte que una puntuacion de simulacro no constituye una garantia de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M, mas el overhead del runner (del orden de 2 a 3 GB en total segun el contexto configurado).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer reciente con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-cell-biology`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural, el modelo se posiciona como un fine-tune especializado de 3B en GGUF Q4_K_M, con licencia Apache-2.0, frente al modelo base HuggingFaceTB.SmolLM3-3B (generalista, mismo linaje y licencia) y frente a otros especialistas de dominio en GGUF de tamano similar, para los que no se aportan cifras comparables.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en biologia celular |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-cell-biology | no disponible (~3B base, GGUF ~1,9 GB) | no disponible | Apache-2.0 | GGUF | +0,7304 F1 sobre el base en examen propio |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible | Apache-2.0 | safetensors y otros | linea base de referencia |
| Otros especialistas GGUF de dominio | no disponible | no disponible | no disponible | GGUF | no disponible |

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un modelo pequeno de demostracion que "puede ser fluido y estar equivocado"; el riesgo de alucinacion en contenido cientifico es relevante.
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni los procedimientos de un centro; es una ayuda de estudio y referencia.
- La puntuacion de +0,7304 F1 procede de ejercicios con plantilla dentro de la distribucion y no garantiza el rendimiento en preguntas abiertas o fuera de dominio.
- Idioma limitado al ingles; no hay soporte documentado de castellano.
- Longitud de contexto no disponible, lo que impide planificar conversaciones largas con garantias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no existe validacion independiente de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero el autor comercializa un kit Pro separado, por lo que conviene revisar los terminos del proyecto si se pretende un uso productivo.
- No se documentan capacidades de tool calling, agentes ni multimodalidad, por lo que no es adecuado para flujos automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-cell-biology
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-cell-biology
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
