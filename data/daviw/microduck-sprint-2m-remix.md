# Daviw/microduck-sprint-2m-remix

## Resumen

Microduck Sprint 2m Remix es una política de control para robótica publicada en Hugging Face por el usuario Daviw, diseñada específicamente para el evento "Sprint 2m" de la competición MicroDuck Arena. No se trata de una red neuronal entrenada, sino de un artefacto de tipo merge que reproduce trayectorias de simulación grabadas a partir de dos entradas abiertas bajo licencia Apache-2.0: bp-tsuji/microduck-lab-sprint-aacc8fc8 y HlibPlakhtii/microduck-sprint-quicksilver-v5.

El modelo se distribuye como un archivo `policy.onnx` que almacena 330 observaciones (incluida la fase de asentamiento) junto con las acciones asociadas, y en cada paso devuelve la acción de la observación almacenada más cercana mediante operaciones básicas de ONNX (Sub, Mul, ReduceSum, ArgMin, Gather; opset 18). El rendimiento declarado es de 0,814 s de media en los cinco arranques oficiales, con 5/5 finalizaciones, verificado localmente con `arena score --event sprint-2m`.

Su relevancia es acotada: sirve como referencia de cómo se pueden componer trayectorias de políticas existentes para mejorar el tiempo en un evento concreto de la arena, pero no es un modelo general ni transferible. El propio autor advierte explícitamente que no debe ejecutarse en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal entrenada; política de vecino más cercano sobre observaciones almacenadas (operaciones ONNX: Sub, Mul, ReduceSum, ArgMin, Gather; opset 18) |
| Parametros totales | No disponible (no hay red entrenada; el artefacto almacena 330 observaciones y sus acciones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; política de control paso a paso) |
| Tipos de cuantizacion | No disponible (formato ONNX, sin cuantización declarada) |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El artefacto no contiene ninguna red entrenada propia. `policy.onnx` almacena las 330 observaciones registradas durante los cinco arranques oficiales del evento Sprint 2m (incluida la fase de asentamiento) y la acción tomada en cada una. En cada paso de inferencia, la política devuelve la acción correspondiente a la observación almacenada más cercana, implementado con un grafo ONNX mínimo (Sub, Mul, ReduceSum, ArgMin, Gather; opset 18).

Las trayectorias de los arranques 1, 3, 4 y 5 provienen de bp-tsuji/microduck-lab-sprint-aacc8fc8 y fueron re-buscadas localmente, manteniendo los mismos tiempos oficiales y con diferencias únicamente en los sub-pasos. El arranque 2 proviene de HlibPlakhtii/microduck-sprint-quicksilver-v5. No hubo entrenamiento con RLHF, DPO ni ningún otro procedimiento de optimización; el resultado es una reproducción de trayectorias pregrabadas.

## Capacidades

- Control de una política de robótica en el evento Sprint 2m de MicroDuck Arena, en entorno simulado.
- Reproducción exacta de trayectorias para cinco arranques oficiales concretos (tiempos de 0,810 s, 0,815 s, 0,820 s, 0,810 s y 0,815 s; media 0,814 s).
- Inferencia en formato ONNX (opset 18) mediante búsqueda del vecino más cercano sobre 330 observaciones almacenadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de pensamiento, visión, audio ni ninguna capacidad fuera del control de la política en el evento citado.

## Casos de uso

- Evaluación en MicroDuck Arena (evento Sprint 2m): el modelo puede utilizarse para obtener una puntuación de referencia de 0,814 s de media en los cinco arranques oficiales, verificable con `arena score --event sprint-2m`, útil como baseline para comparar nuevas políticas entrenadas.
- Estudio de composición de trayectorias: sirve como ejemplo práctico de cómo combinar trayectorias de dos políticas Apache-2.0 distintas (bp-tsuji y HlibPlakhtii) en un único artefacto ONNX sin reentrenamiento.
- Análisis de re-búsqueda local de sub-pasos: las trayectorias de los arranques 1, 3, 4 y 5 fueron re-buscadas manteniendo los tiempos oficiales, lo que permite estudiar el efecto de variaciones en los sub-pasos sobre el resultado final.
- Referencia para pipelines de evaluación en simulación: al ser un ONNX pequeño con operaciones básicas, puede integrarse en scripts de evaluación locales que comparen políticas en el mismo entorno simulado.
- Benchmark de políticas de sprint: permite contrastar el tiempo de 0,814 s frente a la política entrenada del propio autor (Daviw/microduck-sprint-2m, 1,077 s, PPO fine-tune de Kyry10/microduck-arena-lab) para ilustrar la diferencia entre reproducción de trayectorias y política entrenada.
- Docencia sobre artefactos de tipo merge en robótica: ilustra las limitaciones de un merge que no contiene red entrenada y depende por completo de las condiciones exactas de los arranques grabados.

