# learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s44-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. El modelo aprende a manipular un "saggar" cuadrado (una bandeja refractaria industrial) con el brazo y la mano derechos para depositarlo en la bandeja derecha, en el contexto de un conjunto de datos denominado POSCO v7.

El entrenamiento se realizó sobre 90 demostraciones (dos trayectorias GRP por cada uno de los 45 layouts reales que conservaron las siete variantes de la escalera de datos POSCO), simuladas en MuJoCo con un modelo real2sim que incluye la pantalla derecha como muro de colisión y un saggar de 400 g. El espacio de estado y acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha) con objetivos articulares absolutos.

El checkpoint publicado corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 44, ejecutado en una NVIDIA B200. El repositorio ocupa 1,7 GB y contiene los pesos junto con las estadísticas de normalización (`model.pt`). Es un artefacto muy específico de investigación en robótica, no un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantización | no disponible (pesos en `model.pt`, sin GGUF ni safetensors publicados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice bloques de 30 acciones futuras a partir de observaciones visuales y del estado articular actual. Las entradas visuales provienen de dos cámaras renderizadas en MuJoCo: una cámara de cabeza y una cámara de muñeca derecha, con resolución de 192 x 336 píxeles. El estado y la acción se representan como `joint27`: 7 articulaciones del brazo derecho y 20 de la mano derecha, con objetivos articulares absolutos y normalización media/desviación estándar.

El entrenamiento empleó el optimizador AdamW con tasa de aprendizaje 5e-5, tamaño de batch 32 y 80.000 pasos totales, guardando un checkpoint cada 10.000 pasos. La semilla fue 44 y el cómputo se realizó en una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0ngt_n90_m45_square_joint27` contiene 90 demostraciones (dos trayectorias GRP por layout, una de ellas D0NGT y otra con los mismos tiempos de fase) sobre 45 layouts reales. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias.

## Capacidades

- Ejecución de una única tarea de manipulación robótica: coger un saggar cuadrado de 400 g con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Predicción de chunks de acción de 30 pasos (action chunking), lo que reduce el error de acumulación en tareas de precisión.
- Política de imitación condicionada por observaciones visuales de dos cámaras (cabeza y muñeca derecha) y por el estado articular `joint27`.
- Control de 27 grados de libertad: 7 del brazo derecho y 20 de la mano derecha.
- Entrenamiento en simulación MuJoCo con modelo real2sim que incluye la pantalla derecha como muro de colisión.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Automatización de manipulación industrial en simulación: el modelo puede ejecutar la tarea de colocación del saggar en MuJoCo como política de referencia para evaluar el pipeline real2sim antes de transferir a un robot físico.
- Generación de datos sintéticos de demostración: al ser una política entrenada con 90 demostraciones, puede rodar en bucle en el simulador para producir trayectorias adicionales que alimenten un entrenamiento posterior o un dataset aumentado.
- Evaluación de la escalera de datos POSCO v7: sirve como checkpoint de referencia del paso 80.000 para medir el efecto de las 90 demostraciones y los 45 layouts sobre la tasa de éxito de la tarea.
- Benchmark de algoritmos de imitación: al estar entrenado con ACT estándar (LeRobot 0.4.4) y semilla 44, permite comparar frente a otros algoritmos (Diffusion Policy, VQ-BeT) sobre el mismo dataset y la misma tarea.
- Estudio de transferencia sim-a-real: el modelo incorpora un modelo real2sim con colisión de pantalla y masa del saggar de 400 g, por lo que es útil para analizar la brecha entre política simulada y ejecución en hardware.
- Prototipado de control de mano dextra: al cubrir 20 articulaciones de la mano derecha junto con el brazo, puede emplearse para depurar el espacio de acción `joint27` y las normalizaciones media/desviación estándar antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB en disco (pesos más estadísticas), pero no se especifica el desglose por checkpoint ni el tamaño de un único `model.pt`.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se indica hardware objetivo.
- Cabe en GPU de consumo: no disponible (no se especifica el tamaño exacto de los pesos ni el pico de memoria en inferencia).
- Opciones de despliegue: no se documentan alternativas a LeRobot 0.4.4; el formato `model.pt` con estadísticas de normalización sugiere carga mediante el script `posco_act_task_train.py` del propio autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, repo de 1,7 GB |
| Otras políticas ACT de LeRobot | ACT | no disponible | chunk configurable | según repositorio | no disponible |
| Diffusion Policy | política de difusión | no disponible | horizonte configurable | no disponible | no disponible |
| VQ-BeT | transformer discreto | no disponible | chunk configurable | no disponible | no disponible |

No se dispone de datos cuantitativos de modelos comparables en la información proporcionada; la comparativa anterior es meramente categórica.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras manipulaciones ni a otros objetos fuera del saggar cuadrado y la bandeja derecha.
- Entrenado íntegramente en simulación MuJoCo (real2sim); no hay evidencia en la información disponible de validación en robot físico.
- Dataset reducido: 90 demostraciones sobre 45 layouts, lo que limita la cobertura de variaciones de posición, iluminación y fricción.
- Espacio de acción restringido a `joint27` (brazo y mano derechos); no controla el brazo izquierdo ni la base.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, tasas de alucinación (no aplica a un modelo de política) ni límites de contexto en el sentido de modelos de lenguaje.
- El checkpoint publicado corresponde al paso 80.000; no se documenta el rendimiento de checkpoints intermedios ni curvas de entrenamiento.
- Dependencia de la versión LeRobot 0.4.4 y del script `posco_act_task_train.py`; cambios de versión pueden romper la carga de pesos y estadísticas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-s44-80k
- LeRobot (framework): no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
- Repositorio del script `posco_act_task_train.py`: no disponible en la información proporcionada
