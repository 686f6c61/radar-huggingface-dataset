# alexhegit/microduck-hill-dense2-rocm

## Resumen
`alexhegit/microduck-hill-dense2-rocm` es una política de control para el robot bípedo Microduck, publicada por el usuario `alexhegit` bajo pipeline de robótica y formato ONNX. No es un modelo de lenguaje: es un controlador entrenado con aprendizaje por refuerzo (PPO) sobre el simulador MuJoCo mediante el entorno `microduck_rl_unilab`, diseñado para la prueba `hill-climb-1m5` de la Microduck Arena.

La política transforma una observación de 61 valores en 14 objetivos de posición articular, ejecutándose a 50 Hz. El entrenamiento se realizó en una GPU AMD con ROCm, lo que da nombre a esta variante. El repositorio actúa como espejo del modelo mantenido en `alexhegit/microduck-policies`, con el mismo hash SHA-256 que el archivo principal allí publicado.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de entrenamiento de controladores de locomoción con RL en hardware AMD y como entrada existente para la Arena. Tamaño del repo: 0,0 GB en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (RL, PPO); arquitectura interna no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 variables, salida de 14 objetivos articulares a 50 Hz |
| Tipos de cuantizacion | No disponible (exportado en ONNX) |
| Idiomas soportados | No aplica (no es modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento
La model card indica que se trata de una política entrenada con PPO sobre MuJoCo empleando el framework `microduck_rl_unilab`. La interfaz es fija: 61 entradas de observación y 14 salidas de objetivos de posición articular, con frecuencia de control de 50 Hz. No se especifica el número de capas, tamaño de ocultas ni número de parámetros.

El entrenamiento se llevó a cabo en una GPU AMD con ROCm, lo que diferencia esta variante de otras publicadas por el mismo autor. No se detallan el número de pasos de entorno, composición del dataset (generado por simulación) ni técnicas adicionales como DPO o RLHF, que no aplican a este tipo de modelo. El repositorio es un espejo: la copia mantenida es `hill-dense2-xl330-unilab-v1` dentro de `alexhegit/microduck-policies`, con ONNX idéntico en SHA-256.

## Capacidades
- Control de locomoción bípeda para el robot Microduck en el escenario `hill-climb-1m5` (subida de colina).
- Inferencia en tiempo real a 50 Hz con interfaz de observación y acción fijas (61 -> 14).
- Ejecución en formato ONNX, compatible con runtimes ONNX Runtime, incluyendo despliegue en CPU o GPU.
- Participación en la Microduck Arena como entrada de la prueba `hill-climb-1m5`.
- Entrenamiento reproducible en hardware AMD ROCm mediante `microduck_rl_unilab`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio: no es un modelo de lenguaje.

## Casos de uso
- Evaluación en la Microduck Arena: cargar el ONNX en el entorno de la Arena para competir en la prueba `hill-climb-1m5` y comparar la política con otras entradas.
- Reproducción de entrenamiento en ROCm: usar la configuración de `microduck_rl_unilab` para repetir el entrenamiento PPO en GPU AMD y verificar la reproducibilidad.
- Simulación de locomoción en MuJoCo: integrar `policy.onnx` en un bucle de control a 50 Hz para estudiar el comportamiento del robot en terrenos inclinados.
- Benchmark de inferencia ONNX: medir latencia y consumo de la política en distintos runtimes (CPU, CUDA, ROCm) dado el tamaño reducido del modelo.
- Transferencia sim-to-real de referencia: usar la política como punto de partida para estudios de transferencia al robot físico Microduck.
- Docencia e investigación en RL robótico: ejemplo completo de extremo a extremo (entorno MuJoCo, entrenamiento PPO, exportación ONNX, evaluación) con licencia permisiva Apache 2.0.
- Integración en pipelines de control: servir el ONNX mediante un runtime de ONNX en un bucle de control con interfaz fija 61/14, útil como componente intercambiable de controladores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente la participación en la Microduck Arena (`hill-climb-1m5`) sin puntuaciones ni métricas asociadas.

## Requisitos de hardware
- VRAM: no disponible; el tamaño no está publicado, aunque el repo ocupa 0,0 GB, lo que sugiere un ONNX pequeño apto para CPU.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una GPU AMD con ROCm, sin modelo especificado.
- Cabida en GPU de consumo: probablemente sí, dado el formato ONNX y el tamaño reducido, aunque no se confirma con cifras.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, ROCm) y el entorno de simulación MuJoCo de `microduck_rl_unilab`; ejecución a 50 Hz.
- Latencia y throughput: no disponibles; la tasa de control de la política es 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Interfaz | Contexto / tasa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-hill-dense2-rocm` | Política RL (ONNX) | 61 -> 14 a 50 Hz | No aplica | Apache 2.0 | Espejo, activo |
| `hill-dense2-xl330-unilab-v1` (microduck-policies) | Política RL (ONNX) | 61 -> 14 a 50 Hz, mismo SHA-256 | No aplica | Apache 2.0 | Copia mantenida |
| Otras políticas de Microduck Arena | Políticas RL para la misma tarea | No disponible | No aplica | No disponible | Listadas en Space de Arena |

No se dispone de datos de rendimiento comparado entre estas entradas.

## Limitaciones y advertencias
- El repositorio es un espejo; las versiones nuevas se publican en `alexhegit/microduck-policies`, por lo que puede quedar desactualizado.
- La model card no detalla arquitectura, número de parámetros ni configuración de entrenamiento completos.
- La política está acotada al escenario `hill-climb-1m5` y al robot Microduck; no es generalizable a otros robots o tareas sin reentrenamiento.
- Sin datos de benchmarks ni de transferencia sim-to-real; el comportamiento en el robot físico no está verificado en la información disponible.
- No hay datos de sesgos ni de alucinación aplicables (no es un modelo de lenguaje), pero sí riesgo de fallos de estabilidad en distribución fuera de la simulación de entrenamiento.
- Licencia Apache 2.0: uso comercial permitido con atribución y aviso de cambios; sin restricciones adicionales conocidas.

## Enlaces
- Hugging Face: https://huggingface.co/alexhegit/microduck-hill-dense2-rocm
- Repositorio mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/hill-dense2-xl330-unilab-v1
- ONNX de la copia mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/hill-dense2-xl330-unilab-v1/hill-dense2-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entorno de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
