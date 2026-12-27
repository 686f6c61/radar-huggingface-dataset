# jeongsang-ryu/ur-vla-500m

## Resumen

UR-VLA 500M es un modelo vision-language-action (VLA) de pequeno tamano desarrollado por UNICORN Racing, pensado para conducir un coche de carreras a escala 1/10 (plataforma RoboRacer / F1Tenth) en simulacion. Recibe una imagen de camara frontal de 512 x 320 pixeles, una instruccion en ingles y la velocidad propia, y devuelve un texto de razonamiento, 8 waypoints cada 0,3 m y una velocidad objetivo.

El modelo parte de SmolVLM2-500M-Video-Instruct de HuggingFaceTB y se ha ajustado de forma completa (salvo embeddings y capa de salida) sobre 57.600 imagenes simuladas con acciones generadas por un programa que conoce el estado exacto y etiquetas de razonamiento construidas con plantillas en ingles. Con 507.985.922 parametros (unos 508M, 1,0 GB en float16), demuestra que un VLA de menos de 1 GB puede ejecutar tareas de conduccion autonoma cooperativa (seguir, overtaking) en inferencia en torno a 3 GB de VRAM.

Es relevante porque empaqueta el razonamiento textual como capa intermedia real: al desactivar el texto, la tasa de exito cae de 96/96 a 48/48, 23/48, 29/48 y 43/48 segun el escenario, lo que convierte al modelo en una referencia publica y ligera para estudiar VLA y planificacion con trazas linguisticas. La integracion requiere la libreria `ur-vla` (no funciona solo con `transformers`), ya que las consultas de accion y la cabeza de accion estan fuera del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLM2-500M-Video-Instruct (vision-language transformer + cabeza de accion para waypoints y velocidad) |
| Parametros totales | 507.985.922 (~508M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se distribuye en float16; 1,0 GB) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de SmolVLM2-500M-Video-Instruct, manteniendo intactos los embeddings de palabras y la capa de salida. Sobre esa base se anaden la formulacion de consultas de accion y una cabeza de accion dentro del paquete `ur-vla`, que traduce la salida del VLM en 8 waypoints (x adelante, y izquierda) separados 0,3 m y una velocidad objetivo. La entrada visual es una unica imagen RGB uint8 de 512 x 320 con 62 grados de campo de vision vertical, camara situada a 0,365 m de altura e inclinada 15 grados hacia abajo.

El entrenamiento usa 57.600 imagenes simuladas generadas en circuito, etiquetadas con acciones de un controlador privilegiado que ve el estado exacto (teacher) y con etiquetas de razonamiento producidas a partir de plantillas en ingles. El conjunto se centra en escenarios de conduccion individual, seguimiento de un coche mas lento y adelantamiento; el modelo no ha visto ninguna pista real. No se documentan en la model card el numero de tokens, la composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion destacada es el uso de texto de razonamiento como canal intermedio obligatorio: las etiquetas textuales se generan con plantillas, y desactivarlas degrada significativamente la politica.

## Capacidades

- Generacion de trayectorias de conduccion: 8 waypoints cada 0,3 m y velocidad objetivo.
- Razonamiento textual explicito en ingles sobre la decision de conduccion.
- Conduccion cooperativa en simulacion: seguir, mantener carril, adelantar a un coche mas lento.
- Control multi-agente: los resultados incluyen escenarios con dos coches conducidos por el propio modelo.
- Seguimiento de instrucciones en lenguaje natural ("Go fast. Overtake slower cars.", "Drive normally. Stay behind the car ahead.").
- Condicionamiento por velocidad propia como entrada auxiliar.
- No dispone de tool calling, function calling ni soporte de agentes multi-paso segun la informacion disponible.
- No se reporta soporte multilingue: solo ingles.
- No se reporta vision de video ni audio; la entrada visual es una unica imagen frontal.

## Casos de uso

- Investigacion en VLA de bajo coste: punto de partida reproducible para estudios comparativos entre politicas con y sin razonamiento textual; su tamano de 508M permite experimentar en una sola GPU consumer.
- Ensenanza y laboratorio de conduccion autonoma: los escenarios de seguimiento y adelantamiento en pista simulada sirven para cursos de robotica y aprendizaje por imitacion.
- Desarrollo de controladores de RoboRacer / F1Tenth en simulacion: el modelo puede sustituir a un controlador basado en reglas en entrenamientos previos al despliegue real.
- Evaluacion de tecnicas de razonamiento supervisado: al haber sido entrenado con etiquetas de razonamiento plantilladas, permite analizar como el canal linguistico afecta el rendimiento de una politica de control.
- Comparacion frente a lineas base ligeras: el repositorio incluye `baseline_cnn/` como contraste, util para articulos que comparen VLA frente a CNN end-to-end.
- Prototipado rapido de entornos de simulacion: como el modelo responde a instrucciones en ingles, se puede usar para validar nuevos generadores de escenarios y metricas de exito sin contacto.
- Validacion de pipelines multimodales de robotica en entornos con poca VRAM: su uso de unos 3 GB permite ejecutarlo en portatiles con GPU moderada.

