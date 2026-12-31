# learner1119/act-square-demo-quality-1231

## Resumen

Repositorio de politicas de imitacion ACT (Action Chunking Transformer) entrenadas en el entorno simulado Square de robomimic, publicado por el usuario learner1119 bajo el identificador `act-square-demo-quality-1231`. No es un modelo de lenguaje, sino un conjunto de checkpoints de control robotico obtenidos con LeRobot sobre demostraciones de distinta calidad, con el objetivo de comparar el efecto de la calidad y el filtrado de las demostraciones en el rendimiento de la politica final.

La configuracion citada en la model card es homogenea entre variantes: backbone ResNet18, dos camaras como entrada visual, chunk de accion de 40 pasos a 20 Hz, 50 000 pasos de entrenamiento, batch de 128 y semillas 101 a 103. Las politicas difieren unicamente en las demostraciones empleadas (`v0`, `v4c`, `v10c`, `mixB`, `v10n`, `v4n`), lo que convierte este repositorio en un experimento controlado sobre recoleccion de datos.

Su relevancia radica en que permite evaluar de forma replicable como afectan el ruido de accion en las demos y el recorte de segmentos estaticos (las variantes `_before` conservan los instantes en los que ni la mano ni los dedos se mueven; el resto los elimina) al rendimiento en una tarea de manipulacion robótica de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18, politica de imitacion para control robotico |
| Parametros totales | no disponible (repo de 7,6 GB con multiples variantes: `v0`, `v4c`, `v10c`, `mixB`, `v10n`, `v4n`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; chunk de accion de 40 pasos a 20 Hz en el entorno robomimic Square |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robotico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible en la informacion proporcionada (repo de 7,6 GB; checkpoints de LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking Transformer) es una politica de imitacion que predice bloques de acciones futuras ("chunks") en lugar de una accion individual, lo que reduce el horizonte efectivo de planificacion y mitiga el error acumulado en tareas de manipulacion. En esta version el backbone visual es ResNet18 y la entrada consta de dos camaras, tal como se indica en la model card.

El entrenamiento se realizo con 50 000 pasos y batch 128, repitiendo el protocolo para las semillas 101, 102 y 103. Cada variante se entreno sobre un conjunto de demostraciones distinto: `v0` con 200 demostraciones del primer codigo de recoleccion; `v4c` y `v10c` con 200 demostraciones de codigo reparado (versiones 1 y 4 respectivamente); `mixB` con 100 demostraciones de la version 4 con ruido de accion y 100 del codigo original; `v10n` y `v4n` con ruido de accion sobre las versiones 4 y 1 sin recorte de segmentos. Las variantes `_before` mantienen los instantes en los que ni la mano ni los dedos se mueven, mientras que el resto los elimina. No se menciona uso de RLHF, DPO ni tecnicas de refinamiento por preferencias.

## Capacidades

- Prediccion de chunks de 40 acciones a 20 Hz para control de un brazo y mano robotizados en simulacion.
- Manipulacion guiada por vision con dos camaras como entrada.
- Ejecuccion de politicas de imitacion entrenadas en el entorno robomimic Square (tarea de encajar un cuadrado).
- Comparacion experimental de calidad de datos: el repositorio agrega variantes que aislann el efecto del ruido de accion y del recorte de segmentos estaticos.
- Evaluacion multi-semilla (101, 102, 103) para medir varianza de entrenamiento.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Estudio de calidad de datos en imitacion robotica: entrenar y evaluar las seis variantes del repositorio para cuantificar cuanto degrada el ruido de accion en las demostraciones el exito en Square.
- Benchmark de preprocesado de demos: comparar las variantes `_before` (que conservan pausas) frente a las que recortan segmentos estaticos, para decidir si el filtrado mejora o perjudica la politica.
- Reproduccion de experimentos LeRobot: usar los checkpoints con las semillas 101-103 para replicar curvas de aprendizaje y reportar medias y desviaciones.
- Linea base para nuevas politicas: emplear `v10c` o `v4c` como referencia al evaluar modelos de difusion o transformers de mayor tamano en Square.
- Formacion y docencia: ejemplo conciso de ACT con ResNet18 y chunk 40 a 20 Hz para explicar el diseno de politicas de imitacion con vision.
- Analisis de robustez a ruido: usar `mixB` como caso intermedio para estudiar como se comporta una politica entrenada con datos parcialmente corruptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta tasas de exito en Square ni comparaciones numericas entre variantes.

## Requisitos de hardware

- Repo de 7,6 GB que agrupa varias variantes; el espacio en disco necesario depende de cuantos checkpoints se descarguen.
- Un checkpoint individual de ACT con ResNet18 y dos camaras es ligero: la inferencia cabe en una GPU de consumo (RTX 3090, RTX 4090) con holgura.
- Para entrenamiento (50 000 pasos, batch 128, dos camaras) se recomienda una GPU A100 o H100; tambien es viable en RTX 4090 con batch reducido.
- Opciones de despliegue: inferencia mediante LeRobot; no constan formatos GGUF ni soporte declarado de vLLM, TGI, llama.cpp u Ollama, por tratarse de un modelo de control robotico.
- Latencia y throughput: no disponibles. El chunk de 40 acciones a 20 Hz implica predicciones cada 2 segundos de trayectoria, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act-square-demo-quality-1231` | no disponible | chunk 40 a 20 Hz | no disponible | no disponible | Hugging Face, 0 descargas, 0 likes |
| ACT original (Zhao et al., 2023) | no disponible | chunks de accion | publicado en paper ALoha/ACT | no disponible | codigo abierto, repo oficial |
| Politicas de difusion (Diffusion Policy) | no disponible | horizonte de accion | publicado en paper | no disponible | abierto |
| Otras politicas LeRobot para robomimic | no disponible | variable | no disponible | variable | Hugging Face |

No se dispone de resultados comparativos numericos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (robomimic Square); no hay evidencia de transferencia a robot real.
- Solo dispone de evaluacion multi-semilla; no se publican tasas de exito, por lo que no es posible cuantificar el impacto de cada variante de datos.
- La licencia no esta declarada en Hugging Face, lo que impide confirmar si se permite uso comercial o redistribucion.
- No se especifican los idiomas ni metadatos de idioma; los tags se limitan a `region:us`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento simbolico.
- Sin descargas ni likes, el repositorio no tiene validacion de la comunidad; debe tratarse como material experimental.
- Las diferencias entre variantes dependen del codigo de recoleccion de datos, que no se incluye en la informacion proporcionada, lo que dificulta la replicacion exacta.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-square-demo-quality-1231
- Repo oficial de ACT (referencia de arquitectura): https://github.com/tonyzhaozh/act
- LeRobot (framework de entrenamiento citado): https://github.com/huggingface/lerobot
- robomimic (entorno Square): https://robomimic.github.io/
- No se encontraron otros enlaces en la informacion proporcionada.
