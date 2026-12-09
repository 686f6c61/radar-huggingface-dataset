# aarochu/halo-ci-diagnosis-qwen3-4b

## Resumen

Halo CI Diagnosis Qwen3-4B es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario aarochu, orientado especificamente a la diagnosis automatica de ejecuciones de integracion continua (CI) fallidas. El modelo actua como un agente que lee los logs de build mediante herramientas, identifica la causa raiz del fallo, cita las lineas del log que la evidencian y declara su nivel de confianza en el diagnostico. Se trata de un modelo denso de 4.022 millones de parametros con licencia Apache 2.0.

El entrenamiento se realizo con GRPO online (la infraestructura denominada Halo) sobre el modelo base, con una funcion de recompensa descompuesta que pondera formato de respuesta, acierto de la causa, aceptacion de la evidencia y calibracion, evaluada por un grader basado en LLM. El resultado es un modelo especializado que mejora de forma sustancial al base en la tarea: 69 % de acierto en la causa raiz frente al 26 % del Qwen3-4B original, sobre 13 casos no vistos y 4 intentos por caso.

Su relevancia practica radica en que demuestra que un modelo de 4B parametros, con RL sobre una recompensa bien disenada, puede acercarse a modelos mucho mayores (Qwen3-235B-A22B alcanza 76 % de acierto) en una tarea de dominio estrecho como el diagnostico de fallos de CI, lo que lo hace desplegable en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros, y se ajusta mediante GRPO (Group Relative Policy Optimization) online con la infraestructura Halo. El entrenamiento se ejecuto durante 50 de los 100 pasos previstos, con tasa de aprendizaje 1e-6, coeficiente KL beta de 0.04, 8 generaciones por prompt, hasta 12 turnos de uso de herramientas por episodio, semilla 42 y 2 GPU H200. El agente dispone de herramientas para leer los logs de build antes de emitir su diagnostico.

La recompensa es descompuesta y evaluada por un grader LLM: 0,1 por formato de respuesta correcto, 0,4 por acertar la causa raiz, 0,3 por evidencia aceptada y 0,1 por calibracion de la confianza declarada. La variante de grader utilizada es la "v7 decomposed". El autor indica que una segunda semilla de entrenamiento alcanzo recompensas medias de 0,300-0,346, lo que respalda la robustez de la mejora sobre el modelo base, aunque las diferencias entre variantes de grader no resultan concluyentes.

## Capacidades

- Diagnostico de fallos de CI: identifica la causa raiz de una ejecucion fallida a partir de sus logs de build.
- Uso de herramientas (tool calling): el agente lee los logs mediante herramientas, con hasta 12 turnos de interaccion por episodio.
- Citacion de evidencia: intenta citar las lineas concretas del log que demuestran la causa detectada.
- Calibracion de confianza: declara un nivel de confianza asociado al diagnostico emitido.
- Razonamiento multi-paso orientado a agentes: el flujo de lectura de logs, sintesis y respuesta requiere varios pasos encadenados.
- Generacion de texto y razonamiento general: heredados del modelo base Qwen3-4B-Instruct-2507.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Triaje automatico de pipelines CI: integrado como paso posterior a un fallo de build, el modelo lee el log y devuelve la causa raiz con evidencia, reduciendo el tiempo que un ingeniero dedica a revisar trazas largas.
- Asistente en pull requests: al detectar un check fallido, el agente publica un comentario con el diagnostico y las lineas relevantes del log, acelerando la iteracion del autor del cambio.
- Enrutamiento de incidencias: la causa raiz y la confianza declarada permiten clasificar el fallo (dependencia, test, configuracion, infraestructura) y asignarlo al equipo correspondiente de forma automatica.
- Reduccion de ruido en alertas: al exigir evidencia citada y calibracion, el modelo puede filtrar falsos positivos antes de escalar una alerta a guardia.
- Analisis post-mortem: agregacion de diagnosticos sobre historicos de fallos para identificar patrones recurrentes en la infraestructura de CI.
- Formacion y documentacion interna: generar explicaciones de fallos frecuentes a partir de logs reales para bases de conocimiento de ingenieria.
- Evaluacion comparativa de agentes: servir como referencia ligera en experimentos de RL para tareas de diagnostico, dado su bajo coste de despliegue frente a modelos de 20B o 235B.

## Benchmarks y rendimiento

Resultados en 13 casos no vistos, 4 intentos por caso, juez binario:

| Modelo | Recompensa media | Acierto de causa |
|---|---|---|
| Qwen3-4B base | 0,150 | 26 % |
| **Halo CI Diagnosis Qwen3-4B** | **0,367** | **69 %** |
| Qwen3-235B-A22B | 0,437 | 76 % |
| Gemma 4 26B-A4B | 0,281 | 70 % |
| gpt-oss-20b | 0,223 | 65 % |
| Mistral Small 3.2 24B | 0,175 | 38 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 8 GB solo para pesos, mas cache KV y overhead del runtime; en cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en 2 x H200; para inferencia basta una GPU con 8-16 GB de VRAM. Una RTX 4090 (24 GB) permite FP16 con contexto amplio; una RTX 3060 de 12 GB o similar es suficiente en cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en cuantizacion, y en 16 GB o mas en precision completa.
- Opciones de despliegue: vLLM o TGI para servicio con tool calling; llama.cpp u Ollama para entornos locales; el formato publicado es safetensors, por lo que la conversion a GGUF requiere un paso adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media | Acierto de causa | Licencia |
|---|---|---|---|---|---|
| Halo CI Diagnosis Qwen3-4B | 4,02B | no disponible | 0,367 | 69 % | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0,150 | 26 % | Apache 2.0 |
| Gemma 4 26B-A4B | 26B (4B activos) | no disponible | 0,281 | 70 % | no disponible |
| gpt-oss-20b | 20B | no disponible | 0,223 | 65 % | no disponible |
| Mistral Small 3.2 24B | 24B | no disponible | 0,175 | 38 % | no disponible |
| Qwen3-235B-A22B | 235B (22B activos) | no disponible | 0,437 | 76 % | no disponible |

## Limitaciones y advertencias

- La evidencia citada rara vez es aceptada por el juez (0 %): el modelo localiza la causa pero tiende a citar lineas ruidosas o poco representativas del log.
- El entrenamiento se detuvo en el paso 50 de 100, por lo que el modelo puede estar por debajo de su potencial maximo.
- Las diferencias entre variantes de grader no son concluyentes; solo la mejora sobre el modelo base se considera robusta (segunda semilla: 0,300-0,346 de recompensa media).
- Evaluacion limitada a 13 casos no vistos y 4 intentos por caso: muestra pequena, sin intervalos de confianza publicados.
- Especializado en diagnosis de CI: su rendimiento en tareas generales puede haberse degradado respecto al modelo base por el ajuste con RL.
- Idiomas soportados no declarados; el comportamiento fuera del ingles (idioma de los logs de CI habitual) no esta caracterizado.
- Riesgo de alucinacion en la causa raiz cuando los logs son ambiguos o incompletos; la confianza declarada debe tratarse como senal auxiliar, no como garantia.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio propio antes de produccion.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aarochu/halo-ci-diagnosis-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