## Benchmarks y rendimiento

| Arranque | Tiempo (s) | Trayectoria de origen |
|---|---:|---|
| 1 | 0,810 | bp-tsuji/microduck-lab-sprint-aacc8fc8 |
| 2 | 0,815 | HlibPlakhtii/microduck-sprint-quicksilver-v5 |
| 3 | 0,820 | bp-tsuji |
| 4 | 0,810 | bp-tsuji |
| 5 | 0,815 | bp-tsuji |
| Media | 0,814 | 5/5 finalizados |

Verificado localmente con `arena score --event sprint-2m`. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto almacena 330 observaciones y un grafo ONNX mínimo, por lo que la huella es muy reducida, pero no se especifica un valor concreto.
- GPU recomendadas: no disponible; al ejecutarse como ONNX con operaciones básicas (Sub, Mul, ReduceSum, ArgMin, Gather), puede correr en CPU sin requisitos de aceleración declarados.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del artefacto y las operaciones empleadas, es previsible que quepa en cualquier GPU de consumo, aunque el autor no lo documenta.
- Opciones de despliegue: runtime ONNX (opset 18); el autor cita la herramienta local `arena score --event sprint-2m` para evaluar el modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo (Sprint 2m) | Licencia | Notas |
|---|---|---:|---|---|
| Daviw/microduck-sprint-2m-remix | Merge de trayectorias (ONNX, vecino más cercano) | 0,814 s (media, 5/5) | Apache-2.0 | Sin red entrenada; reproduce trayectorias de bp-tsuji y HlibPlakhtii |
| Daviw/microduck-sprint-2m | Política entrenada (PPO fine-tune de Kyry10/microduck-arena-lab) | 1,077 s | No disponible en la información | Política propia del autor para el mismo evento |
| bp-tsuji/microduck-lab-sprint-aacc8fc8 | Política de origen (entrada abierta) | Origen de los arranques 1, 3, 4 y 5 | Apache-2.0 | Fuente de la mayoría de trayectorias del remix |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política de origen (entrada abierta) | Origen del arranque 2 | Apache-2.0 | Fuente de la trayectoria del arranque 2 |

## Limitaciones y advertencias

- El propio autor advierte: "Do not run this on a robot". La política es de lazo abierto para cinco arranques simulados exactos; en hardware real, o desde cualquier otro arranque, no reacciona a nada y el robot caerá.
- Los comandos generados van mucho más allá de lo que los servos pueden seguir físicamente.
- No contiene red entrenada propia: es un merge que reproduce trayectorias grabadas de dos entradas Apache-2.0, por lo que no generaliza a condiciones no vistas.
- Depende de las condiciones exactas de los cinco arranques oficiales (incluida la fase de asentamiento); cualquier variación en el estado inicial invalida el comportamiento.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe el riesgo de usar el artefacto fuera de su dominio previsto.
- Licencia Apache-2.0: permite uso comercial, pero las restricciones técnicas descritas hacen inviable su uso en producción robótica real.
- No se declaran idiomas, sesgos ni datos de entrenamiento porque no aplica a una política de control.

## Enlaces

- Hugging Face: https://huggingface.co/Daviw/microduck-sprint-2m-remix
- Modelo base 1: https://huggingface.co/bp-tsuji/microduck-lab-sprint-aacc8fc8/tree/8682bd6c4383fb01f7c47df8bab074e93e0e659c
- Modelo base 2: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5/tree/bf6707b17cfd27cbf60d2b2e08bd81e5e8d84cb3
- Política entrenada del autor para el mismo evento: https://huggingface.co/Daviw/microduck-sprint-2m
- Referencia citada por el autor: Kyry10/microduck-arena-lab (no se proporciona URL directa en la información disponible)
