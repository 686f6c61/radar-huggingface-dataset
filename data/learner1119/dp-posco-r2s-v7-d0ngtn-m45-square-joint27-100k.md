# learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-100k

## Resumen

El modelo `dp-posco-r2s-v7-d0ngtn-m45-square-joint27-100k` es una política de robótica de tarea única entrenada con Diffusion Policy sobre el framework LeRobot 0.4.4, publicada por el usuario `learner1119` en Hugging Face. La tarea consiste en manipular un saggar cuadrado (un recipiente refractario) depositándolo con el brazo y la mano derechos sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo que replica una celda real de POSCO (real2sim).

El modelo no es un LLM ni un modelo multimodal generativo: es un checkpoint de pesos (`model.pt`) que contiene los parámetros de una red de difusión condicionada por observaciones (dos cámaras: cabeza y muñeca derecha) y estado articular, que produce trayectorias de acción de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) en coordenadas absolutas. Se entrenó durante 100 000 pasos con semilla 42 sobre una NVIDIA B200, con checkpoints cada 50 000 pasos.

Su relevancia es acotada: es un artefacto de investigación reproducible dentro de una escalera de datos ("v7 data ladder") de un proyecto concreto de robótica industrial, con 0 descargas y 0 likes en el momento de la consulta, y sin model card pública más allá de la descripción técnica del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) dentro de `checkpoint-<step>/` |
| Observaciones | 2 cámaras (cabeza + muñeca derecha, render MuJoCo), resolución 192 x 336 |
| Espacio de estado/acción | `joint27` = brazo derecho 7 + mano derecha 20, objetivos articulares absolutos escalados a [-1, 1] |
| Horizonte | 32 |
| Entrenamiento | AdamW 1e-4, scheduler coseno, batch 32, 100 000 pasos, semilla 42, 1 x NVIDIA B200 |
| Tamaño del repositorio | 2.1 GB |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, es decir, un modelo generativo basado en difusión que predice secuencias de acciones condicionadas por observaciones visuales y por el estado articular actual. La configuración declarada en la model card es: dos observaciones (cámara de cabeza y cámara de muñeca derecha, ambas renderizadas en MuJoCo a 192 x 336 píxeles), horizonte de predicción de 32 pasos, estado y acción normalizados al rango [-1, 1] y 27 grados de libertad correspondientes al brazo derecho (7) y la mano derecha (20).

El entrenamiento se realizó con el script `posco_act_task_train.py` sobre LeRobot 0.4.4, con optimizador AdamW a learning rate 1e-4 y scheduler coseno, batch de 32, durante 100 000 pasos con semilla 42, guardando un checkpoint cada 50 000 pasos, en una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0ngtn_m45_square_joint27` combina las trayectorias de D0NGT con las excursiones y la etiqueta de retorno de D0NGN, sobre 45 layouts reales (los 45 que conservaron las siete variantes de la escalera de datos), con un modelo real2sim de MuJoCo en el que la pantalla derecha actúa como muro de colisión y el saggar pesa 400 g. No se documenta número de tokens ni composición de dataset más allá de esta descripción, ni se indica si hubo etapas de RLHF o DPO (no aplica en este tipo de política).

## Capacidades

- Generación de trayectorias de acción de 27 articulaciones (brazo derecho de 7 GDL y mano derecha de 20 GDL) en objetivos articulares absolutos.
- Condicionamiento multimodal por visión: dos cámaras simultáneas (cabeza y muñeca derecha) a 192 x 336.
- Control de tarea única: transporte y colocación de un saggar cuadrado de 400 g sobre la bandeja derecha.
- Predicción de horizonte corto (32 pasos) con replanificación implícita propia de Diffusion Policy.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo de pensamiento (no es un modelo de lenguaje).
- No se documentan capacidades de visión semántica, audio ni comprensión de instrucciones en lenguaje natural.

## Casos de uso

- Investigación en imitación robótica: el checkpoint sirve como referencia reproducible de una política de difusión entrenada sobre una escalera de datos concreta (v7), útil para comparar configuraciones de datos y layouts.
- Validación de pipelines real2sim: permite ejecutar la política en el modelo MuJoCo con la pantalla derecha como muro de colisión y comprobar la transferencia de trayectorias antes de llevarlas a un robot físico.
- Benchmark interno de manipulación diestra: al fijar 45 layouts y una tarea única (saggar cuadrado sobre bandeja derecha), sirve como punto de partida para medir tasas de éxito en tareas de pick-and-place con mano antropomórfica de 20 GDL.
- Estudio de control de manos articuladas: el espacio `joint27` (7 + 20) es útil para analizar cómo una política de difusión coordina brazo y mano en objetivos articulares absolutos.
- Base para fine-tuning en tareas de posicionamiento industrial: el checkpoint puede reentrenarse con nuevos layouts o pesos de objeto (el saggar de 400 g es un parámetro explícito del entorno) para adaptarse a variantes de la celda.
- Reproducción de experimentos de escalera de datos: al estar documentados semilla, pasos, batch y checkpoints cada 50 000 pasos, permite reproducir la curva de aprendizaje de la tarea D0NGTN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2.1 GB, lo que sugiere un checkpoint de tamaño moderado; el número exacto de parámetros no está disponible.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint y las dos cámaras a 192 x 336, es razonable esperar un consumo de pocos GB, pero no hay dato publicado.
- GPU de entrenamiento declarada: 1 x NVIDIA B200 durante 100 000 pasos.
- GPU recomendadas para inferencia: no disponible; no se documenta compatibilidad con GPUs de consumo.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas); no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este checkpoint con alternativas concretas en la información proporcionada. Como referencias de categoría (Diffusion Policy para manipulación robótica), cabría comparar con otras políticas de difusión publicadas en LeRobot, pero no se aportan métricas ni especificaciones de esos modelos en la información disponible.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0ngtn-m45-square-joint27-100k | no disponible | horizonte 32 | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea única: la política está especializada en una sola tarea (saggar cuadrado con brazo y mano derechos sobre la bandeja derecha) y no generaliza a otras tareas sin reentrenamiento.
- Entorno simulado: las observaciones son renders de MuJoCo; el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Dependencia de los 45 layouts: el conjunto de entrenamiento se limita a 45 layouts reales concretos, lo que reduce la cobertura ante variaciones de posición, iluminación o fricción.
- Sin licencia declarada: la ausencia de licencia explícita impide asumir permisos de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin model card completa: no hay información sobre sesgos, métricas de éxito, número de parámetros ni requisitos de hardware; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso o validación por terceros.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de trayectorias inválidas o colisiones no previstas fuera de la distribución de entrenamiento.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Fecha de creación y actualización: 2026-12-20, sin historial de versiones documentado más allá de los checkpoints cada 50 000 pasos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0ngtn-m45-square-joint27-100k
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
