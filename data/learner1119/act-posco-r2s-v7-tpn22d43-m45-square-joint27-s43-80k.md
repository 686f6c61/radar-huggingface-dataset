# learner1119/act-posco-r2s-v7-tpn22d43-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-tpn22d43-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. La desarrolla el usuario de Hugging Face `learner1119` como parte de un experimento de comparación de datos denominado POSCO v7. La tarea concreta es manipular un saggar cuadrado (400 g) con el brazo y la mano derechos hasta depositarlo en la bandeja derecha, dentro de un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión.

El modelo consume observaciones multimodales de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) y emite 30 pasos de acción en el espacio `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos absolutos). Se entrenó durante 80.000 pasos con un único checkpoint cada 10.000 pasos sobre una NVIDIA B200, partiendo de un subconjunto de 22 episodios de teleoperación humana extraídos con `numpy default_rng(43).permutation(45)[:22]`.

Su relevancia es metodológica más que de producto: forma parte de una matriz de comparaciones de datos (variantes `tpn22d43`, escala `m45`, tarea `square`) donde se aísla el efecto del submuestreo de episodios y la inicialización por semilla. El repositorio ocupa 0,6 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación de LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `checkpoint-<step>/model.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación por chunking de acciones: un codificador visual procesa las imágenes de las dos cámaras (192 x 336 píxeles), se condiciona con el estado articular y una secuencia de consultas latentes, y el decodificador emite un bloque de 30 acciones en espacio articular absoluto (`joint27`). Las acciones se normalizan con media y desviación estándar calculadas sobre el conjunto de entrenamiento, y las estadísticas se guardan junto a los pesos en `model.pt`.

Los datos proceden de 22 episodios de teleoperación humana en 45 layouts, reproducidos en el modelo MuJoCo v7 (`posco_r2s_v7_tp_m45_square_joint27`) y submuestreados con `numpy default_rng(43).permutation(45)[:22]`. El saggar pesa 400 g y la pantalla derecha actúa como pared de colisión. El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, batch de 32, entrada de imagen 192 x 336 y 80.000 pasos totales, con checkpoints cada 10.000 pasos, ejecutado íntegramente en una NVIDIA B200. No se reporta número de tokens ni técnicas de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Imitación de una tarea robótica concreta de pick-and-place: coger un saggar cuadrado de 400 g con brazo y mano derechos y colocarlo en la bandeja derecha.
- Política solo-juntas: predice objetivos absolutos para 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha).
- Predicción por chunks de 30 acciones, que reduce el error de acumulación frente a predicción paso a paso.
- Observación multimodal con dos vistas renderizadas en MuJoCo: cámara de cabeza y cámara de muñeca derecha, a resolución 192 x 336.
- Condicionamiento en estado articular y acciones normalizadas con las estadísticas incluidas en el checkpoint.
- No se documentan capacidades de generación de texto, visión general, tool calling, agentes ni multilingüismo: es un modelo de control, no un modelo de lenguaje.

## Casos de uso

