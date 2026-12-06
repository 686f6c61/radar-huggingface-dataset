# napalna/tactile-v18-find-scene-set

## Resumen

`napalna/tactile-v18-find-scene-set` es un checkpoint de investigacion publicado en Hugging Face que contiene una politica de aprendizaje por refuerzo (PPO) para un brazo robotico simulado UR10e equipado con una mano Sharpa Wave. El modelo resuelve una tarea muy concreta: tocar, agarrar y levantar objetos sobre una mesa **sin vision**, usando unicamente propiocepcion y cinco almohadillas tactiles en las puntas de los dedos. No es un modelo de lenguaje ni un modelo multimodal generativo; es una politica de control entrenada en simulacion (MuJoCo Warp) sobre 40 objetos del conjunto YCB.

Su relevancia es acotada y experimental: el autor lo describe explicitamente como una politica de recoleccion de datos tactiles ("data-collection policy"), no como una politica de manipulacion finalizada. El objetivo es generar trayectorias de contacto que sirvan para entrenar despues modelos de percepcion tactil (por ejemplo, clasificacion de objetos por tacto). El checkpoint corresponde al paso 300,2 M de un total de 300 M de pasos globales de entorno planificados, con 2 GPUs y 4096 mundos paralelos.

El repositorio tiene un tamano de 0,0 GB reportado, sin descargas ni likes, y no declara licencia ni idiomas. La informacion disponible sobre arquitectura interna, datos de entrenamiento mas alla de lo descrito y resultados de benchmarks es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica PPO con red neuronal que procesa observaciones propioceptivas y tactiles; incluye un codificador CNN 1-D del historial tactil de los ultimos 30 pasos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de historial de 30 pasos tactiles |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en `latest.pt`) |
| Idiomas soportados | no aplica (politica de control robotico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), cargado con `torch.load(path)["model"]` en `tacfind.networks.model.TacFind` |

## Arquitectura y entrenamiento

La politica se entrena con PPO (Proximal Policy Optimization) en MuJoCo Warp, con contactos rigidos y 40 objetos YCB. La observacion combina angulos, velocidades y objetivos articulares, pose del TCP (tool center point), wrench en la brida, wrench tactil por almohadilla, flag de contacto, punto de contacto, normal y accion previa, ademas de una codificacion CNN 1-D del tacto de los ultimos 30 pasos. La accion consiste en 28 incrementos de objetivos articulares (6 del brazo y 22 de la mano) a 20 Hz.

La recompensa por paso se descompone en: sentido 0,05; agarre 0,0 (pulgar y otra almohadilla sobre un mismo objeto durante 0,2 s, fuera de la mesa); y levantamiento 5,0 x min(altura / 0,1 m, 1). El entrenamiento alcanzo el paso 300,2 M de 300 M planificados, con 2 GPUs y 4096 mundos en paralelo. No se detalla la composicion exacta del dataset mas alla de los 40 objetos YCB, ni si hubo fases de ajuste fino o curriculum.

## Capacidades

- Control de un brazo UR10e simulado con mano Sharpa Wave de 22 articulaciones y brazo de 6 articulaciones.
- Manipulacion tactil ciega: tocar, agarrar y levantar objetos sin entrada de vision.
- Procesamiento de senales tactiles de cinco almohadillas en las puntas de los dedos.
- Uso de propiocepcion (angulos, velocidades, objetivos articulares, pose del TCP, wrench en brida).
- Codificacion temporal del tacto mediante CNN 1-D sobre los ultimos 30 pasos.
- Generacion de trayectorias de contacto para recoleccion de datos de percepcion tactil.
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingues.

## Casos de uso

- Recoleccion de datos tactiles para entrenamiento de percepcion: la politica genera interacciones de contacto y agarre sobre 40 objetos YCB que pueden etiquetarse y usarse para entrenar clasificadores tactiles.
- Investigacion en manipulacion ciega: sirve como linea base para estudiar hasta que punto la propiocepcion y el tacto bastan para agarrar y levantar objetos sin vision.
- Generacion de trayectorias sinteticas en simulacion: al ejecutarse en MuJoCo Warp con 4096 mundos paralelos, permite producir grandes volumenes de episodios a bajo coste.
- Estudio de recompensas dispersas y shaping: la descomposicion de recompensa (sentido, agarre, levantamiento) es un caso practico para analizar el efecto del shaping en PPO.
- Benchmark interno de politicas tactiles: el checkpoint v18 y las versiones previas documentadas en la tabla "Runs" del README permiten comparar variantes de entrenamiento.
- Transferencia sim-a-real como objeto de estudio: aunque no se reporta despliegue en hardware, la configuracion (UR10e + Sharpa Wave) es un punto de partida para experimentos de transferencia.
- Docencia y divulgacion: util como ejemplo reproducible de pipeline PPO + MuJoCo Warp + tacto para cursos de robotica o RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito, tasas de agarre ni curvas numericas; solo menciona la existencia de `metrics.jsonl` y `curves.png` en el repositorio, sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio se reporta como 0,0 GB y no se detalla el numero de parametros.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 2 GPUs y 4096 mundos paralelos, pero no se especifica el modelo de GPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido del checkpoint, pero no se confirma en la informacion disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) en `tacfind.networks.model.TacFind`; la simulacion requiere MuJoCo Warp. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la politica se ejecuta a 20 Hz en simulacion, pero no se reportan tiempos de inferencia por paso.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de manipulacion tactil ciega con PPO en MuJoCo Warp, ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no una politica de manipulacion finalizada; el autor lo declara explicitamente.
- Entrenado solo en simulacion (MuJoCo Warp) con contactos rigidos; no se reporta validacion en hardware real.
- Depende de un entorno y una morfologia concretos (UR10e + Sharpa Wave); no es generalizable sin reentrenamiento.
- No usa vision: cualquier tarea que requiera localizacion visual de objetos queda fuera de su alcance.
- El conjunto de objetos se limita a 40 objetos YCB; el comportamiento fuera de esa distribucion no esta caracterizado.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido.
- No hay informacion sobre sesgos, alucinacion (no aplica en el sentido de modelos generativos) ni evaluacion de robustez.
- El repositorio no tiene descargas ni likes y el tamano reportado es 0,0 GB, lo que puede indicar que los pesos no estan efectivamente alojados o que la informacion esta incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/napalna/tactile-v18-find-scene-set
- Codigo (rama `exp/blind-collector`): https://github.com/AhnJinYoung/tactile-object-classification