## Benchmarks y rendimiento

Resultados en tres pistas no vistas durante el entrenamiento, con arranques aleatorios y un retardo de decision simulado de 0,25 s. La metrica principal es el numero de ejecuciones sin contacto con el muro o con otro coche.

| Escenario | Contexto | UR-VLA | CNN pequena | UR-VLA sin texto | Teacher (estado exacto) | Adelantamientos UR-VLA | Velocidad media UR-VLA |
|---|---|---|---|---|---|---|---|
| En solitario | "Drive normally. Stay behind the car ahead." | 96/96 | 96/96 | 48/48 | 96/96 | – | 1,39 m/s |
| Seguir a un coche mas lento | "Drive normally. Stay behind the car ahead." | 96/96 | 95/96 | 23/48 | 96/96 | – | 0,64 m/s |
| Adelantar a un coche mas lento | "Go fast. Overtake slower cars." | 95/96 | 88/96 | 29/48 | 96/96 | 95/96 | 1,84 m/s |
| Dos coches conducidos por el modelo | "Go fast. Overtake slower cars." | 96/96 | 96/96 | 43/48 | 96/96 | 96/96 | 1,98 m/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u equivalentes) en la informacion disponible. El modelo solo se ha evaluado con metricas de conduccion en simulador.

## Requisitos de hardware

- VRAM estimada: en torno a 3 GB de memoria GPU en uso segun la model card, con pesos en float16 y un total de 1,0 GB en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM disponible; RTX 4090, A100 y H100 sobran con holgura, pero no son necesarias para un modelo de 508M parametros.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas; no hay datos publicados para inferencia solo en CPU.
- Opciones de despliegue: el modelo se carga mediante la libreria `ur-vla` (`Policy("jeongsang-ryu/ur-vla-500m")`), que incluye las consultas de accion y la cabeza de accion; no funciona con `transformers` por si solo, y no se detalla compatibilidad con vLLM, llama.cpp, Ollama, TGI ni cuantizacion GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada; el entorno de evaluacion impone un retardo de decision simulado de 0,25 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UR-VLA 500M | ~508M | no disponible | VLA para conduccion en simulacion (F1Tenth/RoboRacer) | apache-2.0 | Hugging Face + codigo en GitHub |
| SmolVLM2-500M-Video-Instruct (modelo base) | no disponible en la ficha | no disponible | VLM generico de imagen y video | no disponible en la informacion proporcionada | Hugging Face |
| CNN pequena de referencia (`baseline_cnn/`) | no disponible | no disponible | Politica de conduccion end-to-end sin texto | incluida en el repositorio `ur-vla` | GitHub |
| Otros VLA de robotica (por ejemplo, familias de modelos de conduccion y manipulacion de 3B a 7B) | no disponible | no disponible | VLA generales | variables | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar parametros, contexto ni rendimiento frente a modelos VLA externos. La comparacion disponible se limita a la linea base CNN del propio repositorio y al teacher con estado exacto, cuyos resultados figuran en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en simulacion, en pistas planas entre ductos, con un solo tipo de coche rival y velocidades de hasta 2 m/s. Nunca se ha conducido en un coche real.
- El modelo no debe usarse en vehiculos que puedan causar dano a personas.
- El razonamiento sigue las plantillas del conjunto de entrenamiento y no es razonamiento libre: no se debe interpretar el texto como justificacion causal fiable.
- Riesgo de alucinacion no cuantificado: no hay evaluacion publicada de consistencia entre el texto generado y la trayectoria resultante.
- Sesgos y fallos fuera de distribucion (cambios de iluminacion, texturas, obstaculos o tipos de coche no vistos) no han sido medidos.
- Idiomas: solo ingles en la instruccion natural.
- Contexto y capacidad de memoria: no disponible; el modelo esta disenado para una unica imagen por decision, no para historial multi-turno.
- Carga: no es compatible con `transformers` de forma directa; requiere instalar `ur-vla` y conviene revisar que la version del paquete coincida con el checkpoint.
- Licencia apache-2.0 en el repo del modelo; el uso comercial estaria permitido por esa licencia, pero los datos de entrenamiento, el simulador y las plantillas de razonamiento pueden tener sus propios terminos no detallados en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jeongsang-ryu/ur-vla-500m
- Codigo, simulador y resultados completos: https://github.com/unicorn-racing/ur-vla
- Resultados detallados: https://github.com/unicorn-racing/ur-vla#results
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Media (adelantamiento): https://raw.githubusercontent.com/unicorn-racing/ur-vla/main/media/overtake.gif
