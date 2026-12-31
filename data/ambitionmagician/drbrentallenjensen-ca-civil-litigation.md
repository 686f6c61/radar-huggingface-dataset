# ambitionmagician/drbrentallenjensen-ca-civil-litigation

## Resumen

`drbrentallenjensen-ca-civil-litigation` es un ajuste fino especializado del modelo base `HuggingFaceTB/SmolLM3-3B` (3.075 millones de parametros) orientado a litigio civil en el estado de California. Lo publica el autor independiente ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research) como un GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB, listo para ejecutarse de forma local en llamadores compatibles con llama.cpp u Ollama.

El modelo cubre el ciclo de un procedimiento civil californiano —demanda, excepciones previas (demurrer), descubrimiento de pruebas y mociones— y esta pensado como herramienta de investigacion y estudio, no como asesoramiento legal. Su propuesta diferencial es la especializacion estrecha ("un tema por modelo") combinada con ejecucion completamente offline en hardware domestico, sin nube ni cuentas de usuario.

La relevancia practica reside en su formato de distribucion ligero (GGUF Q4_K_M de 1,9 GB, licencia Apache-2.0) y en que el autor publica una metrica de evaluacion en un examen sintetico sellado: un incremento de +0,6368 en F1 medio de conjuntos de tokens frente al modelo base, con un umbral minimo exigido de +0,05. El propio autor advierte que este dato demuestra aprendizaje sobre una distribucion sintetica con plantillas, no dominio real de la materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (heredada de SmolLM3-3B; el autor solo indica ajuste fino con adaptador fusionado) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pensado para llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, el modelo de 3B parametros de HuggingFaceTB, al que se ha fusionado un adaptador especializado en litigio civil de California para producir un unico checkpoint en formato GGUF cuantizado en Q4_K_M. El autor no publica detalles sobre la arquitectura interna, el numero de capas, la atencion, el vocabulario ni la longitud de contexto efectiva, mas alla de lo que se deduce del modelo base.

Respecto al entrenamiento, la model card declara que los datos son sinteticos y generados con plantillas. El autor reporta un "recibo de examen sellado": sobre un examen de litigio civil de California creado y congelado antes del entrenamiento, el ajuste muestra un incremento de +0,6368 en F1 medio de conjuntos de tokens respecto al modelo base, con un umbral bar requerido de +0,05. El propio autor matiza que este delta solo prueba el aprendizaje sobre esta distribucion sintetica y no el dominio de la materia en el mundo real. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles sobre procedimientos de litigio civil de California: tramitacion de una demanda desde la presentacion hasta la fijacion de juicio, explicacion de demurrer frente a summary judgment y planificacion del descubrimiento de pruebas.
- Respuesta a preguntas sobre requisitos procesales, reglas de meet-and-confer y cierre de un caso.
- Ejecucion local completamente offline con llama.cpp u Ollama, sin requerir nube ni cuenta.
- Soporte de etiquetas de conversacion (tag `conversational`) y generacion multi-turno en el marco del chatbot de Ollama.
- No se indica soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Estudio de procedimiento civil californiano: utilizado como tutor interactivo para repasar requisitos de una demanda, articulated pleading y fundamentos de una excepcion previa, con respuestas en ingles cargadas rapidamente en local.
- Borrador inicial de preguntas de discovery: el modelo propone esquemas y conceptos de descubrimiento adaptando el plan al caso; el usuario valida cada punto contra las reglas procesales vigentes antes de llevarlo a juicio.
- Preparacion de exámenes de derecho procesal: repeticion de preguntas sobre plazos, meet-and-confer y mociones, empleando el modelo como simulador de preguntas y respuestas sin conexion a red.
- Apoyo a paralegales y asistentes legales: consulta rapida de conceptos basicos en un portatil o equipo de escritorio; al ser GGUF Q4_K_M, no exige GPU de gama alta.
- Investigacion academica y comparativa de modelos especializados: el autor documenta su metodologia de evaluacion sellada, lo que permite reproducir el flujo con el examen sintetico como referencia metodologica.
- Prototipado de asistentes legales offline en entornos con separacion de red: al distribuirse como GGUF y ejecutarse con Ollama o llama.cpp, se puede embebir en un entorno aislado de intranet para consultas en ingles.
- Despliegue educativo en aula: ejercicios sobre el ciclo de un litigio civil con respuestas generadas localmente y el aviso obligatorio de que no es asesoramiento legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es la metrica del autor:

| Evaluacion | Metrica | Resultado | Nota |
|---|---|---|---|
| Examen sellado de litigio civil de California (sintetico) | Delta F1 medio de conjuntos de tokens frente al modelo base | +0,6368 | Umbral bar >= +0,05; examen congelado antes del entrenamiento; distribucion sintetica con plantillas |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,0-2,5 GB en cuantizacion Q4_K_M (tamano del repo 1,9 GB), teniendo en cuenta el contexto y los buffers de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; modelos como RTX 3050 4 GB, GTX 1660 6 GB, RTX 3060 12 GB o superiores ejecutan el modelo con holgura.
- Cabe en GPU de consumo: si, incluida RTX 4090, RTX 4080, RTX 3080, RTX 3060 y GPUs integradas o portatiles con 4-8 GB compartidos; tambien puede ejecutarse en CPU con llama.cpp pese a su velocidad reducida.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-ca-civil-litigation`), llama.cpp con el GGUF descargado y cualquier runner compatible con formato GGUF; el autor no publica informacion sobre vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-ca-civil-litigation` | 3.075 M | No disponible | Litigio civil de California (en) | Apache-2.0 | Hugging Face y Ollama, GGUF Q4_K_M |
| `HuggingFaceTB/SmolLM3-3B` (modelo base) | 3B | No disponible | Proposito general | No disponible en la informacion | Hugging Face |
| Otro modelo especializado en derecho de California | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas adicionales con modelos de proposito general o especializados en el mismo ambito en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente que es un modelo compacto capaz de "ser fluido y equivocarse"; cualquier punto relevante debe verificarse contra fuentes primarias.
- Es una ayuda para investigacion, no asesoramiento legal; para un asunto concreto hay que recurrir a un abogado admitido en California.
- Los datos de entrenamiento son sinteticos y generados con plantillas; el delta reportado en el examen sellado prueba aprendizaje sobre esa distribucion y no dominio real de la materia.
- Riesgo de alucinacion en plazos, numeracion de reglas, estandares probatorios y citas de casos; el modelo no garantiza exactitud factual.
- Idioma limitado a ingles; no hay soporte declarado para espanol ni otros idiomas.
- No se publica la longitud de contexto, lo que dificulta planificar conversaciones o documentos largos en produccion.
- Sin soporte declarado de tool calling, function calling, agentes ni multimodalidad.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y notificacion pertinentes; no se han publicado restricciones adicionales en la informacion disponible.
- No se han publicado benchmarks estandar ni evaluaciones independientes; el unico dato de rendimiento procede del propio autor.
- Solo se distribuye una cuantizacion (Q4_K_M), sin variantes Q8_0, Q3_K_S u otras para equilibrio entre precision y memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-ca-civil-litigation
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-ca-civil-litigation
- Kits del autor (Gumroad): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
