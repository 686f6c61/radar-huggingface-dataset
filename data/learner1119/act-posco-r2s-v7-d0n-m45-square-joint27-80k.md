# learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0n-m45-square-joint27-80k` es un modelo de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea concreta de manipulación: colocar un *saggar* cuadrado (una bandeja refractaria) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado en MuJoCo con el modelo real2sim del conjunto POSCO v7.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y emite objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho más 20 de la mano derecha). Se entrenó durante 80.000 pasos con *chunk* de 30 acciones, normalización media/desviación típica y AdamW con tasa de aprendizaje 5e-5, sobre una única NVIDIA B200. El repositorio ocupa 0,2 GB y contiene los pesos en `checkpoint-<step>/model.pt` junto con las estadísticas de normalización.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo generalista, sino un *policy checkpoint* de investigación para una tarea y un montaje robótico específicos. Resulta útil como referencia reproducible de la escalera de datos POSCO v7 (45 layouts reales, variante D0N sin esperas) y como ejemplo de entrenamiento ACT con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política por chunk de 30 acciones; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/quantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de *action chunking*: recibe observaciones visuales de dos cámaras (cabeza y muñeca derecha, render MuJoCo a 192 x 336 píxeles) y el estado articular, y predice un bloque de 30 acciones futuras como objetivos articulares absolutos de 27 dimensiones (7 articulaciones del brazo derecho más 20 de la mano derecha). La normalización de entradas y salidas es media/desviación típica, calculada sobre el conjunto de entrenamiento y almacenada junto a los pesos.

Los datos provienen del conjunto `posco_r2s_v7_d0n_m45_square_joint27`: variante D0N de la escalera POSCO v7, en la que se eliminan todas las esperas de D0 (inicio, cierre y apertura de mano, uniones y final) manteniendo los *ticks* en movimiento a la velocidad de D0 y sin *ticks* de D1. Se usan 45 layouts reales (los 45 que conservaron las siete variantes de la escalera) sobre un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un *saggar* de 400 g. El entrenamiento emplea AdamW con tasa 5e-5, *batch* de 32, semilla 42 y 80.000 pasos, con un checkpoint cada 10.000 pasos, ejecutado en una NVIDIA B200. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Política de manipulación de una sola tarea: trasladar un *saggar* cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Control articular continuo de 27 grados de libertad (brazo derecho de 7 + mano derecha de 20) mediante objetivos articulares absolutos.
- Predicción de *chunks* de 30 acciones, lo que reduce el error de acumulación frente a políticas paso a paso.
- Percepción visual bimodal: cámara de cabeza y cámara de muñeca derecha (render MuJoCo).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, *tool calling*, capacidades de agente ni multilingüismo.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Reproducción de experimentos de la escalera POSCO v7: cargar el checkpoint y evaluar la política sobre los 45 layouts reales para comparar la variante D0N frente a D0 y D1 en términos de tasa de éxito y tiempo de ejecución.
- Aprendizaje por imitación en robótica de manipulación: usar el modelo como línea base de ACT con LeRobot 0.4.4 para nuevas tareas con el mismo montaje de brazo y mano derechos.
- Simulación real2sim en MuJoCo: validar la transferencia de políticas entrenadas en simulación antes de desplegarlas en hardware, aprovechando que las observaciones son renders del propio simulador.
- Investigación sobre eliminación de esperas en datos de demostración: el diseño D0N permite estudiar el efecto de comprimir pausas en la política aprendida sin cambiar la velocidad de los tramos en movimiento.
- Generación de datos sintéticos de trayectorias: la política puede rodar en bucle en MuJoCo para producir rollouts etiquetados que alimenten etapas posteriores de entrenamiento o evaluación.
- Docencia y formación en *imitation learning*: el repositorio (0,2 GB, pesos y estadísticas en un único `model.pt`) es un ejemplo compacto y autocontenido de pipeline ACT completo con checkpoints cada 10.000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,2 GB, lo que sugiere que la inferencia cabe con holgura en GPUs de consumo, pero no se publica el desglose de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos; no se documentan requisitos de inferencia.
- GPU de consumo: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) es plausible que quepa en cualquier GPU con unos pocos GB de VRAM, pero no está confirmado.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo `checkpoint-<step>/model.pt` con estadísticas de normalización). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0n-m45-square-joint27-80k | ACT (LeRobot 0.4.4), política robótica de una tarea | no disponible | chunk de 30 acciones | no disponible | Hugging Face (repo de 0,2 GB) |
| Otros checkpoints POSCO v7 de la escalera (D0, D1, etc.) | ACT, misma tarea y montaje | no disponible | chunk de 30 acciones (inferido del entrenamiento común) | no disponible | no disponible en la información proporcionada |
| ACT original (Zhao et al., 2023) | Action Chunking Transformer, política general de manipulación | no disponible | chunk variable según configuración | no disponible | paper y código públicos |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a objetos, bandejas ni montajes distintos del *saggar* cuadrado sobre la bandeja derecha.
- Entrenada íntegramente en simulación (MuJoCo real2sim); el rendimiento en hardware real no está documentado y puede degradarse por la brecha sim-a-real.
- Solo controla el brazo y la mano derechos (27 articulaciones); no hay control del brazo izquierdo ni de la base.
- Depende de las dos cámaras renderizadas en MuJoCo a 192 x 336; cambios de cámara, iluminación o resolución invalidan las estadísticas de normalización.
- La variante D0N elimina todas las esperas, por lo que la política no ha visto pausas durante el entrenamiento y podría comportarse de forma anómala ante interrupciones o bloqueos.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas: no aplican en el sentido habitual, al no ser un modelo de lenguaje; no se documentan sesgos específicos de la política.
- El checkpoint publicado corresponde a 80.000 pasos; no se indica cuál de los checkpoints intermedios (cada 10.000) es el recomendado para evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0n-m45-square-joint27-80k
- LeRobot 0.4.4 (framework de entrenamiento citado): no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible en la información proporcionada
- Paper de ACT (Action Chunking Transformer): no disponible en la información proporcionada
