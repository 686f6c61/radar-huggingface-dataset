# cagataydev/microduck-108-the-missing-beat

## Resumen

MicroDuck 108 "The Missing Beat" es una política de control robótico (actor) entrenada para el escenario "got-a-talent" de MicroDuck Arena, un entorno de simulación de muñecos robóticos con cabeza y tronco articulados. Lo desarrolla el usuario cagataydev como una variante derivada de `cagataydev/microduck-arena-quartet`, manteniendo el actor base congelado y ajustando únicamente un conjunto de ganancias de control.

El modelo no es un modelo de lenguaje: es un actor de política en formato ONNX que mapea 61 observaciones a 14 salidas a 50 Hz, pensado para ejecutarse dentro del simulador MuJoCo a través de MicroDuck Arena 0.7.0. La variante "The Missing Beat" escenifica un cuarteto de cuatro performers durante 12 segundos en el que uno pierde una entrada y se recupera, con música, tiempos y roles guionizados.

Su relevancia es acotada: se trata de una contribución de investigación y demostración dentro de un entorno de simulación, con evaluación emparejada en siete arranques, y explícitamente no apta para robots físicos. La licencia del código y de la política es Apache 2.0, mientras que los medios renderizados usan CC BY-NC-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (actor) exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible (repo de 0.0 GB; no se declara recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 entradas a 50 Hz |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX (tag `base_model:quantized`) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 (código y política); medios renderizados CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entradas / salidas | 61 observaciones / 14 salidas a 50 Hz |
| Modelo base | `cagataydev/microduck-arena-quartet` (congelado) |
| Librería / runtime | `microduck`; MicroDuck Arena 0.7.0, ONNX 1.22.0, MuJoCo |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El actor base (`microduck-arena-quartet`) permanece congelado y cada pato lee su propia parte de la partitura ejecutando el mismo controlador. La adaptación consiste en un ajuste de ganancias que escalan las señales de control de avance, desplazamiento lateral, pitch de cabeza, mirada (gaze), roll de cabeza y roll de tronco; las ganancias inactivas se mantienen en 1. El proceso de optimización fue una búsqueda por entropía cruzada de seis rondas, evaluando 14 candidatos por ronda sobre el escenario de Arena con física compartida.

La escenificación (música, tiempos y roles) está guionizada y los actores no tienen visión directa unos de otros. La repetición se ejecuta con simulación MuJoCo en el primer arranque y un sintetizador local. El código de entrenamiento (`arena2_ensemble.py`) incluye las partes, la partitura, la recompensa y el bucle de optimización, y permite regenerar el actor a partir de las ganancias guardadas en `search.json` de forma determinista (comprobación de igualdad byte a byte con `policy.onnx`). No se especifica el número de tokens ni datos de entrenamiento, al no tratarse de un modelo de lenguaje.

## Capacidades

- Control de locomoción y postura en simulación: avance, desplazamiento lateral, pitch y roll de cabeza, gaze y roll de tronco, a 50 Hz.
- Ejecución de una coreografía guionizada de 12 segundos con cuatro performers y sincronización con una partitura.
- Seguimiento de cabeza y expresividad como parte de la función de recompensa interna.
- Recuperación ante una entrada perdida ("missing beat") con giro de tres cabezas hacia el performer rezagado.
- Evaluación emparejada reproducible mediante `arena score policy.onnx --event got-a-talent --timeline timeline.json`.
- Reconstrucción determinista del actor a partir de las ganancias guardadas.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en control multiagente en simulación: usar el actor como referencia para estudiar coordinación implícita entre agentes que comparten física pero no se observan directamente, aprovechando la evaluación emparejada en siete arranques.
- Benchmark de políticas de control en MicroDuck Arena: servir como línea base reproducible para comparar nuevas variantes de ganancias o controladores sobre el mismo escenario `got-a-talent`.
- Estudio de robustez ante perturbaciones de sincronización: el episodio "missing beat" permite medir recuperación tras una entrada perdida, con métricas de deriva lateral y caídas.
- Docencia y divulgación en robótica: el replay con MuJoCo y sintetizador local facilita demostraciones reproducibles de coordinación y control sin hardware.
- Validación de pipelines de exportación ONNX: el script de reconstrucción byte a byte sirve para verificar reproducibilidad de exportaciones con ONNX 1.22.0 y Arena 0.7.0.
- Generación de datos sintéticos de movimiento para animación: las trayectorias de 12 segundos a 50 Hz con roles guionizados pueden alimentar prototipos de animación o análisis de movimiento.
- Pruebas de integración de un runtime de simulación: verificar la compatibilidad de MicroDuck Arena 0.7.0 con actores ONNX y timelines JSON en entornos de CI.

## Benchmarks y rendimiento

Evaluación emparejada en siete arranques sobre el escenario de Arena:

| Medida | Actor sin modificar | Actor seleccionado |
|---|---:|---:|
| Recompensa interna media ↑ | 0.048 | 0.283 |
| Peor deriva lateral final media ↓ | 14.3 cm | 2.8 cm |
| Actuaciones sin caídas | 7/7 | 7/7 |

La recompensa mide seguimiento de cabeza y expresividad, con penalizaciones por deriva, apiñamiento y pérdida de equilibrio; es específica de esta actuación. El atractivo para audiencia y la votación de Arena no se han medido.

## Requisitos de hardware

- No requiere GPU: el actor es un ONNX pequeño (repo de 0.0 GB) con 61 entradas y 14 salidas a 50 Hz.
- La carga principal es la simulación MuJoCo, ejecutable en CPU; no se publican requisitos mínimos de CPU ni memoria.
- VRAM estimada: no disponible; por tamaño y naturaleza del artefacto, la inferencia del actor es viable en CPU.
- GPU recomendadas: no aplica; no se documenta aceleración GPU.
- Opciones de despliegue: MicroDuck Arena 0.7.0 con `arena score`, runtime ONNX 1.22.0 y MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el control opera a 50 Hz en simulación.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas/salidas | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-108-the-missing-beat | Política ONNX para MicroDuck Arena | 61 / 14 a 50 Hz | Apache 2.0 | Hugging Face, 0 descargas |
| microduck-arena-quartet | Actor base congelado | no disponible | Apache 2.0 (según modelo base) | Hugging Face |
| Otros actores de MicroDuck Arena | Políticas de control del mismo entorno | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros actores del ecosistema MicroDuck ni frente a políticas de control externas.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente "Keep this export off physical robots".
- La recompensa interna es específica de esta actuación y no mide atractivo para audiencia ni votación de Arena.
- Los actores no se observan entre sí; la coordinación depende de la partitura guionizada, no de percepción.
- Evaluación limitada a siete arranques emparejados; no hay resultados de benchmarks estándar.
- Los medios renderizados (vídeo, póster) usan CC BY-NC-SA 4.0, con restricción de uso comercial para esos materiales, aunque el código y la política son Apache 2.0.
- Componentes upstream conservan sus propios términos; conviene revisar `NOTICE.md` y `SHA256SUMS`.
- Repositorio sin descargas ni likes y con tamaño de 0.0 GB declarado; la disponibilidad de artefactos debe verificarse antes de integrarlo.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-108-the-missing-beat
- Modelo base: https://huggingface.co/cagataydev/microduck-arena-quartet
- Actor base (revisión fijada): https://huggingface.co/cagataydev/microduck-arena-quartet/tree/6d20dd62ac8c87b846028d7ed34403dfeb7e0b56
- MicroDuck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Artefactos del repo: `policy.onnx`, `timeline.json`, `search.json`, `replay.mp4`, `arena2_ensemble.py`, `NOTICE.md`, `SHA256SUMS`, `LICENSE-APACHE-2.0.txt`
