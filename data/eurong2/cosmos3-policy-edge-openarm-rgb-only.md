# Eurong2/cosmos3-policy-edge-openarm-rgb-only

## Resumen

Cosmos 3 policy (Edge) para OpenArm en su variante RGB-only es un modelo de politica robotica (visiomotor policy) obtenido por ajuste fino de la base Cosmos3-Edge sobre el robot bimanual OpenArm. Lo publica el usuario Eurong2 en Hugging Face y su funcion es traducir una instruccion en lenguaje natural, el estado articular y una unica vista RGB de camara de cabeza en comandos de articulacion de 28 dimensiones, emitidos como fragmentos de accion (action chunks) de 32 pasos a 20 Hz.

El interes tecnico reside en que sirve como linea base controlada de un conjunto de tres entrenamientos: este no usa renderizado del robot como entrada ni como objetivo de prediccion, mientras que los otros dos si lo incorporan. El entrenamiento se ha realizado exclusivamente en simulacion, con 7.069 episodios de recogida y colocacion (343 reservados para validacion) y 60.000 iteraciones con batch 32 (1,92 millones de muestras procesadas). El modelo no ha sido evaluado ni en simulacion ni en el robot, por lo que debe considerarse un artefacto experimental de investigacion y no un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica visiomotora sobre base Cosmos3-Edge (tamano Edge); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 1 vista RGB, 9 fotogramas por cada 32 acciones, resolucion 256) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 y copia EMA en float32) |
| Idiomas soportados | no disponible (admite instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | PyTorch distributed checkpoint (DCP) |

## Arquitectura y entrenamiento

El modelo parte de la base Cosmos3-Edge, de la que no se documentan en la informacion disponible el numero de parametros ni los detalles de arquitectura; la model card solo identifica el tamano Edge y la modalidad de entrada. Sobre esa base se ha ajustado una politica que recibe tres senales: una unica vista RGB de camara de cabeza, el estado articular del robot y una instruccion textual. La salida son comandos de articulacion de 28 dimensiones (correspondientes al robot bimanual OpenArm) agrupados en chunks de 32 pasos a 20 Hz, es decir, 1,6 s de horizonte de accion por inferencia.

El entrenamiento empleo 7.069 episodios simulados de pick-and-place, con 343 episodios adicionales reservados para validacion, y no incluyo datos de robot real. Se ejecutaron 60.000 pasos con batch de 32 (1,92 millones de muestras). La configuracion de video procesa 9 fotogramas por cada 32 acciones a resolucion 256. El checkpoint contiene dos copias de los pesos: `net.*` en bfloat16 y `net_ema.*` en float32 (media movil exponencial); no se incluye el estado del optimizador. No se documentan en la informacion disponible tecnicas como RLHF, DPO o decodificacion especulativa. La normalizacion conjunta necesaria para convertir la salida del modelo en comandos de articulacion se distribuye aparte, en el archivo `openarm_index/oa_v5sq20_hand.npz`.

## Capacidades

- Prediccion de acciones de manipulacion bimanual: 28-D de comandos articulares en chunks de 32 pasos a 20 Hz.
- Condicionamiento por instruccion en lenguaje natural junto con el estado articular y la observacion RGB.
- Uso con una unica camara RGB de cabeza, sin renderizado del robot en la entrada ni como objetivo de prediccion.
- Control visiomotor para tareas de tipo pick-and-place, el unico tipo de tarea representado en los datos de entrenamiento.
- No dispone de soporte documentado de tool calling, function calling, uso como agente, razonamiento multi-paso ni interfaz conversacional: es un modelo de politica, no un modelo de lenguaje general.
- No se documentan capacidades multilingues, modo de razonamiento explicito, vision generativa ni audio.

## Casos de uso

- Investigacion de politicas visiomotoras: actuar como linea base sin renderizado para comparar contra las dos variantes del mismo autor que anaden representacion del robot, aislando el efecto del render en el rendimiento.
- Evaluacion offline de predicciones: ejecutar el modelo sobre ventanas simuladas reservadas y medir el error absoluto medio frente a mantener la articulacion quieta, como ya se hizo en la comprobacion descrita en la model card (0,100 rad frente a 0,291 rad).
- Estudio de segmentacion de brazos: al usar solo RGB, sirve para medir cuanto empeora la prediccion del brazo derecho o izquierdo cuando no se dispone de un render propio del robot.
- Prototipado en simulacion de robots bimanuales OpenArm: integrar la politica con el servidor del repositorio `cosmos3_policy` para generar trayectorias tentativas antes de cualquier ensayo fisico.
- Generacion de datos sinteticos de acciones: usar los chunks de 32 pasos como trayectorias candidatas en entornos simulados para aumentar episodios de entrenamiento.
- Analisis de sensibilidad a la camara: el hecho de depender de una unica vista RGB permite estudiar el impacto de la colocacion y calibracion de la camara de cabeza en la precision de las acciones, sin confundirlo con variaciones de render.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida reportada es una comprobacion offline en una A100 con 60 ventanas simuladas de episodios no usados en entrenamiento, que indica un error absoluto medio en el brazo derecho y la mano derecha de 0,100 rad frente a 0,291 rad del baseline de mantener la articulacion quieta.

| Metrica | Valor | Contexto |
|---|---|---|
| Error absoluto medio en brazo y mano derechos | 0,100 rad | 60 ventanas simuladas no usadas en entrenamiento, A100 |
| Error absoluto medio del baseline estatico | 0,291 rad | Mantener la articulacion quieta |
| Evaluacion en robot | no realizada | Indicado explicitamente en la model card |

## Requisitos de hardware

- El repositorio ocupa 20,2 GB y aloja dos copias de los pesos (bfloat16 y EMA float32), por lo que la huella en disco es aproximadamente el doble de la de los pesos activos en inferencia.
- La comprobacion reportada se hizo en una GPU A100; en una A100 de 80 GB el modelo cabe en memoria sin cuantizacion.
- El numero de parametros no esta documentado, por lo que no se puede dar una VRAM estimada precisa; como referencia, con dos copias de pesos en un repo de 20,2 GB, el peso en bfloat16 ronda los 5-6 GB y su huella en VRAM dependeria de la reserva de activaciones.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, 3090 u otras) ni sobre cuantizacion GGUF o 4/8 bits.
- El servidor de inferencia de referencia es el del repositorio `openarm-mine`, carpeta `cosmos3_policy`, con instrucciones en `cosmos3_policy/OPENARM.md`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- No se reportan datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye datos de parametros, contexto, licencia ni resultados de evaluacion de modelos comparables. Las dos variantes hermanas del mismo autor (con render del robot como entrada y como objetivo) se mencionan en la model card pero no se aportan sus identificadores ni sus resultados.

