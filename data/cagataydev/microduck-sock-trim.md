# cagataydev/microduck-sock-trim

## Resumen

Trim es una política de control para el reto MicroDuck Sock Challenge, un entorno de manipulación robótica simulado en MuJoCo. El modelo, publicado por el usuario cagataydev bajo el identificador `cagataydev/microduck-sock-trim`, no es un modelo de lenguaje ni una red neuronal de propósito general: se trata de un plan de control denominado `pivot` que consta de 35 coeficientes y que ajusta la pinza de Pivot mediante una búsqueda reducida sobre combinaciones de alcance y apertura de mandíbula.

Su relevancia radica en que forma parte de una colección de cinco políticas experimentales para el MicroDuck Sock Challenge, un banco de pruebas de manipulación de tejidos (calcetines) con un robot de geometría MicroDuck. Trim obtiene 3 de 8 agarres verificados y 0 de 8 ciclos completos en el recorrido estándar, y empata con Pivot en 11 de 16 agarres en una comparación separada. El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes, y se publicó en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Plan de control `pivot` con 35 coeficientes; no es una red neuronal |
| Parametros totales | No disponible (35 coeficientes de control) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | `policy.json` (JSON con el plan de control) |

## Arquitectura y entrenamiento

Trim no emplea una arquitectura de red neuronal convencional. Según la model card, se trata de un plan `pivot` con 35 coeficientes que modifica el agarre de Pivot mediante una búsqueda pequeña sobre combinaciones de ajustes de alcance y mandíbula. El reto proporciona la percepción, la puerta de lenguaje (language gate), el controlador del cuerpo y el simulador MuJoCo; el archivo de Trim requiere ese entorno de ejecución para funcionar.

El escenario simulado utiliza cinco secciones articuladas unidas a un clip. La model card indica que el plan corresponde al identificador `3c5fb1a47bb2`, con MuJoCo 3.10.0 y build de puntuación `7793280ecb15`. No se detalla el proceso de entrenamiento, el número de tokens ni datos de RLHF/DPO, porque no aplica a este tipo de política. La guía de entrenamiento enlazada explica cómo modificar y probar los 35 coeficientes del plan `pivot`.

## Capacidades

- Control de agarre de un clip sobre una tira de calcetín en simulación MuJoCo.
- Búsqueda reducida sobre combinaciones de alcance y ajuste de mandíbula.
- Ejecución de agarres verificados y ciclos de liberación en el recorrido estándar.
- Integración con el runtime del MicroDuck Sock Challenge (percepción, language gate y controlador del cuerpo).
- Reproducción interactiva mediante replays y vídeo de la simulación.
- No dispone de capacidades de generación de texto, visión, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Evaluación de políticas de manipulación de tejidos: Trim sirve como política B en el Hub del reto para comparar su comportamiento frente a Pivot con semillas concretas (por ejemplo, la semilla 2700301).
- Reproducción de experimentos de agarre: con la semilla 2700300 y ocho semillas seleccionadas se puede ejecutar el tablero completo de pruebas y revisar los ocho ensayos en `results.json`.
- Análisis de fallos de liberación: el clip de la semilla 2700301 muestra un agarre correcto y una liberación fallida, útil para estudiar por qué la tira roja golpea el tobillo izquierdo durante la liberación.
- Ajuste de parámetros de control: la guía de entrenamiento permite modificar los 35 coeficientes del plan `pivot` y probar variantes en el simulador.
- Investigación en robótica de manipulación con MuJoCo: el plan puede integrarse en pipelines de simulación que requieran el runtime del reto y la geometría MicroDuck.
- Comparación de políticas en el reto: Trim y Pivot empataron en 11 de 16 agarres en una comparación separada iniciada en la semilla 38732000, lo que permite estudiar diferencias de comportamiento entre políticas.
- Docencia y divulgación: los replays interactivos y el vídeo con velocidad reducida a la mitad facilitan explicar conceptos de agarre, liberación y retorno vertical.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Agarre verificado en recorrido estándar | 3/8 |
| Ciclos completos en recorrido estándar | 0/8 |
| Comparación separada con Pivot (semilla 38732000) | 11/16 agarres para Trim y 11/16 para Pivot |
| Altura mínima de la tira durante el agarre (semilla 2700301) | Al menos 55.25 mm sobre el carril |
| Requisito de agarre verificado | Al menos 30 mm de holgura durante un segundo, contacto de mandíbulas opuestas, soporte de carga y revisión de contacto de 67 mallas |
| Requisito de ciclo completo | Liberación limpia y retorno erguido |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el plan es un JSON de 35 coeficientes.
- GPU recomendadas: no disponibles; el requisito real es el runtime del MicroDuck Sock Challenge con MuJoCo 3.10.0 y el build de puntuación `7793280ecb15`.
- Cabe en cualquier equipo capaz de ejecutar MuJoCo y el simulador del reto; no se especifican requisitos de GPU concretos.
- Opciones de despliegue: el Hub de políticas del reto (seleccionar `cagataydev/microduck-sock-trim` como política B) y el Space interactivo del reto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Agarre verificado (recorrido estándar) | Ciclos completos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trim (`cagataydev/microduck-sock-trim`) | Plan `pivot` de 35 coeficientes | 3/8 | 0/8 | No disponible | Hugging Face |
| Pivot | Política del reto | No disponible en la información | No disponible | No disponible | Colección MicroDuck Sock Challenge |
| Otras políticas de la colección (5 en total) | Políticas del reto | No disponible en la información | No disponible | No disponible | Colección MicroDuck Sock Challenge |

La model card menciona una colección de cinco políticas, pero solo detalla resultados de Trim y de la comparación con Pivot. No se dispone de datos suficientes para comparar con modelos de lenguaje u otras familias.

## Limitaciones y advertencias

- El plan solo funciona dentro del runtime del MicroDuck Sock Challenge; el archivo requiere percepción, language gate, controlador del cuerpo y simulador MuJoCo.
- Los resultados son limitados: 3 de 8 agarres verificados y 0 de 8 ciclos completos en el recorrido estándar.
- El caso de la semilla 2700301 muestra un fallo de liberación: la tira roja golpea el tobillo izquierdo.
- La simulación utiliza cinco secciones articuladas unidas a un clip; los calcetines sueltos y el hardware físico no han sido probados.
- La licencia del modelo no está disponible, lo que impide confirmar si se permite uso comercial.
- La geometría MicroDuck utilizada en el replay y el póster pertenece a Pollen Robotics bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos recursos.
- No se han publicado datos de sesgos, alucinación ni limitaciones idiomáticas porque no aplica a una política de control robótico.
- El repositorio no tiene descargas ni likes y se publicó en diciembre de 2026, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-trim
- Space del reto: https://cagataydev-microduck-sock-challenge.hf.space/?open=hub
- Replay interactivo: https://cagataydev-microduck-sock-challenge.hf.space/?open=board
- Vídeo de la simulación: https://huggingface.co/cagataydev/microduck-sock-trim/resolve/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-trim/resolve/main/poster.jpg
- Plan de control (policy.json): https://huggingface.co/cagataydev/microduck-sock-trim/resolve/main/policy.json?download=true
- Resultados de los ocho ensayos: https://huggingface.co/cagataydev/microduck-sock-trim/resolve/main/results.json
- Colección de las cinco políticas: https://huggingface.co/collections/cagataydev/microduck-sock-challenge-6b2b565dfb25a7f13583f4fe
- Guía de entrenamiento: https://huggingface.co/cagataydev/microduck-sock-training-guide
- MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- MicroDuck Objects: https://cagataycali.github.io/microduck-objects/
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
