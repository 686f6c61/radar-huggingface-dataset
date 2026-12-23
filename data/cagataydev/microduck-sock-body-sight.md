# cagataydev/microduck-sock-body-sight

## Resumen

Sight es un controlador de politica (policy) para un robot simulado bípedo de tipo MicroDuck, desarrollado por el usuario cagataydev y publicado en Hugging Face bajo el identificador `cagataydev/microduck-sock-body-sight`. Su tarea es recoger un calcetín (una tira articulada de 60 mm impresa en una pista) mediante una acción coordinada de cuerpo completo que implica 15 articulaciones: ambas piernas, cuello, cabeza y mandíbula. El modelo está diseñado exclusivamente para simulación en MuJoCo y no debe ejecutarse en un MicroDuck físico.

El controlador procesa 65 valores a 50 Hz (lecturas de IMU, ángulos articulares, velocidades y acciones previas) y produce 15 offsets en radianes respecto a una pose de reposo. Se exporta en formato ONNX y se acompaña de un kit de simulación descargable con scripts de verificación offline. Su relevancia radica en que documenta con rigor sus resultados de prueba (0/9 agarres verificados con geometría CAD detallada, 7/9 con pads divididos) y en que sirve como ejemplo reproducible de políticas de manipulación de cuerpo completo en robótica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (controlador) adaptada de las redes Pollen Robotics Ground Pick y VelStand; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 65 valores a 50 Hz |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible en la ficha; la geometria adaptada de Pollen Robotics esta bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (kit de simulacion con `verify.py`, `replay.json` y `manifest.json`) |

## Arquitectura y entrenamiento

Sight es una politica de control entrenada para un robot simulado de 15 articulaciones. La model card indica que adapta las redes Pollen Robotics Ground Pick y VelStand, y que la geometria de Pollen Robotics fue adaptada para la pelicula bajo licencia CC BY-NC-SA 4.0. Los objetos impresos provienen de MicroDuck Objects. Todas las grabaciones son sinteticas.

El controlador opera en bucle cerrado a 50 Hz: recibe 65 valores (IMU, angulos articulares, velocidades y acciones previas) y emite 15 offsets en radianes desde la pose de reposo. El simulador parte de un controlador de pie estable; un arranque en frio con acciones previas a cero suprime el alcance. La politica asume un objetivo centrado y utiliza una estimacion visual nominal centrada compilada en el grafo de accion; no dispone de camara ni de localizacion de calcetines sueltos. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Control de cuerpo completo con 15 articulaciones coordinadas (piernas, cuello, cabeza y mandibula).
- Generacion de acciones de 15 offsets en radianes a partir de 65 observaciones a 50 Hz.
- Ejecucion en bucle cerrado dentro de simulacion MuJoCo.
- Exportacion a ONNX para inferencia offline con NumPy y ONNX Runtime.
- Verificacion de 270 fotogramas de accion frente a observaciones guardadas mediante `verify.py`.
- No dispone de vision, camara ni localizacion de objetos; asume objetivo centrado.
- No es un modelo de lenguaje: no genera texto, codigo, matematicas ni soporta tool calling, agentes o capacidades multilingues.

## Casos de uso

- Evaluacion de politicas de manipulacion en simulacion: Sight sirve como referencia reproducible para comparar controladores de recogida de cuerpo completo en MuJoCo, con metricas documentadas de agarre verificado, ciclos completos y retornos estables.
- Investigacion en control de cuerpo completo: el modelo coordina piernas, cuello, cabeza y mandibula en una sola politica, lo que permite estudiar el acoplamiento entre locomocion y manipulacion en robots bipedos simulados.
- Benchmarking de geometrias de contacto: la model card compara tres geometrias (CAD detallado, pads divididos y dashboard) con resultados distintos (0/9, 7/9 y 0/9 agarres verificados), lo que lo hace util para analizar el impacto del modelado de colisiones.
- Validacion de pipelines de inferencia ONNX: el kit incluye `verify.py` y `replay.json` para comprobar 270 fotogramas de accion, util como caso de prueba de integracion de ONNX Runtime en flujos roboticos.
- Docencia y demostraciones en simulacion: el Space asociado permite cambiar pose y semilla y ejecutar una simulacion en bucle cerrado, adecuado para ilustrar politicas de control en entornos academicos.
- Desarrollo de tareas de recogida de objetos en robots simulados: aunque limitado a un objetivo centrado de 60 mm, el controlador sirve como punto de partida para tareas de pick-up en pistas impresas dentro de simulacion.

