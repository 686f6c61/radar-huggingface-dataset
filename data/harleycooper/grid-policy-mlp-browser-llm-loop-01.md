# HarleyCooper/grid-policy-mlp-browser-llm-loop-01

## Resumen

grid-policy-mlp-browser-llm-loop-01 es un checkpoint de una red neuronal pequena (un MLP de 17.253 parametros con arquitectura 500 → 32 → 32 → 5 y activacion tanh) que juega al Breakout sobre una fisica de rejilla 10x10. No es un modelo de lenguaje: es una politica de refuerzo entrenada originalmente con PPO y posteriormente modificada mediante un bucle de reparacion asistido por un LLM. Lo desarrolla HarleyCooper y se publica bajo licencia MIT en Hugging Face.

El interes del artefacto no esta en el modelo en si, sino en el proceso: un LLM anfitrion (Kimi-K3, accedido via Hugging Face Inference Providers) propone ediciones escalares de pesos usando un conjunto de herramientas, y un verificador determinista (codigo de simulacion, no un LLM) decide que parches se promueven. De las 17.253 cifras del vector de pesos original, solo 16 cambian, y aun asi el rendimiento medido en 1.024 partidas no vistas sube de 2,96 a 3,62 ladrillos por partida.

Es relevante ahora como ejemplo reproducible de programacion en espacio de pesos (weight-space programming) con traza de auditoria completa: cada prompt, llamada a herramienta, parche y veredicto, incluidos los rechazados, esta en el directorio `experiment/`. El modelo base es HarleyCooper/grid-policy-mlp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP denso 500 → 32 → 32 → 5, activacion tanh |
| Parametros totales | 17.253 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es una rejilla 10x10) |
| Tipos de cuantizacion | no disponible (pesos escalares de una politica; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible en la informacion proporcionada (mismo formato que el modelo base) |

## Arquitectura y entrenamiento

La politica es un perceptron multicapa de tres capas: una entrada de 500 dimensiones (la rejilla 10x10 codificada), dos capas ocultas de 32 unidades con tanh y una capa de salida de 5 logits que se convierten en probabilidades sobre cinco acciones. Los pesos originales provienen de un entrenamiento PPO. El checkpoint publicado es el resultado de una unica ejecucion acotada de un bucle de reparacion: el editor LLM recibe seis herramientas (`get_overview`, `inspect_failure`, `read_weights`, `draft_readout_edit`, `test_patch`, `submit_patch`) y puede proponer como maximo 64 ediciones escalares por parche.

El controlador juega partidas deterministas y muestreadas, y un oraculo exacto etiqueta los estados fallidos (cuando la politica asigna probabilidad a una accion que acorta la partida maxima posible). El verificador compara candidato e incumbente en 512 partidas nuevas con numeros aleatorios emparejados y solo promueve si la ganancia media supera 0,10 ladrillos, la ganancia menos dos errores estandar pareados es positiva y la media en las 10 partidas deterministas no decrece. La herramienta `draft_readout_edit` es un calculador en forma cerrada que ajusta la capa de lectura W3 para mover el margen de logits, con penalizacion sobre los demas estados visitados.

## Capacidades

- Jugar al Breakout sobre la fisica exacta del visualizador web del autor (rejilla 10x10, cinco acciones).
- Generar probabilidades de accion a partir de una codificacion de la rejilla.
- Reparacion de politica mediante edicion acotada de pesos con verificacion estadistica.
- Trazabilidad completa del proceso de edicion (prompts, llamadas a herramientas, parches y veredictos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en programacion en espacio de pesos: usar el repositorio como caso de estudio reproducible de edicion de pesos guiada por LLM con puerta de verificacion estadistica.
- Docencia sobre RL y evaluacion: ilustrar como una mejora de 16 numeros en 17.253 puede medirse con intervalos de confianza pareados.
- Desarrollo de metodos de reparacion de politicas: el bucle `trained_loop.py` sirve como plantilla para minar fallos, proponer parches y validarlos en partidas nuevas.
- Benchmarking de editores LLM: comparar distintos modelos anfitriones sobre la misma tarea y el mismo verificador.
- Auditoria de procesos automatizados: el directorio `experiment/` documenta parches rechazados, util para estudiar modos de fallo de editores automaticos.
- Reproduccion en CPU: el modelo y el bucle caben en un job de CPU basico, lo que permite replicar el experimento sin GPU.

## Benchmarks y rendimiento

Auditoria final sobre 1.024 partidas no vistas, pesos originales frente a pesos seleccionados:

| Metrica | PPO original | Tras el bucle |
|---|---:|---:|
| Ladrillos medios por partida (juego muestreado) | 2,96 | 3,62 |
| Partidas que superan el paso 20 (muestreado) | 46,9% | 61,0% |
| Partidas que completan el tablero (muestreado) | 0% | 0% |
| Ladrillos medios en 10 partidas deterministas | 3,1 | 3,7 |
| Partidas deterministas que superan el paso 20 | 5 de 10 | 7 de 10 |

Ganancia pareada: 0,658 ladrillos por partida, error estandar 0,080. De las 1.024 partidas, 340 mejoraron, 289 empeoraron y 395 no cambiaron. En 20.000 partidas con `main.js` real en Node y `Math.random`, los pesos originales dan 3,03 ladrillos y este checkpoint 3,70.

Resultados por ronda del bucle:

| Ronda | Envio del editor | Numeros cambiados | Ganancia en puerta (ladrillos) | Error estandar | Decision |
|---|---|---:|---:|---:|---|
| 0 | Dos borradores del calculador elegidos, dimensionados y combinados | 16 (W3) | +0,559 | 0,114 | Promovido |
| 1 | Ediciones propias leyendo unidades ocultas 18 y 22 | 4 (W3) | −0,162 | 0,089 | Rechazado |
| 2 | Ediciones propias a los sesgos up y down | 2 (b3) | +0,068 | 0,052 | Rechazado (ganancia no superior a 0,10) |

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo tiene 17.253 parametros y cabe en cualquier GPU o CPU.
- GPU recomendadas: no requiere GPU; el bucle de reparacion se ejecuto en un Hugging Face Job de CPU basico.
- Cabe en cualquier GPU de consumo y en CPU.
- Opciones de despliegue: ejecucion directa del codigo de simulacion (`main.js` en Node o `trained_loop.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grid-policy-mlp-browser-llm-loop-01 | 17.253 | no disponible | 3,62 ladrillos/partida (1.024 partidas no vistas) | MIT | Hugging Face |
| grid-policy-mlp (original PPO) | 17.253 | no disponible | 2,96 ladrillos/partida (mismas 1.024 partidas) | no disponible en la informacion | Hugging Face |
| Otros checkpoints del mismo bucle | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de LLM (MMLU, HumanEval, GSM8K).
- El propio autor advierte que se trata de una reparacion pequena con traza de auditoria completa, no de un metodo resuelto.
- La mejora es promedio: de 1.024 partidas, 289 empeoraron tras el parche.
- El modelo nunca completa el tablero (0% en ambas versiones).
- El editor LLM no controla la pala; solo propone ediciones escalares, y el verificador es codigo de simulacion, no un LLM.
- La herramienta `draft_readout_edit` es un calculador en forma cerrada, por lo que parte del merito del parche promovido corresponde al calculador y no al editor.
- Riesgo de sobreajuste a la fisica de rejilla concreta del visualizador; no se documenta transferencia a otras variantes del juego.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero el alcance practico del modelo es experimental y educativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HarleyCooper/grid-policy-mlp-browser-llm-loop-01
- Modelo base: https://huggingface.co/HarleyCooper/grid-policy-mlp
- Visualizador de la politica: https://harleycoops.github.io/breakout-policy-visualizer/
- Editor LLM utilizado: https://huggingface.co/moonshotai/Kimi-K3
- Codigo del bucle: `experiment/code/trained_loop.py` (dentro del repositorio del modelo)
- Registro de experimentos: `experiment/` (dentro del repositorio del modelo)
