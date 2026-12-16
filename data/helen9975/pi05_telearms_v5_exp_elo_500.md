# helen9975/pi05_telearms_v5_exp_elo_500

## Resumen

`pi05_telearms_v5_exp_elo_500` es un checkpoint de ajuste fino completo del modelo fundacional de robotica pi05 (`lerobot/pi05_base`), desarrollado por el usuario helen9975 y publicado en Hugging Face bajo la libreria LeRobot. El modelo esta especializado en manipulacion bimanual simulada con brazos YAM: se ha entrenado sobre 5.000 demostraciones simuladas repartidas en 10 tareas, con 3.414.293 fotogramas a 30 Hz y tres camaras de 224x224.

Se trata de una de las ejecuciones de escalado de datos de la serie v5 (selecciones Random, Elo y Score a 50/100/500/1000/1500 demostraciones por tarea), todas con la misma receta y el mismo presupuesto de 15,36 millones de muestras, lo que permite compararlas entre si. El checkpoint final corresponde al paso 30.000 y tiene 4.143.404.816 parametros en safetensors, con un tamano de repositorio de 9,4 GB.

Su relevancia es acotada: es un artefacto de investigacion experimental, no evaluado todavia en simulacion, con 0 descargas y 0 likes, y sin licencia ni idiomas declarados. Resulta util como referencia para estudiar el efecto de la seleccion de datos por ELO en el ajuste fino de politicas de robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (modelo fundacional de robotica de LeRobot, con LLM, vision y action expert) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpeta `pretrained_model/` del checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ha sometido a un ajuste fino completo que abarca el LLM, el modulo de vision y el action expert, en precision bf16 con gradient checkpointing. Las acciones se representan en chunks de 50 pasos, con acciones relativas y pinzas absolutas. El entrenamiento se realizo sobre el dataset `mliu48/telearms-yam-cube-v5-exp-elo-500` (revision `c4ea5912`), compuesto por 5.000 demostraciones simuladas bimanuales YAM de 10 tareas, con 3.414.293 fotogramas a 30 Hz, tres camaras de 224x224 y sin aleatorizacion de dominio.

La seleccion de datos es el eje del experimento: se toman 500 demostraciones por tarea, las primeras 500 en orden de UUID (orden aleatorio) del conjunto ELO-1500, que a su vez muestrea 1.500 demostraciones por tarea del tercio superior segun el ELO del jugador en el momento de la grabacion, restringido a demostraciones exitosas con puntuacion y ELO de jugador calificado. Los conjuntos ELO son anidados (ELO-50 contenido en ELO-100, y asi sucesivamente hasta ELO-1500). Se usaron variantes de prompt por tarea (`meta/task_prompt_variants.json`) y no se reservaron episodios de validacion, por lo que no existe perdida de validacion.

El regimen de entrenamiento fue: 8 x H100 en un nodo, batch de 64 por GPU (global 512), 30.000 pasos equivalentes a 15,36 millones de muestras; AdamW con beta 0,9 y 0,95, weight decay 0,01, LR pico 1e-4 (2,5e-5 x sqrt(512/32)), 1.000 pasos de warmup y decaimiento coseno hasta 1e-5 en 30.000 pasos. La perdida de entrenamiento reciente reportada es 0,013. El codigo base es `helen9975/RoboEval-telearms`, rama `PI05_training` en el commit `9dc9e9f`, con cambios locales (guardas de NaN, correccion de logging con PyAV para acelerar la carga de datos y minimo de episodios por tarea configurable), sobre LeRobot 0.6.1 en el commit `e40b58a8` con el parche del repositorio (`tools/install_lerobot_patch.py`).

## Capacidades

- Generacion de politicas de accion para manipulacion robotica bimanual en simulacion, con chunks de 50 pasos y acciones relativas con pinzas absolutas.
- Procesamiento visual multimodal a partir de tres camaras de 224x224.
- Ejecucion de 10 tareas distintas de manipulacion (el detalle de las tareas no esta disponible en la informacion proporcionada).
- Condicionamiento por prompt de tarea, con variantes de prompt por tarea definidas en `meta/task_prompt_variants.json`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision generativa, audio): no disponibles; la vision se limita a la entrada de observacion de las camaras.

## Casos de uso

