# cagataydev/microduck-arena-breakaway

## Resumen

Breakaway es una politica de control para robots (policy) entrenada mediante aprendizaje por refuerzo para completar un sprint recto de 2 metros en el simulador MicroDuck Arena de Pollen Robotics. La desarrolla el usuario cagataydev y se publica como un unico fichero ONNX con 14 salidas de objetivos articulares a 50 Hz, a partir de 61 entradas de observacion. El modelo esta pensado exclusivamente para simulacion y compite dentro del evento `sprint-2m` de la Arena.

Su relevancia radica en que documenta de forma reproducible un flujo completo de entrenamiento (transferencia de un actor PPO preentrenado en 4.096 mundos de mjlab, busqueda de coeficientes por entropia cruzada y evaluacion con un evaluador versionado) con resultados publicados: 1.313 s de media en las cinco salidas estandar y 250/256 finalizaciones en un panel de 256 salidas nuevas. Es un ejemplo de politica de locomania de tamano minimo, distribuible en un fichero ONNX de menos de 1 MB, lo que facilita su inspeccion y su reproduccion.

No se dispone de informacion sobre el numero de parametros de la red ni sobre la arquitectura interna exacta mas alla de que se trata de un actor entrenado con PPO. La licencia del artefacto no esta declarada en la model card, aunque el clip renderizado se comparte bajo CC BY-NC-SA 4.0 y el framework de entrenamiento pertenece a Pollen Robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (actor) entrenada con PPO; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion de 61 valores por paso |
| Tipos de cuantizacion | no disponible (exportacion ONNX en coma flotante) |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | no disponible para el artefacto; el clip renderizado es CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La politica es un actor de PPO heredado de una politica previa denominada Sock Heist, transferida en la actualizacion 1500 del entrenamiento y congelada despues. El entrenamiento se realizo sobre 4.096 mundos simultaneos en mjlab, ejecutados con Hugging Face Jobs, con una funcion de recompensa que combina velocidad hacia delante y un objetivo de frenado independiente. La red recibe 61 valores de entrada (lecturas de sensores, pose y peticion de velocidad) y emite 14 objetivos articulares a 50 Hz.

Sobre la politica congelada se aplico una busqueda por entropia cruzada que ajusto 15 coeficientes de entrada y de motor para este circuito concreto: peticion de velocidad hacia delante, pose, lecturas de sensores, ganancias de piernas y cuello, y desplazamientos articulares. El controlador de realimentacion resultante es el mismo para todas las salidas y no emplea ninguna tabla de trayectorias. Los datos de test publicados incluyen los coeficientes, el digest del padre y los resultados de la seleccion, lo que permite reproducir la evaluacion con el evaluador de la Arena (Arena 0.7.0, runner 5, Python 3.12).

## Capacidades

- Locomocion recta en simulacion: ejecuta un sprint de 2 m desde una pose de pie perturbada sin derivar hacia la pared.
- Control a 50 Hz con 14 objetivos articulares y 61 entradas de observacion.
- Controlador de realimentacion unico valido para todas las posiciones de salida, sin tablas de trayectoria.
- Gestion de perturbaciones de pose inicial y de retardo del motor, con 250/256 finalizaciones y 63/64 en un panel adicional sobre Apple silicon.
- Frenado tras cruzar la linea, aunque con caidas documentadas en continuaciones de un segundo (2/5 con comando mantenido, 1/5 con comando liberado).
- No dispone de capacidades de lenguaje, vision, audio ni tool calling: es una politica de control.

## Casos de uso

- Evaluacion comparativa de politicas de locomocion: el modelo se carga en la Arena con `uv run arena score policy.onnx --event sprint-2m` y se compara con Starting Pistol sobre las mismas 256 salidas, lo que permite medir tiempos y tasas de finalizacion de forma reproducible.
- Estudio de transferencia entre tareas: al derivar de un actor entrenado para otra tarea (Sock Heist) y congelado en la actualizacion 1500, sirve como caso de analisis de cuanto conocimiento locomotor se transfiere entre habilidades.
- Ajuste de controladores de realimentacion en simulacion: los 15 coeficientes sintonizados por entropia cruzada permiten estudiar la sensibilidad del control a ganancias de pierna, cuello y desplazamientos articulares antes de tocar hardware.
- Simulacion masiva de perturbaciones: los 4.096 mundos de mjlab y los paneles de 256 y 64 salidas permiten caracterizar robustez frente a retardo de motor y poses iniciales fuera de distribucion.
- Docencia e investigacion en RL para robotica: el repositorio de entrenamiento de Pollen Robotics y el manifiesto con checksums y digest del padre permiten reconstruir el pipeline completo.
- Referencia para despliegue ONNX en bucles de control: el fichero ONNX de 61 a 14 dimensiones a 50 Hz es un ejemplo minimo de integracion de una politica neuronal en un runtime de inferencia ligero.

