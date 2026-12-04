# magicvec/unidroid-franka-grey-bin-80

## Resumen

UniDroid Franka grey-bin 80 es una política robótica de manipulación construida sobre π0.5 (pi05), el modelo visión-lenguaje-acción de Physical Intelligence, y afinada por el autor magicvec para el robot Franka en tareas de mesa. El modelo parte de la política base `magicvec/unidroid-franka-prefix-160-v1` y aplica un ajuste fino de 80 pasos de optimizador sobre los diez tensores LoRA del experto de acciones, preservando el resto de parámetros y la configuración de ejecución del modelo padre. Su objetivo concreto es mejorar la fase final de colocación de objetos en una papelera gris dentro de tareas de clasificación por categorías.

El modelo es relevante como ejemplo de ajuste fino quirúrgico en robótica: en lugar de reentrenar la política completa, modifica únicamente el experto de acciones mediante LoRA y valida el resultado con comparaciones emparejadas frente al padre. Los resultados son mixtos: mejora en el conjunto reservado de dos layouts originales (9/12 finalizaciones frente a 7/12 y puntuación media 0,70372 frente a 0,67891) y en 16 tareas domésticas adicionales (13/16 frente a 11/16), pero empeora en la réplica completa de la configuración pública de UniDroid (0,25441 y 13/60 frente a 0,30672 y 15/60 del padre).

Por ese motivo, la cola de envío del reto sigue asignada al modelo padre y no a esta variante. El repositorio ocupa 5,3 GB y se distribuye con licencia BSD-3-Clause, con instrucciones de despliegue mediante un script de ensamblado que descarga revisiones inmutables de código y pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (pi05), política visión-lenguaje-acción con experto de acciones ajustado mediante LoRA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en lenguaje natural; el modelo card no detalla idiomas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | no disponible (pesos JAX para la imagen cerebral fijada de Unidroid; el repo incluye manifiesto con sumas de verificación) |

## Arquitectura y entrenamiento

La política se apoya en π0.5, un modelo visión-lenguaje-acción que combina percepción RGB con instrucciones en lenguaje natural para producir acciones de robot. En esta variante, el ajuste se limita a los diez tensores LoRA del experto de acciones; los otros 51 tensores de parámetros y los ajustes de comportamiento en tiempo de ejecución del padre se mantienen intactos. La entrada del modelo incluye dos vistas RGB, siete posiciones articulares, el estado del gripper, una instrucción de lenguaje y los cuatro comandos ya comprometidos por el evaluador.

El entrenamiento consistió en 80 pasos de optimizador con 320 muestras, de las cuales 68 (el 25 % de la probabilidad de muestreo) correspondieron a ventanas de recuperación. Los datos provinieron de dos demostraciones públicas de previsualización y seis continuaciones expertas verificadas en simulador a partir de dos layouts originales; las cuatro trayectorias nuevas comenzaron con un objeto ya dentro de una papelera gris, de modo que el ajuste se centra en la última fase de colocación. No se documentan innovaciones adicionales como decodificación especulativa ni atención lineal.

## Capacidades

- Control robótico de manipulación en mesa para el robot Franka, con salida de acciones articulares.
- Percepción visual multimodal a partir de dos vistas RGB.
- Interpretación de instrucciones en lenguaje natural para condicionar la tarea.
- Uso del estado propioceptivo: siete posiciones articulares y estado del gripper.
- Recuperación ante fallos parciales: las ventanas de recuperación entrenadas cubren situaciones con un objeto ya colocado en la papelera.
- Ejecución de tareas de clasificación por categorías con colocación final en contenedor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.

## Casos de uso

- Clasificación de objetos domésticos en contenedores: el modelo recibe dos vistas RGB y una instrucción de categoría, y genera las acciones articulares para depositar el objeto en la papelera gris; el ajuste específico en la fase de colocación lo hace adecuado para tareas donde el último paso es el crítico.
- Recuperación tras colocación parcial: las ventanas de recuperación entrenadas (25 % del muestreo) permiten retomar la tarea cuando un objeto ya está en el contenedor, un escenario habitual en producción donde los fallos de agarre dejan estados intermedios.
- Evaluación comparativa de políticas en simulación: sirve como variante de referencia frente al modelo padre para medir el efecto de 80 pasos de ajuste LoRA sobre el experto de acciones en un pipeline de validación emparejada.
- Investigación en ajuste fino eficiente de políticas VLA: al modificar solo diez tensores LoRA, es un caso de estudio reproducible para analizar cuánto rendimiento se gana o se pierde con un ajuste mínimo.
- Despliegue en el entorno fijado de Unidroid: la imagen JAX fijada y el manifiesto con sumas de verificación permiten ejecutar la política de forma reproducible en la infraestructura del reto pi05-franka-tabletop-v1.
- Pruebas de robustez en layouts no vistos: los resultados en 16 tareas domésticas adicionales (13/16) permiten usar el modelo para estudiar la generalización del ajuste más allá de los dos layouts de entrenamiento.

