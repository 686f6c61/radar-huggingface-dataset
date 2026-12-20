# learner1119/act-posco-r2s-v7-f10-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-f10-m45-square-joint27-s44-80k` es un checkpoint de política robótica entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` como parte de una escalera de datos denominada "POSCO v7 data ladder", orientada a una única tarea de manipulación: colocar un saggar cuadrado (una bandeja refractaria) con el brazo y la mano derechos sobre la bandeja derecha.

El modelo no es un LLM ni un VLM de propósito general: es una política de control visuomotor que mapea observaciones (cámaras de cabeza y muñeca derecha renderizadas en MuJoCo) y el estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha). El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 44, ejecutado sobre una única NVIDIA B200.

Su relevancia es acotada pero clara en el contexto de investigación en robótica: documenta una ablación concreta sobre aumento de datos (excursiones articulares de hasta 0,075 rad etiquetadas con retorno a la trayectoria base, estilo DART) y sobre selección de layouts reales (45 de los 45 que sobrevivieron a las siete etapas de la escalera). El repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (política visuomotora, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (pesos + estadísticas de normalización) |
| Tamaño del repositorio | 0,4 GB |
| Entradas | cámaras head y right wrist (render MuJoCo), imágenes 192 x 336; estado articular `joint27` |
| Salidas | `joint27` = 7 articulaciones de brazo derecho + 20 de mano derecha, objetivos articulares absolutos |
| Normalización | media/desviación estándar |
| Entrenamiento | 80.000 pasos, batch 32, AdamW con lr 5e-5, semilla 44, 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de la observación actual, en lugar de una única acción por paso. Esta formulación reduce el error de composición en tareas de manipulación de contacto y suaviza la ejecución en el robot. El modelo consume dos vistas (cabeza y muñeca derecha) junto con el vector de estado articular de 27 grados de libertad y emite objetivos articulares absolutos para el brazo y la mano derechos.

El entrenamiento se enmarca en la escalera de datos `posco_r2s_v7_f10_m45_square_joint27`. El conjunto de datos corresponde al set 10, construido sobre el set 9 añadiendo 6 excursiones articulares de hasta 0,075 rad, ninguna de ellas a menos de 0,5 s de las fases de cierre y apertura de la pinza, etiquetadas con retorno a la trayectoria del set 9 (aumento de datos estilo DART). Se utilizan 45 layouts reales, que son exactamente los 45 que conservaron las siete etapas de la escalera. El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha configurada como muro de colisión y un saggar de 400 g. La configuración de entrenamiento es AdamW con lr 5e-5, batch 32, imágenes de 192 x 336, 80.000 pasos con checkpoint cada 10.000, semilla 44, sobre una NVIDIA B200. No se indica en la model card si hubo etapas de RL o ajuste posterior a la imitación supervisada.

## Capacidades

- Política visuomotora de una sola tarea: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 de brazo derecho + 20 de mano derecha).
- Predicción de chunks de acción de longitud 30, con normalización media/desviación estándar.
- Entrada multimodal de dos cámaras (cabeza y muñeca derecha) más estado articular propioceptivo.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico: es una política de control, no un modelo de lenguaje.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo de razonamiento explícito ni de visión semántica de propósito general; las imágenes son renders MuJoCo de baja resolución (192 x 336).

## Casos de uso

- Investigación en aumento de datos para imitación: el checkpoint permite comparar directamente el efecto de las excursiones articulares etiquetadas (estilo DART) frente a los conjuntos base de la escalera, manteniendo fijo el resto de hiperparámetros.
- Evaluación real2sim en MuJoCo: sirve como política de referencia para medir la transferencia del simulador al robot cuando la pantalla derecha actúa como muro de colisión y el saggar pesa 400 g.
- Ablación de selección de layouts: al entrenarse solo con los 45 layouts que sobrevivieron a las siete etapas, es útil para estudiar cuánto rendimiento se pierde al descartar configuraciones de escena.
- Punto de partida para ajuste fino en tareas de manipulación de contacto con objetos de geometría cuadrada y masas del orden de 400 g.
- Reproducción de experimentos de ACT con LeRobot 0.4.4: el checkpoint incluye las estadísticas de normalización, lo que facilita reanudar entrenamiento o evaluar sin recalcularlas.
- Estudio de estabilidad de la pinza: las excursiones se excluyen en una ventana de 0,5 s alrededor de cierre y apertura, por lo que el modelo es un caso de prueba para medir el efecto de perturbaciones cerca de eventos críticos de agarre.
- Integración en pipelines de evaluación offline: al ser un `model.pt` autocontenido de 0,4 GB, se puede cargar en scripts de evaluación por lotes sobre trayectorias grabadas sin infraestructura de servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,4 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU con 4 GB o más, aunque el pico real depende del tamaño del encoder visual y del batch.
- GPU de entrenamiento declarada: 1 x NVIDIA B200 para 80.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponibles; por tamaño de checkpoint, cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente, pero no hay medición publicada.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño de 0,4 GB; sin cifras verificadas.
- Opciones de despliegue: carga directa del `model.pt` con LeRobot 0.4.4 (script `posco_act_task_train.py`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-f10-m45-square-joint27-s44-80k | no disponible | chunk 30 | Colocación de saggar cuadrado, brazo y mano derechos | no disponible | Hugging Face (learner1119) |
| ACT estándar de LeRobot | no disponible | chunk configurable | Manipulación genérica | Apache 2.0 (LeRobot) | Repositorio LeRobot |
| Políticas tipo Diffusion Policy | no disponible | horizonte configurable | Manipulación genérica | según implementación | Repositorios de investigación |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo brazo (derecho): no generaliza a otras tareas, objetos ni configuraciones de brazo sin reentrenamiento.
- Entrenado exclusivamente con renders MuJoCo (real2sim): el salto a imágenes de cámara real no está validado en la información disponible.
- Resolución de entrada fija de 192 x 336 y dependencia de dos cámaras concretas (cabeza y muñeca derecha); cambiar la configuración de sensores invalida el modelo.
- Las excursiones de aumento de datos se limitan a 0,075 rad y se excluyen en una ventana de 0,5 s alrededor de cierre y apertura, por lo que la robustez ante perturbaciones mayores o cerca de eventos de agarre no está cubierta.
- Licencia no especificada: no hay autorización explícita para uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Sin métricas publicadas de éxito, error de posición ni latencia: no es posible justificar su uso en producción con datos objetivos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Riesgo de sobreajuste a los 45 layouts concretos de la escalera; el comportamiento fuera de esa distribución no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f10-m45-square-joint27-s44-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de datos o demos.
