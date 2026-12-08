# diwank/reachy-mini-gesture-intent-lora-v8-20261117

## Resumen

El modelo `diwank/reachy-mini-gesture-intent-lora-v8-20261117` es un adaptador LoRA (PEFT) construido sobre el modelo base `binhpham/reachy-mini-motion-planner-4b`, un planificador de movimiento de 4.000 millones de parametros orientado al robot humanoide Reachy Mini. El adaptador, desarrollado por el usuario diwank (creatorrr), resuelve un problema muy concreto: transformar una instruccion en lenguaje natural y una pose de reposo en una "intencion de gesto" que despues se compila en una receta relativa y se ejecuta como una trayectoria a 25 Hz. No es un modelo de proposito general, sino un componente especializado dentro de un pipeline de generacion de movimiento robotico.

La relevancia de esta version (v8, paso 20 del entrenamiento) radica en la mejora sustancial frente al planificador anterior de receta directa: en la evaluacion numerica sobre 200 tareas reservadas de diez familias de gestos, el pipeline v8 alcanzo un 90,38 % de exito conjunto de tarea y seguridad, frente al 28,25 % del planificador por defecto del paquete. El adaptador tiene un tamano de repositorio de 0,1 GB, lo que es coherente con un LoRA de rango bajo sobre un modelo de 4B.

