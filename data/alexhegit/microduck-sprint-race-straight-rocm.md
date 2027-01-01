# alexhegit/microduck-sprint-race-straight-rocm

## Resumen

`microduck-sprint-race-straight-rocm` es una política de control (controller policy) para el robot caminante Microduck, publicada por el usuario `alexhegit` en Hugging Face. No se trata de un modelo de lenguaje, sino de una política neuronal entrenada con PPO en MuJoCo que mapea 61 observaciones de estado del robot a 14 objetivos de posición articular, ejecutándose a 50 Hz. Está pensada para participar en el evento `sprint-2m` de la Microduck Arena (Pollen Robotics).

La política se entrenó en una GPU AMD ROCm mediante el proyecto `microduck_rl_unilab` y se distribuye en formato ONNX. El repositorio se plantea como un espejo (mirror) de la copia mantenida en `alexhegit/microduck-policies`, concretamente la variante `sprint-race-straight-xl330-unilab-v1`, con el mismo SHA-256 que `policy.onnx`. Según la model card, esta versión corresponde a una selección densa del entrenamiento `sprint_race_v4` con un resultado local de 1,338 s y 5/5 en éxito.

Su relevancia es acotada pero específica: serve como ejemplo reproducible de entrenamiento de políticas de robótica con PPO sobre MuJoCo en hardware AMD ROCm, y como artefacto listo para ejecutar en la Microduck Arena con ONNX Runtime. El repositorio no contiene datos de benchmarks generales, idiomas ni información de arquitectura más allá de las dimensiones de entrada/salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (policy) entrenada con PPO; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; política de control con 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entrada | 61 observaciones |
| Salida | 14 objetivos de posición articular |
| Frecuencia de control | 50 Hz |
| Pipeline declarado | robotics |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

La model card describe el artefacto como un controlador de robot caminante Microduck, con 61 observaciones de entrada, 14 salidas de posición articular y ejecución a 50 Hz. El método de entrenamiento es PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, usando el proyecto `microduck_rl_unilab` y una GPU AMD con ROCm. No se detallan número de parámetros, capas, tipo de red (MLP u otra), número de pasos de entrenamiento, composición del dataset de entornos ni hiperparámetros.

La variante corresponde a un "dense_sprint3: fresh sprint_race_v4 dense Arena pick", con un resultado local reportado de 1,338 s y 5/5 (probablemente 5 de 5 episodios exitosos), dato que no se acompaña de más métricas. La copia mantenida es `sprint-race-straight-xl330-unilab-v1` en `alexhegit/microduck-policies`, con el mismo SHA-256 que el `policy.onnx` de este repositorio; no se indica ningún mecanismo adicional como decodificación especulativa ni atención, al no tratarse de un modelo generativo.

## Capacidades

- Control de locomoción del robot Microduck: genera 14 objetivos de posición articular a 50 Hz a partir de 61 observaciones.
- Especializada en el evento `sprint-2m` (carrera recta de sprint) de la Microduck Arena.
- Ejecución en formato ONNX, compatible con entornos que carguen modelos ONNX (por ejemplo, ONNX Runtime).
- Resultado local reportado de 1,338 s con 5/5 en la model card.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Participación en la Microduck Arena, evento `sprint-2m`: cargar `policy.onnx` en el entorno de la Arena y dejar que la política controle las articulaciones del robot a 50 Hz; el repositorio se mantiene online precisamente para entradas existentes de la Arena.
- Reproducción de entrenamiento con PPO en MuJoCo sobre ROCm: usar el repositorio y el proyecto `microduck_rl_unilab` como punto de partida para validar que el pipeline de entrenamiento funciona en GPUs AMD.
- Comparación de variantes de política: al compartir SHA-256 con `sprint-race-straight-xl330-unilab-v1`, permite verificar identidad de artefactos y comparar contra otras variantes del repositorio `microduck-policies`.
- Despliegue en bucle de control de tiempo real: al ser un ONNX de entrada 61 y salida 14 a 50 Hz, encaja en controladores que necesiten inferencia de baja dimensión sin dependencias de frameworks de LLM.
- Integración en pipelines de simulación a robot físico: la política puede ejecutarse en simulación MuJoCo y, si la interfaz de observaciones coincide, en el robot real mediante un runtime ONNX.
- Base para experimentos de robustez: servir de checkpoint de referencia al evaluar sensibilidad a ruido en observaciones o cambios en el entorno, comparando con las demás políticas publicadas en `microduck-policies`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento en la model card es un resultado local de 1,338 s y 5/5 para la variante `dense_sprint3`, sin especificación de condiciones experimentales ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por las dimensiones (61 entradas, 14 salidas) y el tamaño del repositorio (0,0 GB), el modelo es de muy pocos parámetros y debería ejecutarse en CPU sin problema.
- GPU recomendadas: no disponible; el entrenamiento se realizó en GPU AMD con ROCm, pero no se indica modelo concreto.
- Cabe en GPU consumer: prácticamente con total seguridad sí, dado el tamaño mínimo del artefacto; no hay requisitos documentados.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto); el entorno de la Microduck Arena para la ejecución como controlador del robot.
- Latencia y throughput estimados: no disponible; el bucle de control se ejecuta a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| microduck-sprint-race-straight-rocm | Política de control (PPO + MuJoCo) | 61 obs / 14 objetivos articulares a 50 Hz | apache-2.0 | Hugging Face (mirror) |
| sprint-race-straight-xl330-unilab-v1 | Política de control (misma política mantenida) | 61 obs / 14 objetivos articulares a 50 Hz | apache-2.0 | Hugging Face (`alexhegit/microduck-policies`) |
| Otras políticas de Microduck Arena | Políticas de control | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otras políticas comparables con especificaciones detalladas más allá de la copia mantenida en `alexhegit/microduck-policies`.

## Limitaciones y advertencias

- Es un espejo (mirror): la model card indica que la copia mantenida está en `alexhegit/microduck-policies` y que las nuevas versiones se publican allí; este repositorio se conserva solo para entradas existentes de la Arena.
- Alcance muy restringido: está entrenada para el evento `sprint-2m` (carrera recta), no para navegación general ni otros comportamientos del robot.
- Sin métricas de robustez: no hay datos de sim-to-real, ruido, fallos ni varianza entre episodios más allá del 5/5 local.
- Sin documentación de arquitectura ni hiperparámetros: no se puede reproducir el entrenamiento solo con la model card.
- Sin soporte de idiomas, texto ni otras modalidades: no debe confundirse con un modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial con atribución y avisos, pero el modelo no incluye garantías de rendimiento en entornos reales.
- No se especifica el SHA-256 en la model card más allá de afirmar que coincide con el de la versión mantenida; conviene verificarlo antes de usar el artefacto en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-race-straight-rocm
- Repositorio mantenido de políticas: https://huggingface.co/alexhegit/microduck-policies
- Variante mantenida: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/sprint-race-straight-xl330-unilab-v1
- ONNX de la variante mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-race-straight-xl330-unilab-v1/sprint-race-straight-xl330-unilab-v1.onnx
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Proyecto de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
