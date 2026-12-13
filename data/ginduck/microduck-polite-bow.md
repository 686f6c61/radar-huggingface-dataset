# GinDuck/microduck-polite-bow

## Resumen

`GinDuck/microduck-polite-bow` es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de sobremesa Microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una red neuronal empaquetada en formato ONNX que genera comandos de articulación (pitch del tronco, altura, pitch del cuello y pitch de la cabeza) para ejecutar una reverencia: el robot baja desde una postura de dos apoyos, mantiene la pose medio segundo y vuelve a subir, quedándose quieto antes de devolver el control a la red de equilibrio oficial.

El modelo resuelve un problema muy concreto dentro del ecosistema Microduck: insertar una animación expresiva predecible en una ranura de política existente (el slot `ground_pick`) sin romper la estabilidad del robot. Está diseñado para el modo de marcha y se ejecuta con una periodicidad fija de 4,0 s, cediendo el control a la red `alpha_stand.onnx` en la fase 0,7 (es decir, a los 2,8 s), de modo que la reverencia encaja con la temporización oficial del sistema.

Es relevante ahora porque forma parte de un ecosistema incipiente de políticas de movimiento intercambiables para robots de bajo coste, donde el formato ONNX y una interfaz de carga sencilla (`robotctl policy load`) permiten a desarrolladores e investigadores probar comportamientos motrices sin reentrenar desde cero. El autor es GinDuck, en colaboración con iMundo, y no es una política oficial de Pollen Robotics. El repositorio ocupa 0,0 GB según Hugging Face y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motriz, exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control motriz) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Checkpoint | 1750 de la ejecución `bow-2` (3000 iteraciones, 4096 ducks) |
| Periodo de ejecución | 4,0 s; cesión de control en fase 0,7 (2,8 s) |
| Slot de política | `ground_pick` (modo marcha) |
| Entorno de prueba | Solo simulación; no probado en robot físico |

## Arquitectura y entrenamiento

La política se entrenó con el framework `pollen-robotics/microduck_rl`, en concreto sobre la rama `expressive-motions`, añadiendo una definición de movimiento `BOW_R2` que especifica componentes de pitch del tronco (0,18 rad), desplazamiento vertical `dz` (-0,006), pitch del cuello (-0,30 rad) y pitch de la cabeza (0,40 rad), con ventanas temporales de interpolación entre 0,15 y 2,35 s y un `settle_from` de 0,62. El entrenamiento consistió en 3000 iteraciones sobre 4096 instancias del robot simulado, con física aleatorizada, y el checkpoint publicado corresponde a la iteración 1750.

La arquitectura interna de la red no se detalla en la model card: se describe como una política ONNX consumida por el runtime `robotctl`, pero no se especifican número de capas, dimensión de las observaciones ni parámetros totales. La innovación técnica destacable no está en la red en sí, sino en el diseño de la interfaz temporal: la política se ejecuta como movimiento guiado por fase, se integra en una ranura del planificador oficial y devuelve el control a la red de equilibrio `alpha_stand.onnx` en un instante fijo, lo que permite encadenar animaciones expresivas con el comportamiento de marcha sin conflictos de control.

## Capacidades

- Ejecución de una reverencia completa: descenso (0,15–0,95 s), mantenimiento de la pose (0,95–1,45 s), subida (1,45–2,35 s) y estabilización hasta los 2,8 s.
- Control coordinado de cuatro grados de libertad: pitch del tronco, altura, pitch del cuello y pitch de la cabeza.
- Cesión limpia del control a la red de equilibrio oficial en la fase 0,7 del ciclo de 4,0 s.
- Estabilización previa a la entrega: a partir de ~2,64 s el robot queda quieto con las patas recogidas en postura de apoyo.
- Integración con el runtime `robotctl` mediante carga de política en el slot `ground_pick` y restauración con `policy reset`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es exclusivamente una política motriz.

## Casos de uso

