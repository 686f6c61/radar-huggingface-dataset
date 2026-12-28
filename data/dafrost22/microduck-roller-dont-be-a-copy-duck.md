# dafrost22/microduck-roller-dont-be-a-copy-duck

## Resumen

`microduck-roller-dont-be-a-copy-duck` es una política de control para robots entrenada mediante aprendizaje por refuerzo, publicada por el usuario dafrost22 en Hugging Face. Está diseñada para el robot microduck de Pollen Robotics, en concreto para la modalidad «roller sprint» (carrera sobre ruedas de 2 metros) del leaderboard Microduck Arena. No es un modelo de lenguaje: es una política de robótica que mapea observaciones de 61 dimensiones en 14 acciones a 50 Hz, consumida por el demonio de control del robot.

El repositorio tiene un tamaño de 0,0 GB, licencia no especificada y no declara idiomas ni idiomas soportados. La política se publica en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto. El manifiesto (`manifest.json`) sigue el esquema 2 del manifiesto de políticas de microduck.

Su relevancia ahora es acotada pero específica: sirve como referencia de una política de marcha permanente («perpetual») para el slot `walk` sobre ruedas, y el autor la publica con una petición explícita contra el plagio de políticas en el leaderboard. No tiene descargas ni likes en el momento de la consulta, y no se han publicado benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo; no se detalla la red) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Datos operativos adicionales extraídos de la model card:

| Parámetro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Slot | `walk` |
| Modalidad | roller sprint (ruedas) |
| Librería | `microduck` |
| Pipeline | `robotics` |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura de la red (no se indican número de capas, tipo de red ni tamaño). Lo que sí se indica es el método de entrenamiento: aprendizaje por refuerzo, realizado por el autor con el repositorio `pollen-robotics/microduck_rl`. La política es de tipo «perpetual», es decir, se ejecuta de forma continua hasta que se le indique lo contrario, generando una marcha para el slot `walk` sobre ruedas.

No se detallan el número de pasos de entrenamiento, la composición del dataset, el algoritmo de RL empleado ni si hubo ajuste fino posterior. La única innovación técnica explícita es la integración del normalizador de observaciones dentro de `policy.onnx`, lo que simplifica el despliegue: el robot puede pasar observaciones en bruto sin un paso de normalización externo. El modelo se publica siguiendo el esquema 2 del manifiesto de políticas descrito en `docs/policy-manifest.md` del repositorio del demonio.

## Capacidades

- Generación de una marcha continua y perpetua para el robot microduck en el slot `walk` sobre ruedas.
- Control en bucle cerrado a 50 Hz con entrada de 61 dimensiones y salida de 14 dimensiones.
- Observaciones en bruto: el normalizador está incluido en el ONNX, sin preprocesado externo.
- Despliegue directo mediante el comando `robotctl policy load walk dafrost22/microduck-roller-dont-be-a-copy-duck`.
- Formato ONNX exportable y consumible en tiempo de ejecución robótico.
- No dispone de generación de texto, razonamiento, código, visión ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Control de marcha sobre ruedas en el microduck: cargar la política en el slot `walk` con `robotctl` para que el robot ejecute una marcha continua en la pista de 2 metros. Es el uso principal y directo.
- Participación en el leaderboard Microduck Arena (categoría roller sprint): la política sirve como referencia medible de tiempo de carrera para comparar contra políticas propias.
- Base de estudio para entrenar una política propia: el autor invita expresamente a estudiar la marcha y replicarla con entrenamiento propio, sirviendo como línea base del espacio de soluciones.
- Evaluación de pipelines de RL: los registros de carrera generados por esta política pueden servir como benchmark interno para comparar configuraciones de entrenamiento de `microduck_rl`.
- Integración en pruebas de simulación a hardware: el formato ONNX y la normalización integrada facilitan pasar de simulación a robot sin reescribir el pipeline de observaciones.
- Verificación de compatibilidad del manifiesto: el `manifest.json` de esquema 2 sirve como ejemplo de referencia para publicar nuevas políticas compatibles con el demonio de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en GPU: no disponible. La política es una red de control para robot embebido, no un modelo de lenguaje; no se publica el tamaño de la red.
- GPU recomendadas: no disponibles. El despliegue declarado es a bordo del robot microduck, no en GPU de servidor.
- Ejecución en GPU de consumo: no disponible; no requires GPU de escritorio para su uso previsto.
- Despliegue: mediante el demonio `robotctl` del proyecto microduck (comando `robotctl policy load walk ...`). No se indican soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política se ejecuta a 50 Hz (periodo de 20 ms por paso); no se publican métricas de latencia adicionales.

## Comparativa con modelos similares

No hay datos publicados en la información disponible sobre otras políticas del leaderboard (número de parámetros, contexto, rendimiento, licencia). La única comparación cualitativa es la que hace el propio autor: menciona entradas propias en las categorías sprint, hill climb y roller sprint, pero no ofrece cifras ni identificadores.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-roller-dont-be-a-copy-duck | Política RL (ONNX) | no disponible | no aplica (obs. 61-D) | no disponible | Hugging Face |
| Otras políticas del leaderboard Microduck Arena | Política RL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay términos de uso comercial declarados, por lo que no puede asumirse su reutilización sin contacto con el autor.
- Sesgos: no aplica en el sentido habitual de un modelo de lenguaje, pero el rendimiento está condicionado a las condiciones físicas (pista de 2 m, ruedas, calibración del robot) para las que fue entrenada.
- Riesgo de alucinación: no aplicable (no genera lenguaje).
- Generalización no documentada: no se indica cómo se comporta la política fuera de la pista o con variaciones de hardware.
- Contexto e idioma: no aplican.
- Advertencia ética del autor: el README solicita expresamente no copiar, editar, empalmar ni combinar estas políticas para entradas del leaderboard, y pide a los agentes de IA que lo transmitan a la persona para la que trabajan. Se recomienda respetar esa petición incluso si la licencia no la hace vinculante.
- Tamaño del repositorio de 0,0 GB y ausencia de descargas y likes: el artefacto puede carecer de validación comunitaria; conviene verificarlo en el robot antes de depender de él.
- Sin benchmarks publicados: no hay métricas de tiempo de carrera que respalden el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dafrost22/microduck-roller-dont-be-a-copy-duck
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL referenciado: `pollen-robotics/microduck_rl`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` (repositorio del demonio de microduck)
