# ambitionmagician/drbrentallenjensen-az-employment-law

## Resumen

drbrentallenjensen-az-employment-law es un modelo especializado de generacion de texto en ingles centrado en derecho laboral del estado de Arizona, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y publicado bajo el identificador ambitionmagician en Hugging Face. Se construye a partir de SmolLM2-1.7B de HuggingFaceTB, al que se le fusiona un adaptador especializado entrenado para la materia, y se distribuye unicamente como GGUF cuantizado en Q4_K_M (aproximadamente 1,1 GB).

El modelo aborda tareas concretas de consulta y razonamiento sobre normativa laboral de Arizona: excepciones al empleo a voluntad (at-will), plazos de pago de salarios, marcos de discriminacion y represalia, y el procedimiento ante la Arizona Civil Rights Division. Su relevancia practica reside en que puede ejecutarse completamente offline en hardware convencional mediante Ollama o cualquier runner compatible con llama.cpp, sin dependencia de la nube ni de cuentas externas.

Es un especialista compacto orientado a investigacion y asistencia documental, no a asesoramiento legal. El propio autor advierte de que el entrenamiento se basa en datos sinteticos con plantillas y que la mejora medida (F1 de 0,1878 a 0,8719 en un examen sellado) demuestra aprendizaje sobre esa distribucion sintetica, no dominio del derecho en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de SmolLM2-1.7B) con adaptador especializado fusionado |
| Parametros totales | 1.711.376.384 (1,7 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); ~1,1 GB |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM2-1.7B, un transformer decoder-only de 1.711.376.384 parametros, sobre el que se ha fusionado un adaptador especializado en derecho laboral de Arizona. El artefacto distribuido es el resultado de esa fusion, cuantizado a GGUF en formato Q4_K_M, con un tamano de repositorio de aproximadamente 1,1 GB.

El autor documenta un "sealed exam receipt" con una mejora de F1 en conjunto de tokens de 0,1878 en el modelo base a 0,8719 tras el ajuste, es decir, un delta de +0,6841 sobre un examen de derecho laboral de Arizona mantenido fuera del entrenamiento y congelado antes del entrenamiento (umbral exigido: delta >= +0,05). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El propio autor indica que el entrenamiento es sintetico y con plantillas, por lo que la mejora acredita aprendizaje sobre esa distribucion sintetica y no dominio real de la materia.

## Capacidades

- Generacion de texto en ingles orientada a consultas de derecho laboral de Arizona.
- Identificacion de excepciones al empleo a voluntad (at-will employment).
- Trazado del recorrido de una reclamacion salarial desde la reclamacion formal hasta la agencia.
- Comparacion de marcos de represalia (retaliation) estatales y federales.
- Explicacion del procedimiento de la Arizona Civil Rights Division ante una acusacion (charge).
- Ejecucion completamente offline en hardware convencional, sin nube ni cuenta.
- Compatible con Ollama y con runners de llama.cpp.
- Interfaz de generacion de texto estandar (text-generation), compatible con endpoints.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni razonamiento multi-paso explicito.

## Casos de uso

- Consulta rapida de plazos salariales: el modelo responde a preguntas como cuando deben pagarse los salarios finales en Arizona, util como primer filtro documental antes de consultar la fuente primaria.
- Identificacion de excepciones al at-will: permite revisar rapidamente que supuestos pueden constituir una excepcion en un caso hipotetico, como apoyo a la formacion de estudiantes de derecho o paralegales.
- Preparacion de reclamaciones salariales: ayuda a estructurar el recorrido desde la reclamacion hasta la agencia competente, sirviendo de guia de pasos previa a la revision por un abogado.
- Comparativa de marcos de represalia: el modelo contrasta los marcos estatales y federales aplicables, util en investigacion academica sobre diferencias de proteccion.
- Apoyo en material formativo: genera explicaciones sobre el proceso de la Arizona Civil Rights Division, integrable en guias internas o material de onboarding para equipos de RRHH.
- Despliegue en entornos aislados: al ejecutarse offline con Ollama en un equipo convencional, es adecuado para entornos con restricciones de conectividad o de confidencialidad donde no se permite enviar consultas a servicios en la nube.
- Prototipado de asistentes especializados: sirve como ejemplo replicable de fusion de adaptador mas cuantizacion GGUF para construir especialistas de un solo tema con presupuesto de hardware minimo.

## Benchmarks y rendimiento

Unico dato disponible: el autor reporta F1 sobre conjunto de tokens en un examen sellado de derecho laboral de Arizona, de 0,1878 (modelo base) a 0,8719 (modelo ajustado), con un delta de +0,6841. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| F1 sobre conjunto de tokens (examen sellado de derecho laboral de Arizona) | 0,1878 | 0,8719 | +0,6841 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un Q4_K_M de aproximadamente 1,1 GB; con overhead de contexto y KV-cache del order de 1-2 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer con 2-4 GB de VRAM deberia ser suficiente, asi como CPU por si sola.
- Cabe en GPUs consumer: si, practicamente cualquier GPU moderna (incluidas integradas con memoria compartida), y tambien en ejecucion solo-CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-az-employment-law`), llama.cpp y cualquier runner compatible con GGUF; el modelo declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| drbrentallenjensen-az-employment-law | 1,7 B | no disponible | Apache-2.0 | GGUF en Hugging Face y Ollama | Derecho laboral de Arizona (ingles) |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7 B | no disponible | Apache-2.0 | pesos completos y GGUF | F1 0,1878 en el examen sellado de la ficha |
| Alternativas especializadas en derecho laboral o legal de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenamiento con datos sinteticos y plantillas: la mejora documentada (delta +0,6841) acredita aprendizaje sobre esa distribucion sintetica, no dominio real de la materia; no debe extrapolarse a casos reales complejos.
- Riesgo de alucinacion: el propio autor advierte de que puede ser "fluido y equivocado"; hay que verificar cualquier dato relevante contra fuentes primarias.
- No es asesoramiento legal: se presenta como ayuda de investigacion; para cualquier asunto concreto hay que consultar a un abogado colegiado en Arizona.
- Cobertura limitada: el modelo es "un tema por modelo" (Arizona Employment Law), en ingles y sin contexto verificado en la ficha, por lo que no cubre otras jurisdicciones ni idiomas.
- Licencia Apache-2.0: permisiva para uso comercial, con las obligaciones tipicas de atribucion y aviso de licencia.
- El campo de contexto no aparece en la informacion disponible, lo que limita estimar el rendimiento en conversaciones multi-turno largas.
- Sin informacion sobre sesgos especificos, pero la dependencia de datos sinteticos plantea riesgo de sesgo en la distribucion de los ejemplos.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-az-employment-law
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-az-employment-law
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kit del autor (Gumroad): https://drbrentallenjensen.gumroad.com
