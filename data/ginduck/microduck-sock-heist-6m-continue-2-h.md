# GinDuck/microduck-sock-heist-6m-continue-2-h

## Resumen

Microduck-sock-heist-6m-continue-2-h es un checkpoint de politica de refuerzo entrenado para el robot cuadrupedo microduck de Pollen Robotics. No es un modelo de lenguaje, sino una politica neuronal de control motor que se ejecuta a 50 Hz sobre el robot fisico y que ha sido entrenada mediante aprendizaje por refuerzo en simulacion (mjlab) para resolver una tarea concreta de manipulacion: acercarse a un objetivo tipo calcetin, esquivar guardias y capturarlo sin ser detectado en menos de 10 segundos por episodio.

El autor, GinDuck, lo publica como segundo checkpoint de su serie "sock heist", con la variante "continue-2-h" y el identificador de entrenamiento 6m (probablemente 6 millones de pasos o iteraciones, aunque la model card no lo explicita). El modelo se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, junto con un `manifest.json` compatible con el esquema 2 del manifiesto de politicas de microduck.

Su relevancia es acotada pero clara: demuestra el flujo completo de entrenamiento, exportacion y despliegue de politicas de RL en un cuadrupedo de bajo coste, con un pipeline reproducible documentado (repositorio microduck-challenges, commit concreto, semilla fija). Es material de referencia para quien quiera entrenar sus propias politicas para microduck o entender como se empaqueta una politica como gait cargable en un slot del daemon `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de RL (arquitectura no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` |
| Observacion | 61 dimensiones |
| Acciones | 14 dimensiones |
| Frecuencia de control | 50 Hz |
| Tipo de politica | Perpetua (se ejecuta hasta que se detiene) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (numero de capas, tipo de MLP o red recurrente). Lo que si se documenta es el entorno y el proceso de entrenamiento: la tarea se identifica como `Mjlab-SockHeist6m-MicroDuck`, entrenada con la pila mjlab-microduck 0.1.0 sobre el commit `1efd853be`, en la rama `sock-continue-2` del repositorio `pollen-robotics/microduck-challenges`, commit `10ba3a426`, con semilla 1 y checkpoint 300.

El entrenamiento se ejecuto con 4096 entornos paralelos, hasta 1000 iteraciones maximas del agente, logger TensorBoard y nombre de ejecucion `continue-2`. El autor advierte explicitamente que el entrenamiento no es reproducible bit a bit entre maquinas: misma semilla y mismo codigo producen una politica comparable, no identica. La politica es "perpetua": no tiene condicion de terminacion interna, se ejecuta como una marcha continua hasta que el daemon la descarga del slot. El normalizador de observaciones esta embebido en el ONNX, de modo que el robot debe alimentar observaciones en crudo.

## Capacidades

- Control motor cuadrupedo a 50 Hz para el robot microduck (61-D de observacion, 14 acciones).
- Ejecucion de una tarea especifica de "sock heist": aproximacion al objetivo, evasion de guardias y captura del calcetin.
- Politica perpetua: mantiene la marcha indefinidamente hasta que se detiene externamente.
- Capacidad de completar cada episodio en menos de 10 segundos, segun el autor.
- Despliegue mediante el daemon `robotctl` (carga en un slot de politica).
- Sin soporte de tool calling, agentes, lenguaje, vision ni audio: no es un modelo generativo.

## Casos de uso

- Demostracion de aprendizaje por refuerzo en robotica de bajo coste: usar la politica como ejemplo funcional de un flujo completo simulacion a robot real con microduck, sirviendo de plantilla para entrenar otras tareas.
- Benchmark interno de politicas: comparar esta politica contra otras variantes del mismo autor o contra politicas propias en la misma tarea `SockHeist6m` para medir tiempos de captura y tasa de exito.
- Docencia y talleres de RL: cargar la politica en un microduck y observar en vivo una marcha entrenada, ilustrando conceptos de observacion, accion y frecuencia de control.
- Pruebas de integracion del daemon `robotctl`: validar el ciclo de carga de politica, slot, normalizador embebido y ejecucion perpetua en un entorno controlado.
- Reproduccion de experimentos: reentrenar con el comando documentado (misma semilla, mismo commit) para estudiar la variabilidad entre ejecuciones de RL en GPU.
- Base para fine-tuning o curricula: partir de esta politica como inicializacion para tareas derivadas de evasion o manipulacion en el mismo simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cualitativa aportada por el autor es que la politica completa cada episodio en menos de 10 segundos.

## Requisitos de hardware

- Inferencia en robot: el modelo se ejecuta en el propio microduck a traves del daemon `robotctl`; el coste computacional de una politica de 61 entradas y 14 salidas a 50 Hz es minimo y no requiere GPU.
- VRAM estimada: no disponible; por el tamano del repositorio (0.0 GB) y el formato ONNX, es esperable que quepa en CPU, pero no se documenta.
- GPU recomendadas para entrenamiento: no especificadas; el entrenamiento usa 4096 entornos en paralelo, lo que en la practica exige una GPU de gama alta (A100/H100 o similar), aunque el autor no lo indica.
- Despliegue: daemon `robotctl` con carga por slot; formato ONNX.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-continue-2-h | Politica RL para microduck | no disponible | no aplica | no disponible | Hugging Face (22 descargas) |
| Otras politicas microduck (mismo autor, serie sock-heist) | Politica RL para microduck | no disponible | no aplica | no disponible | Hugging Face |
| Politicas de locomotion genericas para cuadrupedos (p. ej. familias publicadas para Unitree, ANYmal) | Politica RL | no disponible | no aplica | variable | Repositorios de investigacion |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especifica para el robot microduck: no es transferible a otros cuadrupedos sin reentrenamiento.
- Tarea unica: solo resuelve "sock heist"; no generaliza a otras tareas ni entornos no vistos.
- Politica perpetua: no se detiene por si misma; requiere gestion externa del ciclo de ejecucion.
- Licencia no disponible: antes de cualquier uso comercial o redistribucion hay que contactar con el autor.
- Reproducibilidad limitada: el propio autor advierte que el reentrenamiento no produce pesos identicos.
- Sin informacion sobre sesgos, robustez ante perturbaciones, sim-to-real gap ni metricas cuantitativas de exito.
- Modelo con muy poca traccion (22 descargas, 0 likes): sin validacion externa conocida.
- No es un modelo de lenguaje: no admite prompts, contexto textual ni razonamiento simbolico.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-h
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos microduck: https://github.com/pollen-robotics/microduck-challenges
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (Arena Microduck): https://www.imundo.ch/quackpack/
