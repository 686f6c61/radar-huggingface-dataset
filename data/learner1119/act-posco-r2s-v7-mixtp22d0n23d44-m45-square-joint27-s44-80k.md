# learner1119/act-posco-r2s-v7-mixtp22d0n23d44-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-mixtp22d0n23d44-m45-square-joint27-s44-80k` es un checkpoint de una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4. El modelo resuelve una tarea concreta de manipulación: depositar un saggar cuadrado (una bandeja refractaria de 400 g) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado de MuJoCo derivado de un modelo real2sim.

El autor, `learner1119`, lo publica como parte de una comparativa de datos del proyecto POSCO v7: el dataset combina 22 episodios de teleoperación humana (reproducidos en el modelo MuJoCo v7) y 23 episodios de planificación automática sin esperas (Plain MP, D0N), todos sobre los mismos 45 layouts reales. El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 44, ejecutado en una NVIDIA B200.

Su relevancia es acotada pero útil: sirve como referencia reproducible de cómo varía el rendimiento de ACT según la mezcla de datos teleoperados frente a planificados, y como ejemplo de pipeline completo (LeRobot + MuJoCo real2sim + normalización media/desviación) para políticas de manipulación con espacio de acciones conjunto de 27 grados de libertad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación por chunk de acciones, chunk = 30) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF ni safetensors publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada ni salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint de PyTorch con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y del estado del robot, con normalización media/desviación de las acciones. En este caso las entradas son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución de 192 x 336 píxeles, y el espacio de estado/acción es `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 44 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos en una NVIDIA B200. El dataset mezcla 22 episodios de teleoperación humana (replay de la teleoperación real de 45 layouts en el modelo MuJoCo v7) y 23 episodios de Plain MP (ruta del planificador v7 sin ninguna espera), seleccionados con `numpy.default_rng(44).permutation(45)`. El modelo real2sim incluye la pantalla derecha como muro de colisión y un saggar de 400 g. No se documenta uso de RLHF, DPO ni datos adicionales fuera de ese conjunto.

## Capacidades

- Generación de acciones de manipulación en espacio articular (27 dimensiones) para una única tarea: colocar el saggar cuadrado sobre la bandeja derecha.
- Predicción de chunks de 30 pasos, lo que reduce el error de acumulación típico de políticas paso a paso.
- Condicionamiento multimodal: imagen de cámara de cabeza y de muñeca derecha más estado articular.
- Operación en simulación MuJoCo real2sim con contacto físico modelado (muro de colisión y peso del objeto).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento, visión general ni audio.

## Casos de uso

- Evaluación comparativa de mezclas de datos en imitación robótica: el checkpoint permite medir, frente a otros checkpoints de la misma serie, cuánto aporta la teleoperación humana frente a la planificación automática (D0N) en la tasa de éxito de la tarea.
- Reproducción de experimentos de real2sim: al estar entrenado sobre el modelo MuJoCo v7 con la pantalla como muro de colisión, sirve para validar pipelines de transferencia sim-a-real antes de desplegar en hardware.
- Línea base para benchmarking de políticas de manipulación: con 80.000 pasos y checkpoints cada 10.000, permite trazar curvas de aprendizaje y comparar con otras arquitecturas (diffusion policy, VLA) sobre el mismo dataset de 45 layouts.
- Estudio de robustez al peso del objeto: el saggar de 400 g y el contacto con la bandeja permiten analizar el efecto de la dinámica de contacto en políticas entrenadas solo en simulación.
- Desarrollo de pipelines LeRobot: el formato `checkpoint-<step>/model.pt` con estadísticas embebidas facilita integrar el modelo en scripts de entrenamiento y evaluación propios (`posco_act_task_train.py`).
- Análisis de generalización entre layouts: al compartir los 45 layouts reales con los otros conjuntos de la comparativa, se puede aislar el efecto de la composición del dataset sin cambiar la geometría de la escena.
- Docencia e investigación en robótica de imitación: ejemplo completo y reproducible de ACT con espacio de acción de 27 DoF (brazo más mano) y dos vistas de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones numéricas con otros checkpoints de la serie.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,8 GB, lo que da una cota superior aproximada del peso de los checkpoints almacenados, pero no se detalla el tamaño de un único checkpoint ni el pico de memoria en inferencia.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en una NVIDIA B200; por el tamaño del modelo y la resolución de imagen (192 x 336), la inferencia es plausible en GPU de gama media, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el formato `model.pt` de LeRobot 0.4.4 se carga con el propio stack de LeRobot; no se publican variantes para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-...-s44-80k (este) | ACT, chunk 30 | no disponible | no aplica | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints de la serie POSCO v7 | ACT, chunk 30 | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada |
| Diffusion Policy (referencia de categoría) | Política de difusión sobre observaciones | no disponible | no aplica | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la información proporcionada solo describe este checkpoint y el dataset asociado.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de bandeja fuera de la tarea de colocar el saggar cuadrado en la bandeja derecha.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el gap sim-a-real no está cuantificado y puede degradar el rendimiento en hardware físico.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de evaluación que permitan juzgar la calidad del checkpoint de 80.000 pasos frente a los intermedios.
- Repositorio sin descargas ni likes y con fecha de creación futura en los metadatos (2026-12-24), lo que sugiere un artefacto de investigación no validado por la comunidad.
- Dependencia fuerte del entorno: las observaciones son renders de MuJoCo con dos cámaras concretas; cambiar resolución, cámaras o modelo físico invalida la política.
- Riesgo de sobreajuste a los 45 layouts del dataset: no hay evidencia de generalización a geometrías no vistas.
- El espacio de acción asume objetivos articulares absolutos de 27 DoF; requiere un robot con la misma cinemática de brazo y mano.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp22d0n23d44-m45-square-joint27-s44-80k
- LeRobot (framework): no disponible en la informacion proporcionada
- Paper de ACT (Action Chunking with Transformers): no disponible en la informacion proporcionada
- Repositorio o script `posco_act_task_train.py`: no disponible en la informacion proporcionada
- Dataset `posco_r2s_v7_mixtp22d0n23d44_m45_square_joint27`: no disponible en la informacion proporcionada
