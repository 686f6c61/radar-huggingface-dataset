# cagataydev/microduck-107-the-invisible-string

## Resumen

MicroDuck 107 · The Invisible String es una política de control (actor) entrenada para robótica simulada, publicada por el usuario cagataydev dentro del ecosistema MicroDuck Arena de Pollen Robotics. No es un modelo de lenguaje: es una política neuronal exportada en ONNX que controla cuatro "patos" simulados en una coreografía de 12 segundos denominada "Stage rehearsal", dentro del evento simulado "got-a-talent". La política se deriva del modelo base cagataydev/microduck-arena-quartet, que permanece congelado, y se obtiene mediante seis rondas de búsqueda por entropía cruzada que ajustan un conjunto de ganancias (gains) sobre las señales de control del actor original.

El interés de esta ficha es limitado pero concreto: muestra un flujo de trabajo reproducible de optimización de políticas en simulación física compartida (MuJoCo), con evaluación emparejada de siete arranques y artefactos completos (política ONNX, línea temporal, código de entrenamiento y evaluación). El actor consume 61 observaciones y produce 14 salidas a 50 Hz, y está pensado exclusivamente para simulación: el propio autor advierte de que no debe usarse en robots físicos.

Al tratarse de una política específica de una actuación concreta, su relevancia para desarrolladores e investigadores es la de un ejemplo metodológico de ajuste de controladores por búsqueda de hiperparámetros en un entorno simulado, no la de un componente reutilizable de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (actor) exportada en ONNX; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 entradas a 50 Hz |
| Tipos de cuantizacion | No disponible (el tag base_model:quantized apunta al modelo base, no a esta política) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 para código y política; medios renderizados bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

La política es un actor neuronal que opera a 50 Hz con 61 observaciones de entrada y 14 salidas de control. Cada uno de los cuatro patos lee su propia parte de la partitura y ejecuta el mismo controlador; los actores no tienen visión directa unos de otros. La música, el timing y los roles están guionizados. El entrenamiento no consiste en un ajuste completo de pesos, sino en una búsqueda por entropía cruzada de seis rondas con 14 candidatos por ronda evaluados sobre el escenario de Arena en física compartida. Las ganancias seleccionadas escalan las señales de avance, desplazamiento lateral, pitch de cabeza, mirada, roll de cabeza y roll del tronco; las ganancias inactivas permanecen en uno.

El proceso es reproducible: el repositorio incluye arena2_ensemble.py con las piezas, la partitura, la recompensa y el bucle de optimización, además de search.json con las ganancias elegidas. Con ONNX 1.22.0 y Arena 0.7.0 instalados, la función adapt() regenera byte a byte el policy.onnx publicado a partir de base.onnx y las ganancias guardadas. La recompensa interna mide seguimiento de cabeza y expresividad, con penalizaciones por deriva, aglomeración y pérdida de equilibrio, y es específica de esta actuación.

## Capacidades

- Control motor simulado de cuatro agentes ("performers") coordinados por partitura durante 12 segundos.
- Seguimiento de una coreografía guionizada: tirón imaginario de izquierda a derecha y retorno, con las cabezas liderando cada cambio de dirección.
- Control de señales de avance, desplazamiento lateral, pitch de cabeza, mirada, roll de cabeza y roll del tronco mediante ganancias escalares.
- Ejecución determinista en simulación MuJoCo con física compartida entre los cuatro actores.
- Evaluación emparejada reproducible mediante el comando arena score.
- Reproducción local del replay con sintetizador de audio incluido.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Replicación de experimentos de optimización de políticas: el flujo con arena2_ensemble.py y search.json permite reproducir exactamente la política publicada y volver a ajustar las ganancias con el comando python arena2_ensemble.py 107, útil para estudiar búsqueda por entropía cruzada en control simulado.
- Evaluación comparativa de actores en un banco de pruebas común: el comando arena score policy.onnx --event got-a-talent --timeline timeline.json permite puntuar esta política frente a otras variantes del modelo base en el mismo escenario y con la misma métrica de recompensa.
- Docencia y demostración de coordinación multiagente sin comunicación directa: los cuatro patos ejecutan el mismo controlador con partes distintas de la partitura y sin visión mutua, lo que sirve para ilustrar coordinación implícita por guion.
- Generación de datos sintéticos de movimiento para investigación en animación: el replay en MuJoCo y el archivo timeline.json proporcionan trayectorias etiquetadas de 12 segundos a 50 Hz para estudiar seguimiento de cabeza y expresividad.
- Integración en pipelines de simulación robótica: al ser un ONNX de 61 entradas y 14 salidas a 50 Hz, puede cargarse en un bucle de control simulado con ONNX Runtime sin dependencias de entrenamiento.
- Auditoría de metodología de evaluación: las siete pruebas emparejadas con medidas de recompensa interna, deriva lateral y ausencia de caídas sirven como plantilla para diseñar protocolos de evaluación reproducibles en proyectos de robótica simulada.
- Base para experimentos de ajuste de ganancias en otras actuaciones: el código de adapt() y el bucle de búsqueda pueden reutilizarse con otras partituras del ecosistema MicroDuck Arena.