## Benchmarks y rendimiento

| Modelo | Arena | Finalizaciones | Mediana en exitos | Media en todas las salidas |
|---|---:|---:|---:|---:|
| Starting Pistol | 1.458 s | 254/256 | 1.435 s | 1.818 s |
| Breakaway | 1.313 s | 250/256 | 1.305 s | 2.446 s |

Datos adicionales publicados:

| Prueba | Resultado |
|---|---|
| Evaluacion Linux sobre las 5 salidas estandar | 1.313 s, 5/5 finalizaciones |
| Validacion separada | 30/30 finalizaciones, media 1.304 s |
| Panel Apple silicon | 63/64 finalizaciones, media 2.074 s con penalizaciones de timeout |
| Continuacion de 1 s con comando mantenido | 2/5 caidas |
| Continuacion de 1 s con comando liberado | 1/5 caidas |
| Comando de avance seleccionado | 1.20 m/s (entrada de control, no velocidad real) |

## Requisitos de hardware

- VRAM para inferencia: no disponible; con 61 entradas y 14 salidas en un unico fichero ONNX, la huella es marginal y cabe en CPU.
- GPU recomendadas: no requiere GPU; las corridas documentadas se realizaron en Apple silicon y en Linux x86-64.
- Cabe en cualquier GPU de consumo, e incluso en equipos sin GPU, al ejecutarse via runtime ONNX en CPU.
- Despliegue: runtime ONNX (por ejemplo ONNX Runtime); el flujo de evaluacion oficial usa `uv run arena score` con Python 3.12 y runner version 5.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso); el clon local renderizado con 5 salidas se ejecuta a velocidad real en Apple silicon, el resto a mitad de velocidad. No se publican mediciones de throughput.

## Comparativa con modelos similares

| Modelo | Categoria | Rendimiento (Arena) | Finalizaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breakaway | Politica de sprint 2 m | 1.313 s | 250/256 | no disponible | `cagataydev/microduck-arena-breakaway` |
| Starting Pistol | Politica de sprint 2 m | 1.458 s | 254/256 | no disponible | `cagataydev/microduck-arena-starting-pistol` |
| Sock Heist | Politica originaria (actor padre) | no disponible en esta ficha | no disponible | no disponible | referenciada en la model card |

## Limitaciones y advertencias

- Validada solo en simulacion: la model card indica explicitamente que no ha sido validada para robots fisicos.
- Menor robustez que Starting Pistol: cae mas y su media con penalizaciones (2.446 s) empeora la de su competidor (1.818 s), pese a tener mejor mediana sobre exitos.
- Cae en el 40 % de las continuaciones de un segundo con el comando mantenido y en el 20 % con el comando liberado; la Arena deja de cronometrar al cruzar la linea, por lo que ese comportamiento no penaliza la puntuacion.
- El comando de avance de 1.20 m/s es una entrada de control, no una velocidad real medida.
- Entorno de ejecucion acoplado: la puntuacion oficial depende de Arena 0.7.0, runner 5 y Python 3.12; la CLI puede seleccionar una velocidad de comando distinta en carreras.
- Licencia del artefacto no declarada: no hay permiso explicito de uso comercial para el fichero ONNX. El clip renderizado es CC BY-NC-SA 4.0 (no comercial).
- El framework de entrenamiento y la geometria simulada pertenecen a Pollen Robotics y estan sujetos a las condiciones de su repositorio y de la `challenge` referenciada.
- Sin datos de parametros ni de arquitectura interna, lo que impide estimar coste de entrenamiento a partir del artefacto publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-breakaway
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-breakaway/tree/03d184030ebc1e9d20ea32173d46853a16d101c1
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABATBZ5EF90M387FDRJ
- Modelo comparable (Starting Pistol): https://huggingface.co/cagataydev/microduck-arena-starting-pistol/tree/0aa4937dbe13a6b4fbc465351ab11423f93c2152
- Framework de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de Pollen Robotics: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aaf3d95e34b5ea6b1b5b5c58b0c
- Licencia del clip renderizado: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Artefactos del repositorio: `policy.onnx`, `manifest.json`, `evaluation.json`, `official.json`, `paired.json`, `SHA256SUMS`, `replay.mp4`, `media/preview.mp4`, `race.mp4`, `race.jpg`, `poster.png`, `film.json`
