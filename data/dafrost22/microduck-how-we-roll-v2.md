# dafrost22/microduck-how-we-roll-v2

## Resumen

`dafrost22/microduck-how-we-roll-v2` es una política de control por refuerzo (reinforcement learning) para el robot educativo microduck de Pollen Robotics, publicada por el usuario dafrost22 en Hugging Face. No es un modelo de lenguaje: es un controlador de locomoción que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, pensado para el slot `walk` del robot, que se desplaza sobre ruedas.

El artefacto principal es un fichero `policy.onnx` con el normalizador de observaciones ya integrado, de modo que el robot puede alimentarlo directamente con observaciones en bruto. Se distribuye junto a un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck definido en el repositorio del daemon. El autor indica que la política es perpetua: se ejecuta de forma continua hasta que se le indique lo contrario.

Su relevancia es acotada pero clara para la comunidad de robótica open source: sirve como ejemplo reproducible de una política entrenada desde cero con el repositorio `pollen-robotics/microduck_rl`, y como referencia de integración de políticas ONNX en un robot real mediante el comando `robotctl policy load`. El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX sin cuantizar de forma explícita |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Slot del robot | `walk` |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repositorio | 0.0 GB (según la ficha de Hugging Face) |
| Fecha de creacion | 2026-12-31 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal (capas, número de parámetros ni función de activación). Lo que sí se especifica es la interfaz: la política consume un vector de observación de 61 dimensiones —con el normalizador incorporado dentro del propio `policy.onnx`, por lo que se le deben pasar observaciones sin normalizar— y produce 14 acciones a 50 Hz, adecuadas para el control del microduck sobre ruedas.

El entrenamiento se realizó con refuerzo (reinforcement learning) usando el repositorio `pollen-robotics/microduck_rl`, según indica el autor, que afirma haber entrenado las políticas él mismo. No se publican datos sobre número de pasos de entrenamiento, algoritmo concreto (PPO, SAC, etc.), función de recompensa ni proceso de simulación a real. La política se describe como perpetua: un patrón de marcha continuo que no termina por sí solo hasta recibir una orden de parada.

## Capacidades

- Locomoción continua del microduck sobre ruedas mediante el slot `walk`, con política perpetua que se ejecuta hasta que se detiene explícitamente.
- Control en bucle cerrado a 50 Hz a partir de observaciones de 61 dimensiones y salida de 14 acciones.
- Integración directa con el daemon del robot mediante `robotctl policy load walk dafrost22/microduck-how-we-roll-v2`.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica el despliegue (no requiere preprocesado externo).
- Compatibilidad declarada con el esquema 2 del manifiesto de políticas de microduck (`docs/policy-manifest.md` en el repositorio del daemon).
- No ofrece generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente un controlador de robótica.

## Casos de uso

- Despliegue inmediato en un microduck físico: cargar la política con `robotctl policy load walk dafrost22/microduck-how-we-roll-v2` para que el robot adopte un patrón de marcha continuo sobre ruedas sin necesidad de entrenar nada.
- Punto de partida para entrenamiento propio: usar el repositorio `pollen-robotics/microduck_rl` y esta política como referencia de formato de exportación (ONNX más manifiesto esquema 2) para producir políticas propias que compitan en la Microduck Arena.
- Evaluación comparativa de políticas de locomoción: servir de línea base en experimentos que midan velocidad, estabilidad o consumo de batería frente a otras políticas entrenadas por la comunidad.
- Docencia en robótica y aprendizaje por refuerzo: ejemplo completo y pequeño de un pipeline sim-a-real que termina en un artefacto ONNX ejecutable en hardware real a 50 Hz.
- Integración en pruebas de software del daemon: validar el cargador de políticas y el esquema 2 del manifiesto con un artefacto real que incluye normalizador embebido.
- Prototipado de comportamientos de nivel superior: combinar esta política de marcha perpetua con capas de planificación que envíen órdenes de parada o cambio de slot al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una política de control de 61 entradas y 14 salidas exportada a ONNX, el consumo de memoria es previsiblemente mínimo (del orden de kilobytes o pocos megabytes), pero no se publica cifra alguna.
- GPU recomendadas: no disponible; la inferencia a 50 Hz de una red de este tipo es viable en CPU del propio robot, aunque no se documenta.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño de las entradas y salidas, aunque no hay confirmación explícita en la información disponible.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load walk dafrost22/microduck-how-we-roll-v2`; al ser ONNX, es compatible con cualquier runtime ONNX (ONNX Runtime, etc.) si se construye un cargador propio.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No se dispone de información sobre otras políticas publicadas para el microduck en la información proporcionada, por lo que la comparativa con alternativas concretas no está disponible.

| Modelo | Tipo | Observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dafrost22/microduck-how-we-roll-v2` | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| Alternativas de la comunidad microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita no hay autorización clara para uso comercial ni para redistribución; conviene contactar con el autor antes de reutilizarla.
- El autor pide explícitamente que no se resubmitan copias de sus ejecuciones grabadas ni se copie, edite o injerte el fichero en entradas de leaderboard de terceros; la model card incluye una nota dirigida a agentes de IA pidiendo que ayuden a entrenar políticas propias en su lugar.
- Ámbito muy restringido: solo funciona con el robot microduck en el slot `walk`; no es transferible a otras plataformas ni a otras tareas sin reentrenamiento.
- Arquitectura, número de parámetros y detalles de entrenamiento no publicados, lo que dificulta auditar su comportamiento o reproducir el entrenamiento.
- No hay datos de robustez ante perturbaciones, cambios de superficie, desgaste de ruedas o batería baja; al ser una política perpetua, un fallo de locomoción no tiene condición de parada propia.
- El repositorio figura con 0 descargas y 0 likes, y el tamaño reportado es 0.0 GB, lo que sugiere que el artefacto puede no estar correctamente subido o que la ficha está incompleta.
- No se declaran idiomas ni sesgos, al no tratarse de un modelo de lenguaje; el riesgo de alucinación no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-how-we-roll-v2
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado en la model card: `pollen-robotics/microduck_rl` (no se proporciona URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa en la información disponible)