## Limitaciones y advertencias

- El modelo no ha sido evaluado ni en simulacion ni en el robot, y no se ha probado en lazo cerrado; las acciones predichas deben revisarse antes de mover un robot real.
- Entrenado solo con datos simulados (7.069 episodios de pick-and-place): no hay evidencia de transferencia a robot fisico ni a tareas distintas.
- Tarea unica: pick-and-place bimanual; no hay evidencia de generalizacion a otras manipulaciones, objetos o entornos.
- Depende de una sola vista RGB de camara de cabeza, sin render del robot, lo que puede degradar la prediccion de articulaciones que no ve directamente.
- Licencia no disponible: no puede asumirse permiso de uso comercial ni redistribucion.
- Idiomas no especificados: no se garantiza el comportamiento de las instrucciones en castellano u otros idiomas distintos del usado en entrenamiento.
- Idiomas y tamanos de parametros no documentados, lo que dificulta estimar costes de despliegue.
- La configuracion de entrenamiento contiene rutas de un cluster (rutas de cluster), por lo que hay que adaptarla para reproducir el entrenamiento.
- Sesgos no disponibles: no se han publicado analisis de sesgo ni de robustez.
- Riesgo de alucinacion de acciones no documentado, pero relevante en un modelo de control sin evaluacion: puede emitir comandos plausibles pero incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eurong2/cosmos3-policy-edge-openarm-rgb-only
- Repositorio con el servidor de politica: https://github.com/EuroMinyoung186/openarm-mine/tree/main/cosmos3_policy
- Instrucciones de despliegue: `cosmos3_policy/OPENARM.md` dentro del repositorio anterior
