# Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_20shot

## Resumen

DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_20shot es un checkpoint de politica visuomotora (VLA, Vision-Language-Action) para manipulacion robotica diestra de un solo brazo, desarrollado por Dexverse-CSI. Parte del modelo base SmolVLA, un VLA compacto orientado a control de robots con entrada visual y de lenguaje, y se ha ajustado durante 20.000 pasos sobre 54 celdas de entrenamiento (tarea, mano) con 50 demostraciones cada una, mas 20 demostraciones adicionales de cada una de las 6 celdas reservadas para evaluacion. El objetivo es medir la capacidad de aprendizaje few-shot y de generalizacion cross-embodiment: una misma politica debe operar con manos roboticas distintas (shadow, allegro, leap, sharpa, wuji, inspire) sobre tareas distintas (martillar, verter, agarrar, levantar tapas, abrir microondas, recoger cubos).

El checkpoint tiene 450.067.785 parametros (unos 450 M) en formato safetensors, con un repositorio de 0,9 GB, y se distribuye con la estructura de LeRobot (`pretrained_model`), lo que permite cargarlo directamente en el ecosistema LeRobot para inferencia sobre robots reales o simulados. La relevancia actual radica en que demuestra una mejora sustancial con solo 20 demostraciones por celda: la tasa de exito agregada en las 6 celdas reservadas pasa del 32,0 % (96/300, politica 0-shot) al 68,0 % (204/300, con 20-shot), mientras que el rendimiento en las 54 celdas de entrenamiento se mantiene practicamente estable (67,3 % frente a 65,8 %), lo que sugiere que el ajuste few-shot no degrada de forma apreciable lo ya aprendido.

La ficha se limita a los datos publicados en la model card y los metadatos del Hub. No se dispone de informacion sobre licencia, idiomas soportados ni detalles de la composicion exacta del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA; detalles internos de capas y atencion no disponibles |
| Parametros totales | 450.067.785 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (el modelo recibe instrucciones de tarea; no se detalla cobertura linguistica) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint de LeRobot `pretrained_model`) |
| Tamano del repositorio | 0,9 GB |
| Pipeline en el Hub | robotics |
| Espacio de manos | DexVerse_XL-VLA_space_single_right_held-out (congelado) |
| Entrenamiento | 20.000 pasos desde SmolVLA; 54 celdas x 50 demos + 20 demos por celda reservada |

## Arquitectura y entrenamiento

La politica es un VLA construido sobre SmolVLA, un modelo de accion visuomotora que combina un backbone de vision-lenguaje con un modulo de generacion de acciones (el detalle exacto de capas, heads y mecanismo de atencion no se especifica en la informacion proporcionada). El checkpoint pertenece a la familia XL-VLA de DexVerse para el brazo unico derecho (`single`) y se evalua en un espacio de manos congelado (`DexVerse_XL-VLA_space_single_right_held-out`), lo que implica que el modelo debe producir acciones compatibles con morfologias de mano muy distintas sin reentrenar el espacio de accion.

El entrenamiento es de tipo cotrain: 20.000 pasos sobre 54 celdas de entrenamiento con 50 demostraciones cada una, mas 20 demostraciones por cada una de las 6 celdas reservadas. No se menciona uso de RLHF, DPO ni otras tecnicas de alineacion, ni el numero total de tokens o frames procesados. La evaluacion se realiza con 50 episodios por celda y disposiciones iniciales nuevas, lo que da una medida de generalizacion posicional.

## Capacidades

- Generacion de acciones de manipulacion diestra para un brazo robotico a partir de observaciones visuales e instrucciones de tarea.
- Control cross-embodiment: la misma politica se evalua con seis manos distintas (shadow, allegro, leap, sharpa, wuji, inspire).
- Aprendizaje few-shot: mejora notable con solo 20 demostraciones por celda reservada.
- Ejecucion de tareas de contacto fisico: golpeo con martillo, vertido, agarre, levantamiento de tapa, apertura de microondas y recogida de cubos.
- Integracion con LeRobot: el checkpoint sigue la estructura `pretrained_model` del ecosistema, con `settings.json` y `CONVENTION.md`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo es una politica de control, no un agente conversacional.
- Capacidades multilingues: no disponibles.
- Modo thinking o etiquetas think: no disponible.

## Casos de uso