- Benchmark de submuestreo de datos en imitación robótica: sirve para cuantificar cuánto degrada el rendimiento pasar de 45 a 22 episodios de teleoperación en la misma tarea; al compartir semilla 43 con otras variantes, la comparación es controlada.
- Evaluación de robustness de políticas ACT ante reducciones de datos: útil para decidir presupuestos de recolección de demonstrations antes de escalar a robots reales.
- Simulación real2sim con modelos MuJoCo: permite validar la política en un gemelo digital con física de contacto (saggar de 400 g, pared de colisión) antes de trasladarla a hardware.
- Generación de datasets sintéticos de policy rollouts: los 80.000 pasos y los checkpoints intermedios (cada 10.000) permiten estudiar curvas de aprendizaje y calibrar cuándo parar el entrenamiento.
- Integración en pipelines LeRobot 0.4.4: el checkpoint sigue la convención `checkpoint-<step>/model.pt` con estadísticas, lo que facilita cargarlo con las utilidades estándar de LeRobot para reproducción y evaluación.
- Estudio de políticas de control con estado de mano multiarticulada: los 20 grados de la mano derecha permiten investigar prensión y reorientación de objetos cuadrados en entornos manipulativos.
- Investigación pedagógica sobre chunking de acciones: el horizonte de 30 pasos es un parámetro didáctico aislado y reproducible con el script `posco_act_task_train.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica configuración de entrenamiento (AdamW 5e-5, batch 32, 80.000 pasos, NVIDIA B200, checkpoints cada 10.000 pasos); no se reporta tasa de éxito, error de posición, ni comparativas con las demás variantes de la matriz POSCO v7.

## Requisitos de hardware

- Entrenamiento de referencia: una NVIDIA B200, 80.000 pasos con imágenes 192 x 336, batch 32; el repositorio ocupa 0,6 GB.
- VRAM para inferencia: no disponible en la información proporcionada. Como referencia no cuantificada, una política ACT con dos entradas visuales de 192 x 336 es carga ligera para GPUs de consumo, pero no hay cifras medidas.
- GPU recomendadas: no disponibles en la fuente. El entrenamiento se documenta en B200; no se indica el hardware mínimo de inferencia.
- Cabida en GPU de consumo: no confirmado. El repositorio es pequeño (0,6 GB) y la política tiene que cargar una sola vez el checkpoint y las estadísticas, por lo que es viable en GPUs modestas, aunque no hay confirmación expuesta por el autor.
- Opciones de despliegue: el checkpoint usa el formato PyTorch nativo de LeRobot 0.4.4 (`checkpoint-<step>/model.pt`, pesos más estadísticas). El autor menciona el script de entrenamiento `posco_act_task_train.py`; no se mencionan exportaciones a ONNX, TensorRT, GGUF, vLLM, llama.cpp, Ollama ni TGI (ninguna de estas resulta directamente aplicable a una política ACT).
- Latencia y throughput: no disponibles. El horizonte de chunk de 30 pasos es el único dato de control temporal; no se reportan milisegundos por chunk ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| act-posco-r2s-v7-tpn22d43-m45-square-joint27-s43-80k | no disponible | 30 pasos de acción | no disponible | Hugging Face, 0 descargas, 0 likes |
| Variante de la matriz POSCO v7 con 45 episodios (`posco_r2s_v7_tp_m45_square_joint27`) | no disponible | no disponible | no disponible | no disponible |
| Variante de la matriz POSCO v7 con 11 episodios (subconjunto del draw de 22) | no disponible | no disponible | no disponible | no disponible |
| Modelos similares fuera del autor | no disponible | no disponible | no disponible | no disponible |

Comparativa limitada: la model card sí menciona explícitamente la existencia de un dataset de referencia con 45 episodios (`posco_r2s_v7_tp_m45_square_joint27`) y de un subconjunto de 11 episodios dentro del mismo mutación de semilla, pero no se aportan enlaces ni métricas de esas variantes, y no hay datos de benchmarks ni de parámetros que permitan una tabla de rendimiento.

## Limitaciones y advertencias

- Modelo de una sola tarea: entrenado exclusivamente para la tarea `square` (saggar cuadrado de 400 g, brazo y mano derechos, bandeja derecha). No se documenta capacidad de generalización a otras tareas, objetos o configuraciones.
- Entrenado sobre datos de teleoperación humana (22 episodios): el dominio es estrecho y los sesgos provienen de la estrategia de los operadores, no de un dataset diverso.
- Condicionado a un modelo real2sim concreto (MuJoCo v7, pantalla derecha como pared de colisión): el el rendimiento en hardware real no está validado en la información disponible y puede degradarse por discrepancias de simulación a realidad.
- Resolución de entrada fija 192 x 336 y sensores renderizados: cualquier cambio de cámara, calibración o iluminación queda fuera del dominio de entrenamiento.
- Sin licencia declarada: no se permite determinar uso comercial; debe consultarse con el autor antes de cualquier aplicación productiva.
- Sin evaluaciones publicadas: no hay tasa de éxito, métricas de error ni resultados de benchmark oficiales; no se puede afirmar el nivel de rendimiento.
- El repositorio lleva etiqueta `region:us` y no tiene descargas ni likes en el momento de la consulta; no hay señales de comunidad ni de soporte.
- Riesgo de sobreajuste a las 45 disposiciones de la tarea y a la semilla concreta de submuestreo: la variante con 22 episodios y semilla 43 no debe extrapolarse sin reentrenar.
- En la model card no aparece información sobre idiomas, cuantización ni pipeline; su ausencia limita la integración automática y la estimación de requisitos.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-tpn22d43-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces (paper, blog, repositorio ni demo) en la información disponible.