Conviene subrayar que todas las metricas publicadas corresponden a replay numerico, no a validacion fisica en el robot. El propio autor indica que la aceptacion fisica requiere una evaluacion presencial. La model card no proporciona informacion sobre licencia, idiomas soportados ni pipeline de Hugging Face, lo que limita su uso en produccion sin contacto previo con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `binhpham/reachy-mini-motion-planner-4b`; rango y alpha no disponibles |
| Parametros totales | No disponibles para el adaptador; modelo base de 4.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (repo en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo PEFT que se aplica sobre el planificador `reachy-mini-motion-planner-4b`. El pipeline completo, segun la model card, tiene tres etapas: (1) el modelo lee una instruccion y una pose asentada y extrae una intencion de gesto; (2) un compilador convierte esa intencion en una receta relativa; (3) un generador de residuos produce la trayectoria final a 25 Hz. El adaptador v8 corresponde al paso 20 del entrenamiento, seleccionado por criterios de promocion sobre desarrollo y test.

La innovacion principal no es arquitectonica sino de descomposicion de la tarea: en lugar de pedir al modelo que genere directamente la receta (planificador "direct-recipe"), se le pide que extraiga una intencion de gesto abstracta y que sea el compilador quien la materialice. Esa separacion explica la mejora de +62,12 puntos porcentuales en exito conjunto (intervalo de confianza del 95 %: +53,00 a +70,88), calculada con bootstrap sobre 50 grupos completos de 200 tareas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La latencia media del planificador y compilador fue de 1,801 s para el candidato seleccionado, frente a 2,834 s del planificador por defecto.

## Capacidades

- Extraccion de intencion de gesto a partir de instrucciones en lenguaje natural y una pose de reposo ("settled pose").
- Generacion de recetas relativas de movimiento que un compilador externo traduce a trayectorias.
- Produccion de trayectorias a 25 Hz mediante el generador de residuos del pipeline.
- Cobertura de diez familias de gestos individuales evaluadas (las familias concretas no se detallan en la informacion disponible).
- Razonamiento de estado: el modelo es "state-aware", es decir, condiciona la intencion a la pose actual del robot.
- Integracion mediante API y CLI documentadas en el repositorio del paquete (`USAGE.md`).
- No hay evidencia de soporte de tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Control gestual de Reachy Mini en demostraciones: el adaptador traduce ordenes como "saluda" o "senala a la izquierda" en intenciones que el compilador convierte en trayectorias a 25 Hz, lo que permite prototipar interacciones sin escribir cinematica a mano.
- Investigacion en HRI (interaccion humano-robot): sirve como modulo de intencion reproducible en experimentos que comparan planificadores directos frente a planificadores con compilador intermedio, gracias a sus metricas de exito conjunto y seguridad.
- Generacion de gestos condicionada al estado: al ser state-aware, puede usarse en secuencias donde la pose de partida cambia entre gestos, evitando transiciones fisicamente invalidas.
- Evaluacion de seguridad en replay numerico: el pipeline reporta violaciones de amplitud y errores de endpoint, lo que permite filtrar recetas peligrosas antes de ejecutarlas en hardware.
- Prototipado rapido de nuevas familias de gestos: el flujo instruccion → intencion → receta → trayectoria reduce el ciclo de iteracion frente a la programacion manual de keyframes.
- Docencia y divulgacion en robotica: el paquete con API y CLI facilita demostraciones reproducibles de generacion de movimiento con modelos de lenguaje, sin necesidad de GPU de gama alta para el adaptador.
- Integracion en pipelines de prueba automatizada: el replay numerico sobre tareas reservadas permite regresionar cambios del planificador en CI antes de la validacion fisica.

## Benchmarks y rendimiento

Resultados de replay numerico sobre 200 tareas reservadas en diez familias de gestos individuales, segun la model card:

| Metrica | Planificador por defecto | Planificador de intencion seleccionado (v8, paso 20) |
|---|---:|---:|
| Exito conjunto de tarea y seguridad | 28,25 % | 90,38 % |
| Seguridad bruta | 88,00 % | 90,38 % |
| Seguridad en reproduccion | 100,00 % | 99,00 % |
| Conjunto natural | 38,00 % | 81,00 % |
| Conjunto explicito | 18,50 % | 99,75 % |
| Cobertura de recetas | 100,00 % | 99,00 % |
| Latencia media planificador + compilador | 2,834 s | 1,801 s |

La diferencia pareada en exito conjunto fue de +62,12 puntos porcentuales (IC 95 %: +53,00 a +70,88), con bootstrap sobre 50 grupos completos de 200 tareas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no tendrian sentido para este modelo especializado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 0,1 GB; el modelo base de 4B requiere aproximadamente 8 GB en fp16 y en torno a 2,5-3 GB en cuantizacion de 4 bits, aunque no se publican pesos cuantizados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, una RTX 4090 (24 GB) o una A100/H100 son suficientes para fp16; una GPU consumer de 8-12 GB podria servir con cuantizacion, pero no hay artefactos GGUF publicados.
- Cabe en GPU consumer: probablemente si para el modelo base en cuantizacion, pero el adaptador no incluye pesos cuantizados y no se confirma compatibilidad con llama.cpp u Ollama.
- Opciones de despliegue: PEFT sobre el modelo base; el paquete de referencia ofrece API y CLI propias (`reachy-motion-generator`). No se documenta soporte de vLLM ni TGI.
- Latencia: 1,801 s de media para planificador y compilador en la configuracion evaluada. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda realizada. La comparativa mas relevante es interna al propio proyecto:

| Alternativa | Enfoque | Exito conjunto | Latencia media | Licencia |
|---|---|---:|---:|---|
| Planificador direct-recipe (paquete por defecto) | Instruccion → receta directa | 28,25 % | 2,834 s | No disponible |
| Este adaptador v8 (paso 20) | Instruccion → intencion → receta → trayectoria | 90,38 % | 1,801 s | No disponible |

Otros planificadores de movimiento robotico de codigo abierto no estan documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las metricas son de replay numerico; la calidad fisica del movimiento requiere una evaluacion presencial en el robot, segun el propio autor.
- La evaluacion cubre diez familias de gestos "familiares"; el comportamiento en gestos no vistos no esta documentado.
- La seguridad en reproduccion baja del 100,00 % al 99,00 % y la cobertura de recetas del 100,00 % al 99,00 %: el nuevo planificador no domina en todas las metricas.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no disponibles; el modelo esta orientado a instrucciones de gestos y no a conversacion general.
- No hay informacion sobre sesgos, riesgo de alucinacion en el sentido generativo ni comportamiento fuera de dominio.
- El adaptador depende de un modelo base concreto (`binhpham/reachy-mini-motion-planner-4b`) y de un compilador y generador de residuos especificos del paquete; no es portable a otros pipelines sin adaptacion.
- Solo 46 descargas y 0 likes en el momento de la consulta: proyecto de investigacion con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diwank/reachy-mini-gesture-intent-lora-v8-20261117
- Modelo base: https://huggingface.co/binhpham/reachy-mini-motion-planner-4b
- Dataset y experimento: https://huggingface.co/datasets/diwank/reachy-mini-gesture-intent-v8-20261117
- Informe de evaluacion: https://huggingface.co/datasets/diwank/reachy-mini-gesture-intent-v8-20261117/blob/1fd034f9bab46daf65b7b938f0f4f9bbaaa0c18e/report.md
- Repositorio del paquete (revision fijada): https://github.com/creatorrr/reachy-motion-generator/tree/ac7fce7192b77686bd4ed0038f7d4a369fc926a1
- Uso de API y CLI: https://github.com/creatorrr/reachy-motion-generator/blob/ac7fce7192b77686bd4ed0038f7d4a369fc926a1/USAGE.md
- Configuracion fijada del pipeline: https://github.com/creatorrr/reachy-motion-generator/blob/ac7fce7192b77686bd4ed0038f7d4a369fc926a1/default_pipeline.json
- Model card original (revision anterior): https://huggingface.co/diwank/reachy-mini-gesture-intent-lora-v8-20261117/blob/a2614e5ba490e4353854b604d7da6237dbe03552/README.md
