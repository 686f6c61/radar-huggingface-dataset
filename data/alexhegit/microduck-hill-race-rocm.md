# alexhegit/microduck-hill-race-rocm

## Resumen

`microduck-hill-race-rocm` es una política de control (policy) para un robot caminante de bajo coste, entrenada mediante aprendizaje por refuerzo (PPO) sobre MuJoCo y exportada en formato ONNX. La desarrolla el usuario alexhegit y está pensada específicamente para competir en el evento `hill-climb-1m5` de la Microduck Arena, un espacio de pruebas de robots caminantes impulsado por Pollen Robotics.

El modelo recibe 61 observaciones del entorno (estado del robot y del terreno) y emite 14 objetivos de posición articular a 50 Hz. Es un caso atípico dentro de Hugging Face: no es un modelo de lenguaje ni multimodal, sino una política de robótica de control, de ahí que sus métricas y su utilidad se evalúen en términos de recompensa y estabilidad del robot, no en benchmarks de NLP.

Su relevancia actual es doble: por un lado, sirve como referencia para entrenar políticas en GPUs AMD con ROCm; por otro, es un ejemplo de despliegue embarcado real con ONNX. El repositorio es un espejo: la copia mantenida se publica en `alexhegit/microduck-policies` con el nombre `hill-race-xl330-unilab-v1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (no disponible el tipo exacto: MLP o similar) entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva de 61 observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Se trata de una política robótica entrenada con Proximal Policy Optimization (PPO) en el simulador MuJoCo, usando el framework `microduck_rl_unilab` (GitHub rocPAI-Forge). El autor indica que el entrenamiento se realizó en una GPU AMD con ROCm. La entrada del modelo son 61 observaciones por paso y la salida son 14 objetivos de posición articular, ejecutados a 50 Hz, lo que corresponde a un bucle de control estándar para robots caminantes.

La versión publicada corresponde a un reinicio del entrenamiento denominado `hill_race_v2`, con una banda de recompensa más rápida y una recompensa local de 1,381 (según la model card). No se han publicado cifras de tokens, tamaño del dataset, composición de episodios ni detalles del currículo de entrenamiento. La innovación técnica destacable es el entrenamiento en ROCm (no en CUDA), y la exportación a ONNX para su ejecución en la Microduck Arena.

## Capacidades

- Control robótico: genera objetivos de posición para 14 articulaciones a 50 Hz.
- Locomoción de un robot caminante en un entorno de colina (`hill_race_v2`).
- Ejecución mediante inferencia ONNX, ejecutable en entornos heterogéneos (CPU o GPU).
- Integración con la Microduck Arena y el framework `microduck_rl_unilab`.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Competición en Microduck Arena: la política se carga directamente en el espacio de Pollen Robotics para participar en el evento `hill-climb-1m5`, con el bucle de control a 50 Hz.
- Evaluación de entrenamiento en ROCm: sirve como referencia para medir el rendimiento de PPO sobre MuJoCo en GPUs AMD, replicando el flujo con `microduck_rl_unilab`.
- Despliegue embarcado con ONNX Runtime: la política puede exportarse y ejecutarse en un microcontrolador o SBC compatible con ONNX, al ser una red pequeña sin dependencias de CUDA.
- Base para fine-tuning de políticas: partiendo de esta política, se puede continuar el entrenamiento con PPO para otras tareas de locomoción (terrenos, pendientes, velocidades).
- Investigación en sim-to-real: como referencia de arquitectura de política y pipeline de exportación ONNX para validar estrategias de transferencia a un robot físico.
- Integración en pipelines de evaluación automatizada: integrar el ONNX en un banco de pruebas de MuJoCo para comparar sistemáticamente políticas frente a configuraciones de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados en la informacion disponible. La model card únicamente reporta una recompensa local de 1,381 para la variante `hill_race_v2`.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política ONNX muy pequeña (repositorio de 0.0 GB), se espera que la huella de memoria sea de unos pocos MB, pero no se confirma.
- GPU recomendadas: entrenamiento reportado con GPU AMD mediante ROCm; para inferencia debería funcionar en CPU con ONNX Runtime.
- Compatibilidad con GPU de consumo: probable, dado el tamaño mínimo de la red y la ejecución a 50 Hz; no se especifican modelos.
- Opciones de despliegue: ONNX Runtime; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles; el autor solo indica una frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (políticas de control para Microduck).

## Limitaciones y advertencias

- Es un repositorio espejo: la versión mantenida es `hill-race-xl330-unilab-v1` en `alexhegit/microduck-policies`; los nuevos cambios no se publicarán en este repositorio.
- El modelo está entrenado específicamente para el evento `hill-climb-1m5` y el entorno `hill_race_v2`; no se espera generalización a otros robots, tareas o terrenos sin reentrenamiento.
- No se documentan sesgos, alucinaciones ni capacidades lingüísticas, porque no es un modelo de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución y reproducción de la licencia; no se especifican restricciones adicionales.
- No se proporcionan detalles sobre tolerancia a zonas sin entrenar, safety constraints ni estabilidad de la política en condiciones fuera de distribución.
- El modelo se ha validado solo en simulación (MuJoCo); no hay evidencia de transferencia simulada a real.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/alexhegit/microduck-hill-race-rocm
- Repositorio de políticas mantenido: https://huggingface.co/alexhegit/microduck-policies （ONNX: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/hill-race-xl330-unilab-v1/hill-race-xl330-unilab-v1.onnx）
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Framework de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
