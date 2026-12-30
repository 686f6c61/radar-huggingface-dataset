# edctsq/microduck-walk-26150

## Resumen

`microduck-walk-26150` es una política de locomocion (walking policy) de refuerzo para el robot microduck de Pollen Robotics, distribuida como modelo ONNX y publicada por el usuario edctsq. No es un modelo de lenguaje: es un controlador de comportamiento perpetuo que mapea una observacion de 65 dimensiones a 15 acciones a 50 Hz, entrenado en el entorno de simulacion Mjlab-Velocity-Flat-MicroDuck durante 26 150 iteraciones.

El modelo se integra en el robot a traves del daemon `robotctl`, cargandose en el slot `walk` del firmware. La normalizacion de observaciones esta embebida dentro de `policy.onnx`, de modo que la politica consume observaciones brutas sin preprocesado externo. Incluye un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck.

Es relevante por su caracter operativo: no requiere entrenamiento adicional ni servidor de inferencia, sino que se ejecuta localmente en el robot como un archivo ONNX ligero. La informacion publicada es minima (repositorio de 0.0 GB, 0 descargas, 0 likes, sin licencia ni idiomas declarados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observacion de 65 dimensiones por paso, ejecucion a 50 Hz |
| Tipos de cuantizacion | No disponible (artefacto ONNX sin cuantizacion declarada) |
| Idiomas soportados | No disponibles (modelo de control robotico, sin capacidad linguistica) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La model card no especifica la topologia interna de la red (numero de capas, unidades, funcion de activacion). Si indica que se trata de una politica de aprendizaje por refuerzo entrenada sobre el entorno `Mjlab-Velocity-Flat-MicroDuck`, correspondiente al repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `5cb94acc1`, hasta la iteracion 26 150. El entorno es de velocidad sobre terreno plano, lo que implica una tarea de seguimiento de comandos de velocidad en simulacion fisica.

El contrato de interfaz esta definido por el manifiesto: 65 entradas de observacion, 15 salidas de accion y frecuencia de control de 50 Hz. La politica es perpetua, es decir, no tiene condicion de terminacion propia y se ejecuta de forma continua hasta que el daemon la detiene. La normalizacion de la observacion se ha plegado en el propio grafo ONNX. La observacion incluye el angulo de la boca (`mouth`) como ultima columna, expresado en radianes respecto a HOME, con rango de -0.087 (cerrado) a 0.524 (abierto).

## Capacidades

- Generacion de marcha (locomocion) continua para el robot microduck en el slot `walk`.
- Seguimiento de comandos de velocidad en terreno plano segun el entorno de entrenamiento.
- Ejecucion perpetua sin reinicio hasta recibir una orden de parada del daemon.
- Consumo de observaciones brutas: la normalizacion esta embebida en el modelo.
- Control de la articulacion de la boca mediante el angulo en radianes incluido en la observacion.
- Exportacion ONNX para inferencia local en el robot, sin dependencias de servidor.
- Compatibilidad con el manifiesto de politicas microduck en su version 2.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de razonamiento multi-paso.

## Casos de uso

- Locomocion autonoma basica del microduck: cargar la politica en el slot `walk` con `robotctl policy load walk edctsq/microduck-walk-26150` y dejar que el robot se desplace de forma continua sin reentrenamiento.
- Recorridos de larga duracion en interiores: al ser una politica perpetua, es adecuada para sesiones prolongadas de demostracion o vigilancia estatica con desplazamiento lento sobre suelo plano.
- Teleoperacion con asistencia de marcha: enviar comandos de velocidad desde el daemon mientras la politica resuelve el control articular a 50 Hz.
- Pruebas de integracion del firmware microduck: validar el cargador de manifiestos, el esquema 2 y el pipeline de slots `walk` antes de desplegar politicas propias.
- Banco de comparacion de politicas de RL: servir como linea base entrenada 26 150 iteraciones frente a nuevos checkpoints de `microduck_rl` sobre el mismo entorno.
- Control de expresion combinado con movimiento: usar la columna `mouth` de la observacion para coordinar el angulo de la boca (entre -0.087 y 0.524 rad) con la marcha en demostraciones de robot social.
- Investigacion educativa en RL aplicado a robotica: reproducir el entrenamiento desde el commit `5cb94acc1` del repositorio `pollen-robotics/microduck_rl` y contrastar el resultado exportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por la interfaz (65 entradas, 15 salidas, 50 Hz) el modelo es de talla muy reducida y cabe en memoria de microcontrolador o SBC.
- GPU recomendadas: no disponible; el despliegue declarado es en el propio robot mediante `robotctl`, sin GPU.
- Ejecucion en GPU de consumo: no disponible; el artefacto es un ONNX de complejidad baja que previsiblemente se ejecuta en CPU, pero el autor no publica mediciones.
- Opciones de despliegue: carga directa en el robot con `sudo robotctl policy load walk edctsq/microduck-walk-26150`; inferencia ONNX Runtime en cualquier host que quiera simular la politica.
- Latencia y throughput estimados: no disponibles; el autor solo indica la frecuencia de control de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye politicas comparables ni resultados de rendimiento frente a otras politicas del slot `walk` para microduck.

## Limitaciones y advertencias

- Ambito restringido a terreno plano y tarea de velocidad: el entrenamiento se realizo en `Mjlab-Velocity-Flat-MicroDuck`, sin evidencia de generalizacion a terrenos irregulares, escaleras o perturbaciones externas.
- Politica perpetua sin condiciones de seguridad propias: no define criterios de parada; la proteccion depende del daemon `robotctl`.
- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; conviene contactar con el autor antes de integrarlo en producto.
- Sin datos de evaluacion: no hay metricas publicadas de exito, velocidad de seguimiento, estabilidad ni consumo energetico.
- Sin documentacion de la arquitectura de red ni del numero de parametros, lo que limita la auditoria y la reproducion.
- Dependencia de la version del manifiesto (esquema 2) y del daemon `robotctl`; cambios de esquema pueden romper la carga.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- No apto para tareas fuera de la robotica del microduck; no procesa texto, imagen ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edctsq/microduck-walk-26150
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `5cb94acc1`)
- Referencia del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible)
