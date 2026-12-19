# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d4-m45-square-joint27-s45-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) implementada en LeRobot 0.4.4. El modelo ha sido desarrollado por el usuario `learner1119` y resuelve una tarea concreta de manipulación: colocar una saggar (bandeja refractaria) cuadrada en la bandeja derecha mediante el brazo y la mano derechos. Forma parte de una escalera de datos denominada "POSCO v7 data ladder", en la que se comparan configuraciones de entrenamiento con distinto volumen de demostraciones.

El checkpoint corresponde al escalón D4: una demo de teleoperación (leave-one-out) reajustada al nuevo layout y ejecutada, sobre 45 layouts reales que todas las siete configuraciones de la escalera conservaron. El entorno de entrenamiento es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y una saggar de 400 g. Las cámaras son head y right wrist, renderizadas en MuJoCo.

Se trata de un modelo de investigación/experimento de ablación, no de un modelo de lenguaje: no tiene capacidades de generación de texto, tool calling ni multilingüismo. Su relevancia radica en documentar el efecto del volumen y la composición de datos en el rendimiento de una política ACT para una tarea industrial concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), por checkpoint (`checkpoint-<step>/model.pt`) con pesos y estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking with Transformers), que predice bloques de acciones futuras (chunks) de forma condicional a observaciones visuales y al estado del robot. La configuración concreta es: chunk de 30 pasos, normalización mean/std, optimizador AdamW con learning rate 5e-5, batch size 32 e imágenes de entrada de 192 x 336 píxeles. El espacio de estado/acción es `joint27`, compuesto por 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos.

El entrenamiento se realizó con semilla 45 durante 80.000 pasos, guardando un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d4_m45_square_joint27` combina una demo de teleoperación reajustada y ejecutada (D4, leave-one-out) con 45 layouts reales compartidos por las siete configuraciones de la escalera. El simulador MuJoCo incluye la pantalla derecha como muro de colisión y modela la saggar con 400 g de masa. No se documenta en la model card el número total de episodios, ni si hubo aumento de datos o validación cruzada adicional.

## Capacidades

- Control robótico de una única tarea: colocar una saggar cuadrada en la bandeja derecha con el brazo y la mano derechos.
- Predicción de chunks de acción de 30 pasos en el espacio articular `joint27` (7 del brazo + 20 de la mano).
- Entrada multimodal basada en dos cámaras: head y right wrist (render MuJoCo).
- Salida de objetivos articulares absolutos, adecuada para control posicional de bajo nivel.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como punto de la escalera de datos POSCO v7 para medir cómo varía el éxito de la política al cambiar el volumen y la composición de demostraciones (D4 frente a otros escalones).
- Validación de pipelines real2sim: permite comparar el comportamiento en MuJoCo (con la pantalla derecha como muro y saggar de 400 g) frente a la ejecución real, evaluando la fidelidad del modelo de simulación.
- Benchmark de políticas ACT: al fijar semilla 45, 80.000 pasos y chunk 30, es un punto de referencia reproducible para comparar variantes de arquitectura o de normalización.
- Automatización de una celda de manipulación concreta: en un entorno industrial con una saggar de 400 g y una bandeja a la derecha, la política puede ejecutar la colocación de forma autónoma si el layout coincide con los 45 layouts de entrenamiento.
- Estudio de generalización a layouts: al entrenar sobre 45 layouts reales compartidos por las siete configuraciones de la escalera, permite analizar la sensibilidad a cambios de posición de la saggar y de la bandeja.
- Evaluación de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten trazar curvas de éxito frente a pasos de entrenamiento y detectar sobreajuste o mesetas.
- Docencia y reproducción: el repositorio de 0,8 GB y el script `posco_act_task_train.py` facilitan reproducir el entrenamiento en una sola GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones numéricas con otras configuraciones de la escalera POSCO v7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,8 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se documenta la VRAM exacta.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el formato es `model.pt` de PyTorch con estadísticas de normalización; el despliegue esperado es mediante LeRobot 0.4.4 y el script `posco_act_task_train.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de robótica).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d4-m45-square-joint27-s45-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros escalones de la escalera POSCO v7 | ACT (LeRobot 0.4.4) | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; la model card únicamente referencia las siete configuraciones de la escalera POSCO v7 sin detallar sus métricas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a objetos distintos de la saggar cuadrada de 400 g.
- Dependencia del layout: entrenado sobre 45 layouts reales concretos; el rendimiento fuera de esa distribución no está documentado.
- Dependencia del simulador: las cámaras son renders de MuJoCo con la pantalla derecha como muro de colisión; la transferencia a imágenes reales no está verificada en la información disponible.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de evaluación, por lo que no es posible afirmar su fiabilidad en producción.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Sin soporte de lenguaje, tool calling ni agentes: no debe emplearse fuera del ámbito de control robótico para el que fue entrenado.
- Riesgo de sobreajuste a los 45 layouts y a la demo D4 reajustada; los checkpoints intermedios cada 10.000 pasos permiten auditar la evolución, pero no se aportan resultados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s45-80k
- LeRobot (framework): no disponible en la informacion proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace en la informacion proporcionada
- Paper de ACT: no disponible en la informacion proporcionada
- Dataset `posco_r2s_v7_d4_m45_square_joint27`: no disponible como enlace en la informacion proporcionada