- Demostraciones interactivas de robótica de sobremesa: la reverencia sirve como gesto de saludo o cierre en ferias y presentaciones, ya que el movimiento es corto (2,8 s) y termina con el robot estable, lo que facilita encadenar otras acciones.
- Pruebas de integración de políticas en `microduck_rl`: sirve como ejemplo de referencia para desarrolladores que quieran añadir movimientos expresivos con temporización fija y cesión de control a la red de equilibrio.
- Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste: el checkpoint y la definición del movimiento permiten reproducir el entrenamiento y comparar variantes de física aleatorizada.
- Evaluación de robustez ante perturbaciones: la model card reporta pruebas con empujes (96 ducks, 2 caídas), lo que permite usar la política como banco de pruebas de estabilidad tras la entrega de control.
- Educación y divulgación: el movimiento es visualmente claro y seguro en simulación, adecuado para talleres sobre control motriz y RL.
- Prototipado de animaciones expresivas: la estructura de componentes (`pitch`, `dz`, `neck_pitch`, `head_pitch`) con ventanas temporales sirve de plantilla para diseñar otros gestos.
- Validación de pipelines de despliegue ONNX en robótica: permite probar el flujo `robotctl policy load` y la restauración de políticas por defecto antes de llevar otras políticas a hardware real.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de estabilidad en simulación, no benchmarks estándar de NLP:

| Condición | Ducks | Caídas | Inclinación máxima tras la entrega | Deslizamiento del pie (95 % de los ducks) |
|---|---|---|---|---|
| Sin empujes | 256 | 0 | 7,4° | 1,7 mm |
| Con empujes | 96 | 2 | 9,1° (solo los que se mantuvieron en pie) | 35,0 mm |

Las dos caídas con empujes ocurrieron 1,2 s y 2,4 s después de la entrega de control. La red de equilibrio sola cayó una vez en 96 ducks en una prueba similar, por lo que el autor indica que la muestra es demasiado pequeña para separar ambos comportamientos.

Precisión de la pose durante el mantenimiento:

| Articulación | Objetivo | Medido |
|---|---|---|
| Tronco | 10,3° | 10,3° |
| Cuello | -17,2° | -14,8° |
| Barbilla | 22,9° | 22,8° |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se documentan parámetros, por lo que la huella es presumiblemente mínima (política ONNX de control).
- GPU recomendadas: no especificadas; al ejecutarse en el robot o en su simulador, el requisito real es el hardware del Microduck o del entorno de simulación, no una GPU de inferencia de gran formato.
- ¿Cabe en GPU de consumo? No se documenta, pero por la naturaleza del artefacto (política ONNX para un robot de sobremesa) es razonable esperar que sí; el autor no aporta cifras.
- Opciones de despliegue: runtime `robotctl` (carga mediante `robotctl policy load ground_pick GinDuck/microduck-polite-bow`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; la temporización relevante es la del ciclo de control (periodo de 4,0 s, entrega en fase 0,7), no métricas de inferencia de lenguaje.
- Requisito operativo: solo probado en simulación; el autor recomienda probarlo en el suelo, con espacio alrededor y una mano cerca del robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables del ecosistema Microduck ni datos de modelos alternativos de la misma categoría (control motriz para robots de sobremesa). El único elemento de comparación mencionado es la red de equilibrio oficial `alpha_stand.onnx`, usada como referencia de estabilidad tras la entrega de control, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Solo probado en simulación: no se ha ejecutado en un Microduck físico, por lo que el comportamiento real puede diferir.
- Dependencia de versión: la temporización se leyó del código de `pollen-robotics/microduck` en el commit `b2b0d21` (2026-10-30); otra versión del software del robot puede comportarse de forma distinta.
- Ocupa y reemplaza el slot `ground_pick` hasta que se restablece con `sudo robotctl policy reset ground_pick`.
- Solo válido en modo de marcha; no está pensado para otros modos de operación.
- Robustez limitada ante empujes: 2 caídas en 96 ducks con perturbaciones, con deslizamiento del pie de hasta 35,0 mm en el 95 % de los casos.
- No es una política oficial de Pollen Robotics; el soporte y la validación corren a cargo del autor.
- La licencia del modelo y del código de entrenamiento es Apache 2.0, pero el vídeo de previsualización usa el modelo 3D del Microduck de Pollen Robotics bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- No aplica a tareas de lenguaje, visión ni agentes; no debe evaluarse con métricas de NLP.
- Sin descargas ni likes registrados en Hugging Face en el momento de la consulta, lo que limita la validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-polite-bow
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl (rama `expressive-motions`)
- Licencia CC BY-NC-SA 4.0 del modelo 3D: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Microduck Arena / QuackPack (iMundo): https://www.imundo.ch/quackpack/
- iMundo: https://imundo.ch