- Investigacion en generalizacion cross-embodiment: el modelo permite comparar, con un protocolo fijo de 50 episodios por celda, como se transfiere una politica entrenada en 54 celdas a manos no vistas cuando se anaden 20 demostraciones, sirviendo de linea base reproducible frente al checkpoint 0-shot.
- Ajuste rapido de politicas en laboratorio: con 20 demostraciones por tarea se obtiene una mejora del 32,0 % al 68,0 % en las celdas reservadas, lo que reduce el coste de recogida de datos frente a entrenar desde cero con 50 demos por celda.
- Manipulacion diestra con manos antropomorficas: las tareas de agarre (GraspPot:leap, 34/50) y recogida (PickCube:inspire, 46/50) son representativas de escenarios de pick-and-place con dedos articulados, utiles para prototipos de manipulacion fina.
- Tareas de contacto y herramientas: FunctionalHammerStrike:shadow (15/50) y LiftLid:sharpa (48/50) cubren golpeo y apertura de tapas, aplicables a bancos de pruebas de robotica de manipulacion con herramienta.
- Automatizacion de tareas domesticas simuladas: OpenMicrowave:wuji alcanza 48/50 en ambos regímenes, lo que lo hace adecuado como politica de referencia para entornos tipo cocina en simulacion antes de transferir a hardware.
- Benchmarking de metodos few-shot en robotica: el repositorio incluye `eval/metrics.json` con resultados por celda, lo que facilita la comparacion directa con otros metodos de adaptacion few-shot sobre SmolVLA.
- Verificacion de pipelines de despliegue LeRobot: al distribuirse como `pretrained_model` con `CONVENTION.md`, sirve para validar flujos de carga, normalizacion de observaciones y ejecucion de politicas en el stack de LeRobot.

## Benchmarks y rendimiento

Los unicos resultados publicados son las tasas de exito por celda reservada, con 50 episodios por celda y disposiciones iniciales nuevas, comparando la politica 0-shot con la 20-shot:

| Celda reservada (tarea:mano) | 0-shot | 20-shot |
|---|---|---|
| FunctionalHammerStrike:shadow | 0/50 | 15/50 |
| FunctionalPourCan:allegro | 7/50 | 13/50 |
| GraspPot:leap | 4/50 | 34/50 |
| LiftLid:sharpa | 31/50 | 48/50 |
| OpenMicrowave:wuji | 48/50 | 48/50 |
| PickCube:inspire | 6/50 | 46/50 |
| **Total 6 celdas reservadas** | **96/300 (32,0 %)** | **204/300 (68,0 %)** |
| 54 celdas de entrenamiento | 1816/2700 (67,3 %) | 1777/2700 (65,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de robotica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parametros en safetensors (precision completa o media), el peso ocupa del orden de 0,9 a 1,8 GB; el consumo real depende del backbone visual y de los buffers de observacion, no detallados. Como referencia, un checkpoint de 450 M en fp16 ronda 0,9 GB de pesos.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, cabe en GPUs consumer (RTX 3060 12 GB, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema de memoria; la latencia de control dependera del bucle de simulacion o del robot.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM, aunque no hay medicion publicada.
- Opciones de despliegue: LeRobot (formato nativo `pretrained_model`); no se indican soportes para vLLM, llama.cpp, Ollama o TGI, que no son el cauce habitual para politicas VLA.
- Latencia y throughput estimados: no disponibles; no se publican cifras de frecuencia de control ni de tiempo por episodio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_20shot | 450 M | No disponible | 204/300 (68,0 %) en 6 celdas reservadas; 1777/2700 (65,8 %) en 54 celdas | No disponible | Hugging Face (Dexverse-CSI) |
| DexVerse_single_XL-VLA_smolvla_held-out (0-shot) | No disponible | No disponible | 96/300 (32,0 %) en 6 celdas reservadas; 1816/2700 (67,3 %) en 54 celdas | No disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (modelo base) | No disponible en la informacion | No disponible | No disponible | No disponible | Referenciado como base del entrenamiento |

No se dispone de datos de otros VLA comparables (por ejemplo, de la misma categoria de manipulacion diestra) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Sesgos conocidos: no se documentan, pero el entrenamiento se limita a 54 celdas de tarea y mano y a un brazo unico derecho, por lo que la generalizacion fuera de esa distribucion no esta garantizada.
- Riesgo de alucinacion en el sentido de acciones erroneas: el modelo puede ejecutar trayectorias no validas fisicamente; las tasas de exito por celda (por ejemplo, FunctionalPourCan:allegro con 13/50) muestran que hay tareas con rendimiento bajo incluso tras el ajuste few-shot.
- Limitaciones de contexto e idioma: no se especifica la longitud de contexto ni la cobertura linguistica de las instrucciones; las instrucciones de tarea parecen estar limitadas al conjunto de tareas del benchmark.
- Caveat de evaluacion: las cifras provienen de 50 episodios por celda con disposiciones iniciales nuevas, pero no se detalla si son en simulacion o en hardware real, ni la varianza entre ejecuciones.
- Dependencia del espacio de manos congelado (`DexVerse_XL-VLA_space_single_right_held-out`): cambiar de espacio de accion o de configuracion de mano invalida el checkpoint.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo recien publicado, sin validacion independiente de la comunidad.
- No se documentan requisitos de seguridad fisica para la ejecucion en robots reales.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_few-shot_cotrain_20shot
- Politica 0-shot de referencia: https://huggingface.co/Dexverse-CSI/DexVerse_single_XL-VLA_smolvla_held-out
- Espacio de manos congelado: https://huggingface.co/Dexverse-CSI/DexVerse_XL-VLA_space_single_right_held-out
- Resultados por celda: `eval/metrics.json` dentro del repositorio
- Convenciones del checkpoint: `CONVENTION.md` dentro del repositorio