- Investigacion sobre escalado de datos en robotica: el checkpoint permite comparar, con la misma receta y presupuesto de 15,36 millones de muestras, el efecto de seleccionar demostraciones por ELO frente a seleccion aleatoria o por puntuacion en la serie v5.
- Reentrenamiento y reproduccion de experimentos: al publicarse el codigo, la rama y los commits exactos, se puede reproducir el ajuste fino completo sobre 8 x H100 con batch global de 512 y 30.000 pasos.
- Punto de partida para ajuste fino en tareas bimanuales YAM: el modelo ya ha visto 10 tareas con tres camaras y acciones en chunks de 50 pasos, por lo que sirve como inicializacion para nuevas tareas del mismo dominio simulado.
- Estudio de seleccion de datos por calidad del demostrador: la definicion anidada de los conjuntos ELO-50 a ELO-1500 permite analizar la relacion entre el ELO del jugador y el rendimiento de la politica resultante.
- Analisis de perdida y estabilidad de entrenamiento: con perdida reciente de 0,013 y guardas de NaN documentadas, es un caso practico para estudiar convergencia en ajuste fino completo de pi05.
- Evaluacion comparativa de checkpoints intermedios y finales: al tratarse del checkpoint final del paso 30.000, se puede contrastar con otros miembros de la serie v5 (Random, Elo, Score) bajo el mismo presupuesto de muestras.
- Referencia para pipelines de LeRobot: el repositorio incluye el parche de LeRobot 0.6.1 y la correccion de logging con PyAV, utiles para montar un entorno de entrenamiento con carga de datos acelerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el modelo no ha sido evaluado todavia en simulacion. El unico dato de rendimiento reportado es la perdida de entrenamiento reciente: 0,013.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 4.143.404.816 parametros en bf16, el peso del modelo ocupa aproximadamente 8,3 GB, a lo que hay que sumar el estado de inferencia y las tres entradas de camara de 224x224; no se han publicado cifras medidas.
- GPU recomendadas: no disponible. El entrenamiento se realizo en 8 x H100 en un nodo, con batch de 64 por GPU y gradient checkpointing en bf16.
- Encaje en GPU de consumo: no disponible; no hay datos publicados de inferencia en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: la libreria declarada es LeRobot, con los pesos en `pretrained_model/` en formato safetensors. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_exp_elo_500` | 4.143.404.816 | no disponible | sin evaluar en simulacion; perdida de entrenamiento 0,013 | no disponible | publico en Hugging Face, 0 descargas, 0 likes |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | no disponible | publico en Hugging Face (modelo base del ajuste fino) |
| Otros miembros de la serie v5 (Random, Elo, Score a 50/100/500/1000/1500) | no disponible | no disponible | no disponible | no disponible | referenciados en la model card, sin enlaces directos |

La comparativa se limita al modelo base y a los otros miembros de la misma serie de escalado de datos; no se dispone de datos de rendimiento ni de especificaciones completas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido evaluado en simulacion, por lo que no existe evidencia publicada de su rendimiento en las 10 tareas entrenadas.
- No se reservaron episodios de validacion, de modo que no hay perdida de validacion ni medida de generalizacion fuera de las demostraciones de entrenamiento.
- Los datos son exclusivamente simulados y sin aleatorizacion de dominio; no hay indicios de transferencia a robot real.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- El repositorio tiene 0 descargas y 0 likes, y el autor no ha publicado documentacion adicional; el soporte y el mantenimiento no estan garantizados.
- El checkpoint depende de una version concreta de LeRobot (0.6.1 en el commit `e40b58a8`) y de un parche especifico del repositorio, lo que puede complicar la reproduccion exacta.
- La seleccion ELO-500 se define como las primeras 500 demostraciones en orden de UUID del conjunto ELO-1500, es decir, un orden aleatorio; no es una seleccion determinista por ELO exacto, lo que introduce variabilidad entre ejecuciones.
- Los parametros activos, la longitud de contexto, los idiomas y las cuantizaciones no estan disponibles, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_exp_elo_500
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-500
- Dataset ELO-1500: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-exp-elo-1500
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Codigo de entrenamiento: repositorio `helen9975/RoboEval-telearms`, rama `PI05_training`, commit `9dc9e9f` (sin URL directa en la informacion proporcionada)
- LeRobot 0.6.1, commit `e40b58a8` (sin URL directa en la informacion proporcionada)
