# ambitionmagician/drbrentallenjensen-wind-turbine-technician

## Resumen

`ambitionmagician/drbrentallenjensen-wind-turbine-technician` es un modelo de lenguaje especializado en el dominio de la tecnologia de aerogeneradores, publicado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador de la organizacion `ambitionmagician`. Se construye a partir de `HuggingFaceTB/SmolLM2-1.7B`, sobre el que se ha fusionado un adaptador especializado (adapter merged in) y posteriormente se ha cuantizado a formato GGUF en Q4_K_M. Resuelve el problema de disponer de un asistente compacto y totalmente offline, ejecutable en hardware convencional, que cubra temas como aerodinamica, tren de potencia, control de pitch y yaw, convertidores de potencia, mantenimiento y disciplina de seguridad en trabajos en altura.

El modelo se distribuye como un unico artefacto GGUF de aproximadamente 1,1 GB, con 1.711.376.384 parametros segun los metadatos del Hub, y esta pensado para ejecutarse en cualquier runtime compatible con llama.cpp o directamente mediante Ollama. Su relevancia actual es acotada pero concreta: demuestra un patron reproducible de "un tema por modelo", cuantizacion agresiva para despliegue local sin nube ni cuentas, y una validacion medida con un examen sellado antes del entrenamiento. No obstante, el propio autor advierte de que el delta de rendimiento obtenido (F1 de 0,0000 a 0,6885) esta inflado por aprendizaje de formato sobre datos sinteticos plantillados, por lo que la cifra demuestra ajuste a esa distribucion sintetica y no dominio real de la materia.

La ficha describe un modelo de 1,7B parametros, contexto no disponible en la documentacion publicada, un unico idioma declarado (ingles) y licencia Apache-2.0, con capacidades orientadas a generacion de texto tecnico y apoyo al estudio, no a sustituir procedimientos de seguridad ni a tecnicos cualificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B); tamano exacto de capas y cabezas no disponible |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes en el repositorio |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B, un transformer decoder-only denso de la familia SmolLM2 de Hugging Face. Sobre ese modelo base se ha fusionado un adaptador especializado en el dominio de aerogeneradores (el autor indica "base model ... with the Wind Turbine Technician specialist adapter merged in"), y el resultado se ha convertido a GGUF y cuantizado a Q4_K_M. No se publican detalles sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card unicamente indica que el entrenamiento del especialista es sintetico y plantillado ("Templated synthetic training").

La validacion se realizo con un "sealed exam receipt": un examen de dominio sobre aerogeneradores sellado y congelado antes del entrenamiento. El resultado reportado es una F1 de conjunto de tokens (mean token-set F1) que pasa de 0,0000 en el modelo base a 0,6885 en el modelo ajustado, con un delta de +0,6885 (el umbral exigido por el autor era delta >= +0,05). El propio autor anota la caveat de que el modelo base puntuo vacio o cero en ese formato de examen, de modo que el delta esta inflado por el aprendizaje del formato y no prueba dominio real de la materia.

## Capacidades

- Generacion de texto tecnico en ingles sobre el dominio de aerogeneradores: aerodinamica, tren de potencia, control de pitch, yaw y par, convertidores de potencia y mantenimiento.
- Explicacion integrada de sistemas: el autor ejemplifica con explicar pitch, yaw y control de par de forma conjunta.
- Trazado del flujo de potencia desde el rotor hasta el convertidor conectado a red.
- Apoyo a la planificacion de procedimientos de bloqueo y etiquetado (lockout/tagout) para tareas en nacelle.
- Respuesta a preguntas de diagnostico basico y mantenimiento (por ejemplo, por que se paran las turbinas con viento muy fuerte, que se desgasta antes en una caja multiplicadora, como se detecta y gestiona el hielo en palas).
- Ejecucion completamente offline mediante Ollama o cualquier runner compatible con llama.cpp, sin nube ni cuentas.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Apoyo al estudio y formacion de tecnicos de aerogeneradores: el modelo responde preguntas tecnicas basicas sobre pitch, yaw, caja multiplicadora e icing de palas en un entorno offline, lo que permite usarlo en aula o en campo sin conectividad.
- Consulta tecnica en campo desde equipos de bajo recursos: al ocupar 1,1 GB en Q4_K_M, puede desplegarse en portatiles o mini-PC para consultas puntuales durante inspecciones, siempre con verificacion posterior en fuentes primarias.
- Generacion de borradores de procedimientos de bloqueo y etiquetado (lockout/tagout): util como punto de partida documental para tareas en nacelle, que luego un tecnico cualificado debe validar y ajustar a la normativa aplicable.
- Material didactico y guiones de formacion: generacion de explicaciones introductorias sobre flujo de potencia del rotor al convertidor y sobre control de par, para preparar contenido de cursos internos.
- Apoyo a la elaboracion de preguntas y examenes de repaso: el propio autor valida el modelo con un examen de dominio, de modo que puede usarse para generar preguntas de autoevaluacion sobre el temario.
- Integracion en pipelines locales de documentacion tecnica: como generador de resumenes o borradores de notas tecnicas en un entorno sin conexion, aprovechando el formato GGUF y la compatibilidad con llama.cpp.

