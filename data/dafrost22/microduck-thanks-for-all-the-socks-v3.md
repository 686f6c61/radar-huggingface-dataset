# dafrost22/microduck-thanks-for-all-the-socks-v3

## Resumen

`microduck-thanks-for-all-the-socks-v3` es una politica de control por refuerzo (reinforcement learning) para el robot bioinspirado Microduck de Pollen Robotics, publicada por el usuario `dafrost22` en Hugging Face. No es un modelo de lenguaje: es un controlador que ocupa el slot `walk` del robot y produce una marcha perpetua a partir de observaciones de 61 dimensiones y 14 acciones a 50 Hz. El autor lo describe como "un ladron de calcetines" que se detiene con la luz roja, corre con la luz verde y nunca ha devuelto un calcetin.

El artefacto se distribuye como `policy.onnx` con el normalizador de observaciones ya integrado en el grafo, de modo que el robot puede alimentarse con observaciones en bruto, mas un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de una politica de locomocion entrenada por el propio autor y como referencia para cualquiera que quiera entrenar una politica propia que la supere en el Microduck Arena. El autor pide explicitamente que no se copie ni se injerte el fichero en entradas de leaderboard ajenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de reinforcement learning exportada a ONNX; no se detalla la topologia de la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de la politica: solo se indica que es una politica de reinforcement learning entrenada por el autor y exportada a ONNX, con el normalizador de observaciones incrustado en el propio fichero `policy.onnx`. El espacio de observacion tiene 61 dimensiones y el de acciones 14, con una frecuencia de control de 50 Hz, lo que corresponde a la interfaz estandar del Microduck. La politica es de tipo perpetuo: se ejecuta de forma continua hasta recibir una orden de parada, y esta asociada al slot `walk`.

El autor menciona el repositorio `pollen-robotics/microduck_rl` como base de entrenamiento, pero no se aportan en la model card el numero de pasos de entorno, la composicion de los datos, el algoritmo de RL empleado (PPO, SAC u otro) ni si hubo tecnicas adicionales como domain randomization o curricula. Tampoco se documenta ninguna innovacion tecnica concreta mas alla de la exportacion a ONNX con normalizacion embebida.

## Capacidades

- Locomocion perpetua del Microduck en el slot `walk`, a 50 Hz, con 61 observaciones de entrada y 14 acciones de salida.
- Comportamiento reactivo a senales visuales descrito por el autor: se detiene ante el color rojo y se desplaza ante el color verde.
- Ejecucion continua sin limite de pasos hasta que se le indique lo contrario ("perpetual policy").
- Carga directa en el robot mediante `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v3`.
- Inferencia con observaciones en bruto, gracias al normalizador embebido en el ONNX.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Marcha autonoma en el Microduck Arena: la politica ocupa el slot `walk` y mantiene la locomocion de forma indefinida, lo que permite al robot desplazarse por el recinto sin intervencion externa mientras el resto de slots gestionan otras tareas.
- Demostracion de carga de politicas en robot real: el comando `robotctl policy load walk ...` sirve como ejemplo operativo de despliegue de una politica ONNX en el daemon de microduck, util para validar el flujo completo de instalacion.
- Base de comparacion para entrenamiento propio: al ser una politica publica y funcional, un desarrollador puede medir su rendimiento en el arena y usarla como linea base antes de entrenar su propia politica con `pollen-robotics/microduck_rl`.
- Estudio de politicas reactivas a color: el comportamiento descrito (parar en rojo, correr en verde) permite analizar como una politica de RL aprende condicionamiento simple a partir de observaciones sensoriales, sin necesidad de un modelo de percepcion separado.
- Pruebas de integracion del manifiesto de politicas: el `manifest.json` sigue el esquema 2 de `docs/policy-manifest.md`, por lo que el repositorio sirve para verificar que el daemon parsea correctamente manifiestos de ese esquema.
- Experimentos de inferencia ONNX en tiempo real: con 61 entradas, 14 salidas y 50 Hz, la politica es adecuada para validar latencias de inferencia ONNX en el hardware del robot o en un PC de escritorio conectado.
- Docencia en robotica y RL: el caso es pequeno y autocontenido, lo que lo hace util como ejemplo de politica entrenada por un particular y publicada con instrucciones de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recompensa, tasa de exito, velocidad de marcha, consumo ni comparaciones cuantitativas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye como ONNX y el tamano del repositorio es de 0,0 GB, por lo que el fichero de pesos es muy pequeno; no obstante, no se publica el numero de parametros ni el tamano exacto de `policy.onnx`.
- GPU recomendadas: no disponible. Al tratarse de una politica de control a 50 Hz con 61 entradas y 14 salidas, es previsible que pueda ejecutarse en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible. No se especifica ningun requisito de GPU.
- Opciones de despliegue: el despliegue documentado es en el robot mediante `robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v3`; el runtime es el daemon de microduck y el formato de ejecucion es ONNX. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible. Solo se conoce la frecuencia de control nominal, 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

No se dispone de informacion sobre otras politicas publicas del Microduck con la que comparar parametros, contexto, rendimiento, licencia y disponibilidad. La model card menciona la existencia de un leaderboard y de otras entradas en el Microduck Arena, pero no incluye datos de ninguna de ellas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-thanks-for-all-the-socks-v3 | no disponible | no aplica | no disponible | no disponible | publico en Hugging Face |
| Alternativas del Microduck Arena | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible, por lo que no puede asumirse ningun permiso de uso comercial ni de redistribucion.
- El autor prohibe explicitamente enviar copias de sus politicas y pide que no se copie, edite ni injerte el fichero en entradas de leaderboard ajenas; cualquier uso debe respetar esa peticion.
- El comportamiento descrito (detenerse en rojo, correr en verde) procede unicamente de la model card y no esta respaldado por metricas publicadas; puede no generalizar a condiciones de iluminacion, superficie o sensores distintas.
- No se documentan la arquitectura, el algoritmo de entrenamiento, el numero de pasos ni el dominio de entrenamiento, lo que dificulta evaluar su robustez fuera del entorno del Microduck Arena.
- Al ser una politica perpetua sin condicion de parada interna, requiere que el sistema externo gestione la finalizacion de la marcha.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de idioma porque el artefacto no es un modelo de lenguaje; esos riesgos no aplican, pero si aplica el riesgo de fallo fisico del robot si la politica se ejecuta en condiciones no previstas.
- El repositorio no registra descargas ni likes, por lo que no existe evidencia publica de validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v3
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL citado: `pollen-robotics/microduck_rl` (no se proporciona URL en la informacion disponible)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL en la informacion disponible)
