# cetiennec/mjlab-push-test-cartpole

## Resumen

`cetiennec/mjlab-push-test-cartpole` es una política de control entrenada mediante aprendizaje por refuerzo para la tarea `Mjlab-Cartpole-Balance` del simulador de robótica mjlab, un framework de entrenamiento basado en MuJoCo. El autor es `cetiennec` y el repositorio se publica en Hugging Face bajo la librería `mjlab`, con el pipeline `reinforcement-learning`.

El modelo no es un modelo de lenguaje ni una red neuronal de propósito general: es un agente de control que mapea observaciones del entorno (estado del carro y del péndulo) a acciones de fuerza sobre el carro. Se entrenó con PPO mediante la implementación RSL-RL, partiendo del checkpoint `model_42.pt` en la iteración 42. El repositorio incluye, además del checkpoint de entrenamiento (actor, crítico y estado del optimizador), una exportación del actor a ONNX para inferencia ligera, las configuraciones de entorno y agente usadas durante el entrenamiento y un vídeo de repetición de la política.

Su relevancia es acotada: se trata de un artefacto de prueba o experimento (el nombre incluye "push-test") con 10 descargas y 0 likes, útil como ejemplo reproducible de entrenamiento y despliegue de políticas en mjlab, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL (actor-crítico, entrenada con PPO); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones del entorno de cartpole) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | PyTorch checkpoint (`model_42.pt`, RSL-RL con actor, crítico y optimizador) y ONNX (`policy.onnx`, actor exportado) |

## Arquitectura y entrenamiento

La política se entrenó con PPO (Proximal Policy Optimization) usando RSL-RL sobre el entorno `Mjlab-Cartpole-Balance` de mjlab, un framework de simulación robótica construido sobre MuJoCo. El checkpoint publicado corresponde a la iteración 42 (`model_42.pt`) e incluye el estado completo de entrenamiento: actor, crítico y estado del optimizador, lo que permite reanudar el entrenamiento o inspeccionar el proceso.

El repositorio adjunta las configuraciones exactas empleadas: `params/env.yaml` (configuración del entorno de entrenamiento) y `params/agent.yaml` (configuración del runner). La arquitectura concreta de las redes actor y crítico (número de capas, unidades, funciones de activación) no se detalla en la model card. La exportación `policy.onnx` contiene únicamente el actor, pensada para inferencia sin dependencias de PyTorch. No se documentan innovaciones técnicas adicionales como decodificación especulativa, atención lineal ni mecanismos híbridos; el interés técnico reside en la reproducibilidad del pipeline PPO + mjlab + exportación ONNX.

## Capacidades

- Control de un entorno cartpole: la política genera acciones de fuerza sobre el carro a partir de las observaciones del entorno para mantener el péndulo en equilibrio.
- Inferencia ligera mediante ONNX: el actor exportado puede ejecutarse con runtimes ONNX sin necesidad de PyTorch.
- Reproducción del entrenamiento: al incluir actor, crítico, optimizador y las configuraciones `env.yaml` y `agent.yaml`, permite reanudar o replicar el entrenamiento con RSL-RL.
- Carga directa desde el Hub mediante el comando `uv run play Mjlab-Cartpole-Balance --checkpoint-file hf://cetiennec/mjlab-push-test-cartpole/model_42.pt`, con el extra `mjlab[hub]`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Prueba de integración del flujo de trabajo mjlab: sirve para verificar que la carga de checkpoints desde el Hub (`hf://...`), la reproducción con `play` y la exportación a ONNX funcionan de extremo a extremo en un entorno de desarrollo.
- Ejemplo didáctico de RL con PPO: el repositorio incluye configuraciones de entorno y agente, lo que permite estudiar cómo se define y entrena una tarea de control en mjlab con RSL-RL sin partir de cero.
- Validación de pipelines de simulación robótica: la política puede ejecutarse en el simulador MuJoCo para comprobar el comportamiento del entorno `Mjlab-Cartpole-Balance` tras cambios en la configuración o en la versión de mjlab.
- Inferencia embebida con ONNX: `policy.onnx` permite integrar el actor en aplicaciones ligeras (por ejemplo, scripts de control o demos en tiempo real) que solo necesiten ejecutar la política sin el stack de entrenamiento.
- Reproducción de experimentos de investigación: al conservar el estado del optimizador, es posible reanudar el entrenamiento desde la iteración 42 y comparar curvas de aprendizaje con otras semillas o hiperparámetros.
- Base para experimentos de transferencia o ajuste: el checkpoint puede usarse como punto de partida para entrenar variantes de la tarea (por ejemplo, con perturbaciones, como sugiere el nombre "push-test") y evaluar la robustez de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasa de éxito ni comparaciones con otras políticas; únicamente adjunta un vídeo de repetición (`replay.mp4`) como evidencia cualitativa del comportamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política para cartpole, el tamaño del actor es presumiblemente muy reducido (el repositorio ocupa 0.0 GB según Hugging Face), por lo que cabría en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; para entrenamiento con mjlab/MuJoCo se recomienda una GPU con soporte CUDA, pero no hay requisitos documentados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer (el tamaño del checkpoint no se detalla, pero el repositorio es de tamaño despreciable).
- Opciones de despliegue: ejecución con mjlab (`uv run play ...`), inferencia con ONNX Runtime a partir de `policy.onnx`, y reanudación de entrenamiento con RSL-RL a partir de `model_42.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables publicadas en el Hub para la misma tarea `Mjlab-Cartpole-Balance` ni alternativas de referencia con las que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica licencia en el repositorio, por lo que no se puede asumir su uso comercial ni su redistribución sin consultar al autor.
- Modelo de propósito muy específico: solo controla el entorno cartpole de mjlab; no es reutilizable como modelo de lenguaje ni como política general para otras tareas robóticas sin reentrenamiento.
- Estado de experimento: el nombre del repositorio ("push-test") y el bajo número de descargas (10) y likes (0) sugieren un artefacto de prueba, no una política validada para producción.
- Sin métricas publicadas: no hay datos de recompensa, robustez ni tasa de éxito que permitan evaluar su rendimiento de forma objetiva; la única evidencia es el vídeo de repetición.
- Dependencia del entorno: la política está entrenada para una configuración concreta (`params/env.yaml`); cambios en la dinámica, las observaciones o las acciones del entorno pueden degradar su comportamiento.
- Arquitectura interna no documentada: se desconoce el tamaño y la estructura de las redes, lo que dificulta estimar requisitos de cómputo o analizar el modelo en detalle.
- Sin soporte multilingüe ni de texto: cualquier expectativa de uso como modelo generativo es inaplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cetiennec/mjlab-push-test-cartpole
- Checkpoint de entrenamiento: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/model_42.pt
- Exportación ONNX del actor: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/policy.onnx
- Configuración del entorno: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/params/env.yaml
- Configuración del agente: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/params/agent.yaml
- Vídeo de repetición: https://huggingface.co/cetiennec/mjlab-push-test-cartpole/resolve/main/replay.mp4
- Framework mjlab: https://github.com/mujocolab/mjlab