## Benchmarks y rendimiento

| Prueba | Modelo base | Modelo ajustado | Delta |
|---|---|---|---|
| Examen sellado de Wind Turbine Technician (mean token-set F1) | 0,0000 | 0,6885 | +0,6885 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato numerico es la metrica del examen sellado descrita anteriormente, que el autor advierte que esta inflada por aprendizaje de formato sobre datos sinteticos y no constituye evidencia de dominio real de la materia.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, el peso del modelo ocupa aproximadamente 1,1 GB, por lo que con overhead de contexto y KV cache se puede ejecutar con comodidad en torno a 1,5-2 GB de VRAM o incluso en CPU con RAM suficiente.
- GPU recomendadas: no se publican recomendaciones especificas; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (por ejemplo, RTX 3050, RTX 4060, RTX 3060, RTX 4090), asi como GPUs de centro de datos (A100, H100) si se quiere sobredimensionar.
- Cabe en GPU consumer: si, en la practica totalidad de GPU consumer modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-wind-turbine-technician`) y cualquier runner compatible con llama.cpp que cargue GGUF; el autor anuncia compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-wind-turbine-technician | 1,71B (Q4_K_M, GGUF) | No disponible | F1 0,6885 en examen sellado propio (delta +0,6885 sobre base), con caveat de datos sinteticos | Apache-2.0 | Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (modelo base) | 1,71B | No disponible en esta ficha | F1 0,0000 en el examen sellado propio del especialista | Apache-2.0 | Hugging Face |
| Especialistas de dominio de 1-2B en GGUF (categoria generica) | ~1-2B | No disponible | No disponible | Variable | Variable |

No se dispone de datos publicados de terceros comparables en la informacion proporcionada; la unica comparacion cuantitativa es contra su propio modelo base.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: el autor advierte explicitamente de que el modelo "puede ser fluido y equivocado" ("It can be fluent and wrong") y recomienda verificar cualquier dato critico contra fuentes primarias.
- Sesgos conocidos: no documentados en la informacion disponible; al tratarse de un ajuste sobre datos sinteticos plantillados, cabe esperar sesgo hacia los patrones de esas plantillas.
- Limitaciones de idioma: solo ingles declarado (`en`); no hay soporte documentado de castellano.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y avisos; no se documentan restricciones adicionales del autor.
- Caveat de validacion: el delta de F1 (+0,6885) esta inflado por aprendizaje de formato, ya que el modelo base puntuo cero o vacio en ese formato de examen; el delta prueba aprendizaje sobre la distribucion sintetica, no dominio real de la materia.
- Advertencia de seguridad y uso profesional: el modelo es solo una ayuda educativa o de estudio; el trabajo real en aerogeneradores requiere tecnicos cualificados, proteccion contra caidas y procedimientos de bloqueo y etiquetado.
- Madurez del artefacto: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se documenta soporte de la comunidad ni mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-wind-turbine-technician
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-wind-turbine-technician
- Kits del autor: https://drbrentallenjensen.gumroad.com
- Modelo base: HuggingFaceTB/SmolLM2-1.7B (referenciado en la model card; no se incluye URL directa en la informacion proporcionada)
