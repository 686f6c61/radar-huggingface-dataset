# GinDuck/microduck-sock-heist-6m-daily-1-ac

## Resumen

microduck-sock-heist-6m-daily-1-ac es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un robot cuadrúpedo de pequeño tamaño. El modelo, publicado por el usuario GinDuck, implementa una política perpetua que recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, pensada para ejecutarse de forma continua en el robot hasta que se le indique lo contrario.

El entrenamiento se realizó en el entorno de simulación Mjlab con la tarea `Mjlab-SockHeist6m-MicroDuck`, un escenario de locomoción tipo "sock heist" de aproximadamente 6 metros. Se trata del checkpoint 290 de la rama `daily-1`, con semilla 3, entrenado sobre la base `mjlab-microduck 0.1.0`. El modelo se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo, lo que permite alimentar observaciones en bruto directamente.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de extremo a extremo de entrenamiento RL para robótica con una cadena de herramientas abierta (mjlab + microduck-challenges), y demuestra el flujo de despliegue de políticas en un robot real mediante `robotctl`. No es un modelo de lenguaje ni un modelo fundacional; es una política de control especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (RL); arquitectura interna no especificada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; política perpetua con observación de 61 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada con el framework Mjlab sobre el robot microduck. La interfaz es fija: entrada de 61 dimensiones de observación y salida de 14 acciones, ejecutadas a 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el despliegue no requiere preprocesado externo. La arquitectura concreta de la red (capas, activaciones, número de parámetros) no se detalla en la información disponible.

El entrenamiento se ejecutó con 4096 entornos paralelos, un máximo de 600 iteraciones y semilla 3, sobre el commit `32c69bc64` de `microduck-challenges` y la base `mjlab-microduck 0.1.0 @ 1efd853be`. El checkpoint publicado es el 290. El autor advierte explícitamente que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos. No se documenta el número total de tokens ni datos de RLHF/DPO, por no tratarse de un modelo de lenguaje.

## Capacidades

- Locomoción cuadrúpeda continua: política perpetua que mantiene la marcha hasta recibir una orden de parada.
- Ejecución de la tarea "sock heist" de aproximadamente 6 metros en el entorno de simulación Mjlab.
- Interfaz de observación de 61 dimensiones y acción de 14 dimensiones a 50 Hz.
- Normalización de observaciones integrada en el grafo ONNX.
- Despliegue directo en robot real mediante `robotctl policy load <slot> <repo>`.
- Carga como política en un slot de la daemon de microduck, siguiendo el schema 2 del manifiesto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Despliegue en robot microduck real: cargar la política en un slot con `robotctl policy load` y ejecutar la marcha de forma continua en el robot físico, aprovechando que el normalizador está embebido en `policy.onnx` y no requiere pipeline de preprocesado.
- Investigación en aprendizaje por refuerzo para robótica: usar el checkpoint como punto de partida o referencia para comparar políticas entrenadas con distintas semillas y checkpoints dentro de la rama `daily-1`.
- Reproducción de experimentos: replicar el entrenamiento con el comando documentado (`uv run train Mjlab-SockHeist6m-MicroDuck --env.scene.num-envs 4096 --agent.max-iterations 600 --agent.seed 3`) para validar la cadena de herramientas mjlab + microduck-challenges.
- Benchmarking de políticas de locomoción: emplear el modelo como baseline en competiciones o carreras del ecosistema QuackPack/Arena, donde se comparan políticas sobre la misma tarea.
- Integración en pipelines de simulación: ejecutar la política en el simulador Mjlab para evaluar robustez de la marcha antes de transferirla al robot físico.
- Desarrollo de herramientas de despliegue: servir como caso de prueba para validar el formato `manifest.json` schema 2 y el flujo de carga de políticas en la daemon de microduck.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la política completa aproximadamente 10 segundos sobre 6 metros en la tarea de locomoción, sin métricas comparativas formales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política es de dimensiones reducidas (61 observaciones, 14 acciones), por lo que se espera que quepa en cualquier GPU consumer, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido tamaño de la política, aunque no se especifica.
- Opciones de despliegue: ejecución en robot real mediante `robotctl` (daemon de microduck); inferencia ONNX con runtime compatible con ONNX (por ejemplo, ONNX Runtime), aunque no se documenta el runtime exacto.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz por diseño.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. La categoría (políticas RL para el robot microduck) es muy específica y no se documentan alternativas con parámetros, contexto o licencia comparables.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si se permite uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Entrenamiento no reproducible bit a bit: el autor advierte que repetir el comando con la misma semilla produce una política comparable, no los mismos pesos.
- Especialización estrecha: la política está entrenada para una única tarea (`Mjlab-SockHeist6m-MicroDuck`) y un único robot (microduck); no generaliza a otras tareas ni morfologías.
- Sin datos de benchmarks ni de robustez ante perturbaciones, cambios de terreno o fallos de hardware.
- Sin documentación de sesgos ni de comportamiento fuera de distribución.
- El modelo no es un modelo de lenguaje: no tiene capacidades de texto, código, visión, tool calling ni multilingües.
- Dependencia de la versión de la daemon y del schema 2 del manifiesto de políticas; cambios en el formato podrían romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ac
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