## Benchmarks y rendimiento

| Evaluación | Padre | Grey-bin 80 |
|---|---:|---:|
| Clasificación reservada, dos layouts originales: finalizaciones | 7/12 | 9/12 |
| Clasificación reservada, dos layouts originales: puntuación media | 0,67891 | 0,70372 |
| Clasificación reservada: primeras elevaciones de objeto incorrecto | 3 | 3 |
| 16 tareas domésticas adicionales: finalizaciones | 11/16 | 13/16 |
| 16 tareas domésticas adicionales: puntuación media | 0,55789 | 0,67235 |
| Réplica local completa de la configuración pública de UniDroid: puntuación | 0,30672 | 0,25441 |
| Réplica local completa: finalizaciones | 15/60 | 13/60 |

La comparación emparejada en el conjunto reservado ganó tres finalizaciones y perdió una; ambas ganancias netas se produjeron en uno de los dos layouts. El autor indica que estos experimentos no tienen rango oficial en el validador y que la cola de envío sigue asignada al modelo padre.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el modelo se ejecuta en la imagen JAX fijada de Unidroid, sin que se detallen aceleradores concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: script `assemble.py` para descargar revisiones inmutables de código y pesos, seguido de `udcli submission check --offline --path grey-bin-miner`; el paquete de inferencia está publicado en el directorio `deployment` del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Ajuste | Finalizaciones (reservado) | Puntuación media (reservado) | Licencia |
|---|---|---|---:|---:|---|
| magicvec/unidroid-franka-grey-bin-80 | unidroid-franka-prefix-160-v1 | 80 pasos LoRA sobre experto de acciones | 9/12 | 0,70372 | BSD-3-Clause |
| magicvec/unidroid-franka-prefix-160-v1 | π0.5 | 160 pasos de minería de prefijos | 7/12 | 0,67891 | no disponible en la información proporcionada |
| π0.5 (Physical Intelligence) | — | modelo base | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo rinde peor que su padre en la réplica completa de la configuración pública de UniDroid (0,25441 frente a 0,30672; 13/60 frente a 15/60), por lo que no es la elección recomendada para la cola de envío oficial.
- Las mejoras en el conjunto reservado se concentran en uno de los dos layouts; el autor reconoce que la comparación ganó tres finalizaciones pero perdió una.
- El ajuste se centró en la última fase de colocación y en escenarios con un objeto ya en la papelera gris; puede degradarse en fases anteriores de la tarea.
- Riesgo de sobreajuste a los dos layouts originales y a las cuatro trayectorias nuevas, con solo 80 pasos de optimizador y 320 muestras.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática; la información disponible no permite evaluarlos.
- Los resultados no tienen rango oficial en el validador y provienen de evaluaciones locales del autor.
- La licencia BSD-3-Clause permite uso comercial, pero el modelo depende de la imagen JAX fijada de Unidroid y de pesos con sumas de verificación, lo que restringe modificaciones fuera de ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/magicvec/unidroid-franka-grey-bin-80
- Modelo padre: https://huggingface.co/magicvec/unidroid-franka-prefix-160-v1/tree/ae0546d73f5b6e17af2f03f05d7010282217eb0b
- Script de ensamblado: https://huggingface.co/magicvec/unidroid-franka-grey-bin-80/blob/main/assemble.py
- Paquete de inferencia: https://huggingface.co/magicvec/unidroid-franka-grey-bin-80/tree/33ea5a85e609f8ca36be3cd691a2fc52334f5d67/deployment
- Pesos fijados: https://huggingface.co/magicvec/unidroid-franka-grey-bin-80/tree/47c8055d2af252f198e13b978aaa02050b69c803
- Resultados emparejados: https://huggingface.co/magicvec/unidroid-franka-grey-bin-80/blob/main/research/current-full-results.json
- Reto UniDroid: https://api.unidroid.ai/v1/challenges/pi05-franka-tabletop-v1
