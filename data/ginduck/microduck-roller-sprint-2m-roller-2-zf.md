# GinDuck/microduck-roller-sprint-2m-roller-2-zf

## Resumen

roller-sprint-2m-roller-2-zf es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: es un checkpoint de control motor entrenado para que el robot avance sobre ruedas (rollers) manteniendo el equilibrio y cruzando la línea de meta de forma consistente. Lo publica el usuario GinDuck como parte de una serie de experimentos orientados a competiciones de velocidad con este robot.

El artefacto se distribuye principalmente como `policy.onnx`, un grafo ONNX que incluye el normalizador de observaciones integrado, de modo que el consumidor puede alimentar observaciones en bruto directamente. La política opera a 50 Hz, recibe un vector de observación de 61 dimensiones y emite 14 acciones de control. Es una política "perpetua": una vez cargada en una ranura de política del demonio `robotctl`, se ejecuta indefinidamente hasta que se le indique lo contrario.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quien entrene políticas de locomoción con ruedas en microduck usando el stack mjlab, y como ejemplo de empaquetado de políticas (manifiesto de esquema 2, normalizador embebido) para el ecosistema del robot. No hay datos de benchmarks, licencia declarada ni idiomas, y el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere que los pesos pueden no estar materializados o son de tamaño mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de reinforcement learning exportada a ONNX (red neuronal de control; topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación usando el entorno `Mjlab-RollerSprint2m-MicroDuck`, definido en el repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`. La base es `mjlab-microduck 0.1.0 @ 1efd853be`. El entrenamiento arrancó el 2 de noviembre de 2026 con semilla 1, 2048 entornos en paralelo y un máximo de 6000 iteraciones; el checkpoint publicado corresponde a la iteración 1250. El autor indica que la reproducibilidad es funcional, no bit a bit: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no pesos idénticos, algo esperable en RL sobre GPU.

La interfaz de control está bien definida: observación de 61 dimensiones, 14 acciones y frecuencia de 50 Hz, con el robot sobre ruedas. El normalizador de observaciones está horneado dentro de `policy.onnx`, de modo que la política consume observaciones en bruto sin preprocesado externo. El `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` del repositorio del demonio. No se detalla en la información disponible la topología de la red (capas, activaciones, número de parámetros) ni el algoritmo de RL empleado, ni la composición del dominio de aleatorización.

## Capacidades

- Locomoción sobre ruedas: mantiene el equilibrio sobre las ruedas y avanza de forma sostenida, según el autor, cruzando la línea de meta en las cinco pruebas realizadas.
- Política perpetua: se ejecuta de forma continua hasta que se detiene explícitamente; no es una habilidad episódica de un solo disparo.
- Interfaz de observación y acción fija: 61 dimensiones de observación y 14 acciones a 50 Hz, adecuada para el bucle de control del demonio microduck.
- Normalización integrada: no requiere pipeline de preprocesado separado para las observaciones.
- Despliegue en robot real mediante `robotctl policy load <slot> ...`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Carreras de velocidad con microduck: cargar la política en una ranura del demonio y dejar que el robot recorra el circuito sobre ruedas; está entrenada específicamente para maximizar velocidad manteniendo el equilibrio.
- Referencia de línea base en experimentos de locomoción: sirve como punto de comparación al entrenar políticas propias con `microduck-challenges`, ya que el comando de reproducción y el commit están documentados.
- Validación del stack de despliegue: útil para verificar que el pipeline `robotctl` carga correctamente un manifiesto de esquema 2 y un ONNX con normalizador embebido antes de invertir en entrenamientos propios.
- Demostraciones y divulgación: el autor la vincula a la app QuackPack para seguir carreras y copas en iPhone, por lo que encaja en contenido demostrativo del robot.
- Pruebas de integración continua de firmware o del demonio: una política perpetua y determinista en inferencia permite comprobar de forma repetible el bucle de control a 50 Hz.
- Punto de partida para ajuste fino o destilación: al ser un checkpoint intermedio (iteración 1250 de 6000), puede emplearse como inicialización en recetas de velocidad similares.
- Evaluación de robustez en banco de pruebas: al estar entrenada solo en simulación, sirve para medir la brecha sim-a-real en rollers antes de desplegar políticas más elaboradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es cualitativo: la política cruzó la línea de meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y se trata de una política de control de tamaño reducido, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no aplica para inferencia; para reentrenar, el comando documentado usa 2048 entornos en paralelo, lo que exige una GPU de gama alta (no se especifica el modelo).
- Cabe en GPU de consumo: sí, con total probabilidad, dado el tamaño del artefacto; no se detalla el modelo concreto.
- Opciones de despliegue: ONNX Runtime a través del demonio `robotctl` del stack microduck; también es posible ejecutarlo con cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; el bucle de control está fijado a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. No se han proporcionado otras políticas de microduck ni checkpoints comparables en la información recibida.

## Limitaciones y advertencias

- Entrenada exclusivamente en simulación: el autor no documenta validación en robot físico más allá de sus pruebas, por lo que la brecha sim-a-real es un riesgo abierto.
- Entrenada para una configuración concreta: microduck sobre ruedas, 61 observaciones y 14 acciones a 50 Hz; no es transferible a otras morfologías ni a locomoción con patas.
- Licencia no declarada: no hay autorización explícita de uso comercial; conviene contactar con el autor antes de integrarla en un producto.
- Sin datos de benchmarks ni métricas cuantitativas de velocidad, estabilidad o tasa de éxito.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no produce pesos idénticos.
- Repositorio de 0.0 GB y sin descargas ni likes: verificar que los artefactos (`policy.onnx`, `manifest.json`) están realmente accesibles antes de depender de ellos.
- Riesgo de sobreajuste al circuito o a la receta de entrenamiento concreta; el rendimiento fuera de las condiciones de prueba no está caracterizado.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni esperar comportamiento generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-zf
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y recetas de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack (seguimiento de carreras): https://www.imundo.ch/quackpack/
