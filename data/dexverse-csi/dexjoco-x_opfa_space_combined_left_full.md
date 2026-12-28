# Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_full

## Resumen

DexJoCo-X_OPFA_space_combined_left_full es un checkpoint de política para manipulación diestra en robótica, publicado por Dexverse-CSI dentro del benchmark DexJoCo-X. Corresponde a la mano izquierda de una política combinada capaz de operar tanto en tareas de un solo brazo como bimanuales. El modelo se libera como un «space» (espacio latente) asociado a la mano OPFA, representado por sus primeras 32 coordenadas principales de un latente de 1024 dimensiones.

El repositorio es muy ligero (0,1 GB), lo que sugiere un artefacto de pesos pequeño o un mapeo latente más que una red de gran tamaño, aunque no se especifica la arquitectura concreta. La model card indica que se entrenó sobre 21 celdas de entrenamiento y ninguna celda reservada (*held-out*), lo que implica que no se ha reportado una evaluación de generalización fuera de las condiciones de entrenamiento. Se complementa con un modelo simétrico para la mano derecha, `DexJoCo-X_OPFA_space_combined_right_full`.

Su relevancia actual reside en que aborda el problema de *cross-embodiment* (transferencia entre distintas morfologías de mano robótica) mediante un espacio latente compartido, lo que permite reutilizar una única política para configuraciones de mano diferentes. La información pública disponible es muy escasa: no hay licencia, idiomas, benchmarks ni especificaciones de arquitectura declarados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (espacio latente OPFA de 1024-D reducido a 32 coordenadas principales; arquitectura de red no declarada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de robótica, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB; no se indica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

La model card define el artefacto como un espacio latente de la mano OPFA de 1024 dimensiones, utilizado en sus 32 coordenadas principales. Esta representación actúa como interfaz común entre morfologías distintas de mano, de forma que la política aprende sobre un espacio de acción/estado compartido en lugar de sobre articulaciones específicas de un robot concreto. No se detalla la red que consume o produce dicho latente (tipo transformer, MLP o política basada en difusión), ni su número de capas o parámetros.

En cuanto al entrenamiento, se declaran 21 celdas de entrenamiento que cubren tareas de un brazo y bimanuales, y **ninguna celda reservada**: todas las celdas disponibles se usaron para entrenar y no hay un conjunto de validación separado. Los hiperparámetros y ajustes de entrenamiento se encuentran en el archivo `settings.json` del repositorio. No se informa del número de demostraciones, del simulador o del entorno físico empleado, ni de si hubo fases de *reinforcement learning*, imitación o ajuste por preferencias.

Este checkpoint corresponde exclusivamente a la **mano izquierda** de la política combinada. La mano derecha se distribuye en un repositorio hermano, y usar ambos de forma conjunta es necesario para las tareas bimanuales.

## Capacidades

- Control de manipulación diestra para la mano izquierda (una sola mano), con espacio de acción latente OPFA compartido entre morfologías.
- Política combinada: soporta tanto tareas de un solo brazo como tareas bimanuales cuando se empareja con el checkpoint de la mano derecha.
- Transferencia entre morfologías (*cross-embodiment*) gracias a la representación latente común de 1024-D reducida a 32 componentes principales.
- Integración con el benchmark DexJoCo-X, que evalúa una única política entrenada sobre tareas de un brazo y bimanuales.
- No se declaran capacidades de generación de texto, razonamiento simbólico, tool calling, agentes, multilingüismo, visión ni audio: es un modelo del *pipeline* `robotics`.

## Casos de uso

- Manipulación bimanual simulada y transferible: usar este checkpoint junto al de mano derecha para ejecutar políticas entrenadas en DexJoCo-X sobre tareas que requieren dos manos, aprovechando que la política es única y se apoya en un espacio latente común.
- Investigación en *cross-embodiment*: emplear el latente OPFA de 32 coordenadas principales como interfaz para transferir una política entrenada en una morfología de mano a otra con distinto número de grados de libertad.
- Evaluación comparativa sobre DexJoCo-X: reproducir los resultados del benchmark con las 21 celdas de entrenamiento como referencia y estudiar la degradación fuera de esas celdas, dado que no se publican celdas reservadas.
- Entrenamiento de cabezas de política o decodificadores sobre el espacio latente: reutilizar este artefacto como representación congelada y entrenar módulos específicos por mano, tarea o robot.
- Desarrollo de entornos de simulación bimanual: usar la política como agente de referencia para generar trayectorias y validar entornos antes de trasladar los controladores a hardware real.
- Línea base en experimentos de robótica de manipulación: comparar políticas entrenadas desde cero frente a políticas que operan en el espacio latente OPFA compartido, midiendo el beneficio de la representación común.
- Análisis de cómo se distribuye el control de la mano izquierda en las 32 coordenadas principales, con posible uso para compresión de acciones en entornos con presupuesto computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que el modelo pertenece al benchmark DexJoCo-X, que el entrenamiento abarcó 21 celdas y que no hay celdas reservadas para evaluación. No se incluyen métricas de tasa de éxito, precisión ni coste de entrenamiento.

## Requisitos de hardware

- Memoria para inferencia: no disponible de forma directa. El repositorio ocupa 0,1 GB, por lo que el almacenamiento necesario es mínimo, pero no se declara la arquitectura de la red ni por tanto la memoria activa en inferencia.
- GPU recomendadas: no disponible (no se indica ninguna GPU de referencia).
- ¿Cabe en GPU de consumo?: probablemente sí, dado el tamaño del repositorio, pero es una inferencia no confirmada por la documentación; no se especifica el modelo concreto (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: no se declaran servidores de inferencia (vLLM, TGI, Ollama, llama.cpp). El repositorio incluye `settings.json` con la configuración de entrenamiento, que sería el punto de partida para reproducir el entorno.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Mano | Arquitectura | Entrenamiento | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DexJoCo-X_OPFA_space_combined_left_full | izquierda | espacio latente OPFA 1024-D → 32 PCs, red no declarada | 21 celdas, sin held-out | no publicados | no disponible | Hugging Face (repo 0,1 GB) |
| DexJoCo-X_OPFA_space_combined_right_full | derecha | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos del benchmark DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable claro es el checkpoint de la mano derecha del mismo autor, que forma la política combinada. No se dispone de información de otros modelos de manipulación diestra para comparar parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- Ausencia de licencia: no se declara licencia, por lo que no se puede asumir uso comercial ni redistribución sin autorización expresa del autor.
- Sin celdas reservadas: las celdas *held-out* son «none», de modo que no hay evidencia publicada de generalización fuera de las condiciones de entrenamiento.
- Cobertura limitada: solo 21 celdas de entrenamiento.
- Ámbito restringido a la mano izquierda; el uso en tareas bimanuales exige descargar y emparejar el modelo de la mano derecha.
- Sin información de arquitectura ni de parámetros, lo que impide estimar la memoria de inferencia y de entrenamiento con precisión.
- No hay datos de sesgos ni de robustez (variación de fricción, masas del objeto, oclusiones, ruido sensorial) ni de evaluación en hardware real.
- No se indican idiomas, pero al ser un modelo de robótica y un artefacto latente de acciones, las consideraciones textuales o multilingües no aplican.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí existe riesgo de ejecución inestable porque no hay evaluación publicada de la política.
- Artifacto recién creado (diciembre de 2026) con 0 descargas y 0 *likes*: no existe comunidad que haya validado su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_left_full
- Checkpoint de la mano derecha: https://huggingface.co/Dexverse-CSI/DexJoCo-X_OPFA_space_combined_right_full
- Página del autor: https://huggingface.co/Dexverse-CSI
- Configuración de entrenamiento: `settings.json` dentro del repositorio del modelo
