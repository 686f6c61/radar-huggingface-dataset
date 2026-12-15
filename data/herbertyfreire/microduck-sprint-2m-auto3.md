# herbertyfreire/microduck-sprint-2m-auto3

## Resumen

microduck-sprint-2m-auto3 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo en el simulador mjlab. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, generando una marcha perpetua que se ejecuta de forma continua hasta que se le indica lo contrario. Se distribuye en formato ONNX con el normalizador de observaciones integrado, de modo que el robot puede alimentar observaciones en bruto directamente.

La política se entrenó con el task_id Mjlab-Sprint2m-MicroDuck del repositorio microduck-challenges, usando 4096 entornos paralelos, 250 iteraciones máximas y la semilla 13, con reanudación desde el checkpoint model_2248.pt del run auto2. El checkpoint final es el 2497. El repositorio tiene un tamaño de 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo de propósito general, sino un artefacto de robótica de nicho pensado para cargarse en una ranura de política del daemon robotctl del microduck. No hay información pública sobre licencia, idiomas ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (arquitectura de red no especificada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal. Se sabe que es una política de control entrenada con aprendizaje por refuerzo en el simulador mjlab (versión base mjlab-microduck 0.1.0, commit 1efd853be), dentro del repositorio microduck-challenges (rama main, commit 160295b48). La política mapea observaciones de 61 dimensiones a 14 acciones ejecutadas a 50 Hz.

El entrenamiento usó 4096 entornos paralelos, un máximo de 250 iteraciones del agente, semilla 13, registro en TensorBoard con nombre de run auto3, y reanudación desde el run auto2 en el checkpoint model_2248.pt. El checkpoint final es el 2497. El autor advierte que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, uv.lock y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Generación de una marcha perpetua para el robot cuadrúpedo microduck, ejecutada de forma continua hasta recibir una orden de parada.
- Control en bucle cerrado a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalización de observaciones integrada en policy.onnx, por lo que acepta observaciones en bruto sin preprocesado externo.
- Carga directa en una ranura de política del daemon mediante robotctl.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Locomoción continua en el microduck: la política se carga en una ranura con `robotctl policy load <slot> herbertyfreire/microduck-sprint-2m-auto3` y el robot mantiene la marcha de forma indefinida, adecuada para demostraciones de desplazamiento sin supervisión.
- Investigación en aprendizaje por refuerzo para robótica: sirve como política de referencia reproducible a partir del repositorio microduck-challenges con el comando documentado, útil para comparar variantes de entrenamiento.
- Benchmarking de simuladores: al estar entrenada en mjlab con 4096 entornos paralelos, permite evaluar la transferencia sim-a-real en un robot de bajo coste.
- Pruebas de integración del daemon robotctl: el manifiesto schema 2 y el formato ONNX permiten validar el flujo de carga de políticas en el daemon.
- Educación y divulgación en robótica: una política de marcha perpetua lista para cargar simplifica talleres y demostraciones con el microduck.
- Base para ajuste fino o reentrenamiento: el comando de reproducción y el commit fijado permiten partir de esta configuración para explorar otras marchas o tareas del repositorio de desafíos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política se ejecuta en el robot, no en GPU de servidor.
- GPU recomendadas: no aplica para inferencia en el robot; el entrenamiento documentado usa GPU con 4096 entornos paralelos, pero no se especifica el modelo de GPU.
- Cabe en consumer GPU: no disponible; la inferencia está pensada para ejecutarse en el hardware del microduck.
- Opciones de despliegue: daemon robotctl del microduck con `robotctl policy load`; formato ONNX ejecutable con runtime ONNX.
- Latencia y throughput estimados: control a 50 Hz según la model card; no se publican cifras de latencia adicionales.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas comparables del mismo repositorio o categoría con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Ámbito muy restringido: solo controla el robot microduck con observaciones de 61 dimensiones y 14 acciones; no es reutilizable como modelo de propósito general.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento por refuerzo en GPU no es reproducible bit a bit; los pesos exactos no se pueden regenerar de forma determinista.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en el robot real frente al simulador.
- Sin datos de sesgos ni de alucinación aplicables, al no ser un modelo de lenguaje; el riesgo principal es el fallo de la política de locomoción en condiciones no vistas durante el entrenamiento.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m-auto3
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