## Benchmarks y rendimiento

Resultados de prueba publicados en la model card (nueve arranques por mandibula: una pose fija a 65 mm con semilla 1015108 y ocho colocaciones aleatorias cerca del centro con semillas 5520000–5520007; todos con los pesos exportados):

| Geometria de contacto | Agarre verificado | Ciclos completos | Retornos estables |
|---|---:|---:|---:|
| CAD detallado | 0/9 | 0/9 | 9/9 |
| Pads divididos | 7/9 | 0/9 | 9/9 |
| Dashboard | 0/9 | 0/9 | 9/9 |

Un agarre verificado exige al menos 30 mm de holgura durante un segundo, contacto opuesto en 180 de 200 muestras, al menos 45 muestras portantes y una revision de colisiones y liner sobre 67 mallas. El ciclo completo comprueba ademas liberacion, contactos, postura y el traspaso de pie de dos segundos. La cesta es decorado para esta prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU con NumPy y ONNX Runtime segun la model card.
- GPU recomendadas: no se especifican; al ser una politica ONNX de 65 entradas y 15 salidas, no requiere GPU dedicada.
- Cabida en GPU de consumo: no aplica; la inferencia offline descrita usa CPU.
- Opciones de despliegue: ONNX Runtime con NumPy para inferencia offline (`python verify.py`), y simulacion MuJoCo en bucle cerrado mediante el Space o el kit descargable.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz en simulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sight (cagataydev) | no disponible | 65 valores a 50 Hz | 0/9 a 7/9 agarres verificados segun geometria | no disponible (geometria base CC BY-NC-SA 4.0) | Hugging Face y Space |
| Pollen Robotics Ground Pick | no disponible | no disponible | no disponible | no disponible | Hugging Face (`pollen-robotics/microduck-policies`) |
| Pollen Robotics VelStand | no disponible | no disponible | no disponible | no disponible | Hugging Face (`pollen-robotics/microduck-policies`) |

Sight adapta las redes Ground Pick y VelStand de Pollen Robotics; no se dispone de datos cuantitativos de esos modelos en la informacion proporcionada para una comparacion numerica.

## Limitaciones y advertencias

- Solo simulacion: la model card advierte explicitamente de que no debe ejecutarse en un MicroDuck fisico.
- Sin vision ni localizacion: asume un objetivo centrado y utiliza una estimacion visual nominal compilada; no hay camara ni deteccion de calcetines sueltos.
- El clip toco el cuerpo durante el alcance ilustrado y el levantamiento medido fallo la comprobacion de contacto.
- Cero ciclos completos en las tres geometrias probadas; los agarres verificados solo alcanzan 7/9 con pads divididos.
- Arranque en frio con acciones previas a cero suprime el alcance; requiere partir de un controlador de pie estable.
- La verificacion con entradas grabadas no prueba la fisica ni certifica un agarre fisico.
- Licencia no disponible en la ficha; la geometria adaptada de Pollen Robotics esta bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esa parte.
- Riesgo de alucinacion y sesgos: no aplica al no ser un modelo de lenguaje; no se documentan sesgos.
- Repositorio de 0.0 GB y sin descargas ni likes en el momento de la consulta; soporte comunitario inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-sock-body-sight
- Space de demostracion: https://cagataydev-microduck-sock-challenge.hf.space/full-body/?policy=sight
- Kit de simulacion (descarga): https://huggingface.co/cagataydev/microduck-sock-models/resolve/main/full-body/sight.zip?download=true
- Resultados: https://huggingface.co/cagataydev/microduck-sock-body-sight/resolve/main/results.json
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-body-sight/resolve/main/manifest.json
- Politicas MicroDuck de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Geometria Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
