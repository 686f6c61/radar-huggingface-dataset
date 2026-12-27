# alexhegit/microduck-sprint-dense2-rocm

## Resumen

`microduck-sprint-dense2-rocm` es una política de control robótico entrenada por el usuario `alexhegit` para el robot caminante Microduck, desarrollado por Pollen Robotics. El modelo resuelve el problema de locomoción: recibe 61 observaciones del estado del robot y devuelve 14 objetivos de posición articular a una frecuencia de control de 50 Hz, actuando como controlador de bajo nivel dentro de un bucle de simulación o de robot real.

Se entrenó con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo mediante la librería `microduck_rl_unilab`, ejecutando el entrenamiento en una GPU AMD con ROCm. La arquitectura es una política densa (sin mezcla de expertos) exportada en formato ONNX, lo que facilita su despliegue como grafo de inferencia independiente del framework de entrenamiento.

Su relevancia es acotada pero concreta: es una entrada de la competición Microduck Arena (evento `sprint-2m`), distribuida como espejo de una copia mantenida en el repositorio `alexhegit/microduck-policies`. La licencia Apache 2.0 permite reutilización y modificación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB registrado, lo que sugiere un artefacto muy pequeño (coherente con una política de observaciones y acciones de baja dimensión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política densa (sin MoE) para control robótico; red neuronal feedforward, detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de política con 61 observaciones de entrada y 14 salidas; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto distribuido en ONNX en precisión nativa) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es una red densa que mapea un vector de 61 observaciones a 14 objetivos de posición articular, emitidos a 50 Hz. No se especifica en la model card el número de capas, el ancho de las mismas, la función de activación ni el esquema exacto de normalización de observaciones y acciones. No se menciona ninguna innovación como atención lineal, decodificación especulativa o arquitecturas híbridas; se trata de una política de control estándar para locomoción.

El entrenamiento se realizó con PPO sobre el simulador MuJoCo, utilizando el código `microduck_rl_unilab` del repositorio `rocPAI-Forge/microduck_rl_unilab`, y se ejecutó en una GPU AMD con ROCm. No se detallan el número de pasos de entrenamiento, el número de entornos paralelos, la composición del dataset de simulación ni el rango de dominio (domain randomization) aplicado. El autor indica que este repositorio es un espejo: la versión mantenida es `sprint-dense2-xl330-unilab-v1` dentro de `alexhegit/microduck-policies`, con el mismo SHA-256 en el fichero ONNX.

## Capacidades

- Control de locomoción del robot Microduck mediante política reactiva: 61 observaciones de entrada, 14 objetivos de posición articular de salida, a 50 Hz.
- Inferencia en formato ONNX, ejecutable sin el framework de entrenamiento.
- Entrada para la competición Microduck Arena, evento `sprint-2m`.
- No soporta tool calling, function calling ni uso como agente conversacional.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No tiene capacidades multilingües: no procesa lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Despliegue en competición Microduck Arena: la política se carga como grafo ONNX y se ejecuta a 50 Hz en el bucle de control del evento `sprint-2m`, sustituyendo el controlador base del robot.
- Simulación de locomoción en MuJoCo: integrar el fichero `policy.onnx` en un entorno MuJoCo con el modelo del Microduck para reproducir la marcha entrenada y comparar métricas de velocidad y estabilidad.
- Referencia para entrenamiento de nuevas políticas con PPO: usar esta entrada como línea base en `microduck_rl_unilab` para evaluar mejoras en el número de pasos o en el rango de dominio.
- Validación de entorno ROCm: al haberse entrenado en GPU AMD con ROCm y exportado a ONNX, sirve para verificar que el pipeline `microduck_rl_unilab` funciona de extremo a extremo en hardware AMD.
- Integración en bucle de control de robot real: el ONNX puede ejecutarse a 50 Hz sobre CPU o GPU de bajo consumo (dado el tamaño reducido del artefacto), alimentando los objetivos articulares al actuador del Microduck.
- Benchmark de controladores: comparar esta política densa frente a otras entradas de la Arena bajo las mismas condiciones de observaciones y frecuencia de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de entrada (61 valores) y salida (14 valores) y un repositorio de 0.0 GB, la política es muy pequeña y cabe en memoria de CPU o de cualquier GPU.
- GPU recomendadas: no disponibles; se menciona que el entrenamiento se realizó en una GPU AMD con ROCm, pero no se especifica el modelo concreto.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso solo en CPU, dado el reducido tamaño del artefacto; no se han publicado mediciones que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa en un bucle de control Python a 50 Hz; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de política.
- Latencia y throughput: no disponibles; el único requisito temporal explícito es la frecuencia de control de 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alexhegit/microduck-sprint-dense2-rocm` | Política densa PPO (ONNX) | 61 obs / 14 objetivos | 50 Hz | Apache 2.0 | Espejo en este repo; copia mantenida en `alexhegit/microduck-policies` |
| `sprint-dense2-xl330-unilab-v1` | Política densa PPO (ONNX) | 61 obs / 14 objetivos | 50 Hz | Apache 2.0 | Repo `alexhegit/microduck-policies` (mismo SHA-256, versión mantenida) |
| Otras entradas de Microduck Arena | Políticas de control | no disponible | 50 Hz (según reglas de la Arena) | no disponible | Hugging Face Spaces `pollen-robotics/microduck-arena` |

No se dispone de datos de rendimiento ni de parámetros de las otras entradas de la Arena, por lo que la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- El repositorio es un espejo: la versión mantenida y las publicaciones futuras están en `alexhegit/microduck-policies`, ruta `policies/sprint-dense2-xl330-unilab-v1`. Este repo se conserva solo para entradas existentes de la Arena.
- No se documenta el rango de dominio del entrenamiento: la transferencia a robot real o a condiciones físicas distintas de las de MuJoCo no está garantizada.
- No se especifican número de parámetros, capas ni arquitectura interna, lo que dificulta evaluar la capacidad de generalización.
- La model card no incluye métricas de rendimiento ni análisis de sesgos o de fallos de la política.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no impone restricciones adicionales conocidas.
- Sin datos de idiomas, benchmarks o cuantizaciones; cualquier uso fuera de la tarea de locomoción del Microduck no está soportado.
- El repositorio registra 0 descargas y 0 likes, y no se ha verificado su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-dense2-rocm
- Repositorio de políticas mantenidas: https://huggingface.co/alexhegit/microduck-policies
- Política mantenida: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/sprint-dense2-xl330-unilab-v1
- ONNX de la política mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-dense2-xl330-unilab-v1/sprint-dense2-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Código de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