## Benchmarks y rendimiento

El autor publica una evaluación emparejada de siete arranques comparando el actor sin modificar con el actor seleccionado:

| Medida | Actor sin modificar | Actor seleccionado |
|---|---:|---:|
| Recompensa interna media (mayor es mejor) | -0.054 | 0.222 |
| Peor deriva lateral final media (menor es mejor) | 25.7 cm | 16.8 cm |
| Actuaciones sin caídas | 7/7 | 7/7 |

La recompensa mide seguimiento de cabeza y expresividad, con deducciones por deriva, aglomeración y pérdida de equilibrio, y es específica de esta actuación. El atractivo para audiencia y la votación de Arena no se han medido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política es un ONNX de 61 entradas y 14 salidas a 50 Hz, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU. La inferencia puede ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, dado el reducido tamaño de la política; no se publican cifras concretas.
- Opciones de despliegue: ONNX Runtime con ONNX 1.22.0 y MicroDuck Arena 0.7.0 para la evaluación y el replay; el replay usa MuJoCo en el primer arranque y un sintetizador local.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz (paso de 20 ms) según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-107-the-invisible-string | Política de control ONNX | No disponible | 61 observaciones, 14 salidas a 50 Hz | Apache 2.0 (medios CC BY-NC-SA 4.0) | Hugging Face |
| microduck-arena-quartet | Política base (congelada) | No disponible | No disponible | No disponible | Hugging Face |
| Otras políticas MicroDuck Arena | Políticas de control ONNX | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada; la única comparación cuantitativa publicada es la del actor sin modificar frente al actor seleccionado dentro de este mismo repositorio.

## Limitaciones y advertencias

- Uso exclusivo en simulación: el autor indica explícitamente que este export debe mantenerse fuera de robots físicos.
- Es una política específica de una actuación de 12 segundos ("got-a-talent"); no es un modelo de propósito general ni un modelo de lenguaje.
- La recompensa interna está ajustada a esta actuación concreta y no mide atractivo para audiencia ni votación de Arena.
- Los actores no tienen visión directa unos de otros; la coordinación depende por completo de la partitura y del timing guionizados.
- Los medios renderizados (vídeo, póster) están bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial aunque el código y la política sean Apache 2.0.
- Los componentes upstream conservan sus propios términos; deben revisarse NOTICE.md y SHA256SUMS antes de redistribuir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay información sobre sesgos, alucinación o limitaciones de idioma porque no aplican a este tipo de modelo.
- El script de reajuste de ganancias sube resultados a un repositorio privado de Hub configurado por el usuario; hay que tenerlo en cuenta antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-107-the-invisible-string
- Modelo base: https://huggingface.co/cagataydev/microduck-arena-quartet
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/cagataydev/microduck-arena-quartet/tree/6d20dd62ac8c87b846028d7ed34403dfeb7e0b56
- Espacio MicroDuck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Licencia CC BY-NC-SA 4.0 de los medios: https://creativecommons.org/licenses/by-nc-sa/4.0/
