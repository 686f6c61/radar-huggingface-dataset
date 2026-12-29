# alexhegit/microduck-domino-ducks

## Resumen

`domino-ducks` es una política de control para el robot caminante Microduck, desarrollada por el usuario alexhegit y publicada en Hugging Face. No se trata de un modelo de lenguaje, sino de un controlador de robótica entrenado mediante aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo, pensado para que un robot de pequeñas dimensiones ejecute una coreografía coordinada entre varias unidades: una primera fila que hace una ola de volteretas, una fila trasera con un pato que se sienta al ritmo de cada ola y dos patos que se enfrentan y se derriban mutuamente antes del final.

El modelo se presenta como una entrada para el evento `got-a-talent` de la Microduck Arena, un espacio de Pollen Robotics en Hugging Face. Técnicamente, consume 61 observaciones y produce 14 objetivos de posición articular a 50 Hz, lo que lo sitúa como una política de control de bajo nivel con entrada y salida fijas y un único fichero de pesos en formato ONNX. El repositorio es un espejo: la copia mantenida activamente es `domino-ducks-xl330-unilab-v1` dentro de `alexhegit/microduck-policies`.

Su relevancia es acotada pero representativa del ecosistema de robótica abierta: demuestra entrenamiento con PPO en MuJoCo sobre GPU AMD con ROCm (no CUDA), y un formato de distribución ligero (ONNX) que permite ejecutar la política en entornos de simulación o en el robot sin depender de un framework de deep learning completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (red neuronal; arquitectura interna no detallada en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica; interfaz de 61 observaciones de entrada y 14 objetivos de posición articular de salida a 50 Hz |
| Tipos de cuantizacion | No disponible (pesos en ONNX) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal; únicamente indica que se ha entrenado con PPO (*Proximal Policy Optimization*) en MuJoCo mediante el proyecto `microduck_rl_unilab`, sobre una GPU AMD con ROCm. La política recibe 61 observaciones por paso y emite 14 objetivos de posición articular, ejecutada a 50 Hz.

La tarea entrenada es una coreografía multi-robot denominada «domino ducks»: la primera fila mantiene una ola de volteretas; la fila trasera incorpora un pato que se sienta al ritmo de cada ola y dos patos que se enfrentan, cargan antes del final y se derriban entre sí. El repositorio actúa como espejo de la copia mantenida en `alexhegit/microduck-policies`, con el mismo SHA-256 que el fichero `policy.onnx` presente aquí.

## Capacidades

- Generación de comandos de control articular para el robot caminante Microduck a 50 Hz.
- Política de entrada fija de 61 observaciones y salida fija de 14 objetivos de posición articular.
- Ejecución de una coreografía multi-robot preentrenada («domino ducks»): ola de volteretas, pato que se sienta al ritmo y dos patos que se derriban.
- Inferencia mediante ONNX, sin dependencias de un framework de deep learning completo.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes. No tiene soporte multilingüe.

## Casos de uso

- Demostración en la Microduck Arena: sirve como entrada lista para el evento `got-a-talent` del espacio de Pollen Robotics, permitiendo visualizar la coreografía de los patos sin entrenar la política desde cero.
- Reproducción de una coreografía multi-robot en simulación: cargando `policy.onnx` en un entorno MuJoCo compatible se reproduce la secuencia entrenada (ola, pato que se sienta y patos que se derriban) a 50 Hz.
- Punto de partida para transferencia a hardware Microduck: los 14 objetivos de posición articular y la frecuencia de 50 Hz definen una interfaz directa con el controlador del robot.
- Comparación de políticas en robótica abierta: sirve como referencia frente a otras políticas `microduck-policy` del mismo autor o de terceros en términos de tarea ejecutada y formato ONNX.
- Experimentación con entrenamiento PPO sobre ROCm: el proyecto asociado `microduck_rl_unilab` documenta un flujo de entrenamiento en GPU AMD, útil para quienes quieren reproducir o modificar el pipeline.
- Integración en un cliente ONNX ligero: al ser un único fichero ONNX, puede incrustarse en scripts de evaluación, demos interactivas o herramientas de análisis de movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamano del repositorio es 0.0 GB y la tarjeta no detalla el tamano de la red; al ser una política de control de un robot caminante, es previsible que sea pequena, pero no hay dato confirmado).
- GPU recomendadas: no disponible. El entrenamiento se realizo en una GPU AMD con ROCm, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmado, aunque por la naturaleza del modelo (controlador de robot de baja dimension) es compatible con CPU y con GPU de consumo en la mayoria de casos; no hay dato del autor.
- Opciones de despliegue: inferencia ONNX (runtime de ONNX, ONNX Runtime u otros clientes ONNX compatibles); MuJoCo para simulacion junto con el proyecto `microduck_rl_unilab`. No se indican soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible; la politica opera a 50 Hz, lo que fija un presupuesto de 20 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `domino-ducks` (este) | Política robótica Microduck (PPO, MuJoCo) | 61 observaciones / 14 articulaciones a 50 Hz | Apache 2.0 | ONNX | Espejo en HF; copia activa en `microduck-policies` |
| `domino-ducks-xl330-unilab-v1` | Misma política, copia mantenida | Igual (mismo SHA-256) | Apache 2.0 | ONNX | Repositorio activo `alexhegit/microduck-policies` |
| Otras políticas `microduck-policy` del mismo autor | Políticas robóticas Microduck | No disponible | No disponible | ONNX | Repositorio `alexhegit/microduck-policies` |

No se dispone de datos comparativos de rendimiento (recompensa, tasa de exito) entre estas políticas en la informacion disponible.

## Limitaciones y advertencias

- Es un espejo: el repositorio no es la copia mantenida. Las versiones nuevas se publican en `alexhegit/microduck-policies`; este repositorio permanece en linea solo para entradas existentes de la Arena.
- La model card no detalla la arquitectura interna de la red, el numero de parametros ni la composicion del dataset de entrenamiento (solo indica PPO y MuJoCo).
- La tarea es una coreografia especifica denominada «domino ducks»; no es un controlador generico de locomocion ni admite instrucciones arbitrarias.
- Requiere el ecosistema Microduck (robot y/o simulador MuJoCo con `microduck_rl_unilab`) para su ejecucion; no es un modelo de proposito general.
- El modelo no tiene capacidades lingüisticas, de vision ni de razonamiento simbolico; no debe usarse fuera de su dominio de control.
- No se ha verificado rendimiento en hardware real (solo simulacion) en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no obstante, el uso en produccion con hardware fisico deberia validarse con las condiciones del proyecto Microduck y de la Microduck Arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-domino-ducks
- Repositorio de políticas Microduck: https://huggingface.co/alexhegit/microduck-policies
- Copia mantenida (`domino-ducks-xl330-unilab-v1`): https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/domino-ducks-xl330-unilab-v1
- ONNX de la copia mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/domino-ducks-xl330-unilab-v1/domino-ducks-xl330-unilab-v1.onnx
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Proyecto de entrenamiento `microduck_rl_unilab`: https://github.com/rocPAI-Forge/microduck_rl_unilab
