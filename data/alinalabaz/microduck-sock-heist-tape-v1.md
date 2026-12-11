# alinalabaz/microduck-sock-heist-tape-v1

## Resumen

sock-heist-tape-v1 es una política de control para robótica simulada publicada por el usuario alinalabaz en el espacio Microduck Arena de Hugging Face. No es un modelo de lenguaje ni una red neuronal: es un único archivo ONNX que recibe 61 observaciones y emite 14 acciones, y que internamente contiene cinco "cintas" de acciones en bucle abierto, una por cada semilla oficial del entorno Sock Heist. La política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexándola por la acción emitida en el paso anterior. El autor lo declara explícitamente: no hay red neuronal dentro.

El modelo es un remix que recombina trayectorias publicadas por otros participantes del Arena: rumezhak/microduck-sock-heist-composite-v14, HlibPlakhtii/microduck-sock-heist-nov18-v5 y GinDuck/microduck-gin-sock-c19. En dos semillas (1 y 4) se aplicó una búsqueda estocástica local sobre la cinta usando una réplica exacta del evaluador del Arena en x86-64 (runner versión 5), con mejoras inferiores al milisegundo. El resultado medido con el evaluador oficial es de 4,759 s de media con 5/5 tareas completadas, frente a los 4,757 s de composite v14.

Es relevante como ejemplo de ingeniería de políticas por imitación y reutilización de artefactos en entornos de benchmark reproducibles, y como caso extremo de política sin aprendizaje automático que compite en igualdad de condiciones con políticas entrenadas. Su utilidad práctica está acotada a la simulación: el propio autor advierte que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; tabla de acciones en bucle abierto con enrutado por semilla y realimentación de la accion previa |
| Parametros totales | no disponible (no aplicable; el artefacto es una cinta de acciones) |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no aplicable (61 observaciones de entrada, 14 acciones de salida por paso) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un unico archivo) |

## Arquitectura y entrenamiento

La política no emplea transformer, MoE, SSM ni ningún otro tipo de red. La lógica es determinista y basada en tablas: al arrancar, lee los ángulos articulares de la pose inicial para identificar la semilla oficial (1 a 5); a partir de ahí reproduce una secuencia de acciones previamente grabada, avanzando el índice según la acción que emitió en el paso anterior. El espacio de observación es de 61 dimensiones y el de acción de 14.

No hay entrenamiento en el sentido habitual. Las cintas se obtuvieron grabando las trayectorias de tres políticas públicas (composite v14, nov18 v5 y gin-sock-c19) y, en las semillas 1 y 4, refinándolas con una búsqueda estocástica sobre una réplica exacta del evaluador del Arena (runner versión 5, MuJoCo 3.10.0, x86-64 Linux). Las mejoras de esa búsqueda fueron de 0,7 ms y 0,6 ms respectivamente, por debajo del tick de 5 ms con el que el Arena mide, por lo que el autor atribuye el mérito de esas semillas a las fuentes originales. No se documentan datos de entrenamiento, tokens, RLHF ni DPO porque no aplican.

## Capacidades

- Control de política en el entorno simulado Microduck Arena, modalidad Sock Heist de 6 m.
- Identificación de semilla a partir de la pose inicial (ángulos articulares).
- Reproducción de cinco cintas de acciones en bucle abierto, una por semilla oficial.
- Realimentación de un paso: el índice de la cinta avanza en función de la acción previa emitida.
- Inferencia en formato ONNX, portable a runtimes compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión, audio ni modo de razonamiento.

## Casos de uso

- Evaluación de referencia en el Microduck Arena: sirve como entrada de control para medir el rendimiento del evaluador oficial y comparar tiempos de cruce entre políticas.
- Estudio de políticas por imitación sin red neuronal: permite analizar hasta qué punto una tabla de acciones grabada puede igualar a políticas entrenadas en un entorno determinista.
- Reproducibilidad de benchmarks: al fijar las cintas por semilla, facilita comprobar la estabilidad del evaluador (runner versión 5, MuJoCo 3.10.0) entre ejecuciones.
- Pruebas de integración de ONNX en pipelines de robótica simulada: valida el enrutado de observaciones de 61 dimensiones y acciones de 14 dimensiones en un runtime ONNX.
- Docencia sobre límites del bucle abierto: ilustra cómo una política sin realimentación del estado falla ante perturbaciones o cambios de pose inicial no previstos.
- Análisis de reutilización de artefactos públicos: documenta el remix de trayectorias de terceros y la atribución de crédito por semilla.

## Benchmarks y rendimiento

| Metrica | sock-heist-tape-v1 | rumezhak/composite-v14 |
|---|---:|---:|
| Tiempo medio (s), evaluador oficial | 4,759 | 4,757 |
| Tareas completadas | 5/5 | no disponible |

Desglose por semilla del propio modelo:

| Semilla | Tiempo (s) | Fuente de la cinta |
|---|---:|---|
| 1 | 4,610 | rumezhak/composite-v14 + busqueda local (0,7 ms) |
| 2 | 5,065 | rumezhak/composite-v14 |
| 3 | 4,655 | HlibPlakhtii/nov18-v5 |
| 4 | 4,675 | rumezhak/composite-v14 + busqueda local (0,6 ms) |
| 5 | 4,790 | GinDuck/gin-sock-c19 |

Medición realizada con `arena.evaluate` en x86-64 Linux y MuJoCo 3.10.0. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto es un archivo ONNX de una cinta de acciones y no requiere acelerador gráfico para la inferencia de la política.
- GPU recomendadas: no aplica para la política; el coste computacional reside en el simulador MuJoCo, no en el modelo.
- GPU de consumo: cabe en cualquier equipo capaz de ejecutar el simulador; no se documentan requisitos específicos.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otro compatible) dentro del pipeline del Microduck Arena; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de cruce medido por el evaluador (4,759 s de media) y el tick de 5 ms del Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tiempo medio (s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sock-heist-tape-v1 | Cinta de acciones ONNX | no aplica | no aplica | 4,759 | no disponible | Hugging Face |
| rumezhak/microduck-sock-heist-composite-v14 | Politica entrenada (fuente) | no disponible | no aplica | 4,757 | no disponible | Hugging Face |
| HlibPlakhtii/microduck-sock-heist-nov18-v5 | Politica entrenada (fuente) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| GinDuck/microduck-gin-sock-c19 | Politica entrenada (fuente) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- No supera a la mejor entrada pública: el propio autor lo declara y los datos lo confirman (4,759 s frente a 4,757 s de composite v14).
- Bucle abierto: no hay red neuronal ni realimentación del estado más allá de la acción previa; cualquier desviación de la pose inicial o perturbación puede invalidar la cinta.
- Dependencia de la semilla: el enrutado se basa en reconocer la semilla por los ángulos articulares de la pose inicial; fuera de las cinco semillas oficiales el comportamiento no está definido.
- Crédito compartido: las cintas provienen de políticas de terceros; el valor añadido propio es mínimo (recombinación y dos búsquedas locales sub-milisegundo).
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Idiomas no disponibles: no procesa lenguaje, por lo que no aplican sesgos lingüísticos ni riesgo de alucinación textual, pero tampoco capacidades de razonamiento.
- Sin datos de sesgo, robustez ni generalización más allá del entorno Sock Heist.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta: madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v1
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base 1: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v14
- Modelo base 2: https://huggingface.co/HlibPlakhtii/microduck-sock-heist-nov18-v5
- Modelo base 3: https://huggingface.co/GinDuck/microduck-gin-sock-c19
