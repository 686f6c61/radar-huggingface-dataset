# alexhegit/microduck-heist-peak-hunt-rocm

## Resumen

`microduck-heist-peak-hunt-rocm` es una politica de control para el robot caminante Microduck, publicada por el usuario `alexhegit`. No es un modelo de lenguaje: es un controlador de locomocion entrenado por refuerzo (PPO sobre MuJoCo) que mapea 61 observaciones a 14 objetivos de posicion articular a 50 Hz. Se empleo para participar en el evento `sock-heist-6m` de la Microduck Arena, un espacio de competicion alojado en Hugging Face Spaces por Pollen Robotics.

El entrenamiento se realizo con el framework `microduck_rl_unilab` sobre una GPU AMD con ROCm, y los pesos se distribuyen en formato ONNX. El repositorio se presenta explicitamente como un espejo: la copia mantenida activamente vive en `alexhegit/microduck-policies` bajo el identificador `heist-peak-hunt-xl330-unilab-v1`, con el mismo SHA-256 del fichero `policy.onnx`.

Su relevancia actual es acotada pero practica: sirve como ejemplo reproducible de entrenamiento de politicas de robotica con ROCm (alternativa abierta al stack CUDA) y como artefacto listo para inferencia en el ecosistema ONNX sin dependencias de frameworks de aprendizaje profundo. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal para control robotico (entrenada con PPO sobre MuJoCo); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (politica de control; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

Datos adicionales de la interfaz de la politica: 61 observaciones de entrada, 14 salidas de objetivo de posicion articular, frecuencia de control de 50 Hz. El autor hace referencia a un identificador de variante `xl330-unilab-v1`, que sugiere actuadores Dynamixel XL330 con un entorno estilo UniLab, aunque no se detallan las especificaciones de hardware del robot.

## Arquitectura y entrenamiento

Se trata de una politica de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) en el simulador MuJoCo, mediante el framework `microduck_rl_unilab` del repositorio `rocPAI-Forge/microduck_rl_unilab`. La politica consume un vector de 61 observaciones y emite 14 objetivos de posicion articular con una cadencia de 50 Hz, lo que corresponde a un bucle de control de 20 ms por paso. No se publica la topologia de red (capas, activaciones, numero de parametros) ni el numero de pasos de entorno, recompensas o curriculum de entrenamiento.

El detalle tecnico destacable es el entorno de computo: el entrenamiento se ejecuto sobre una GPU AMD con ROCm. El sufijo `-rocm` del repositorio identifica esta circunstancia, y el autor mantiene ademas un identificador de variante (`xl330-unilab-v1`) en el repositorio canonico `microduck-policies`, que actua como fuente de versiones futuras. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste supervisado, algo esperable en una politica de control motor.

## Capacidades

- Control de locomocion del robot caminante Microduck: generacion de 14 objetivos de posicion articular a 50 Hz a partir de 61 observaciones.
- Inferencia en tiempo real con un modelo exportado a ONNX, ejecutable sin dependencias de PyTorch o de un framework de RL.
- Comportamiento especializado en la tarea `sock-heist-6m` de la Microduck Arena, no una politica generalista.
- Reproducibilidad del pipeline de entrenamiento mediante el codigo abierto `microduck_rl_unilab` sobre ROCm.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni soporte multilingue.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Competiciones de robotica simulada: la politica esta preparada para ejecutarse directamente en el evento `sock-heist-6m` de la Microduck Arena, gestionando el bucle de observacion-accion a 50 Hz exigido por la plataforma.
- Banco de pruebas para despliegue ONNX en robotica: permite validar una tuberia de inferencia ONNX Runtime sobre hardware de borde sin cargar un stack de entrenamiento completo.
- Referencia de entrenamiento con ROCm: sirve como ejemplo verificable de PPO sobre MuJoCo ejecutado en GPU AMD, util para equipos que quieran reproducir el flujo fuera de CUDA.
- Linea base en experimentos de locomocion: al publicarse con SHA-256 y con un repositorio canonico versionado, permite comparar nuevas politicas contra un punto de partida concreto para el mismo robot.
- Integracion en simuladores propios: al ser una politica ONNX con interfaz fija (61 entradas, 14 salidas), se puede insertar en un bucle de simulacion propio que replique el formato de observaciones del entorno UniLab.
- Docencia y practicas de RL aplicado: el par repositorio de entrenamiento mas artefacto exportado reduce el coste de montar una practica de PPO en robotica con una tarea acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recompensa, tasas de exito, distancias recorridas ni comparaciones con otras politicas del mismo evento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio se registra como 0.0 GB y no se indica el numero de parametros, por lo que no puede acotarse el consumo de memoria.
- GPU recomendadas: no disponible. El unico dato de hardware es que el entrenamiento se realizo en una GPU AMD con ROCm, sin modelo concreto.
- Ejecucion en GPU de consumo: no disponible; al entregarse en ONNX, es probable que quepa en hardware modesto, pero no hay mediciones publicadas que lo confirmen.
- Opciones de despliegue: ONNX Runtime como via principal, dado el formato de pesos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica de control.
- Latencia y throughput: no disponible. La unica restriccion conocida es la cadencia de control de 50 Hz (20 ms por paso) exigida por la arena.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-heist-peak-hunt-rocm` | Politica RL (PPO + MuJoCo), ONNX | 61 / 14 | 50 Hz | apache-2.0 | Hugging Face (espejo) |
| `heist-peak-hunt-xl330-unilab-v1` | Misma politica, copia canonica | 61 / 14 | 50 Hz | apache-2.0 | `alexhegit/microduck-policies` |
| Otras politicas de la Microduck Arena | Politicas RL para Microduck | no disponible | 50 Hz (segun la arena) | no disponible | Hugging Face Spaces |

No se dispone de datos de rendimiento comparado entre politicas del mismo evento, por lo que la comparativa se limita a disponibilidad y formato del artefacto.

## Limitaciones y advertencias

- El repositorio es un espejo: la version mantenida es `heist-peak-hunt-xl330-unilab-v1` en `alexhegit/microduck-policies`. Las actualizaciones no se publicaran aqui, de modo que este artefacto puede quedar desfasado.
- La politica esta especializada en la tarea `sock-heist-6m`; no hay evidencia de generalizacion a otras tareas, terrenos o perturbaciones.
- No se documentan datos sobre robustez, sim-to-real, sesgos de comportamiento ni tasas de fallo. Cualquier uso fuera del entorno de entrenamiento requiere validacion propia.
- Al ser una politica de control, no procesa lenguaje ni texto: no tiene sentido evaluarla con benchmarks de LLM ni aplicarle consideraciones de alucinacion linguistica.
- No se publica informacion sobre el robot fisico objetivo ni sobre diferencias entre la variante `xl330` y el hardware de la arena, lo que limita el despliegue en un Microduck real.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no se ofrecen garantias ni soporte del autor.
- El repositorio registra 0 descargas y 0 likes, y el tamano de 0.0 GB podria indicar que los ficheros de pesos no estan presentes o se resuelven en el repositorio canonico; conviene verificar el contenido antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexhegit/microduck-heist-peak-hunt-rocm
- Repositorio canonico de politicas: https://huggingface.co/alexhegit/microduck-policies
- Politica mantenida (`heist-peak-hunt-xl330-unilab-v1`): https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/heist-peak-hunt-xl330-unilab-v1
- ONNX de la version canonica: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/heist-peak-hunt-xl330-unilab-v1/heist-peak-hunt-xl330-unilab-v1.onnx
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Codigo de entrenamiento (`microduck_rl_unilab`): https://github.com/rocPAI-Forge/microduck_rl_unilab
