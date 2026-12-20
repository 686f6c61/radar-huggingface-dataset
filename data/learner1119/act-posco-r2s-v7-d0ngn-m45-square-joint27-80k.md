# learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0ngn-m45-square-joint27-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. El autor, `learner1119`, lo publica como artefacto experimental dentro de una escalera de datos denominada POSCO v7, orientada a la tarea de colocar un saggar cuadrado (un tipo de bandeja refractaria) sobre la bandeja derecha mediante el brazo y la mano derechos.

El modelo no es un modelo de lenguaje: es una política de imitación que mapea observaciones visuales (cámara de cabeza y cámara de muñeca derecha, renders de MuJoCo) y estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El repositorio ocupa 0,2 GB y contiene pesos y estadísticas de normalización en formato `model.pt` dentro de directorios `checkpoint-<step>/`.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin licencia declarada ni idiomas, pensado para reproducir un experimento concreto de real2sim y no para uso general en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4, chunk de 30 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, con pesos y estadísticas) |

Otros parámetros declarados en la model card: resolución de imagen 192 x 336, normalización mean/std, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42, 80.000 pasos de entrenamiento con checkpoint cada 10.000 pasos, entrenado en una NVIDIA B200.

## Arquitectura y entrenamiento

ACT es un transformer de acción fragmentada (action chunking) que predice secuencias de 30 acciones futuras a partir de observaciones visuales y del estado articular. En este caso la entrada son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y el estado articular, y la salida son objetivos articulares absolutos de 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha. El entrenamiento se realizó con el script `posco_act_task_train.py` sobre LeRobot 0.4.4, con normalización mean/std y AdamW a 5e-5 durante 80.000 pasos en una única NVIDIA B200.

El conjunto de datos `posco_r2s_v7_d0ngn_m45_square_joint27` combina la trayectoria base D0NG con 6 excursiones de hasta 0,075 rad (ninguna dentro de los 0,5 s previos al cierre o apertura) y una etiqueta que retorna a la trayectoria D0NG, al estilo DART, como en el conjunto D5. Incluye 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera) y un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. No se indica el número de episodios ni de tokens/transiciones totales.

## Capacidades

- Política de imitación de una sola tarea: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (joint27).
- Entrada multimodal visual: cámara de cabeza y cámara de muñeca derecha a 192 x 336 píxeles.
- Condicionamiento por estado articular de 27 grados de libertad.
- Robustez parcial a perturbaciones articulares: el dataset de entrenamiento incluye excursiones de hasta 0,075 rad con retorno a la trayectoria nominal.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Investigación en imitación robótica: reproducir el experimento de la escalera POSCO v7 cargando `checkpoint-<step>/model.pt` en LeRobot 0.4.4 y evaluando la tasa de éxito en la tarea del saggar cuadrado.
- Simulación real2sim en MuJoCo: usar el modelo junto al entorno MuJoCo descrito (pantalla derecha como pared de colisión, saggar de 400 g) para validar políticas antes de transferirlas a hardware.
- Estudio de robustez a perturbaciones: las 6 excursiones de hasta 0,075 rad permiten analizar cómo responde la política ante desviaciones articulares y si retorna a la trayectoria nominal.
- Benchmark interno de checkpoints: los checkpoints cada 10.000 pasos (hasta 80.000) permiten trazar curvas de aprendizaje y seleccionar el punto de corte óptimo.
- Comparación de conjuntos de datos: al compartir los 45 layouts reales con el resto de la escalera POSCO v7, sirve para aislar el efecto de la estrategia de aumento de datos (D0NG + DART).
- Docencia y formación en ACT/LeRobot: ejemplo compacto (0,2 GB) de pipeline completo de entrenamiento de una política de acción fragmentada con dos cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,2 GB, por lo que los pesos caben holgadamente en cualquier GPU consumer, pero el consumo real depende del backbone visual y de las dos cámaras a 192 x 336.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica GPU concreta.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación explícita.
- Opciones de despliegue: LeRobot 0.4.4 (carga directa de `model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngn-m45-square-joint27-80k | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas |
| ACT original (Action Chunking Transformer) | no disponible | no aplica | no disponible | no disponible | paper y código públicos |
| Otros checkpoints de la escalera POSCO v7 | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Política de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni configuraciones de cámara.
- Entrenada sobre renders de MuJoCo (real2sim): el salto a hardware real no está validado en la información disponible.
- El dataset tiene solo 45 layouts reales; la cobertura de variabilidad es reducida.
- Sin licencia declarada: no se puede asumir uso comercial ni redistribución.
- Sin pipeline, idiomas ni métricas de evaluación publicadas; 0 descargas y 0 likes indican que es un artefacto no revisado por la comunidad.
- El checkpoint publicado corresponde a 80.000 pasos; no se indica cuál de los checkpoints intermedios es el mejor.
- Riesgo de sobreajuste al simulador y a la geometría concreta del saggar de 400 g y de la pantalla derecha como pared de colisión.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngn-m45-square-joint27-80k
- LeRobot 0.4.4 (dependencia declarada): no se proporciona URL en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona URL en la información disponible
- Paper de ACT: no se proporciona URL en la información disponible
