# DenRakEiw/microduck-git-pull-force-v17m-169006

## Resumen

microduck-git-pull-force-v17m-169006 es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. Se trata de un finetune de jrubiosainz/microduck-tug-r49-0963c7b2, entrenado mediante aprendizaje por refuerzo y auto-juego, que implementa una marcha perpetua para la tarea de "tug of war" (tirar de una cuerda). El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.

El repositorio empaqueta dos componentes en un mismo fichero: una red de política (denominada "cup network") entrenada por el autor mediante auto-juego y promediado de checkpoints propios, y cinco "rating bouts" que son cintas de acciones fijas obtenidas por búsqueda local iterativa sobre políticas de autores como alinalabaz, jrubiosainz y GinDuck. El resultado reportado es una distancia de 169,00699 cm en la tarea de arrastre.

Es relevante dentro del ecosistema microduck porque documenta un linaje explícito de mejoras colaborativas entre distintos autores sobre el mismo benchmark de simulación, con políticas exportadas a ONNX listas para cargarse en el daemon robotctl. El aviso del autor es explícito: es solo simulación y no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control reactiva, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del policy manifest de microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (capas, dimensiones ocultas ni función de activación). Se sabe que es una política de control entrenada por aprendizaje por refuerzo con auto-juego, entrenada en el repositorio pollen-robotics/microduck_rl, rama `denrakeiw-070`, commit `6c0b5d452`, exportada desde un checkout con cambios sin commitear. La política opera como "perpetual": se ejecuta de forma continua hasta que se detiene, con 61 dimensiones de observación, 14 acciones y una frecuencia de control de 50 Hz.

El normalizador de observaciones está incrustado dentro de policy.onnx, de modo que la política consume observaciones sin procesar. Además de la red entrenada por el autor, el fichero incluye cinco cintas de acciones fijas ("rating bouts") para semillas 1 a 5, con distancias reportadas de 169,05825 cm, 169,12675 cm, 168,82380 cm, 169,46830 cm y 168,55785 cm respectivamente. Estas cintas provienen de un proceso de búsqueda local iterativo entre DenRakEiw, jrubiosainz y alinalabaz, con orígenes en versiones anteriores de tug-rating (v20 a v40) y políticas microduck-tug-r26 a r49, además de tug-cup7 y tug-cup8. El autor indica explícitamente que no se reutiliza ninguna red de esas entradas.

## Capacidades

- Política de locomoción perpetua para el robot microduck en la tarea de tirar de una cuerda (tug of war) en simulación.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones discretas.
- Auto-juego y promediado de checkpoints como estrategia de entrenamiento.
- Carga directa en el robot mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17m-169006`.
- Inclusión de cintas de acciones fijas para cinco semillas de evaluación.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni agentes.

## Casos de uso

- Evaluación de políticas de locomoción en simulación: usar la política como referencia de 169,00699 cm en el benchmark de tug of war de microduck para comparar otras políticas del mismo entorno sin necesidad de reentrenar.
- Investigación en aprendizaje por refuerzo multiagente: analizar la dinámica de auto-juego y el efecto del promediado de checkpoints sobre el rendimiento final de la política.
- Reproducción de experimentos: cargar policy.onnx y manifest.json con el esquema 2 del policy manifest para replicar los resultados de las cinco semillas documentadas.
- Desarrollo de pipelines de búsqueda local: usar las cintas de acciones como punto de partida para nuevas búsquedas locales sobre políticas de tug of war.
- Benchmarking de herramientas de exportación ONNX: validar el flujo de exportación desde microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`) a un fichero ONNX autónomo con normalizador incrustado.
- Estudio de linajes de políticas colaborativas: trazar la evolución de tug-rating v20-v40 y microduck-tug-r26-r49 para entender qué mejoras aporta cada búsqueda local.
- Integración en el daemon robotctl: probar la carga de políticas en un slot mediante robotctl en entornos de evaluación simulados.

## Benchmarks y rendimiento

La model card únicamente reporta la métrica de distancia en tug of war para la política global y para las cinco semillas:

| Metrica | Valor |
|---|---|
| Distancia global | 169,00699 cm |
| Semilla 1 | 169,05825 cm |
| Semilla 2 | 169,12675 cm |
| Semilla 3 | 168,82380 cm |
| Semilla 4 | 169,46830 cm |
| Semilla 5 | 168,55785 cm |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y se distribuye en ONNX, pero no se indica tamaño del fichero ni número de parámetros.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga mediante el daemon robotctl de microduck con `robotctl policy load <slot>`; inferencia ONNX en el entorno de simulación del robot.
- Latencia y throughput estimados: frecuencia de control de 50 Hz (20 ms por paso), según la especificación de la política perpetua.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17m-169006 | no disponible | no aplica | 169,00699 cm (global) | no disponible | Hugging Face, 0 descargas |
| jrubiosainz/microduck-tug-r49-0963c7b2 | no disponible | no aplica | 169,05822 cm (semilla 1 base) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v41 | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| GinDuck (Tug Norris) | no disponible | no aplica | mismos bouts que cup7/cup8 | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que no debe usarse en un robot real.
- Licencia no disponible: no se indica licencia, por lo que no puede asumirse uso comercial.
- Repositorio de 0,0 GB y 0 descargas: no hay evidencia de validación por terceros.
- Exportado desde un checkout con cambios sin commitear (rama `denrakeiw-070`, commit `6c0b5d452`), lo que dificulta la reproducción exacta.
- La arquitectura interna, el número de parámetros y los datos de entrenamiento (número de episodios, composición) no están documentados.
- El autor pide que si algún autor de las políticas base objeta, se abra una discusión, lo que indica que la cadena de atribución es sensible.
- No es un modelo de lenguaje, por lo que todas las secciones de capacidades textuales de la plantilla no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r49-0963c7b2
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del policy manifest: docs/policy-manifest.md en el repositorio del daemon
- Modelos citados en los bouts: alinalabaz/microduck-tug-rating-v25, jrubiosainz/microduck-tug-r40-770a457e, jrubiosainz/microduck-tug-r45-ae0ff665 (entre otros)
