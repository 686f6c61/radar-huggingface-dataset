# GinDuck/microduck-sock-heist-6m-run-1031-1310-b

## Resumen

sock-heist-6m-run-1031-1310-b es un checkpoint de politica de control para el robot cuadrupedo microduck, desarrollado por el usuario GinDuck y publicado en Hugging Face. No se trata de un modelo de lenguaje, sino de una politica de aprendizaje por refuerzo entrenada para ejecutar una tarea concreta de locomocion y manipulacion: acercarse sigilosamente a un calcetin y agarrarlo sin ser detectado. El modelo se distribuye en formato ONNX y se carga en una ranura de politica del daemon robotctl del ecosistema microduck.

El checkpoint corresponde a la iteracion 900 de un entrenamiento con semilla 1 sobre la tarea Mjlab-SockHeist6m-MicroDuck, ejecutado con el framework mjlab-microduck 0.1.0 y el repositorio microduck-challenges. La politica es de tipo perpetuo: una vez cargada, se ejecuta de forma continua a 50 Hz hasta que se le indique lo contrario, actuando como una marcha o gait dentro de una ranura de politica.

Es relevante como ejemplo de politica de RL de bajo nivel para robotica de bajo coste, entrenada con receta estandar de Pollen Robotics y reproducible mediante comandos documentados. El autor reporta que el robot completo la tarea en las cinco pruebas realizadas, aunque con una locomocion lenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (no disponible el detalle de la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json (esquema 2) |

## Arquitectura y entrenamiento

La politica se entrena mediante aprendizaje por refuerzo con el framework mjlab-microduck 0.1.0, sobre la tarea Mjlab-SockHeist6m-MicroDuck del repositorio microduck-challenges (commit a9cdfdd03). El entrenamiento se ejecuto con 4096 entornos paralelos, un maximo de 1000 iteraciones y semilla 1, registrando metricas con TensorBoard bajo el nombre de ejecucion run-1031-1310. El checkpoint publicado corresponde a la iteracion 900.

La interfaz de la politica es fija: recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones esta integrado en el propio fichero policy.onnx, de modo que el robot puede alimentar observaciones en bruto. El autor advierte que el entrenamiento no es reproducible bit a bit entre maquinas, por lo que repetir el comando con la misma semilla produce una politica comparable, no identica. No se documenta la topologia concreta de la red neuronal ni el numero de parametros.

## Capacidades

- Control de locomocion cuadrupeda a 50 Hz mediante politica perpetua cargada en una ranura de politica.
- Ejecucion de la tarea sock heist: aproximacion sigilosa al objetivo y agarre del calcetin.
- Recepcion de observaciones en bruto de 61 dimensiones con normalizacion integrada en el modelo ONNX.
- Emision de 14 acciones de control.
- Despliegue en robot real mediante el comando robotctl policy load.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues.

## Casos de uso

- Demostracion de aprendizaje por refuerzo en robotica de bajo coste: cargar la politica en un microduck real para mostrar una tarea de manipulacion aprendida de principio a fin, util en divulgacion y docencia.
- Pruebas de integracion del daemon robotctl: usar el checkpoint como politica de referencia para validar la carga de politicas en ranuras y el flujo de observaciones y acciones a 50 Hz.
- Comparacion de recetas de entrenamiento: servir como linea base frente a otras ejecuciones de la misma tarea para evaluar el efecto de cambios en hiperparametros o semillas.
- Investigacion en transferencia sim-a-real: emplear la politica como caso de estudio de una politica entrenada en simulacion (mjlab) y desplegada en hardware microduck.
- Desarrollo de retos y competiciones: el autor menciona carreras y copas de Arena seguidas con QuackPack, por lo que el checkpoint puede usarse como participante o referencia en dichas competiciones.
- Reproduccion de experimentos: ejecutar el comando de entrenamiento documentado para generar politicas comparables y estudiar la variabilidad entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo: la politica completo el agarre del calcetin sin ser detectada en las cinco pruebas realizadas, con una locomocion lenta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del repositorio es de 0,0 GB y no se detalla el numero de parametros).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se ejecuta mediante el daemon robotctl del ecosistema microduck (comando robotctl policy load) y se distribuye en formato ONNX, por lo que podria ejecutarse con cualquier runtime compatible con ONNX Runtime, aunque no se documenta.
- Latencia y throughput: la politica opera a 50 Hz, segun la model card.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros checkpoints comparables de la misma tarea o del mismo ecosistema microduck.

## Limitaciones y advertencias

- La licencia no esta especificada, por lo que no se puede confirmar el uso comercial ni la redistribucion.
- La politica esta especializada en una unica tarea (sock heist) y no es generalista.
- El autor reporta una locomocion lenta, lo que limita su uso en escenarios que requieran velocidad.
- El entrenamiento no es reproducible bit a bit: la misma semilla produce pesos distintos entre maquinas.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje.
- No se detallan los datos de entrenamiento, la topologia de red ni el numero de parametros, lo que dificulta evaluar su robustez.
- El despliegue esta acoplado al ecosistema microduck y a su esquema de manifest (esquema 2).

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-b
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- QuackPack (carreras y copas Arena): https://www.imundo.ch/quackpack/
