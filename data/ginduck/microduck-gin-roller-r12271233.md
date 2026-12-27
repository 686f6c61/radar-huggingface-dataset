# GinDuck/microduck-gin-roller-r12271233

## Resumen

Microduck-gin-roller-r12271233 es una politica de control para robots, distribuida por el usuario GinDuck en Hugging Face bajo el identificador `GinDuck/microduck-gin-roller-r12271233`. Se trata de un modelo de aprendizaje por refuerzo (reinforcement learning) destinado al robot Microduck de Pollen Robotics, orientado a la locomocion sobre ruedas (rollers). El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, comportandose como una politica perpetua: ejecuta una marcha hasta que se le indica lo contrario.

El modelo se exporta en formato ONNX (`policy.onnx`) junto con un `manifest.json` que sigue el esquema 2 del manifiesto de politicas de microduck. La model card indica que es un modelo de simulacion ("Simulation only") y que recombina ejecuciones publicas de jrubiosainz, semilla por semilla. No se proporcionan datos sobre arquitectura interna, numero de parametros, ventana de contexto ni licencia.

Su relevancia es limitada fuera del ecosistema microduck: se trata de una politica de control de robot de bajo nivel, no de un modelo de lenguaje, y no dispone de descargas ni interacciones registradas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de aprendizaje por refuerzo exportada a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; trabaja con observaciones de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (politica de control robotico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) mas `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red. La model card indica que se trata de una politica de aprendizaje por refuerzo entrenada en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, con la anotacion de que el export se hizo desde un checkout con cambios sin confirmar. La politica se exporta a ONNX e incorpora el normalizador de observaciones dentro de `policy.onnx`, por lo que recibe observaciones en bruto.

El modelo se describe como "perpetuo": ejecuta una marcha sobre ruedas de forma continua hasta que se le indica lo contrario. La model card lo califica como "Simulation only" y señala que recombina ejecuciones publicas de jrubiosainz semilla por semilla, lo que sugiere un proceso de entrenamiento o seleccion basado en combinacion de politicas o trayectorias ya entrenadas, aunque no se ofrecen detalles tecnicos sobre el algoritmo, el dataset o el numero de pasos de entrenamiento.

## Capacidades

- Locomocion sobre ruedas del robot Microduck (rollers), con una salida de 14 acciones a 50 Hz.
- Procesamiento de observaciones de 61 dimensiones con normalizador integrado en el propio fichero ONNX.
- Ejecucion continua como politica perpetua: mantiene una marcha hasta que se le detiene o sustituye.
- Carga en un slot de politica del daemon mediante `robotctl policy load <slot> GinDuck/microduck-gin-roller-r12271233`.
- Integracion con el manifiesto de politicas de microduck (esquema 2).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling, agentes ni multilingues, dado que no es un modelo de lenguaje.

## Casos de uso

- Locomocion continua del Microduck sobre ruedas: la politica se carga en un slot del daemon y ejecuta una marcha perpetua hasta recibir orden de parada o reemplazo.
- Competiciones y carreras simuladas: la model card menciona carreras y copas de Arena y la aplicacion QuackPack, por lo que el modelo sirve como politica participante en dichos eventos basados en simulacion.
- Prototipado de politicas de control: util como base o pieza reutilizable para investigaciones sobre recombinacion de ejecuciones de refuerzo semilla por semilla.
- Experimentos de gaitas sobre rollers: permite comparar distintas marchas (otras politicas del mismo espacio `microduck-gin-roller-*`) cargandolas en slots y evaluando comportamiento.
- Educacion y demostraciones de robotica: al ser un fichero ONNX autocontenido con normalizador integrado, la puesta en marcha se reduce a un comando `robotctl`.
- Desarrollo de integraciones en la aplicacion QuackPack: seguimiento de eventos y pruebas de politicas mediante el flujo descrito por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recompensa, distancia recorrida, velocidad ni comparaciones cuantitativas frente a otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la politica es un fichero ONNX y no se especifican su tamano ni el numero de parametros.
- GPU recomendadas: no disponibles; la model card no indica requisitos de computo.
- Ejecucion en GPU de consumo: no disponible; el modelo apunta a ejecucion en el robot Microduck mediante el daemon `robotctl`.
- Opciones de despliegue: carga en el daemon de microduck via `robotctl policy load <slot> ...`; formato ONNX compatible con runtimes de inferencia ONNX.
- Latencia y throughput: no disponibles; el ciclo de control declarado es de 50 Hz (periodo de 20 ms) con 61 dimensiones de observacion y 14 acciones.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-roller-r12271233 | Politica RL (ONNX) | 61-D obs / 14 acciones | 50 Hz | No disponible | Hugging Face (0 descargas, 0 likes) |
| Otras politicas `microduck-gin-roller-*` | Politica RL (ONNX) | No disponible | No disponible | No disponible | No disponible en la informacion |
| Politicas publicas de jrubiosainz | Politica RL | No disponible | No disponible | No disponible | Mencionadas en la model card |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- La model card indica explicitamente "Simulation only": el comportamiento en hardware real no esta validado por el autor.
- Licencia no disponible: no puede asumirse uso comercial sin confirmacion del autor.
- El export se realizo desde un checkout con cambios sin confirmar (commit `debcfcae0`, rama `talent-3`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Se declara que recombina ejecuciones publicas de jrubiosainz semilla por semilla; el origen exacto de las trayectorias y los derechos sobre ellas no se detallan.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma, por no ser un modelo de lenguaje.
- No se documentan arquitectura, parametros ni requisitos de hardware, lo que dificulta evaluar el coste de inferencia y su portabilidad a otros robots.
- Con 0 descargas y 0 likes, no existe evidencia publica de uso ni de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-roller-r12271233
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Aplicacion QuackPack (mencionada en la model card): https://www.imundo.ch/quackpack/
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (sin URL directa proporcionada)
